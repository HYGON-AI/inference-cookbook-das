# MiniMax-2.x on vLLM

## 模型简介

MiniMax-2.x 是 MiniMax 推出的大规模 MoE（混合专家）语言模型系列，总参数量 229B，激活参数约 10B，在长文本理解和生成方面表现突出。
支持模型MiniMax-2.5和MiniMax-2.7，MiniMax-2.7复用MiniMax-2.5的运行命令。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/MiniMax-M2.5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/MiniMax-M2.5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [hygon/MiniMax-M2.5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | PP2TP4 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-8x-pp2tp4-mlx) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-018-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.15.1 | BW1100 | 144G | 8x | PP2TP4 | mlx | [**``>_``**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0151-bw1100-144g-8x-pp2tp4-mlx) |
|  | INT8 W8A8 | 0.15.1 | BW1000 | 64G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0151-bw1000-64g-8x-tp8-mlx) |
| [hygon/MiniMax-M2.5-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/MiniMax-M2.5-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-channel-fp8-w8a8-fp8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | 0.18.1 | BW1100 | 144G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-channel-fp8-w8a8-fp8-w8a8-vllm-0181-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | 0.15.1 | BW1100 | 144G | 8x | PP2TP4 | mlx | [**``>_``**](#minimax-m25-channel-fp8-w8a8-fp8-w8a8-vllm-0151-bw1100-144g-8x-pp2tp4-mlx) |
| [hygon/MiniMax-M2.7-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.7-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m27-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.7-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/MiniMax-M2.7-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m27-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-bf16](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-bf16) | BF16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-bf16](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-bf16) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-bf16](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-bf16) | BF16 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0330-bw1000-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-bf16](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-bf16) | BF16 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0330-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/MiniMax-M2.5-bf16](https://www.modelscope.cn/models/hygon/MiniMax-M2.5-bf16) | BF16 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-021-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#minimax-m25-bf16-bf16-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | 0.15.1 | BW1100 | 144G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-bf16-bf16-vllm-0151-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | 0.15.1 | BW1000 | 64G | 8x | TP8 | mlx | [**``>_``**](#minimax-m25-bf16-bf16-vllm-0151-bw1000-64g-8x-tp8-mlx) |

## 启动命令

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 shca(sf_b075)

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL","custom_ops":["all"]}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL","custom_ops":["all"]}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  --kv-cache-dtype fp8_e4m3 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
    --enable-auto-tool-choice \
    --tool-call-parser minimax_m2 \
    --reasoning-parser minimax_m2
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 8x PP2TP4 mlx

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export USE_FUSED_SILU_MUL_QUANT=1
export USE_FUSED_RMS_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 4 \
  -pp 2 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --disable-cascade-attn
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export USE_FUSED_SILU_MUL_QUANT=1
export USE_FUSED_RMS_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --enable-prefix-caching \
  --disable-cascade-attn
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 K100_AI 64G 8x TP8 mlx

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export USE_FUSED_SILU_MUL_QUANT=1
export USE_FUSED_RMS_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-Channel-INT8-w8a8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --enable-prefix-caching \
  --disable-cascade-attn
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15.1 BW1100 144G 8x PP2TP4 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1


export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export USE_FUSED_SILU_MUL_QUANT=1
export USE_FUSED_RMS_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1 


export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1 
export VLLM_USE_GLOBAL_CACHE13=1 
export VLLM_FUSED_MOE_CHUNK_SIZE=16384  
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1 
export VLLM_USE_AITER_MOE_W8A8=0


vllm serve hygon/MiniMax-M2.5-W8A8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 4 -pp 2 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --disable-cascade-attn
```

### MiniMax-M2.5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15.1 BW1000 64G 8x TP8 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1

export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export USE_FUSED_SILU_MUL_QUANT=1
export USE_FUSED_RMS_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1

export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-W8A8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --enable-prefix-caching \
  --disable-cascade-attn 
```

