"""CPU checks for portable commands and shared-owner cleanup, without model execution."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock

import launch_pd as launch

HERE = Path(__file__).resolve().parent


class RecipeTests(unittest.TestCase):
    def profile(self,role):
        return json.loads((HERE/(role+'.json')).read_bytes())

    def test_prefill_command(self):
        profile=self.profile('prefill')
        original=json.dumps(profile,sort_keys=True)
        cmd,env=launch.build(profile,{'model':'/model','plugin':'/opt/plugin','role':'prefill'},Path('/tmp/test-p'),'10.0.0.10','shca_0')
        value=lambda key:cmd[cmd.index(key)+1]
        self.assertEqual(cmd[:5],['numactl','--interleave=all','vllm','serve','/model'])
        self.assertEqual([value(k) for k in ['--tensor-parallel-size','--prefill-context-parallel-size','--data-parallel-size']],['1','8','1'])
        self.assertIn('--enable-expert-parallel',cmd)
        self.assertNotIn('--speculative-config',cmd)
        self.assertEqual(value('--moe-backend'),'deep_gemm_mega_moe')
        self.assertEqual(value('--kv-cache-memory-bytes'),str(16*2**30))
        self.assertEqual(json.loads(value('--compilation-config'))['cudagraph_mode'],'PIECEWISE')
        shared=json.loads(value('--additional-config'))['hyv4_flash_engram_shared']
        self.assertEqual(len(shared['run_id']),32)
        self.assertEqual(shared['socket'],'/tmp/test-p/owner.sock')
        self.assertEqual(env['HCU_HY4_FLASH_IHC_PRE'],'2048x1')
        self.assertEqual(env['PYTHONPATH'],'/opt/plugin/adapter_extension/src')
        self.assertEqual(json.dumps(profile,sort_keys=True),original)

    def test_decode_command(self):
        cmd,env=launch.build(self.profile('decode'),{'model':'/model','plugin':'/opt/plugin','role':'decode'},Path('/tmp/test-d'),'10.0.0.12','shca_2')
        value=lambda key:cmd[cmd.index(key)+1]
        self.assertEqual([value(k) for k in ['--tensor-parallel-size','--data-parallel-size']],['2','2'])
        self.assertNotIn('--enable-expert-parallel',cmd)
        self.assertEqual(value('--kv-cache-memory-bytes'),str(24*2**30))
        self.assertEqual(json.loads(value('--speculative-config'))['num_speculative_tokens'],5)
        self.assertEqual(json.loads(value('--kv-transfer-config'))['kv_connector_extra_config']['device_name'],'shca_2')
        self.assertEqual(env['HIP_VISIBLE_DEVICES'],'0,1,2,3')
        self.assertEqual(value('--max-num-batched-tokens'),'192')

    def test_invalid_ip(self):
        with self.assertRaises(ValueError):
            launch.build(self.profile('prefill'),{'role':'prefill','model':'/model','plugin':'/opt/plugin'},Path('/tmp/test-p'),'not-an-ip','shca_0')

    def test_snapshot_values(self):
        values=json.loads((HERE/'verified_results.json').read_bytes())
        rows=values['rows']
        self.assertEqual(len(rows),13)
        self.assertEqual(values['participating_gpus'],20)
        for row in rows:
            m=row['metrics']
            self.assertEqual(m['requests'],2*row['concurrency'])
            self.assertEqual((m['failed'],m['preemptions']),(0,0))
            self.assertAlmostEqual(m['output_tpm_per_participating_gpu'],m['output_throughput']*3)
            self.assertEqual(m['joint_sample_threshold_pass'],m['p90_ttft_ms']<10000 and m['p90_tpot_ms']<40)
        repeats=[r for r in rows if r['workload']=='input61440_output6144' and r['concurrency']==32]
        self.assertEqual(sum(r['metrics']['joint_sample_threshold_pass'] for r in repeats),1)
        self.assertEqual(len(repeats),3)

    def test_cleanup_restores_driver_on_failure(self):
        with tempfile.TemporaryDirectory() as temp:
            work=Path(temp)
            hf=work/'hf_config';hf.mkdir();(hf/'config.json').write_text('{}')
            profile=self.profile('prefill')
            info={'role':'prefill','plugin':'/opt/plugin','model':'/model','source_commit':profile['source_commit'],
                  'profile_sha256':hashlib.sha256((HERE/'prefill.json').read_bytes()).hexdigest(),
                  'hf_config_sha256':hashlib.sha256((hf/'config.json').read_bytes()).hexdigest()}
            (work/'prepared.json').write_text(json.dumps(info))
            driver=work/'driver';driver.write_text('N\n')
            (work/'owner.sock').touch()
            args=argparse.Namespace(work_dir=work,host_ip='10.0.0.10',rdma_device='shca_0',print_command=False,allow_driver_parameter=True)
            owner=Mock();owner.poll.return_value=None
            with patch.object(launch,'PARAMETER',driver),patch.object(launch.subprocess,'run'),patch.object(launch.subprocess,'Popen',side_effect=[owner,RuntimeError('model spawn failed')]),patch.object(launch,'terminate',side_effect=[RuntimeError('cleanup failed'),None]) as stop:
                with self.assertRaisesRegex(RuntimeError,'cleanup failed'):
                    launch.main(args)
                self.assertEqual(stop.call_count,2)
            self.assertEqual(driver.read_text(),'N\n')
            self.assertTrue(json.loads((work/'shutdown.json').read_bytes())['driver_restored'])


if __name__=='__main__':
    unittest.main()
