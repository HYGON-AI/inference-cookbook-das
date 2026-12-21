# HY4 Flash cookbook packaging validation

2026-12-21, using the existing DTK 26.10 / Python 3.12 serving container with GPU visibility disabled.

- `python3 -m pytest -p no:cacheprovider -q test_recipe.py test_proxy.py` completed with 6 passed.
- `proxy.py --help`, `prepare_pd.py --help`, `launch_pd.py --help`, and `benchmark_pd.py --help` completed.
- Python syntax, JSON syntax, relative documentation links, generated commands and result denominators were checked.
- P/D command tests cover TP/PCP/DP/EP, fixed DFly5, Graph modes, KV budgets, RDMA device selection and shared owner settings.
- The cleanup test injects a model startup failure and a cleanup failure, then verifies restoration of the driver parameter.
- The proxy test checks actual HTTPX request serialization for both roles, request IDs, transfer metadata, original prompt preservation and decode output limits.
- `verified_results.json` was exported from records whose referenced raw evidence files were SHA-256 checked. The three 60K/C32 repetitions retain one passing and two failing results. The failed original 250K/C16 point is not assigned throughput.

The test runtime had HTTPX 0.29.0, FastAPI 0.136.3, Starlette 1.10.0, AnyIO 4.16.0, Uvicorn 0.56.0 and psutil 7.2.2. The proxy source is pinned and hash-checked by its wrapper.

The performance and HumanEval32 numbers in the recipe belong to the original full-model deployment. The portable launcher and rewritten paths/ports have CPU validation only. This documentation update did not load new model instances or rerun the full GPU workload.