### MiniMax-M2.5-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL_AND_PIECEWISE","custom_ops":["all"]}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### MiniMax-M2.5-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL_AND_PIECEWISE","custom_ops":["all"]}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### MiniMax-M2.5-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-Channel-FP8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  --kv-cache-dtype fp8_e4m3 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2
```
### MiniMax-M2.5-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.18.1 BW1100 144G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve hygon/MiniMax-M2.5-Channel-FP8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  --kv-cache-dtype fp8_e4m3 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  -q slimquant_marlin
```

### MiniMax-M2.5-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.15.1 BW1100 144G 8x PP2TP4 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1

export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0


vllm serve hygon/MiniMax-M2.5-Channel-FP8-w8a8 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 4 -pp 2 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --disable-cascade-attn \
  -q slimquant_marlin 

```

### MiniMax-M2.7-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.7-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL_AND_PIECEWISE","custom_ops":["all"]}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### MiniMax-M2.7-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.7-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false},"cudagraph_mode":"FULL_AND_PIECEWISE","custom_ops":["all"]}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.33.0 BW1000 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.33.0 BW1000 64G 8x TP8EP8 shca(sf_b075)

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

Eagle3 草稿权重需提前准备到命令指定的本地路径；两平台使用相同的草稿模型。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser minimax_m2 \
  --reasoning-parser minimax_m2 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
    --enable-auto-tool-choice \
    --tool-call-parser minimax_m2 \
    --reasoning-parser minimax_m2
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.92 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
    --enable-auto-tool-choice \
    --tool-call-parser minimax_m2 \
    --reasoning-parser minimax_m2
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0

vllm serve hygon/MiniMax-M2.5-bf16 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --enable-prefix-caching \
  --disable-cascade-attn \
  --kv-cache-dtype fp8_e5m2
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.15.1 BW1100 144G 8x TP8 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1

export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0


vllm serve hygon/MiniMax-M2.5-bf16 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn
```

### MiniMax-M2.5-bf16 BF16 vLLM 0.15.1 BW1000 64G 8x TP8 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HSA_FORCE_FINE_GRAIN_PCIE=1
export NCCL_P2P_LEVEL=SYS
export NCCL_LAUNCH_MODE=GROUP
export NCCL_NET_GDR_READ=1
export VLLM_RPC_TIMEOUT=1800000
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export VLLM_USE_OPT_ZEROS=1
export VLLM_USE_PD_SPLIT=1
export VLLM_V1_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=1
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1

export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_USE_OPT_OP=1
export VLLM_USE_AITER_MOE_W8A8=0


vllm serve hygon/MiniMax-M2.5-bf16 \
  --host 0.0.0.0 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-model-len 73216 \
  --max-num-batched-tokens 16384 \
  -cc '{"pass_config": {"fuse_act_quant": false},
        "cudagraph_mode": "full",
        "custom_ops": ["all"]}' \
  --enable-prefix-caching \
  --disable-cascade-attn
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/MiniMax-M2.5-W8A8",
    messages=[
        {"role": "system", "content": "你是一个专业的 AI 助手。"},
        {"role": "user", "content": "请详细分析大模型在金融领域的应用前景"},
    ],
    max_tokens=4096,
)
print(response.choices[0].message.content)
```

```bash
curl -X POST http://localhost:8000/v1/chat/completions \
-H "Content-Type: application/json" \
-d '{
    "model": "hygon/MiniMax-M2.5-W8A8",
    "messages": [
        {"role": "user", "content": "中国的首都是哪里？"}
    ],
    "max_tokens": 1024
}'

```

### MiniMax-M2.7-Channel-FP8-w8a8（vLLM 0.28.1）

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/MiniMax-M2.7-Channel-FP8-w8a8",
    "messages": [{"role": "user", "content": "中国的首都是什么？"}],
    "max_tokens": 400
  }'
```
