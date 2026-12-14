# GLM-4-32B-0414 on vLLM

## 模型简介

GLM-4-32B-0414 是智谱 AI 推出的 32B 参数稠密大语言模型，支持长上下文、工具调用、代码生成等能力。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [ZhipuAI/GLM-4-32B-0414](https://www.modelscope.cn/models/ZhipuAI/GLM-4-32B-0414) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw10064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#glm-4-32b-0414-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|                                                                               | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw100064g-mlx-tp2-2x-vllm-021) |
|                                                                               | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-k100_ai64g-mlx-tp2-2x-vllm-021) |
|                                                                               | BF16 | [0.18](../docker_images.md)  | BW1100 | mlx | 144G | TP1 | 1x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|                                                                               | BF16 | 0.18 | BW1000 | mlx | 64G | TP2 | 2x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-bw100064g-mlx-tp2-2x-vllm-018) |
|                                                                               | BF16 | 0.18 | K100_AI | mlx | 64G | TP2 | 2x | IFB | [**`>_`**](#glm-4-32b-0414-ifb-k100_ai64g-mlx-tp2-2x-vllm-018) |

## 启动命令

### GLM-4-32B-0414 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4-32B-0414 IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### GLM-4-32B-0414 IFB BW100(64G) mlx TP2 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### GLM-4-32B-0414 IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4-32B-0414 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash
vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUTLASS
```

### GLM-4-32B-0414 IFB BW1000(64G) mlx TP2 2x vLLM 0.21

```bash
vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUTLASS
```

### GLM-4-32B-0414 IFB K100_AI(64G) mlx TP2 2x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 2 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### GLM-4-32B-0414 IFB BW1100(144G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 1 \
  --trust-remote-code
```

### GLM-4-32B-0414 IFB BW1000(64G) mlx TP2 2x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 2 \
  --trust-remote-code
```

### GLM-4-32B-0414 IFB K100_AI(64G) mlx TP2 2x vLLM 0.18

```bash
vllm serve ZhipuAI/GLM-4-32B-0414 \
  --tensor-parallel-size 2 \
  --trust-remote-code
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="ZhipuAI/GLM-4-32B-0414",
    messages=[
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=2048,
    temperature=0.7,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "ZhipuAI/GLM-4-32B-0414",
  "messages": [
    {"role": "system", "content": "你是一个专业的编程助手。"},
    {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
  ],
  "max_tokens": 128
  }'
```
