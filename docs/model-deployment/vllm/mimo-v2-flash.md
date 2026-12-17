# MiMo-V2-Flash on vLLM

## 模型简介

本文提供 MiMo-V2-Flash 系列模型在 BW1100、BW1000、K100_AI 上的 vLLM 0.28.1 部署命令，具体权重规格和支持平台见模型列表。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/MiMo-V2-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/MiMo-V2-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiMo-V2-Flash-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#mimo-v2-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |

第二批平台支持：BW1000 不支持以下 FP8 权重模型，仅提供 BW1100 命令：`hygon/MiMo-V2-Flash-Channel-FP8-w8a8`。

## 启动命令

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiMo-V2-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --generation-config vllm \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash

vllm serve hygon/MiMo-V2-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiMo-V2-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash

vllm serve hygon/MiMo-V2-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --tool-call-parser mimo \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/MiMo-V2-Flash-Channel-INT8-w8a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```
