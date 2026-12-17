# QwQ on vLLM

## 模型简介

QwQ 是 Qwen 系列的推理模型。本页提供 QwQ-32B 在 HCU 平台上的 vLLM 部署最佳实践。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwq-32b-fp16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwq-32b-fp16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-fp16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-021-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-018-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-018-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwq-32b-bf16-vllm-018-k100_ai-64g-4x-tp4-mlx) |

## 启动命令

### QwQ-32B FP16 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### QwQ-32B FP16 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### QwQ-32B FP16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype auto \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### QwQ-32B FP16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype auto \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### QwQ-32B FP16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype auto \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### QwQ-32B FP16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype auto \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### QwQ-32B BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype auto \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### QwQ-32B FP16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend TRITON_ATTN \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### QwQ-32B FP16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/QwQ-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --attention-backend TRITON_ATTN \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### QwQ-32B BF16 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
vllm serve Qwen/QwQ-32B \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --kv-cache-dtype fp8_e4m3 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### QwQ-32B BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash
vllm serve Qwen/QwQ-32B \
  --dtype float16 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### QwQ-32B BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
vllm serve Qwen/QwQ-32B \
  --dtype float16 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```
### QwQ-32B BF16 vLLM 0.18 BW1100 144G 4x TP4 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/QwQ-32B \
  --host 0.0.0.0 \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### QwQ-32B BF16 vLLM 0.18 BW1000 64G 4x TP4 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/QwQ-32B \
  --host 0.0.0.0 \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### QwQ-32B BF16 vLLM 0.18 K100_AI 64G 4x TP4 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/QwQ-32B \
  --host 0.0.0.0 \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/QwQ-32B",
    messages=[{"role": "user", "content": "解释量子计算的基本原理"}],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/QwQ-32B",
    "messages": [
      {"role": "user", "content": "解释量子计算的基本原理"}
    ],
    "max_tokens": 128
  }'
```
