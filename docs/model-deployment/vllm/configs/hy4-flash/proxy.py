"""Use the frozen upstream request coordinator, adding client discovery and health."""

import hashlib
import importlib.util
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'mooncake_connector_proxy.py'
SHA256 = 'ed6d75b20026fd8714748e6bd3803b1ddaf3857f76ab6f397dbce52582d2e16f'


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SHA256
    spec = importlib.util.spec_from_file_location('frozen_mooncake_proxy', SOURCE)
    upstream = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = upstream
    spec.loader.exec_module(upstream)
    upstream.global_args = upstream.parse_args()
    app = upstream.app

    @app.get('/health')
    async def health():
        if not app.state.ready.is_set():
            raise upstream.HTTPException(status_code=503, detail='Prefill bootstrap is not ready')
        for endpoint in app.state.prefill_clients + app.state.decode_clients:
            response = await endpoint['client'].get('/health', timeout=10)
            response.raise_for_status()
        return {'status': 'ready'}

    @app.get('/v1/models')
    async def models():
        response = await app.state.decode_clients[0]['client'].get('/v1/models', timeout=10)
        response.raise_for_status()
        return response.json()

    import uvicorn
    uvicorn.run(app, host=upstream.global_args.host, port=upstream.global_args.port)


if __name__ == '__main__':
    main()
