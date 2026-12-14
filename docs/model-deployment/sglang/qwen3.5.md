# Qwen3.5 on SGLang

## 模型简介

Qwen3.5 是 Qwen3 系列的增强版本，在推理能力、代码生成、多语言理解等方面进一步提升。

Qwen3.5-397B-A17B 采用 MoE 架构（397B 总参数 / 17B 激活参数）。

## 模型列表

| 模型权重 | 量化方式 | SGLang 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [Qwen/Qwen3.5-27B](https://www.modelscope.cn/models/Qwen/Qwen3.5-27B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
|                                                                       | BF16 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-bw100064g-mlx-tp2-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-bw10064g-mlx-tp2-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-27b-ifb-k100_ai64g-mlx-tp4-4x-sglang-0518) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-bw1100144g-mlx-tp2-2x-sglang-0512) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-27b-ifb-bw100064g-mlx-tp4-4x-sglang-0512) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-k100_ai64g-mlx-tp2-2x-sglang-0512) |
|                                                                       | BF16 | 0.5.10 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-bw1100144g-mlx-tp2-2x-sglang-0510) |
|                                                                       | BF16 | 0.5.10 | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-ifb-k100_ai64g-mlx-tp2-2x-sglang-0510) |
| [hygon/Qwen3.5-27B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-27B-Channel-INT8-w8a8) | INT8 W8A8 | 0.5.18 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
|  | INT8 W8A8 | 0.5.18 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-channel-int8-w8a8-ifb-bw100064g-mlx-tp2-2x-sglang-0518) |
| [hygon/Qwen3.5-27B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.5-27B-Channel-FP8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-27b-channel-fp8-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
| [Qwen/Qwen3.5-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3.5-35B-A3B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
|                                                                       | BF16 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw100064g-mlx-tp2-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw10064g-mlx-tp2-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-k100_ai64g-mlx-tp2-2x-sglang-0518) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw1100144g-mlx-tp2-2x-sglang-0512) |
|                                                                       | BF16 | 0.5.12 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw100064g-mlx-tp2-2x-sglang-0512) |
|                                                                       | BF16 | [0.5.12](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-k100_ai64g-mlx-tp2-2x-sglang-0512) |
|                                                                       | BF16 | 0.5.10 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-ifb-bw1100144g-mlx-tp2-2x-sglang-0510) |
| [hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
|                                                                                                                   | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-bw100064g-mlx-tp2-2x-sglang-0518) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-bw10064g-mlx-tp2-2x-sglang-0518) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp2-2x-sglang-0518) |
|                                                                                                                   | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0512) |
|                                                                                                                   | INT8 W8A8 | 0.5.12 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-bw100064g-mlx-tp2-2x-sglang-0512) |
|                                                                                                                   | INT8 W8A8 | [0.5.12](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp2-2x-sglang-0512) |
| [hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0518) |
|                                                                                                                  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0512) |
|                                                                                                                  | FP8 W8A8 | 0.5.10 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp2-2x-sglang-0510) |
| [Qwen/Qwen3.5-122B-A10B](https://www.modelscope.cn/models/Qwen/Qwen3.5-122B-A10B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-bw1100144g-mlx-tp4-4x-sglang-0518) |
|                                                                                       | BF16 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-bw100064g-mlx-tp8-8x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-bw10064g-mlx-tp8-8x-sglang-0518) |
|                                                                                       | BF16 | 0.5.18 | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-k100_ai64g-mlx-tp8-8x-sglang-0518) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-bw1100144g-mlx-tp4-4x-sglang-0512) |
|                                                                                       | BF16 | [0.5.12](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-bw100064g-mlx-tp8-8x-sglang-0512) |
|                                                                                       | BF16 | [0.5.12](../docker_images.md) | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-122b-a10b-ifb-k100_ai64g-mlx-tp8-8x-sglang-0512) |
| [hygon/Qwen3.5-122B-A10B-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-122B-A10B-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-w8a8-ifb-bw1100144g-mlx-tp4-4x-sglang-0518) |
|   | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-w8a8-ifb-bw100064g-mlx-tp4-4x-sglang-0518) |
|                                                                                                  | INT8 W8A8 | [0.5.18](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-w8a8-ifb-k100_ai64g-mlx-tp4-4x-sglang-0518) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-w8a8-ifb-bw100064g-mlx-tp4-4x-sglang-0512) |
|                                                                                                  | INT8 W8A8 | [0.5.12](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-w8a8-ifb-k100_ai64g-mlx-tp4-4x-sglang-0512) |
| [hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp4-4x-sglang-0518) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp4-4x-sglang-0512) |
| [Qwen/Qwen3.5-397B-A17B](https://www.modelscope.cn/models/Qwen/Qwen3.5-397B-A17B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#qwen35-397b-a17b-ifb-bw1100144g-mlx-tp8-8x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP16 | 16 | IFB | [**`>_`**](#qwen35-397b-a17b-ifb-bw100064g-mlx-tp16-16x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | mlx | 64G | TP16 | 16 | IFB | [**`>_`**](#qwen35-397b-a17b-ifb-k100_ai64g-mlx-tp16-16x-sglang-0518) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#qwen35-397b-a17b-ifb-bw1100144g-mlx-tp8-8x-sglang-0512) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | mlx | 64G | TP16 | 16 | IFB | [**`>_`**](#qwen35-397b-a17b-ifb-bw100064g-mlx-tp16-16x-sglang-0512) |
| [hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-397b-a17b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp4-4x-sglang-0518) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen35-397b-a17b-channel-fp8-w8a8-ifb-bw1100144g-mlx-tp4-4x-sglang-0512) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | scaleX40-3G | shca | 144G | P-TP2PP4·D-DP16EP16 | 24 | PD | [**`>_`**](#qwen35-397b-a17b-channel-fp8-w8a8-pd-scalex40-3g144g-shca-p-tp2pp4d-dp16ep16-24x-sglang-0512) |
| [hygon/Qwen3.5-397B-A17B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-FP8) | FP8 W8A8 | [0.5.10](../docker_images.md) | BW1100 | mlx | 144G | TP4 |  4 | IFB  | [**`>_`**](#qwen35-397b-a17b-channel-fp8-ifb-bw1100144g-mlx-tp4-4x-sglang-0510)   |
|                                                                                                            | FP8 W8A8 | 0.5.10 | BW1100 | mlx | 144G | P-TP4·D-TP8 | 12 | 1P1D | [**`>_`**](#qwen35-397b-a17b-channel-fp8-1p1d-bw1100144g-mlx-p-tp4d-tp8-12x-sglang-0510) |
| [hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp8-8x-sglang-0518) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-ifb-bw100064g-mlx-tp8-8x-sglang-0518) |
| [hygon/Qwen3.5-397B-A17B-W8A8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-W8A8) | INT8 W8A8 | [0.5.10](../docker_images.md) | BW1000 | mlx | 64G | TP8 |  8 | IFB  | [**`>_`**](#qwen35-397b-a17b-w8a8-ifb-bw100064g-mlx-tp8-8x-sglang-0510)          |

## 启动命令

### Qwen3.5-27B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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

### Qwen3.5-27B IFB BW1000(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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

### Qwen3.5-27B IFB BW100(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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

### Qwen3.5-27B IFB K100_AI(64G) mlx TP4 4x SGLang 0.5.18

~~~bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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

### Qwen3.5-27B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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
  --trust-remote-code \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --chunked-prefill-size -1
```

### Qwen3.5-27B IFB BW1000(64G) mlx TP4 4x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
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
  --trust-remote-code \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --chunked-prefill-size -1
```

### Qwen3.5-27B IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-27B \
  --tp-size 2 \
  --attention-backend fa3 \
  --page-size 64 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-27B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.10

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1

sglang serve --model-path Qwen/Qwen3.5-27B \
    --attention-backend fa3 \
    --mm-attention-backend fa3 \
    --speculative-algorithm NEXTN \
    --speculative-num-steps 3 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 4 \
    --tp-size 2 --pp-size 1 \
    --page-size 64  \
    --mamba-scheduler-strategy extra_buffer \
    --kv-cache-dtype fp8_e4m3  \
    --trust-remote-code \
    --reasoning-parser qwen3 \
    --chunked-prefill-size -1
```
### Qwen3.5-27B IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.10

```bash
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_ROCM_USE_AITER_MOE=False
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve --model-path Qwen/Qwen3.5-27B \
    --tp-size 2 \
    --attention-backend fa3 \
    --page-size 64 \
    --pp-size 1 \
    --mem-fraction-static 0.8 \
    --chunked-prefill-size 8192 \
    --cuda-graph-max-bs 256 \
    --max-prefill-tokens 45000 \
    --mamba-scheduler-strategy extra_buffer \
    --speculative-algorithm EAGLE \
    --speculative-num-steps 1 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 2
```

### Qwen3.5-27B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-27B-Channel-INT8-w8a8 \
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

### Qwen3.5-27B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-27B-Channel-INT8-w8a8 \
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

### Qwen3.5-27B-Channel-FP8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-27B-Channel-FP8 \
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

### Qwen3.5-35B-A3B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB BW1000(64G) mlx TP2 2x SGLang 0.5.18

```bash
sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB BW100(64G) mlx TP2 2x SGLang 0.5.18

```bash
sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LAYER_NORM_FWD=1

sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB BW1000(64G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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

### Qwen3.5-35B-A3B IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path Qwen/Qwen3.5-35B-A3B \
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
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B IFB BW1100(144G) mlx TP2 2x SGLang 0.5.10

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve --model-path Qwen/Qwen3.5-35B-A3B \
    --attention-backend fa3 \
    --mm-attention-backend fa3 \
    --speculative-algorithm EAGLE \
    --enable-piecewise-cuda-graph \
    --speculative-num-steps 3 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 4 \
    --tp-size 2 --pp-size 1 \
    --page-size 64  \
    --mamba-scheduler-strategy extra_buffer \
    --kv-cache-dtype fp8_e4m3  \
    --trust-remote-code \
    --chunked-prefill-size -1
```

> NMZ 卡使用 `fp8_e4m3`，非 NMZ 卡使用 `fp8_e5m2`，请按照使用硬件情况进行配置。

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB BW100(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LAYER_NORM_FWD=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP2 2x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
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
  --moe-runner-backend triton \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.12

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
  --model-path hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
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

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP2 2x SGLang 0.5.10

```bash
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_MODELSCOPE=1

sglang serve --model-path hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
    --attention-backend fa3 \
    --mm-attention-backend fa3 \
    --speculative-algorithm EAGLE \
    --enable-piecewise-cuda-graph \
    --speculative-num-steps 3 \
    --speculative-eagle-topk 1 \
    --speculative-num-draft-tokens 4 \
    --tp-size 2 --pp-size 1 \
    --page-size 64  \
    --chunked-prefill-size -1 \
    --kv-cache-dtype fp8_e4m3  \
    --trust-remote-code \
    --mamba-scheduler-strategy extra_buffer
```

### Qwen3.5-122B-A10B IFB BW1100(144G) mlx TP4 4x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B IFB BW1000(64G) mlx TP8 8x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B IFB BW100(64G) mlx TP8 8x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B IFB K100_AI(64G) mlx TP8 8x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B IFB BW1100(144G) mlx TP4 4x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B IFB BW1000(64G) mlx TP8 8x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 8 \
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

### Qwen3.5-122B-A10B IFB K100_AI(64G) mlx TP8 8x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3.5-122B-A10B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --enable-piecewise-cuda-graph \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-w8a8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e4m3 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-w8a8 IFB BW1000(64G) mlx TP4 4x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --kv-cache-dtype fp8_e5m2
```

### Qwen3.5-122B-A10B-w8a8 IFB K100_AI(64G) mlx TP4 4x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export TRITON_FAST_JIT=1
export TRITON_HCUTUNE=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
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

### Qwen3.5-122B-A10B-w8a8 IFB BW1000(64G) mlx TP4 4x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --mamba-scheduler-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e5m2 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-w8a8 IFB K100_AI(64G) mlx TP4 4x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export TRITON_FAST_JIT=1
export TRITON_HCUTUNE=1
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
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

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.85 \
  --page-size 64 \
  --tp-size 4 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --moe-runner-backend aiter \
  --quantization w8a8_fp8
```

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.12

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_CUDA_IPC_TRANSPORT=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_FP8_W8A8_MOE=1

sglang serve \
  --model-path hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 4 \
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

### Qwen3.5-397B-A17B IFB BW1100(144G) mlx TP8 8x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B IFB BW1000(64G) mlx TP16 16x SGLang 0.5.18

#### Node 0

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --page-size 64 \
  --tp-size 16 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --dist-init-addr '<node0_ip>:5000' \
  --nnodes 2 \
  --node-rank 0
```

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --page-size 64 \
  --tp-size 16 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e5m2 \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --dist-init-addr '<node0_ip>:5000' \
  --nnodes 2 \
  --node-rank 1
```

### Qwen3.5-397B-A17B IFB K100_AI(64G) mlx TP16 16x SGLang 0.5.18

#### Node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 16 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --dist-init-addr '<node0_ip>:5000' \
  --nnodes 2 \
  --node-rank 0
```

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_USE_MARLIN_W16A16_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0

sglang serve \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.9 \
  --page-size 64 \
  --tp-size 16 \
  --pp-size 1 \
  --trust-remote-code \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --disable-custom-all-reduce \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --dist-init-addr '<node0_ip>:5000' \
  --nnodes 2 \
  --node-rank 1
```

### Qwen3.5-397B-A17B IFB BW1100(144G) mlx TP8 8x SGLang 0.5.12

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MARLIN_W16A16_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --tp-size 8 \
  --pp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --port 30005 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --host "$(hostname -I | awk '{print $1}')" \
  --mem-fraction-static 0.85 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --chunked-prefill-size -1 \
  --skip-server-warmup \
  --cuda-graph-max-bs 64 \
  --max-running-requests 64
```

### Qwen3.5-397B-A17B IFB BW1000(64G) mlx TP16 16x SGLang 0.5.12

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --tp-size 16 \
  --pp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --port 30005 \
  --mm-attention-backend fa3 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e5m2 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path Qwen/Qwen3.5-397B-A17B \
  --host "$(hostname -I | awk '{print $1}')" \
  --mem-fraction-static 0.85 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --dist-init-addr "$(hostname -I | awk '{print $1}'):5019" \
  --nnodes 2 \
  --node-rank 0 \
  --chunked-prefill-size -1 \
  --skip-server-warmup \
  --cuda-graph-max-bs 64 \
  --max-running-requests 64
```

### Qwen3.5-397B-A17B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.18

须按本机 GPU 与 NUMA 亲和性设置 `--numa-node`。

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_ROCM_USE_AITER_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --tp-size 4 \
  --pp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --quantization slimquant_marlin \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mem-fraction-static 0.85 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --chunked-prefill-size 16384 \
  --skip-server-warmup \
  --cuda-graph-max-bs 64 \
  --max-running-requests 64
```

### Qwen3.5-397B-A17B-Channel-FP8-w8a8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.12

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_FP8_W8A8_MOE=1

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --tp-size 4 \
  --pp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --port 30005 \
  --attention-backend fa3 \
  --quantization slimquant_marlin \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --host "$(hostname -I | awk '{print $1}')" \
  --mem-fraction-static 0.85 \
  --mamba-scheduler-strategy extra_buffer \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --chunked-prefill-size -1 \
  --skip-server-warmup \
  --cuda-graph-max-bs 64 \
  --max-running-requests 64
```

### Qwen3.5-397B-A17B-Channel-FP8-w8a8 PD scaleX40-3G(144G) shca P-TP2PP4·D-DP16EP16 24x SGLang 0.5.12

#### P node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_MIN_NCHANNELS=32
export RCCL_COLL_XHCL_CHANNEL_NUM=28
export RCCL_P2P_XHCL_CHANNEL_NUM=29
export NCCL_MIN_P2P_NCHANNELS=32
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export HSA_QUEUE_ON_DEVICE=1
export GPU_MAX_HW_QUEUES=4
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export GPU_FLUSH_ON_EXECUTION=false
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export MC_IB_GID_INDEX=0
export ROCSHMEM_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
sysctl -w kernel.numa_balancing=0
export SGLANG_PP_LAYER_PARTITION="15,15,15,15"
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 2 \
  --pp-size 4 \
  --dp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <P_node0_ip>:<port0> \
  --host <P_node0_ip> \
  --port <port1> \
  --nnodes 2 \
  --node-rank 0 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.85 \
  --chunked-prefill-size 8192 \
  --skip-server-warmup \
  --disable-cuda-graph \
  --enable-cache-report \
  --disaggregation-mode prefill \
  --load-balance-method round_robin \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### P node 1

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_MIN_NCHANNELS=32
export RCCL_COLL_XHCL_CHANNEL_NUM=28
export RCCL_P2P_XHCL_CHANNEL_NUM=29
export NCCL_MIN_P2P_NCHANNELS=32
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export HSA_QUEUE_ON_DEVICE=1
export GPU_MAX_HW_QUEUES=4
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export GPU_FLUSH_ON_EXECUTION=false
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export MC_IB_GID_INDEX=0
export ROCSHMEM_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
sysctl -w kernel.numa_balancing=0
export SGLANG_PP_LAYER_PARTITION="15,15,15,15"
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 2 \
  --pp-size 4 \
  --dp-size 1 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <P_node0_ip>:<port0> \
  --host <P_node1_ip> \
  --port <port1> \
  --nnodes 2 \
  --node-rank 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.85 \
  --chunked-prefill-size 8192 \
  --skip-server-warmup \
  --disable-cuda-graph \
  --enable-cache-report \
  --disaggregation-mode prefill \
  --load-balance-method round_robin \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### D node 0

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=0
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_DP_ATTENTION_LOCAL_CONTROL_BROADCAST=1
sysctl -w kernel.numa_balancing=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=512
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export DEEP_EP_DEVICE_TO_HCA_MAPPing=shca_0,shca_1,shca_2,shca_4
export DEEPEP_ENABLE_LL_LAYERED_OPT=0
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 16 \
  --pp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <D_node0_ip>:<port0> \
  --host <D_node0_ip> \
  --port <port1> \
  --nnodes 4 \
  --node-rank 0 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.7 \
  --skip-server-warmup \
  --enable-cache-report \
  --chunked-prefill-size 8192 \
  --moe-dense-tp-size 1 \
  --enable-dp-lm-head \
  --enable-dp-attention \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --prefill-round-robin-balance \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### D node 1

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=0
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_DP_ATTENTION_LOCAL_CONTROL_BROADCAST=1
sysctl -w kernel.numa_balancing=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=512
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export DEEP_EP_DEVICE_TO_HCA_MAPPing=shca_0,shca_1,shca_2,shca_4
export DEEPEP_ENABLE_LL_LAYERED_OPT=0
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 16 \
  --pp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <D_node0_ip>:<port0> \
  --host <D_node1_ip> \
  --port <port1> \
  --nnodes 4 \
  --node-rank 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.7 \
  --skip-server-warmup \
  --enable-cache-report \
  --chunked-prefill-size 8192 \
  --moe-dense-tp-size 1 \
  --enable-dp-lm-head \
  --enable-dp-attention \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --prefill-round-robin-balance \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### D node 2

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=0
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_DP_ATTENTION_LOCAL_CONTROL_BROADCAST=1
sysctl -w kernel.numa_balancing=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=512
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export DEEP_EP_DEVICE_TO_HCA_MAPPing=shca_0,shca_1,shca_2,shca_4
export DEEPEP_ENABLE_LL_LAYERED_OPT=0
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 16 \
  --pp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <D_node0_ip>:<port0> \
  --host <D_node2_ip> \
  --port <port1> \
  --nnodes 4 \
  --node-rank 2 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.7 \
  --skip-server-warmup \
  --enable-cache-report \
  --chunked-prefill-size 8192 \
  --moe-dense-tp-size 1 \
  --enable-dp-lm-head \
  --enable-dp-attention \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --prefill-round-robin-balance \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### D node 3

```bash
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/home/proj_qwen3.5-397b/profiling
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=0
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_GEMMRMS_QUANT=0
export SGLANG_USE_FUSED_RMS_ROTARY=0
export SGLANG_USE_LAYER_NORM_FWD=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_DP_ATTENTION_LOCAL_CONTROL_BROADCAST=1
sysctl -w kernel.numa_balancing=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=512
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export DEEP_EP_DEVICE_TO_HCA_MAPPing=shca_0,shca_1,shca_2,shca_4
export DEEPEP_ENABLE_LL_LAYERED_OPT=0
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_HEALTH_CHECK_TIMEOUT=300
export ROCSHMEM_IPC_MNVL=1

sglang serve \
  --numa-node 0 5 3 2 \
  --tp-size 16 \
  --pp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --trust-remote-code \
  --dtype bfloat16 \
  --dist-init-addr <D_node0_ip>:<port0> \
  --host <D_node3_ip> \
  --port <port1> \
  --nnodes 4 \
  --node-rank 3 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8 \
  --mamba-scheduler-strategy extra_buffer \
  --mem-fraction-static 0.7 \
  --skip-server-warmup \
  --enable-cache-report \
  --chunked-prefill-size 8192 \
  --moe-dense-tp-size 1 \
  --enable-dp-lm-head \
  --enable-dp-attention \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --prefill-round-robin-balance \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --model-loader-extra-config '{"enable_multithread_load": "true", "num_threads": 32}'
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://172.20.2.156:30005 \
  --decode http://172.20.2.152:30005 \
  --policy cache_aware \
  --port 40001
```

### Qwen3.5-397B-A17B-Channel-FP8 IFB BW1100(144G) mlx TP4 4x SGLang 0.5.10

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_RMS_ROTARY=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export GPU_MAX_HW_QUEUES=4

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  --trust-remote-code \
  --tp-size 4 \
  --pp-size 1 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --page-size 64 \
  --watchdog-timeout 36000 \
  --kv-cache-dtype fp8_e4m3 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.8 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --skip-server-warmup \
  --cuda-graph-max-bs 50
```

> 图文数据集场景需额外添加：环境变量 `export SGLANG_USE_CUDA_IPC_TRANSPORT=1`，启动命令添加 `--mm-attention-backend fa3`，`--keep-mm-feature-on-device`

### Qwen3.5-397B-A17B-Channel-FP8 1P1D BW1100(144G) mlx P-TP4·D-TP8 12x SGLang 0.5.10

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

#### P node 0

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_RMS_ROTARY=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_TOPO_FILE_FORCE=mc_topo.config
export MC_IB_GID_INDEX=1
export GPU_MAX_HW_QUEUES=4

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  --trust-remote-code \
  --tp-size 4 \
  --pp-size 1 \
  --dtype bfloat16 \
  --host "$(ip route get 1.1.1.1 | awk '/src/{print $7}')" \
  --port 30000 \
  --attention-backend fa3 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.90 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --disable-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disaggregation-mode prefill \
  --load-balance-method round_robin \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
```

> 图文数据集场景需额外添加：环境变量 `export SGLANG_USE_CUDA_IPC_TRANSPORT=1`，启动命令添加 `--mm-attention-backend fa3`。

#### D node 0

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_RMS_ROTARY=1
export SGLANG_KV_LAYOUT_DCU_FA=1
export SGLANG_USE_MODELSCOPE=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_TOPO_FILE_FORCE=mc_topo.config
export MC_IB_GID_INDEX=1
export GPU_MAX_HW_QUEUES=4

sglang serve \
  --numa-node 0 0 0 0 1 1 1 1 \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  --trust-remote-code \
  --tp-size 8 \
  --pp-size 1 \
  --dtype bfloat16 \
  --host "$(ip route get 1.1.1.1 | awk '/src/{print $7}')" \
  --port 30000 \
  --attention-backend fa3 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.90 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disaggregation-mode decode \
  --prefill-round-robin-balance \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
```

> 图文数据集场景需额外添加：环境变量 `export SGLANG_USE_CUDA_IPC_TRANSPORT=1`，启动命令添加 `--mm-attention-backend fa3`。

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node0_ip>:30000 \
  --decode http://<D_node0_ip>:30000 \
  --policy cache_aware \
  --port 30001
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP8 8x SGLang 0.5.18

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.85 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size 16384 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e4m3 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP8 8x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1

sglang serve \
  --model-path hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --trust-remote-code \
  --mem-fraction-static 0.90 \
  --page-size 64 \
  --tp-size 8 \
  --pp-size 1 \
  --mamba-radix-cache-strategy extra_buffer \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --kv-cache-dtype fp8_e5m2 \
  --quantization w8a8_int8 \
  --moe-runner-backend lightop \
  --speculative-moe-runner-backend lightop \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-W8A8 IFB BW1000(64G) mlx TP8 8x SGLang 0.5.10

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=0
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_FUSED_RMS_ROTARY=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_MODELSCOPE=1
export GPU_MAX_HW_QUEUES=4

sglang serve \
  --numa-node 3 1 1 0 7 5 5 4 \
  --model-path hygon/Qwen3.5-397B-A17B-W8A8 \
  --trust-remote-code \
  --tp-size 8 \
  --pp-size 1 \
  --dtype bfloat16 \
  --attention-backend fa3 \
  --mm-attention-backend fa3 \
  --page-size 64 \
  --kv-cache-dtype fp8_e5m2 \
  --quantization slimquant_marlin \
  --mem-fraction-static 0.90 \
  --disable-radix-cache \
  --chunked-prefill-size -1 \
  --enable-piecewise-cuda-graph \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4
```

> 图文数据集场景使用 `--mm-attention-backend fa3`；纯文本场景可移除该参数。

## API 调用

### Qwen3.5-35B-A3B

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3.5-35B-A3B",  # 替换为实际使用的模型名
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "中国的首都是哪里？"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

### Qwen3.5-397B-A17B IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/Qwen3.5-397B-A17B-Channel-FP8",  # 替换为实际使用的模型名
    messages=[
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/Qwen3.5-397B-A17B-Channel-FP8",
    "messages": [
      {"role": "system", "content": "你是一个专业的编程助手。"},
      {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
    ],
    "max_tokens": 128
  }'
```

### Qwen3.5-397B-A17B PD 分离

PD 分离模式下，客户端请求发送到 SGLang Router，而非直接发送到 P/D 节点。Router 默认端口为 `30000`，
若与 P node 0 部署在同一机器上需指定其他端口（示例中为 `30001`）。

```python
from openai import OpenAI

client = OpenAI(base_url="http://<router_ip>:30001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/Qwen3.5-397B-A17B-Channel-FP8",  # 替换为实际使用的模型名
    messages=[
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://<router_ip>:30001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/Qwen3.5-397B-A17B-Channel-FP8",
    "messages": [
      {"role": "system", "content": "你是一个专业的编程助手。"},
      {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
    ],
    "max_tokens": 128
  }'
```

