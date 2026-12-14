# Gemma-4 on vLLM

## 模型简介

Gemma-4-31B-it 是 Gemma 系列指令模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [hygon/gemma-4-31B-it](https://www.modelscope.cn/models/hygon/gemma-4-31B-it) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP2 | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw110096g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw10064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 1 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw100064g-mlx-tp2-1x-vllm-021) |

## 启动命令

### gemma-4-31B-it IFB BW1100(96G) mlx TP2 2x vLLM 0.28.1

```bash
vllm serve hygon/gemma-4-31B-it \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser gemma4 \
  --reasoning-parser gemma4 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --limit-mm-per-prompt '{"image":1,"video":0}'
```

### gemma-4-31B-it IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

```bash
vllm serve hygon/gemma-4-31B-it \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser gemma4 \
  --reasoning-parser gemma4 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --limit-mm-per-prompt '{"image":1,"video":0}'
```

### gemma-4-31B-it IFB BW100(64G) mlx TP2 2x vLLM 0.28.1

```bash
vllm serve hygon/gemma-4-31B-it \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser gemma4 \
  --reasoning-parser gemma4 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --limit-mm-per-prompt '{"image":1,"video":0}'
```

### gemma-4-31B-it IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

```bash
vllm serve hygon/gemma-4-31B-it \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser gemma4 \
  --reasoning-parser gemma4 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --limit-mm-per-prompt '{"image":1,"video":0}'
```

### Gemma-4-31B-it IFB BW1000(64G) mlx TP2 1x vLLM 0.21

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/gemma-4-31B-it \
    -tp 2 \
    --enable-auto-tool-choice \
    --tool-call-parser gemma4 \
    --reasoning-parser gemma4 \
    --chat-template tool_chat_template_gemma4.jinja \
    --attention-backend TRITON_ATTN
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "hygon/gemma-4-31B-it",
        "messages": [{"role": "user", "content": "中国的首都是什么？"}],
        "temperature": 0,
        "max_tokens": 400
    }'
```
