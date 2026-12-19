# Qwen3 on SGLang

## 模型简介

Qwen3 是阿里通义千问第三代大语言模型，支持 0.6B ~ 235B 多种参数规模，原生支持思考模式和工具调用。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0518-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0518-bw100-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0518-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0512-bw1100-144g-1x-tp1-mlx) |
|                                                                         | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0512-bw1000-64g-1x-tp1-mlx) |
|                                                                         | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-sglang-0512-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0518-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0518-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0518-bw100-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0518-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0512-bw1100-144g-1x-tp1-mlx) |
|                                                                     | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0512-bw1000-64g-1x-tp1-mlx) |
|                                                                     | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-sglang-0512-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-sglang-0518-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-sglang-0518-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-sglang-0518-k100_ai-64g-1x-tp1-mlx) |
| | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-sglang-0512-bw1100-144g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0518-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0518-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0518-bw100-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0518-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0512-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0512-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.5.10 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-sglang-0510-bw1000-64g-1x-tp1-mlx) |
| [hygon/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-sglang-0518-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0518-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0518-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0518-bw100-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0518-k100_ai-64g-2x-tp2-mlx) |
|   | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0512-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0512-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-sglang-0512-k100_ai-64g-2x-tp2-mlx) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0518-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0518-bw100-64g-4x-tp4-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0518-k100_ai-64g-4x-tp4-mlx) |
| | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2x | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0512-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 4x | TP4 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0512-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | 0.5.10 | BW1100 | 144G | 2x | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-sglang-0510-bw1100-144g-2x-tp2-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0518-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0518-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | 0.5.18 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0518-k100_ai-64g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0512-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0512-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0512-k100_ai-64g-8x-tp8-mlx) |
|  | BF16 | 0.5.10 | BW1100 | 144G | 4x | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-sglang-0510-bw1100-144g-4x-tp4-mlx) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0518-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0518-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0518-k100_ai-64g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0512-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0512-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-sglang-0512-k100_ai-64g-8x-tp8-mlx) |

## 启动命令

### Qwen3-0.6B BF16 SGLang 0.5.18 BW1000 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-0.6B BF16 SGLang 0.5.18 BW100 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-0.6B BF16 SGLang 0.5.18 K100_AI 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.85 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-0.6B BF16 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-0.6B BF16 SGLang 0.5.12 BW1000 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-0.6B BF16 SGLang 0.5.12 K100_AI 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-0.6B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.85 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.18 BW1100 144G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.18 BW1000 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.18 BW100 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.18 K100_AI 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.12 BW1000 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-4B BF16 SGLang 0.5.12 K100_AI 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-overlap-schedule \
  --attention-backend fa3 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3
```

### Qwen3-4B-Thinking-2507 BF16 SGLang 0.5.18 BW1100 144G 1x TP1 mlx

~~~bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B-Thinking-2507 \
  --tp-size 1 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64
~~~

### Qwen3-4B-Thinking-2507 BF16 SGLang 0.5.18 BW1000 64G 1x TP1 mlx

~~~bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B-Thinking-2507 \
  --tp-size 1 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64
~~~

### Qwen3-4B-Thinking-2507 BF16 SGLang 0.5.18 K100_AI 64G 1x TP1 mlx

~~~bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-4B-Thinking-2507 \
  --tp-size 1 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64
~~~

### Qwen3-4B-Thinking-2507 BF16 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-4B-Thinking-2507 \
  --tp-size 1 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64
```

### Qwen3-8B BF16 SGLang 0.5.18 BW1100 144G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0 >/dev/null 2>&1 || true
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1
export SGLANG_TORCH_COMPILE_MODE=default

sglang serve \
  --host 127.0.0.1 \
  --model-path Qwen/Qwen3-8B \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --skip-server-warmup \
  --attention-backend fa3 \
  --kv-cache-dtype auto \
  --enable-torch-compile \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --cuda-graph-max-bs 128 \
  --torch-compile-max-bs 128 \
  --chunked-prefill-size 4096
```

### Qwen3-8B BF16 SGLang 0.5.18 BW1000 64G 1x TP1 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-8B \
  --tp-size 1 \
  --trust-remote-code \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.85 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen
```

