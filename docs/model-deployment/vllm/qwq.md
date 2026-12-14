# QwQ on vLLM

## 模型简介

QwQ 是 Qwen 系列的推理模型。本页提供 QwQ-32B 在 HCU 平台上的 vLLM 部署最佳实践。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [Qwen/QwQ-32B](https://www.modelscope.cn/models/Qwen/QwQ-32B) | FP16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-bw110096g-mlx-tp2-2x-vllm-0281) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-bw10064g-mlx-tp2-2x-vllm-0281) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-bw1100144g-mlx-tp2-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-bw100064g-mlx-tp2-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwq-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-021) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwq-32b-ifb-bw1100144g-mlx-tp4-4x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwq-32b-ifb-bw100064g-mlx-tp4-4x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwq-32b-ifb-k100_ai64g-mlx-tp4-4x-vllm-018) |

## 启动命令

### QwQ-32B IFB BW1100(96G) mlx TP2 2x vLLM 0.28.1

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

### QwQ-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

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


### QwQ-32B IFB BW100(64G) mlx TP2 2x vLLM 0.28.1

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


### QwQ-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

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

### QwQ-32B IFB BW1100(144G) mlx TP2 2x vLLM 0.21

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

### QwQ-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.21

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

### QwQ-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.21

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
### QwQ-32B IFB BW1100(144G) mlx TP4 4x vLLM 0.18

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

### QwQ-32B IFB BW1000(64G) mlx TP4 4x vLLM 0.18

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

### QwQ-32B IFB K100_AI(64G) mlx TP4 4x vLLM 0.18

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
