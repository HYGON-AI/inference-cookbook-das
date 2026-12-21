"""Prepare pinned HY4 Flash runtime inputs in a dedicated serving container."""
import argparse
import hashlib
import importlib.util
import importlib.metadata
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(args):
    if sys.version_info[:2] != (3, 12):
        raise RuntimeError('The recorded ABI requires Python 3.12')
    profile = json.loads((HERE / (args.role + '.json')).read_text())
    plugin = args.plugin.resolve()
    head = subprocess.check_output(['git', '-C', str(plugin), 'rev-parse', 'HEAD'], text=True).strip()
    if head != profile['source_commit']:
        raise RuntimeError('Wrong plugin revision for ' + args.role)
    subprocess.run(['git', '-C', str(plugin), 'diff', '--exit-code', 'HEAD'], check=True, stdout=subprocess.DEVNULL)
    model = args.model.resolve()
    if digest(model / 'config.json') != profile['model_config_sha256']:
        raise RuntimeError('Model config differs from the recorded checkpoint. Validate the new model before using these results.')
    for name in ('model.safetensors.index.json', 'tokenizer_config.json'):
        if not (model / name).is_file():
            raise FileNotFoundError(model / name)
    import torch
    if not torch.__version__.startswith('2.13.'):
        raise RuntimeError('This profile uses the torch2130 wheels')
    spec = importlib.util.find_spec('vllm')
    if not spec or not spec.origin:
        raise RuntimeError('vLLM is not installed')
    site = Path(spec.origin).parent.parent
    if args.install_core:
        if args.role != 'prefill':
            raise RuntimeError('The Core backport belongs to the P container')
        patch = plugin / 'experiments/hy4_flash_pcp_20261209/core033_pcp_global_write.patch'
        targets = {p: h for p, h in profile['core_files'].items() if p.endswith('.py')}
        if not all((site/p).is_file() and digest(site/p) == h for p,h in targets.items()):
            subprocess.run(['git', 'apply', '--check', str(patch)], cwd=site, check=True)
            subprocess.run(['git', 'apply', str(patch)], cwd=site, check=True)
    for package, expected in profile.get('package_versions', {}).items():
        if importlib.metadata.version(package) != expected:
            raise RuntimeError('Recorded package version differs: ' + package)
    for path, expected in {**profile['core_files'], **profile.get('library_files', {})}.items():
        if not (site/path).is_file() or digest(site/path) != expected:
            raise RuntimeError('Recorded Core ABI mismatch: ' + path)
    if args.check_only:
        print(json.dumps({'role':args.role, 'commit':head, 'model_config_verified':True, 'core_verified':True}))
        return
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=False)
    hf = output / 'hf_config'
    hf.mkdir()
    config = json.loads((model/'config.json').read_bytes())
    if args.role == 'prefill':
        config['text_config']['flash_deepep_ht'] = True
    (hf/'config.json').write_text(json.dumps(config, indent=2)+'\n')
    manifest = {'role':args.role, 'plugin':str(plugin), 'model':str(model),
                'source_commit':head, 'profile_sha256':digest(HERE/(args.role+'.json')),
                'hf_config_sha256':digest(hf/'config.json')}
    (output/'prepared.json').write_text(json.dumps(manifest, indent=2)+'\n')
    print(json.dumps(manifest))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--role', choices=('prefill','decode'), required=True)
    parser.add_argument('--plugin', type=Path, required=True)
    parser.add_argument('--model', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--install-core', action='store_true')
    parser.add_argument('--check-only', action='store_true')
    options = parser.parse_args()
    if options.install_core and options.check_only:
        parser.error('--check-only does not install Core files')
    main(options)
