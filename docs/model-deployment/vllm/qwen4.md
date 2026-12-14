# Qwen4 on vLLM

## 模型简介

Qwen4 系列模型面向长上下文推理与工具调用场景，支持 vLLM 部署。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B) | BF16 | [0.33](../docker_images.md) | BW1100 | mlx | 96G |  | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw110096g-mlx-1x-vllm-033) |
|  | BF16 | [0.33](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw100064g-mlx-tp2-2x-vllm-033) |
| [Qwen/Qwen4-35B-A3B-FP8](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B-FP8) | FP8 | [0.33](../docker_images.md) | BW1100 | mlx | 96G |  | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-fp8-ifb-bw110096g-mlx-1x-vllm-033) |
|  | FP8 | [0.33](../docker_images.md) | BW1000 | mlx | 64G |  | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-fp8-ifb-bw100064g-mlx-2x-vllm-033) |
| Qwen4-35B-A3B-W8A8 | W8A8 | [0.33](../docker_images.md) | BW1100 | mlx | 96G |  | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-w8a8-ifb-bw110096g-mlx-1x-vllm-033) |
|  | W8A8 | [0.33](../docker_images.md) | BW1000 | mlx | 64G | DP2EP2 | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-w8a8-ifb-bw100064g-mlx-dp2ep2-2x-vllm-033) |

## 启动命令

### Qwen4-35B-A3B IFB BW1100(96G) mlx 1x vLLM 0.33

```bash

```

### Qwen4-35B-A3B IFB BW1000(64G) mlx TP2 2x vLLM 0.33

```bash
vllm serve Qwen/Qwen4-35B-A3B \
  --served-model-name Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --language-model-only \
  --trust-remote-code \
  --enable-prefix-caching \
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

### Qwen4-35B-A3B-FP8 IFB BW1100(96G) mlx 1x vLLM 0.33

```bash

```

### Qwen4-35B-A3B-FP8 IFB BW1000(64G) mlx 2x vLLM 0.33
```bash

```

### Qwen4-35B-A3B-W8A8 IFB BW1100(96G) mlx 1x vLLM 0.33
```bash

```

### Qwen4-35B-A3B-W8A8 IFB BW1000(64G) mlx DP2EP2 2x vLLM 0.33
```bash
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve /models/Qwen4-35B-A3B-w8a8-compressed-tensors-ple-mtp \
  -tp 1 \
  -dp 2 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-aiter \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --all2all-backend allgather_reducescatter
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
