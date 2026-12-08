# Qwen4 on vLLM

## 模型简介

Qwen4 系列模型面向长上下文推理与工具调用场景，支持 vLLM 部署。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | -------- | -------- |
| [Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B) | BF16 | [0.33](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw1100-1x-vllm-033) |
|  | BF16 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw1000-2x-vllm-033) |
| [Qwen/Qwen4-35B-A3B-FP8](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B-FP8) | FP8 | [0.33](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-fp8-ifb-bw1100-1x-vllm-033) |
|  | FP8 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-fp8-ifb-bw1000-2x-vllm-033) |
| Qwen4-35B-A3B-W8A8 | W8A8 | [0.33](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-w8a8-ifb-bw1100-1x-vllm-033) |
|  | W8A8 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-w8a8-ifb-bw1000-2x-vllm-033) |

## 启动命令

### Qwen4-35B-A3B IFB BW1100 1x vLLM 0.33

```bash

```

### Qwen4-35B-A3B IFB BW1000 2x vLLM 0.33

```bash
vllm serve Qwen/Qwen4-35B-A3B \
  --served-model-name Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --language-model-only \
  --trust-remote-code \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 2 \
  --kv-cache-dtype fp8_e5m2 \
  --max-model-len auto \
  --moe-backend aiter \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}' \
  --max-num-batched-tokens 10240
```

### Qwen4-35B-A3B-FP8 IFB BW1100 1x vLLM 0.33

```bash

```

### Qwen4-35B-A3B-FP8 IFB BW1000 2x vLLM 0.33

```bash

```

### Qwen4-35B-A3B-W8A8 IFB BW1100 1x vLLM 0.33

```bash

```

### Qwen4-35B-A3B-W8A8 IFB BW1000 2x vLLM 0.33

```bash

```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen4-35B-A3B",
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
    "model": "Qwen/Qwen4-35B-A3B",
    "max_tokens": 2048,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": [
        {"type": "text", "text": "中国的首都是哪里？"}
      ]}
    ]
  }'
```
