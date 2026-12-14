# Qwen3.6 on SGLang

## 模型简介

Qwen3.6 模型相较于 Qwen3.5 模型，**在智能体编程能力、推理速度、架构效率及多模态表现上实现了全面升级。**

## 模型列表


| 模型 | 量化方式 | 框架版本 | DCU型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen3.6-27B](https://www.modelscope.cn/models/Qwen/Qwen3.6-27B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|                                                                       | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0518-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0518-bw100-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0518-k100_ai-64g-4x-tp4-mlx) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0512-bw1100-144g-2x-tp2-mlx) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0512-bw1000-64g-2x-tp2-mlx) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0512-k100_ai-64g-2x-tp2-mlx) |
| [Qwen/Qwen3.6-27B](https://www.modelscope.cn/models/Qwen/Qwen3.6-27B) | BF16 | 0.5.10 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-bf16-sglang-0510-bw1100-144g-2x-tp2-mlx) |
| [hygon/Qwen3.6-27B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.6-27B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw100-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0518-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-int8-w8a8-int8-w8a8-sglang-0512-k100_ai-64g-2x-tp2-mlx) |
| [hygon/Qwen3.6-27B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.6-27B-Channel-FP8-w8a8) | FP8 W8A8 | 0.5.18 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-27b-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-2x-tp2-mlx) |
| [Qwen/Qwen3.6-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3.6-35B-A3B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|                                                                                             | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0518-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0518-bw100-64g-2x-tp2-mlx) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0518-k100_ai-64g-2x-tp2-mlx) |
|                                                                                             | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0512-bw1100-144g-2x-tp2-mlx) |
|                                                                                             | BF16 | 0.5.12 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0512-bw1000-64g-2x-tp2-mlx) |
|                                                                                             | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0512-k100_ai-64g-2x-tp2-mlx) |
|                                                                       | BF16 | 0.5.10 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-bf16-sglang-0510-bw1100-144g-2x-tp2-mlx) |
| [hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                   | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0518-bw100-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0518-k100_ai-64g-2x-tp2-mlx) |
|                                                                                                                   | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                   | INT8 W8A8 | 0.5.12 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-2x-tp2-mlx) |
|                                                                                                                   | INT8 W8A8 | [0.5.12](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-int8-w8a8-int8-w8a8-sglang-0512-k100_ai-64g-2x-tp2-mlx) |
| [hygon/Qwen3.6-35B-A3B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.6-35B-A3B-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen36-35b-a3b-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-2x-tp2-mlx) |

## 启动命令

### Qwen3.6-27B BF16 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B BF16 SGLang 0.5.18 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B BF16 SGLang 0.5.18 BW100 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B BF16 SGLang 0.5.18 K100_AI 64G 4x TP4 mlx

~~~bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 4 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code \
  --disable-custom-all-reduce
~~~

### Qwen3.6-27B BF16 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B BF16 SGLang 0.5.12 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B BF16 SGLang 0.5.12 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.6-27B \
  --tp-size 2 \
  --attention-backend fa3 \
  --page-size 64 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-27B BF16 SGLang 0.5.10 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve --model-path Qwen/Qwen3.6-27B \
    --attention-backend fa3 \
    --mm-attention-backend fa3 \
    --speculative-algorithm NEXTN \
    --speculative-num-steps 3 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 4 \
    --tp-size 2 --pp-size 1 \
    --page-size 64 \
    --mamba-scheduler-strategy extra_buffer \
    --kv-cache-dtype fp8_e4m3 \
    --reasoning-parser qwen3 \
    --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW100 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 K100_AI 64G 4x TP4 mlx

~~~bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 4 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code \
  --disable-custom-all-reduce
~~~

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm NEXTN \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-27B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-INT8-w8a8 \
  --tp-size 2 \
  --attention-backend fa3 \
  --page-size 64 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-27B-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-27B-Channel-FP8-w8a8 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --tp-size 2 \
  --pp-size 1 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --trust-remote-code
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.18 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.18 BW100 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.18 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LAYER_NORM_FWD=1

sglang serve \
  --model-path Qwen/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --mamba-radix-cache-strategy extra_buffer \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path RedHatAI/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.12 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.12 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LAYER_NORM_FWD=1

sglang serve \
  --model-path RedHatAI/Qwen3.6-35B-A3B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --enable-piecewise-cuda-graph \
  --mamba-scheduler-strategy extra_buffer \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B BF16 SGLang 0.5.10 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve --model-path Qwen/Qwen3.6-35B-A3B \
    --attention-backend fa3 \
    --mm-attention-backend fa3 \
    --speculative-algorithm EAGLE \
    --enable-piecewise-cuda-graph \
    --speculative-num-steps 3 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 4 \
    --tp-size 2 --pp-size 1 \
    --page-size 64 \
    --mamba-scheduler-strategy extra_buffer \
    --kv-cache-dtype fp8_e4m3 \
    --trust-remote-code \
    --chunked-prefill-size -1
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --quantization w8a8_int8 \
  --moe-runner-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --quantization w8a8_int8 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW100 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --quantization w8a8_int8 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LAYER_NORM_FWD=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --mamba-radix-cache-strategy extra_buffer \
  --quantization w8a8_int8 \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 K100_AI 64G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-custom-all-reduce \
  --quantization w8a8_int8 \
  --moe-runner-backend triton \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-FP8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.6-35B-A3B-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 2x TP2 mlx

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_FP8_W8A8_MOE=1

sglang serve \
  --model-path hygon/Qwen3.6-35B-A3B-Channel-FP8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 2 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3.6-35B-A3B",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "中国的首都是哪里？"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.6-35B-A3B",
    "max_tokens": 2048,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": [
        {"type": "text", "text": "中国的首都是哪里？"}
      ]}
    ]
  }'
```
