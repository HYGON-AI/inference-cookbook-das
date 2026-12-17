# Qwen2.5 on vLLM

## 模型简介

Qwen2.5 是阿里通义千问开源大语言模型系列，支持中英文、多语言、长文本与结构化输出。本页提供 Qwen2.5-14B 与 Qwen2.5-14B-Instruct 在 HCU 上基于 vLLM 的推理部署方案。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen2.5-14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen25-14b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen25-14b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen2.5-14B](https://www.modelscope.cn/models/Qwen/Qwen2.5-14B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen25-14b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |

## 启动命令

### Qwen2.5-14B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2.5-14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2.5-14B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2.5-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen2.5-14B-Instruct",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "中国的首都是哪里？"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen2.5-14B-Instruct",
    "max_tokens": 2048,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "中国的首都是哪里？"}
    ]
  }'
```