### Qwen3-8B BF16 SGLang 0.5.18 BW100 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0 >/dev/null 2>&1 || true
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1
export SGLANG_TORCH_COMPILE_MODE=default

sglang serve \
  --host 127.0.0.1 \
  --model-path Qwen/Qwen3-8B \
  --dtype bfloat16 \
  --tp-size 1 \
  --mem-fraction-static 0.9 \
  --trust-remote-code \
  --page-size 64 \
  --skip-server-warmup \
  --attention-backend fa3 \
  --kv-cache-dtype auto \
  --enable-torch-compile \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --cuda-graph-max-bs 128 \
  --torch-compile-max-bs 128 \
  --chunked-prefill-size 4096
```

### Qwen3-8B BF16 SGLang 0.5.18 K100_AI 64G 1x TP1 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-8B \
  --tp-size 1 \
  --trust-remote-code \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.85 \
  --port 30000
```

### Qwen3-8B BF16 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-8B \
  --tp-size 1 \
  --trust-remote-code \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.85 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen
```

### Qwen3-8B BF16 SGLang 0.5.12 BW1000 64G 1x TP1 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-8B \
  --tp-size 1 \
  --trust-remote-code \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.85 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen
```

### Qwen3-8B BF16 SGLang 0.5.10 BW1000 64G 1x TP1 mlx

```bash
python -m sglang.launch_server \
    --model-path Qwen/Qwen3-8B \
    --tp-size 1 \
    --trust-remote-code \
    --attention-backend fa3 \
    --page-size 64 \
    --mem-fraction-static 0.85
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1

unset SGLANG_USE_MARLIN_W16A16_MOE
unset SGLANG_ROCM_USE_AITER_MOE

sglang serve \
  --model-path hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --quantization w8a8_int8 \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 1 \
  --page-size 64 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 K100_AI 64G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1

unset SGLANG_USE_MARLIN_W16A16_MOE
unset SGLANG_ROCM_USE_AITER_MOE

sglang serve \
  --model-path hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --quantization w8a8_int8 \
  --tensor-parallel-size 1 \
  --page-size 64 \
  --tool-call-parser qwen \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.18 BW1100 144G 1x TP1 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 1 \
  --page-size 64 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.18 BW1000 64G 2x TP2 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --kv-cache-dtype fp8_e5m2 \
  --tensor-parallel-size 2 \
  --page-size 64 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.18 BW100 64G 2x TP2 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --moe-runner-backend triton \
  --tensor-parallel-size 2 \
  --page-size 64 \
  --tool-call-parser qwen \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.18 K100_AI 64G 2x TP2 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --moe-runner-backend triton \
  --tensor-parallel-size 2 \
  --page-size 64 \
  --tool-call-parser qwen \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 1 \
  --page-size 64 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.12 BW1000 64G 2x TP2 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --kv-cache-dtype fp8_e5m2 \
  --tensor-parallel-size 2 \
  --page-size 64 \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B BF16 SGLang 0.5.12 K100_AI 64G 2x TP2 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0


sglang serve \
  --model-path Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype float16 \
  --moe-runner-backend triton \
  --tensor-parallel-size 2 \
  --page-size 64 \
  --tool-call-parser qwen \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --model-path hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype bfloat16 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --tensor-parallel-size 1 \
  --kv-cache-dtype fp8_e4m3 \
  --page-size 64 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1

sglang serve \
  --model-path hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype bfloat16 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --tensor-parallel-size 1 \
  --kv-cache-dtype fp8_e5m2 \
  --page-size 64 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 K100_AI 64G 1x TP1 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_TORCH_PROFILER_DIR=/home/profile
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
sysctl -w kernel.numa_balancing=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --numa-node 0 0 0 0 1 1 1 1 \
  --dtype bfloat16 \
  --quantization w8a8_int8 \
  --moe-runner-backend triton \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --tensor-parallel-size 1 \
  --page-size 64 \
  --mem-fraction-static 0.9 \
  --attention-backend fa3
```

### Qwen3-32B BF16 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_BAILING_RMS_ROTARY=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --trust-remote-code \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 2 \
  --kv-cache-dtype fp8_e4m3 \
  --pp-size 1 \
  --mem-fraction-static 0.8
