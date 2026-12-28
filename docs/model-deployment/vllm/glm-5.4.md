# GLM-5.4 on vLLM

## 模型简介

本文介绍如何在单机 8 张 BW1100 上部署 [GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型。

- **在线生成**选用 TP8EP8，启用 FP8 KV Cache、FlashMLA 和 HIP Graph。
- **长前缀 Prefill** 选用 PCP8EP8，支持 128K 共享前缀和 16K 后缀。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | PCP8EP8 | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-pcp8ep8-mlx) |

## 部署准备

- 使用 HCU 版 vLLM 0.33.0 环境，配套 DTK 26.10、Python 3.12、PyTorch 2.13 和 Transformers 5.20.2。保留环境中的原生 `sgl-kernel`，确认已安装 FlashMLA、支持 HIP IPC 的 DeepGEMM、DeepEP 和 LightOP，且 `hipcc` 支持 `gfx938`。
- 需单独准备 W4A8 量化权重。将权重、配置和分词器放在当前工作目录的 `GLM-5.4-Channel-INT4-w4a8/` 下。检查 `config.json` 中的 `model_type` 为 `glm_loop`，`quantization_config.quant_method` 为 `compressed-tensors`。
- 在同一容器中以同一用户执行以下命令。各终端使用相同的工作目录、系统临时目录和卡号顺序。

### 安装 Plugin 和 Adapter

