# Gemma-4 on vLLM

## 模型简介

Gemma-4-31B-it 是 Gemma 系列指令模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#gemma-4-31b-it-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |

## 启动命令

### gemma-4-31B-it BF16 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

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

### gemma-4-31B-it BF16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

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

### gemma-4-31B-it BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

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

### gemma-4-31B-it BF16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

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

### Gemma-4-31B-it BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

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
