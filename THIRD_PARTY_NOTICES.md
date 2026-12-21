# Third-Party Notices

The third-party source code redistributed by this repository is listed below.

The documentation references third-party models, frameworks, tools, services, and their public documentation. External projects remain subject to their respective licenses and terms.

If third-party source code or copied/adapted examples are added later, record the project name, repository URL, fixed commit or version, copyright, license, local path, and HYGON modifications in this file before release.

## HY4 Flash Mooncake proxy

The HY4 Flash recipe vendors vLLM's `examples/disaggregated/mooncake_connector/mooncake_connector_proxy.py` at commit `5f1df80d3663a236c4b30d0948dca6f83619f227` as `docs/model-deployment/vllm/configs/hy4-flash/mooncake_connector_proxy.py`. Copyright contributors to the vLLM project. Licensed under Apache-2.0, with a copy at `docs/model-deployment/vllm/configs/hy4-flash/LICENSE`. The vendored file is unchanged, SHA-256 `ed6d75b20026fd8714748e6bd3803b1ddaf3857f76ab6f397dbce52582d2e16f`.

`docs/model-deployment/vllm/configs/hy4-flash/proxy.py` adds a wrapper with health and model-discovery endpoints. The launch profiles, benchmark helpers and recorded results originate from the HY4 Flash deployment work in this repository's project environment. Packaging relocates local imports and paths without changing the benchmark workload or warmup logic. The external plugin implementation is referenced by fixed commits in `HYGON-AI/vllm-plugin-das` and is not copied into this cookbook.
