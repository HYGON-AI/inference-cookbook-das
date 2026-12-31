# Hy4.1 Flash on vLLM

## 模型简介

Hy4.1 Flash 是 Hy 系列模型，本文档提供其在 vLLM 上的 2P1D 部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| Hy4.1-flash-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 20 | 2P1D | shca(sf_b075) | [**`>_`**](#hy41-flash-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-20x-2p1d-shcasf_b075) |

## 环境

```text
shca(sf_b075)镜像：10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261224-2223
```

将 `Hy4.1-flash-Channel-INT4-w4a8` 模型目录挂载到各容器的 `/model`。在各容器的空工作目录中执行以下命令。

```bash
git clone --single-branch --branch release/vllm_v0.33.0 \
  https://github.com/HYGON-AI/adapter-das.git .adapter-das
git clone --single-branch --branch proj_033_hy4_flash_w4a8 \
  https://github.com/HYGON-AI/vllm-plugin-das.git .vllm-plugin-das
python3 -m pip wheel --no-deps --no-build-isolation --wheel-dir ./wheels \
  ./.adapter-das/packaging/hcu-adapter ./.vllm-plugin-das/adapter_extension
python3 -m pip install --no-deps --force-reinstall \
  ./wheels/hcu_adapter-*.whl ./wheels/hcu_vllm_das_plugin-*.whl
```

仅 P0 和 P1 安装以下 DeepGEMM。D 使用镜像自带的 `2.1.0+dtk2610.torch2130.2612241836.g2a658e`。

```bash
python3 -m pip install --no-deps --force-reinstall \
  ./wheels/deepgemm-2.1.0+dtk2610.torch2130.2612111218.g1b0abc-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl
```

## 启动命令

### Hy4.1-flash-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 20x 2P1D shca(sf_b075)

P 使用 2 台节点，每台 8 卡。D 使用 1 台节点、4 卡。将 `<P0_IP>`、`<P1_IP>` 和 `<D_IP>` 替换为各节点的通信 IP。P、D 使用默认端口 `8000`，Proxy 在 D 节点监听 `127.0.0.1:8001`。

#### P 节点准备

P0、P1 各独占一台节点。每台 P 的 Engram 表约占 118 GiB 共享主存，`/dev/shm` 还需为进程间通信预留空间。

启动前，请管理员在 **P0、P1 宿主机** 上分别记录驱动参数的原值，并确认设为 `Y`，避免 Engram 主存注册失败。D 节点无需设置。

```bash
param=/sys/module/hycu/parameters/no_system_mem_limit
cat "$param"
if [ "$(cat "$param")" = N ]; then
  printf 'Y
' | sudo tee "$param"
fi
cat "$param"
```

确认两台宿主机均返回 `Y` 后，在对应容器内启动服务。

#### P0

```bash
export VLLM_USE_MODELSCOPE=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP="<P0_IP>"
export OMP_NUM_THREADS=8
export W4A8_HANG_FIX=1

vllm serve /model \
  --served-model-name hy41-flash-int4-w4a8 \
  --host "<P0_IP>" \
  --numa-bind \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --max-model-len 262144 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"PIECEWISE","custom_ops":["none"],"cudagraph_capture_sizes":[1,2,4,8,16,32,64],"inductor_compile_config":{"benchmark_combo_kernel":false}}' \
  --engram-config '{"cpu_offload":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2},"kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel
```

#### P1

```bash
export VLLM_USE_MODELSCOPE=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP="<P1_IP>"
export OMP_NUM_THREADS=8
export W4A8_HANG_FIX=1

vllm serve /model \
  --served-model-name hy41-flash-int4-w4a8 \
  --host "<P1_IP>" \
  --numa-bind \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --max-model-len 262144 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"PIECEWISE","custom_ops":["none"],"cudagraph_capture_sizes":[1,2,4,8,16,32,64],"inductor_compile_config":{"benchmark_combo_kernel":false}}' \
  --engram-config '{"cpu_offload":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2},"kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel
```

#### D

```bash
export VLLM_USE_MODELSCOPE=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18612
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP="<D_IP>"
export OMP_NUM_THREADS=8
export HIP_VISIBLE_DEVICES=0,1,2,3

vllm serve /model \
  --served-model-name hy41-flash-int4-w4a8 \
  --host "<D_IP>" \
  --tensor-parallel-size 2 \
  --data-parallel-size 2 \
  --numa-bind \
  --all2all-backend allgather_reducescatter \
  --moe-backend aiter \
  --max-model-len 262144 \
  --max-num-seqs 32 \
  --max-num-batched-tokens 256 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,128,192,256]}' \
  --engram-config '{"cpu_offload":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2}}' \
  --speculative-config '{"method":"dfly","num_speculative_tokens":7,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}'
```

#### Proxy

待 P0、P1 和 D 就绪后，在 D 容器的工作目录另开终端执行。

```bash
python3 .vllm-plugin-das/experiments/hy4_pd_proxy/serve_pd_fresh_20261218.py \
  --host 127.0.0.1 --port 8001 \
  --prefill "http://<P0_IP>:8000" 18621 \
  --prefill "http://<P1_IP>:8000" 18621 \
  --decode "http://<D_IP>:8000"
```

## API 调用

### PD 分离

在 D 容器中执行。

```bash
curl http://127.0.0.1:8001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hy41-flash-int4-w4a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```

## 性能测试

### 250K 输入，6 并发

每个请求输入 256000 个 token，其中 217600 个为共享前缀（85%），输出 1280 个 token。先串行发送 4 个请求填充缓存，再预热 3 轮，每轮 6 个请求。正式测试共 12 个请求，统计 TTFT P90、TPOT P90 和 20 卡总输出吞吐。

<details>
<summary>展开测试命令，在新启动且空闲的 D 容器中通过 Proxy 执行</summary>

```bash
python3 - <<'PY'
import asyncio
import random

from vllm.benchmarks.datasets import SampleRequest
from vllm.benchmarks.serve import TaskType, benchmark
from vllm.tokenizers import get_tokenizer

url = "http://127.0.0.1:8001"
model = "hy41-flash-int4-w4a8"
tokenizer = get_tokenizer("/model")
sampling = {"temperature": 0.6, "top_p": 0.95, "seed": 42}
seed = 202612090001
concurrency = 6


def tokens(start, length):
    rng = random.Random(start)
    return [rng.randrange(1000, 100000) for _ in range(length)]


prefix = tokens(seed, 217600)


async def run(start, count, limit, output_len):
    requests = [
        SampleRequest(
            prompt=prefix + tokens(start + i, 38400),
            prompt_len=256000, expected_output_len=output_len,
            request_id=f"hy41-{start}-{i}", request_overrides=sampling.copy(),
        )
        for i in range(count)
    ]
    result = await benchmark(
        task_type=TaskType.GENERATION, endpoint_type="vllm",
        api_url=url + "/v1/completions", base_url=url,
        model_id=model, model_name=model, tokenizer=tokenizer,
        input_requests=requests, logprobs=None, request_rate=float("inf"),
        burstiness=1.0, disable_tqdm=True, num_warmups=0, profile=False,
        selected_percentile_metrics=["ttft", "tpot"], selected_percentiles=[90],
        ignore_eos=True, goodput_config_dict=None, max_concurrency=limit,
        lora_modules=None, extra_headers=None, extra_body=sampling.copy(),
        ready_check_timeout_sec=0,
    )
    if (result["completed"] != count or result["failed"]
            or result["input_lens"] != [256000] * count
            or result["output_lens"] != [output_len] * count):
        raise RuntimeError("Unexpected request count or token length")
    return result


async def main():
    await run(seed + 10000, 4, 1, 1)
    start = seed + concurrency * 100000
    for i in range(3):
        await run(start + i * 20000, concurrency, concurrency, 1280)
    result = await run(start + 50000, 2 * concurrency, concurrency, 1280)
    print(f"TTFT P90 = {result['p90_ttft_ms']:.2f} ms")
    print(f"TPOT P90 = {result['p90_tpot_ms']:.2f} ms")
    print(f"Output throughput = {result['output_throughput']:.2f} token/s")


asyncio.run(main())
PY
```

</details>

## 恢复 P 节点设置

停止服务并确认所有 P worker 退出后，请管理员仅在原值为 `N` 的 P 宿主机上执行以下命令，确认恢复为 `N`。

```bash
printf 'N
' | sudo tee /sys/module/hycu/parameters/no_system_mem_limit
cat /sys/module/hycu/parameters/no_system_mem_limit
```
