# DeepSeek-V3 on SGLang

## 模型简介

DeepSeek-V3-0324 是 DeepSeek V3 系列的 MoE 大模型版本，适用于对话、推理与代码生成场景。本页提供其 INT8 W8A8 量化模型在 HCU 平台上的 SGLang IFB 部署方法。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/DeepSeek-V3-0324-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3-0324-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v3-0324-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v3-0324-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-16x-tp16-mlx) |
| | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 144GB | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v3-0324-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 64GB | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v3-0324-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-16x-tp16-mlx) |

## 启动命令

### DeepSeek-V3-0324-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 8x TP8 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --numa-node 0 0 0 0 1 1 1 1 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --max-running-requests 32 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --trust-remote-code \
  --dtype bfloat16 \
  --tp-size 8 \
  --pp-size 1 \
  --mem-fraction-static 0.9 \
  --attention-backend hcu_mla
```

### DeepSeek-V3-0324-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 16x TP16 mlx

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

#### Node 0

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --max-running-requests 32 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --disable-radix-cache \
  --dtype bfloat16 \
  --tp-size 16 \
  --pp-size 1 \
  --mem-fraction-static 0.9 \
  --attention-backend hcu_mla \
  --numa-node 0 0 0 0 1 1 1 1 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr '<node0_ip>:5000' \
  --host '<node0_ip>'
```

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

```bash
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --max-running-requests 32 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --disable-radix-cache \
  --dtype bfloat16 \
  --tp-size 16 \
  --pp-size 1 \
  --mem-fraction-static 0.9 \
  --attention-backend hcu_mla \
  --numa-node 0 0 0 0 1 1 1 1 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr '<node0_ip>:5000' \
  --host '<node1_ip>'
```

### DeepSeek-V3-0324-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 8x TP8 mlx

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --numa-node 0 0 0 0 1 1 1 1 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --trust-remote-code \
  --dtype bfloat16 \
  --tp-size 8 \
  --pp-size 1 \
  --mem-fraction-static 0.9 \
  --attention-backend hcu_mla
```

### DeepSeek-V3-0324-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 16x TP16 mlx


#### Node 0

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --numa-node 0 0 0 0 1 1 1 1 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --host xxxxx\
  --dist-init-addr "<node0_ip>:xxxxx" \
  --nnodes 2 \
  --node-rank 0 \
  --dtype bfloat16 \
  --tp-size 16 \
  --pp-size 1 \
  --mem-fraction-static 0.85 \
  --attention-backend hcu_mla
```

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

```bash
export USE_DCU_CUSTOM_ALLREDUCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export SGLANG_USE_FUSED_RMS_QUANT=0
export SGLANG_USE_RMS_QUANT_PATH=1
export USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_TORCH_PROFILER_DIR=/workspace/prof
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_RMSNORM_ROPE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1

sglang serve \
  --model-path hygon/DeepSeek-V3-0324-Channel-INT8-w8a8 \
  --numa-node 0 0 0 0 1 1 1 1 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --cuda-graph-max-bs 32 \
  --quantization slimquant_marlin \
  --kv-cache-dtype fp8_e5m2 \
  --trust-remote-code \
  --host xxxxx\
  --dist-init-addr "<node0_ip>:xxxxx" \
  --nnodes 2 \
  --node-rank 1 \
  --dtype bfloat16 \
  --tp-size 16 \
  --pp-size 1 \
  --mem-fraction-static 0.85 \
  --attention-backend hcu_mla
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-V3-0324-Channel-INT8-w8a8",
    messages=[
        {"role": "user", "content": "请介绍一下你自己。"},
    ],
    max_tokens=2048,
)

print(response.choices[0].message.content)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"hygon/DeepSeek-V3-0324-Channel-INT8-w8a8","messages":[{"role":"user","content":"请介绍一下你自己。"}],"max_tokens":128}'
```
