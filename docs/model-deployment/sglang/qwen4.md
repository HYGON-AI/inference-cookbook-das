# Qwen4 on SGLang

## 模型简介

本文使用海光发布的 Qwen4-35B-A3B SlimQuant INT8 W8A8 权重。量化线性层的权重按输出通道量化，激活值按 token 动态量化。启动时由 HCU 插件读取权重配置。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| [hygon/Qwen4-35B-A3B-channel-w8a8-slimquant](https://www.modelscope.cn/models/hygon/Qwen4-35B-A3B-channel-w8a8-slimquant) | INT8 W8A8 | 1.0.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen4-35b-a3b-channel-w8a8-slimquant-int8-w8a8-sglang-100-bw1100-96g-2x-tp2-mlx) |
|  | INT8 W8A8 | 1.0.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen4-35b-a3b-channel-w8a8-slimquant-int8-w8a8-sglang-100-bw1000-64g-2x-tp2-mlx) |

## 启动命令

在安装了 HCU 插件和适配器的 SGLang 1.0.0 环境中，选择两张空闲加速卡，按卡型执行一组命令。可以让 SGLang 从 ModelScope 下载权重，也可以将完整仓库预先放在当前目录下的 `hygon/Qwen4-35B-A3B-channel-w8a8-slimquant`。

BW1100 的 96G 和 144G 共用下方命令。本文在 BW1100 96G 和 BW1000 64G 上验证了文本推理。

两组命令均使用 TP2 和 EAGLE 3/1/4。`SGLANG_HCU_QSA_DECODE_IMPL=native-paged` 让 Qwen4 稀疏注意力在解码时使用分页缓存。`--mem-fraction-static` 为 INT8 专家权重重排和图捕获预留显存。`--kv-cache-dtype` 只指定 KV 缓存精度，模型权重使用 SlimQuant INT8。

### Qwen4-35B-A3B-channel-w8a8-slimquant INT8 W8A8 SGLang 1.0.0 BW1100 96G 2x TP2 mlx

```bash
export SGLANG_USE_MODELSCOPE=1
export PYTORCH_ALLOC_CONF=pinned_max_round_threshold_mb:1024
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_AITER_AR=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_HCU_QWEN4_KV_STORAGE=1
export SGLANG_HCU_QSA_DECODE_IMPL=native-paged
export W8A8_SUPPORT_METHODS=3

exec sglang serve \
  --model-path hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --served-model-name hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --trust-remote-code \
  --tp-size 2 \
  --moe-runner-backend aiter \
  --dtype bfloat16 \
  --mem-fraction-static 0.74 \
  --max-running-requests 48 \
  --cuda-graph-backend-decode full \
  --cuda-graph-max-bs-decode 48 \
  --cuda-graph-backend-prefill breakable \
  --cuda-graph-max-bs-prefill 2048 \
  --chunked-prefill-size 4096 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer_lazy \
  --enable-gdn-ssm-replay \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --speculative-moe-runner-backend aiter \
  --decode-log-interval 1 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder \
  --watchdog-timeout 1200 \
  --ple-offload-embedding
```

### Qwen4-35B-A3B-channel-w8a8-slimquant INT8 W8A8 SGLang 1.0.0 BW1000 64G 2x TP2 mlx

```bash
export SGLANG_USE_MODELSCOPE=1
export PYTORCH_ALLOC_CONF=pinned_max_round_threshold_mb:1024
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FUSED_TOPK_SOFTMAX=1
export SGLANG_USE_CAUSAL_CONV1D=1
export SGLANG_USE_AITER_LINEAR_ATTN=1
export SGLANG_USE_AITER_AR=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_HCU_QWEN4_KV_STORAGE=1
export SGLANG_HCU_QSA_DECODE_IMPL=native-paged
export W8A8_SUPPORT_METHODS=3

exec sglang serve \
  --model-path hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --served-model-name hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --trust-remote-code \
  --tp-size 2 \
  --moe-runner-backend aiter \
  --dtype bfloat16 \
  --mem-fraction-static 0.60 \
  --max-running-requests 48 \
  --cuda-graph-backend-decode full \
  --cuda-graph-max-bs-decode 48 \
  --cuda-graph-backend-prefill breakable \
  --cuda-graph-max-bs-prefill 2048 \
  --chunked-prefill-size 4096 \
  --page-size 64 \
  --mamba-radix-cache-strategy extra_buffer_lazy \
  --enable-gdn-ssm-replay \
  --kv-cache-dtype fp8_e5m2 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --speculative-moe-runner-backend aiter \
  --decode-log-interval 1 \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder \
  --watchdog-timeout 1200 \
  --ple-offload-embedding
```

## API 调用

服务就绪后，在同一台机器的另一个终端中运行以下命令。检查返回的 `choices[0].message.content` 是否为“北京”，以及 `finish_reason` 是否为 `stop`。

```bash
curl -sS http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/Qwen4-35B-A3B-channel-w8a8-slimquant",
    "messages": [{"role": "user", "content": "中国的首都是哪座城市？仅回答城市名。"}],
    "temperature": 0,
    "max_tokens": 160,
    "chat_template_kwargs": {"enable_thinking": false, "reasoning_effort": "off"}
  }'
```
