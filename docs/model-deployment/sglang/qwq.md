# QwQ on SGLang

## 模型简介

QwQ 是 Qwen 系列的推理模型。本页提供 QwQ-32B 在 HCU 平台上的 SGLang 部署方案。

## 模型列表

| 模型 | 量化方式 | 框架版本 | DCU型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | BF16 | [0.5.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bw1100-144g-tp2-mlx-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bw1000-64g-tp2-mlx-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bw100-64g-tp2-mlx-2x-sglang-0518) |
|  | BF16 | [0.5.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwq-32b-k100_ai-64g-tp4-mlx-4x-sglang-0518) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bw1100-144g-tp2-mlx-2x-sglang-0512) |
|  | BF16 | [0.5.12](../docker_images.md) | BW1000 | 64G | 4 | TP2 | mlx | [**`>_`**](#qwq-32b-bw1000-64g-tp2-mlx-4x-sglang-0512) |
|  | BF16 | [0.5.12](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwq-32b-k100_ai-64g-tp4-mlx-4x-sglang-0512) |

## 启动命令

### QwQ-32B BW1100 144G TP2 mlx 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 2 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1 \
  --kv-cache-dtype fp8_e4m3
```

### QwQ-32B BW1000 64G TP2 mlx 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 2 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1
```

### QwQ-32B BW100 64G TP2 mlx 2x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 2 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1
```

### QwQ-32B K100_AI 64G TP4 mlx 4x SGLang 0.5.18

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 4 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1 \
  --disable-custom-all-reduce
```

### QwQ-32B BW1100 144G TP2 mlx 2x SGLang 0.5.12

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 2 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1 \
  --kv-cache-dtype fp8_e4m3
```

### QwQ-32B BW1000 64G TP2 mlx 4x SGLang 0.5.12

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 2 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1
```

### QwQ-32B K100_AI 64G TP4 mlx 4x SGLang 0.5.12

```bash
export SGLANG_USE_FUSED_SPLIT_QKV_RMS_ROTARY_EMBEDDING=1

sglang serve \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 256 \
  --model-path Qwen/QwQ-32B \
  --tp-size 4 \
  --pp-size 1 \
  --attention-backend fa3 \
  --page-size 64 \
  --mem-fraction-static 0.8 \
  --reasoning-parser deepseek-r1 \
  --disable-custom-all-reduce
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/QwQ-32B",
    messages=[...],
    max_tokens=2048,
)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "Qwen/QwQ-32B", "messages": [...], "max_tokens": 128}'
```
