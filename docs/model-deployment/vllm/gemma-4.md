# Gemma-4 on vLLM

## 模型简介

Gemma-4-31B-it 是 Gemma 系列指令模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | -------- | -------- |
| [hygon/gemma-4-31B-it](https://www.modelscope.cn/models/hygon/gemma-4-31B-it) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw1100-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw1000-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw100-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-k100_ai-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw1000-1x-vllm-021) |
| [google/gemma-4-31B-it](https://www.modelscope.cn/models/google/gemma-4-31B-it) | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#gemma-4-31b-it-ifb-bw1000-2x-vllm-0281-mtp-flashattention) |
| [google/gemma-4-31B-it-assistant](https://www.modelscope.cn/models/google/gemma-4-31B-it-assistant) | BF16 | - | - | - | - | - | - |

## 启动命令

### gemma-4-31B-it IFB BW1100 2x vLLM 0.28.1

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

### gemma-4-31B-it IFB BW1000 2x vLLM 0.28.1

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

### gemma-4-31B-it IFB BW100 2x vLLM 0.28.1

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

### gemma-4-31B-it IFB K100_AI 2x vLLM 0.28.1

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

### gemma-4-31B-it IFB BW1000 2x vLLM 0.28.1 MTP FlashAttention

**此方案仅支持纯文本输入。** 图文或混合请求请使用上方的 [BW1000 Triton 方案](#gemma-4-31b-it-ifb-bw1000-2x-vllm-0281)。如果当前终端曾导出 FA 开关，请先执行 `unset VLLM_HCU_GEMMA4_USE_FA`。仅指定 `--attention-backend TRITON_ATTN` 无法覆盖已启用的 Gemma4 FA 路由。

启动前，请使用包含 [Gemma4 FA 支持](https://github.com/HYGON-AI/vllm-plugin-das/pull/391?overview=false) 的 `vllm_hcu`。HCU FlashAttention 必须支持 D512/block32 packed K/V 内层 stride，不能仅凭构建号判断兼容性。

BW1000（gfx936）已使用 FlashAttention DAS `2611140208`（`g38948d`）完成单卡算子验证。NHD 和 HND 布局在 KV 长度为 519 和 17,000 时均通过 FP32 对照，最大绝对误差为 0.003970。下方双卡 MTP 配置尚未在 BW1000 上做端到端验证。

将 `{PATH-TO-ASSISTANT-WEIGHT}` 替换为辅助模型的本地路径。以下两个环境变量仅对本次启动的服务生效。

```bash
VLLM_HCU_USE_CUSTOM_OPS=1 VLLM_HCU_GEMMA4_USE_FA=1 \
vllm serve google/gemma-4-31B-it \
  --served-model-name gemma4 \
  --tensor-parallel-size 2 \
  --trust-remote-code \
  --max-model-len 19968 \
  --data-parallel-size 1 \
  --enable-auto-tool-choice \
  --tool-call-parser gemma4 \
  --reasoning-parser gemma4 \
  --block-size 32 \
  --compilation-config '{"cudagraph_capture_sizes": [1,2,4,8,16,24,32,40,48,56,64,80,96,112,120,125,128]}' \
  --speculative-config '{"method":"mtp","model":"{PATH-TO-ASSISTANT-WEIGHT}","num_speculative_tokens":4}'
```

使用此命令启动后，API 请求中的 `model` 填写 `gemma4`。

### Gemma-4-31B-it IFB BW1000 1x vLLM 0.21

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