```

### Qwen3-32B BF16 SGLang 0.5.18 BW1000 64G 4x TP4 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_BAILING_RMS_ROTARY=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --tool-call-parser qwen3_coder \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 4 \
  --pp-size 1 \
  --mem-fraction-static 0.9
```

### Qwen3-32B BF16 SGLang 0.5.18 BW100 64G 4x TP4 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_BAILING_RMS_ROTARY=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --trust-remote-code \
  --tool-call-parser qwen3_coder \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 4 \
  --pp-size 1 \
  --mem-fraction-static 0.9
```

### Qwen3-32B BF16 SGLang 0.5.18 K100_AI 64G 4x TP4 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --trust-remote-code \
  --tool-call-parser qwen3_coder \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 4 \
  --pp-size 1 \
  --mem-fraction-static 0.9
```

### Qwen3-32B BF16 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_BAILING_RMS_ROTARY=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --trust-remote-code \
  --tool-call-parser qwen \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 2 \
  --kv-cache-dtype fp8_e4m3 \
  --pp-size 1 \
  --mem-fraction-static 0.8
```

### Qwen3-32B BF16 SGLang 0.5.12 BW1000 64G 4x TP4 mlx

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_BAILING_RMS_ROTARY=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --page-size 64 \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --tool-call-parser qwen \
  --disable-custom-all-reduce \
  --reasoning-parser qwen3 \
  --model-path Qwen/Qwen3-32B \
  --attention-backend fa3 \
  --tp-size 4 \
  --pp-size 1 \
  --mem-fraction-static 0.9
```

### Qwen3-32B BF16 SGLang 0.5.10 BW1100 144G 2x TP2 mlx

```bash
python -m sglang.launch_server \
    --model-path Qwen/Qwen3-32B \
    --tp-size 2 \
    --trust-remote-code \
    --attention-backend fa3 \
    --page-size 64 \
    --mem-fraction-static 0.85
```

### Qwen3-235B-A22B BF16 SGLang 0.5.18 BW1100 144G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder
```

### Qwen3-235B-A22B BF16 SGLang 0.5.18 BW1000 64G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7

sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --mem-fraction-static 0.93 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder
```

### Qwen3-235B-A22B BF16 SGLang 0.5.18 K100_AI 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder \
  --mem-fraction-static 0.95 \
  --disable-custom-all-reduce
```

### Qwen3-235B-A22B BF16 SGLang 0.5.12 BW1100 144G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen
```

### Qwen3-235B-A22B BF16 SGLang 0.5.12 BW1000 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --mem-fraction-static 0.95 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen
```

### Qwen3-235B-A22B BF16 SGLang 0.5.12 K100_AI 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B \
  --tp-size 8 \
  --attention-backend fa3 \
  --page-size 64 \
  --trust-remote-code \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen \
  --mem-fraction-static 0.95 \
  --disable-custom-all-reduce
```

### Qwen3-235B-A22B BF16 SGLang 0.5.10 BW1100 144G 4x TP4 mlx

```bash
python -m sglang.launch_server \
    --model-path Qwen/Qwen3-235B-A22B \
    --tp-size 4 \
    --trust-remote-code \
    --attention-backend fa3 \
    --page-size 64 \
    --mem-fraction-static 0.90
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.18 BW1100 144G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen3_coder
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.18 BW1000 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.95 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen3_coder \
  --context-length 32768
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.18 K100_AI 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.90 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen3_coder \
  --disable-custom-all-reduce
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.12 BW1100 144G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.12 BW1000 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.95 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen \
  --context-length 32768
```

### Qwen3-235B-A22B-Instruct-2507 BF16 SGLang 0.5.12 K100_AI 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --tp-size 8 \
  --trust-remote-code \
  --mem-fraction-static 0.90 \
  --attention-backend fa3 \
  --page-size 64 \
  --tool-call-parser qwen \
  --disable-custom-all-reduce
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3-8B",
    messages=[{"role": "user", "content": "解释量子计算的基本原理"}],
    max_tokens=1024,
)
print(response.choices[0].message.content)
```
