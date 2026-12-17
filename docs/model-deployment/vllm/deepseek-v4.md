# DeepSeek-V4 on vLLM

## 模型简介

DeepSeek-V4 是 DeepSeek 系列大语言模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP4DP4EP16 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp4dp4ep16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP4DP4EP16 | shca(sf_b075) | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp4dp4ep16-shcasf_b075) |
| [hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel) | INT4 W4A8 | 0.28.1 | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-vllm-0281-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-vllm-0281-bw1100-96g-8x-dp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8) | FP8 | 0.28.1 | BW1100 | 144G | 16 | TP4DP4EP16 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-vllm-0281-bw1100-144g-16x-tp4dp4ep16-mlx) |
| [hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8) | FP8 | 0.33.0 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-vllm-0330-bw1100-96g-32x-tp4dp8ep32-mlx) |
|  | FP8 | 0.28.1 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-vllm-0281-bw1100-96g-32x-tp4dp8ep32-mlx) |
| [hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 16 | TP4DP4EP16 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-16x-tp4dp4ep16-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-32x-tp4dp8ep32-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 32 | TP32EP32 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-32x-tp32ep32-mlx) |
| [hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8) | FP8 | 0.28.1 | BW1100 | 144G | 16 | TP4DP4EP16 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-fp8-w8a8-fp8-vllm-0281-bw1100-144g-16x-tp4dp4ep16-mlx) |
| [hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8) | FP8 | 0.33.0 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-fp8-w8a8-fp8-vllm-0330-bw1100-96g-32x-tp4dp8ep32-mlx) |
|  | FP8 | 0.28.1 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-fp8-w8a8-fp8-vllm-0281-bw1100-96g-32x-tp4dp8ep32-mlx) |
| [hygon/DeepSeek-V4-Pro-0813-INT8-Channel](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-0813-INT8-Channel) | INT8 | 0.28.1 | BW1100 | 144G | 16 | TP4DP4EP16 | mlx | [**`>_`**](#deepseek-v4-pro-0813-int8-channel-int8-vllm-0281-bw1100-144g-16x-tp4dp4ep16-mlx) |
|  | INT8 | 0.28.1 | BW1100 | 96G | 32 | TP4DP8EP32 | mlx | [**`>_`**](#deepseek-v4-pro-0813-int8-channel-int8-vllm-0281-bw1100-96g-32x-tp4dp8ep32-mlx) |
| [hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8) | INT4 W4A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP8DP2EP16 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-96g-16x-tp8dp2ep16-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v4-pro-0813-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16 | shca(sf_b075) | [**`>_`**](#deepseek-v4-pro-0813-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16-shcasf_b075) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8`、`hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8`。

## 启动命令

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x DP8EP8 mlx

```bash

vllm serve hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.8 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx

```bash
vllm serve hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.85 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x DP8EP8 mlx

```bash
vllm serve hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.85 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --quantization compressed-tensors \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.94 \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --quantization compressed-tensors \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 4096 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.94 \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --quantization compressed-tensors \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 4096 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.94 \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --quantization compressed-tensors \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 4096 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x DP8EP8 mlx

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.8 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.85 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x DP8EP8 mlx

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.85 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 8x DP8EP8 mlx

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.8 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 8x DP8EP8 mlx

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.85 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP4DP4EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 和 `DATA_PARALLEL_ADDRESS` 均填写 rank 0 节点地址，`MASTER_PORT` 和 `DATA_PARALLEL_RPC_PORT` 分别使用两个不同的可用端口。每个变量的取值须在所有节点保持一致，curl请求地址：${MASTER_ADDR}，默认端口：8000。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.9 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --data-parallel-size 4 \
  --data-parallel-size-local 2 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --api-server-count 1 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --disable-custom-all-reduce
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.9 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --data-parallel-size 4 \
  --data-parallel-size-local 2 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --disable-custom-all-reduce
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP4DP4EP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 和 `DATA_PARALLEL_ADDRESS` 均填写 rank 0 节点地址，`MASTER_PORT` 和 `DATA_PARALLEL_RPC_PORT` 分别使用两个不同的可用端口。每个变量的取值须在所有节点保持一致，curl请求地址：${MASTER_ADDR}，默认端口：8000。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.9 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --data-parallel-size 4 \
  --data-parallel-size-local 2 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --api-server-count 1 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --disable-custom-all-reduce
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --gpu-memory-utilization 0.9 \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --data-parallel-size 4 \
  --data-parallel-size-local 2 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --disable-custom-all-reduce
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 vLLM 0.28.1 BW1100 144G 8x DP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.8 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x DP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --gpu-memory-utilization 0.85 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --max-model-len -1
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export NCCL_P2P_DISABLE=1
export TORCH_NCCL_ASYNC_ERROR_HANDLING=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export NCCL_P2P_DISABLE=1
export TORCH_NCCL_ASYNC_ERROR_HANDLING=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export NCCL_P2P_DISABLE=1
export TORCH_NCCL_ASYNC_ERROR_HANDLING=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --reasoning-config '{"reasoning_parser":"deepseek_v4","reasoning_start_str":"","reasoning_end_str":""}' \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 vLLM 0.28.1 BW1100 144G 16x TP4DP4EP16 mlx

#### rank 0

```bash
vllm serve /llm-models/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${master_node_ip}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 1

```bash
vllm serve /llm-models/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${master_node_ip}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 vLLM 0.33.0 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 vLLM 0.28.1 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 16x TP4DP4EP16 mlx

`master_node_ip` 为 rank 0 节点地址。

#### rank 0

```bash
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${master_node_ip}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 1

```bash
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${master_node_ip}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 32x TP32EP32 mlx

在四个节点分别执行对应命令；`master_node_ip` 为 rank 0 节点地址，各节点保持一致。

#### rank 0

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${master_node_ip}" \
  --moe-backend aiter \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 1

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --headless \
  --master-addr "${master_node_ip}" \
  --moe-backend aiter \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 2

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --headless \
  --master-addr "${master_node_ip}" \
  --moe-backend aiter \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 3

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=7200
vllm serve hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --headless \
  --master-addr "${master_node_ip}" \
  --moe-backend aiter \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

### DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 FP8 vLLM 0.28.1 BW1100 144G 16x TP4DP4EP16 mlx

`master_node_ip` 为 rank 0 节点地址。

#### rank 0

```bash
vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${master_node_ip}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 1

```bash
vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${master_node_ip}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

### DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 FP8 vLLM 0.33.0 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 FP8 vLLM 0.28.1 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-FP8-w8a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-0813-INT8-Channel INT8 vLLM 0.28.1 BW1100 144G 16x TP4DP4EP16 mlx

`master_node_ip` 为 rank 0 节点地址。

#### rank 0

```bash
vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${master_node_ip}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

#### rank 1

```bash
vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 4 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${master_node_ip}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enforce-eager \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 16 \
  --gpu-memory-utilization 0.9
```

### DeepSeek-V4-Pro-0813-INT8-Channel INT8 vLLM 0.28.1 BW1100 96G 32x TP4DP8EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --api-server-count 1 \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 1

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 2

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

#### rank 3

```bash
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/DeepSeek-V4-Pro-0813-INT8-Channel \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 4 \
  --data-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --data-parallel-size-local 2 \
  --enable-expert-parallel \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --all2all-backend deepep_auto \
  --moe-backend deep_gemm \
  --kv-cache-dtype fp8 \
  --block-size 256 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 167936 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8
```

### DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --distributed-executor-backend mp \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-model-len 65536 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 64
```

### DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1100 96G 16x TP8DP2EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --disable-custom-all-reduce \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --data-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-cudagraph-capture-size 64 \
  --max-model-len 167936 \
  --gpu-memory-utilization 0.9 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export ROCSHMEM_GDA_RAIL_ONLY=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export VLLM_ENGINE_READY_TIMEOUT_S=7200

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --disable-custom-all-reduce \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 8 \
  --data-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --max-cudagraph-capture-size 64 \
  --max-model-len 167936 \
  --gpu-memory-utilization 0.9 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --gpu-memory-utilization 0.96 \
  --max-model-len 120000 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 64 \
  --max-cudagraph-capture-size 16
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --gpu-memory-utilization 0.96 \
  --max-model-len 120000 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 64 \
  --max-cudagraph-capture-size 16
```

### DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --gpu-memory-utilization 0.96 \
  --max-model-len 120000 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 64 \
  --max-cudagraph-capture-size 16
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1

vllm serve hygon/DeepSeek-V4-Pro-0813-Channel-INT4-w4a8 \
  --trust-remote-code \
  --model-loader-extra-config '{"enable_multithread_load":true,"num_threads":2}' \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --quantization slimquant_w4a8 \
  --tokenizer-mode deepseek_v4 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 256 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dspark","num_speculative_tokens":3,"draft_sample_method":"probabilistic"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v4 \
  --reasoning-parser deepseek_v4 \
  --default-chat-template-kwargs '{"reasoning_effort":"low"}' \
  --gpu-memory-utilization 0.96 \
  --max-model-len 120000 \
  --max-num-batched-tokens 1024 \
  --max-num-seqs 64 \
  --max-cudagraph-capture-size 16
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```
