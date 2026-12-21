"""Launch one pinned HY4 Flash role with shared Engram lifetime on a P host."""
import argparse
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import shlex
import signal
import subprocess
import sys
import time
import uuid

HERE = Path(__file__).resolve().parent
PARAMETER = Path('/sys/module/hycu/parameters/no_system_mem_limit')


def build(profile, prepared, work, host_ip, device):
    ipaddress.ip_address(host_ip)
    command = list(profile['command'])
    command[2] = prepared['model']
    transfer = json.loads(command[command.index('--kv-transfer-config')+1])
    transfer['kv_connector_extra_config']['device_name'] = device
    command[command.index('--kv-transfer-config')+1] = json.dumps(transfer)
    command += ['--hf-config-path', str(work/'hf_config')]
    env = dict(profile['environment'])
    env['VLLM_HOST_IP'] = host_ip
    env['PYTHONPATH'] = str(Path(prepared['plugin'])/'adapter_extension/src')
    if prepared['role'] == 'prefill':
        shared = {'run_id':uuid.uuid4().hex, 'socket':str(work/'owner.sock')}
        extra = json.loads(command[command.index('--additional-config')+1])
        extra['hyv4_flash_engram_shared'] = shared
        command[command.index('--additional-config')+1] = json.dumps(extra)
        env['VLLM_LOGGING_CONFIG_PATH'] = str(HERE/'prefill_logging.json')
    return ['numactl', '--interleave=all', *command], env


def terminate(child):
    if child is None or child.poll() is not None:
        return
    import psutil
    try:
        parent = psutil.Process(child.pid)
        owned = [parent, *parent.children(recursive=True)]
    except psutil.NoSuchProcess:
        child.wait(timeout=30)
        return
    for item in reversed(owned):
        try:
            item.terminate()
        except psutil.NoSuchProcess:
            pass
    _, alive = psutil.wait_procs(owned, timeout=30)
    for item in alive:
        try:
            item.kill()
        except psutil.NoSuchProcess:
            pass
    child.wait(timeout=30)


def main(args):
    work = args.work_dir.resolve()
    prepared = json.loads((work/'prepared.json').read_bytes())
    profile_path = HERE/(prepared['role']+'.json')
    if hashlib.sha256(profile_path.read_bytes()).hexdigest() != prepared['profile_sha256']:
        raise RuntimeError('Prepared profile changed')
    if hashlib.sha256((work/'hf_config/config.json').read_bytes()).hexdigest() != prepared['hf_config_sha256']:
        raise RuntimeError('Prepared model config changed')
    profile = json.loads(profile_path.read_bytes())
    command, env = build(profile,prepared,work,args.host_ip,args.rdma_device)
    if args.print_command:
        print('\n'.join('export '+k+'='+shlex.quote(v) for k,v in env.items()))
        print(shlex.join(command))
        return
    subprocess.run([sys.executable,str(HERE/'prepare_pd.py'),'--role',prepared['role'],
        '--plugin',prepared['plugin'],'--model',prepared['model'],'--output-dir',str(work),
        '--check-only'],check=True)
    if (work/'launch.json').exists():
        raise RuntimeError('Use a fresh work directory for each launch')
    os.umask(0o077)
    environment = dict(os.environ, **env)
    environment.pop('VLLM_PLUGINS',None)
    if len(os.fsencode(work/'owner.sock')) > 100:
        raise ValueError('Work directory is too long for a shared owner socket')
    owner = model = None
    previous = None
    changed = False
    try:
        if prepared['role'] == 'prefill':
            if not args.allow_driver_parameter:
                raise RuntimeError('P shared Engram requires --allow-driver-parameter on its dedicated host')
            previous = PARAMETER.read_text().strip()
            if previous != 'N':
                raise RuntimeError('Expected no_system_mem_limit=N before the shared owner starts')
            extra = json.loads(command[command.index('--additional-config')+1])['hyv4_flash_engram_shared']
            with (work/'owner.log').open('x') as stream:
                owner = subprocess.Popen([sys.executable,'-m','hcu_vllm_das.models.hy_v4_flash.shared_engram',
                    '--model',prepared['model'],'--socket',extra['socket'],'--run-id',extra['run_id']],
                    env=dict(environment,HIP_VISIBLE_DEVICES='-1'),stdout=stream,stderr=subprocess.STDOUT)
            deadline = time.monotonic()+600
            while not Path(extra['socket']).exists():
                if owner.poll() is not None:
                    raise RuntimeError('Shared owner exited, inspect owner.log')
                if time.monotonic()>deadline:
                    raise TimeoutError('Shared owner did not become ready')
                time.sleep(1)
            changed = True
            PARAMETER.write_text('Y\n')
            if PARAMETER.read_text().strip() != 'Y':
                raise RuntimeError('Driver mapping parameter was not applied')
        with (work/'server.log').open('x') as stream:
            model = subprocess.Popen(command,env=environment,stdout=stream,stderr=subprocess.STDOUT)
            (work/'launch.json').write_text(json.dumps({'pid':model.pid,'command':command,
                'environment':env,'source_commit':prepared['source_commit'],'started_unix':time.time()},indent=2)+'\n')
            while model.poll() is None:
                if owner is not None and owner.poll() is not None:
                    raise RuntimeError('Shared owner stopped during serving')
                time.sleep(1)
            return model.returncode
    finally:
        try:
            terminate(model)
        finally:
            try:
                terminate(owner)
            finally:
                if changed:
                    PARAMETER.write_text(previous+'\n')
                (work/'shutdown.json').write_text(json.dumps({'driver_restored':not changed or PARAMETER.read_text().strip()==previous,
                    'finished_unix':time.time()})+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work-dir',type=Path,required=True)
    parser.add_argument('--host-ip',required=True)
    parser.add_argument('--rdma-device',required=True)
    parser.add_argument('--print-command',action='store_true')
    parser.add_argument('--allow-driver-parameter',action='store_true')
    args=parser.parse_args()
    signal.signal(signal.SIGTERM,lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        raise SystemExit(main(args))
    except KeyboardInterrupt:
        raise SystemExit(130)