先安装 [Plugin](https://github.com/HYGON-AI/vllm-plugin-das/commit/a7cb83c16272f27444b8cb4d58f4e5333a9e665d)，再安装 [Adapter](https://github.com/HYGON-AI/adapter-das/commit/68cb5d2ef153330962b6b5551f1544f50390ebdb)。Plugin 在安装时编译 FP8 Decode 和 HIP IPC 算子。

```bash
git clone --no-checkout https://github.com/HYGON-AI/vllm-plugin-das.git
git -C vllm-plugin-das checkout --detach a7cb83c16272f27444b8cb4d58f4e5333a9e665d
HCU_REQUIRE_GLM54_GFX938=1 python3 -m pip install --no-build-isolation --no-deps -e ./vllm-plugin-das/adapter_extension

git clone --no-checkout https://github.com/HYGON-AI/adapter-das.git
git -C adapter-das checkout --detach 68cb5d2ef153330962b6b5551f1544f50390ebdb
python3 -m pip install --no-build-isolation --no-deps -e ./adapter-das/packaging/hcu-adapter
```

### 预加载权重

确认 0–7 号卡空闲后，在第一个终端启动预加载。`--static` 使用 Adapter 内置的 08 专家布局。看到 `Weight cache daemon READY` 后保持该终端运行。已启动相同配置的预加载时，直接检查健康状态。

```bash
HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8" \
  bash adapter-das/examples/glm5.4-w4a8/preload.sh --static
```

在第二个终端检查预加载服务，成功后再执行下方任一启动命令。两个配置均使用 vLLM 默认的用户私有 IPC 目录。`fallback=false` 会在缓存不可用时终止启动，避免重新读取权重。

```bash
curl -fsS http://127.0.0.1:8053/health
```

## 启动命令

两种配置共用同一组卡和预加载权重，每次只启动一个服务。切换配置时先停止当前 `vllm serve`，再打开新终端，避免沿用上一组环境变量。更换权重或专家布局时，先停止所有推理服务，再重启预加载。

### GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

**在线生成**的单请求输入与输出合计最多 2,048 个 token。`--max-num-seqs 128` 是调度上限，实际并发取决于请求长度和启动日志中的 `GPU KV cache size`。保留 `--enforce-eager` 让 vLLM 外层使用 eager 模式，Adapter 通过 `cudagraph` 捕获和回放 Decode 的 HIP Graph。

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 HCU_ADAPTER_GLM54_W4A8=1
export NCCL_IB_DISABLE=1 ROCSHMEM_BACKEND=ipc ROCSHMEM_GDR_DISABLE_HDP=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0 VLLM_WORKER_MULTIPROC_METHOD=spawn OMP_NUM_THREADS=2

vllm serve "$PWD/GLM-5.4-Channel-INT4-w4a8" --served-model-name glm54 --host 127.0.0.1 \
  --tensor-parallel-size 8 --enable-expert-parallel --distributed-executor-backend mp \
  --dtype bfloat16 --enforce-eager --max-model-len 2048 --max-num-seqs 128 \
  --max-num-batched-tokens 8320 --no-enable-chunked-prefill --no-enable-prefix-caching \
  --disable-custom-all-reduce --kv-cache-memory-bytes 11274289152 \
  --gpu-memory-utilization 0.80 --load-format ipc_cache \
  --model-loader-extra-config '{"fallback":false}' \
  --additional-config '{"glm54_decode":{"profile":"fp8_flashmla","cudagraph":true}}'
```

### GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x PCP8EP8 mlx

**长前缀 Prefill** 使用 TP1、PCP8 和 EP8。首次运行或更新 Plugin、DTK 后，在启动目录编译 C4 算子，生成 `./lib/glm54_c4.so`。仅运行在线生成时可跳过此步。

```bash
bash adapter-das/examples/glm5.4-w4a8/build_kernels.sh
```

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 HCU_ADAPTER_GLM54_W4A8=1
export GLM54_PCP=1 GLM54_C4=1 GLM54_HOST_KV=1 GLM54_FP8_WIRE=1
export LIGHTOP_MQA_LOGITS_BETA=1 GPU_MAX_HW_QUEUES=8 NCCL_IB_DISABLE=1 OMP_NUM_THREADS=2
export VLLM_USE_V2_MODEL_RUNNER=1 VLLM_ALLOW_LONG_MAX_MODEL_LEN=1
export VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=3600 VLLM_WORKER_MULTIPROC_METHOD=spawn

vllm serve "$PWD/GLM-5.4-Channel-INT4-w4a8" --served-model-name glm54 --host 127.0.0.1 \
  --tensor-parallel-size 1 --prefill-context-parallel-size 8 --enable-expert-parallel \
  --distributed-executor-backend mp --no-async-scheduling \
  --scheduler-cls hcu_adapter.features.glm54.pcp_scheduler.FixedPrefixScheduler \
  --enforce-eager --dtype bfloat16 --max-model-len 147457 \
  --max-num-batched-tokens 65536 --max-num-seqs 64 \
  --enable-chunked-prefill --enable-prefix-caching --enable-prompt-tokens-details \
  --disable-custom-all-reduce --kv-cache-memory-bytes 12365332480 \
  --gpu-memory-utilization 0.8 --load-format glm54_pcp_ipc \
  --model-loader-extra-config '{"fallback":false}'
```

## API 调用

### 验证在线生成

在另一个终端检查 TP8EP8 服务。每种批量首次使用时需要预热。生成多个 token 后，可在各卡日志中查看 `GLM54 online CUDAGraph replay=` 计数。

```bash
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/v1/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm54","prompt":"请用一句话介绍人工智能。","temperature":0,"max_tokens":32}'
```

### 验证长前缀复用

仅在 PCP8EP8 服务上执行。先发送 131,072 个 token 预热缓存，再追加 16,384 个 token 并生成首个 token，恰好达到 147,457 的长度上限。第二次请求的 `cached_tokens` 应为 `131072`，各卡日志中应出现 `GLM54_C4 DONE`。单独发送 16K 输入会走普通 PCP 注意力路径。

```bash
curl -fsS http://127.0.0.1:8000/health
python3 - <<'PY'
import uuid

import requests

prefix = [1000 + i % 24000 for i in range(131072)]
salt = uuid.uuid4().hex
for prompt in (prefix, prefix + [2000 + i % 24000 for i in range(16384)]):
    response = requests.post(
        "http://127.0.0.1:8000/v1/completions",
        json=dict(model="glm54", prompt=prompt, max_tokens=1, temperature=0,
                  ignore_eos=True, cache_salt=salt),
        timeout=3600,
    )
    response.raise_for_status()
    usage = response.json()["usage"]
    print(usage)
    assert usage["prompt_tokens"] == len(prompt) and usage["completion_tokens"] == 1
assert usage["prompt_tokens_details"]["cached_tokens"] == len(prefix)
PY
```
