# GLM-5.2 on vLLM

## 模型简介

GLM-5.2 是智谱 AI 推出的新一代大语言模型，在中文理解、长文本处理、工具调用等方面表现优异。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [ZhipuAI/GLM-5.2](https://www.modelscope.cn/models/ZhipuAI/GLM-5.2) | BF16 | 0.28.1 | BW1100 | 144G | 16 | TP16 | mlx | [**`>_`**](#glm-52-bf16-vllm-0281-bw1100-144g-16x-tp16-mlx) |
| [ZhipuAI/GLM-5.2](https://www.modelscope.cn/models/ZhipuAI/GLM-5.2) | BF16 | 0.33.0 | BW1100 | 96G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0330-bw1100-96g-32x-tp32-mlx) |
|  | BF16 | 0.28.1 | BW1100 | 96G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0281-bw1100-96g-32x-tp32-mlx) |
| [ZhipuAI/GLM-5.2](https://www.modelscope.cn/models/ZhipuAI/GLM-5.2) | BF16 | 0.33.0 | BW1000 | 64G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0330-bw1000-64g-32x-tp32-mlx) |
|  | BF16 | 0.28.1 | BW1000 | 64G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0281-bw1000-64g-32x-tp32-mlx) |
| [ZhipuAI/GLM-5.2](https://www.modelscope.cn/models/ZhipuAI/GLM-5.2) | BF16 | 0.33.0 | K100_AI | 64G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0330-k100_ai-64g-32x-tp32-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 32 | TP32 | mlx | [**`>_`**](#glm-52-bf16-vllm-0281-k100_ai-64g-32x-tp32-mlx) |
| [hygon/GLM-5.2-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.2-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT4-w4a8) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.2-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [hygon/GLM-5.2-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| [hygon/GLM-5.2-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | 0.28.1 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.21](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-021-bw1000-64g-16x-tp16-mlx) |
|  | INT4 W4A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.18](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-018-bw1000-64g-16x-pp2tp8-mlx) |
|  | INT4 W4A8 | [0.15](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int4-w4a8-int4-w4a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.2-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.2-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-16x-pp2tp8ep8-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-pp2tp8ep8-mlx) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 16 | TP8+DP8EP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-021-bw1100-144g-16x-tp8dp8ep8-mlx) |
|  | FP8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.15](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-fp8-w8a8-fp8-w8a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-16x-pp2tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-16x-pp2tp8ep8-mlx) |
| [hygon/GLM-5.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 32 | TP32EP32 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-32x-tp32ep32-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 32 | TP32EP32 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-32x-tp32ep32-mlx) |
| [hygon/GLM-5.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-16x-tp16-mlx) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-16x-tp16-mlx) |
|  | INT8 W8A8 | [0.15](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.15](../docker_images.md) | BW1100 | 144G | 24 | TP8+DP16EP16 | mlx | [**`>_`**](#glm-52-channel-int8-w8a8-int8-w8a8-vllm-015-bw1100-144g-24x-tp8dp16ep16-mlx) |

## 启动命令

### GLM-5.2 BF16 vLLM 0.28.1 BW1100 144G 16x TP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.33.0 BW1100 96G 32x TP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.28.1 BW1100 96G 32x TP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.33.0 BW1000 64G 32x TP32 mlx

总计 32 卡，4 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.28.1 BW1000 64G 32x TP32 mlx

总计 32 卡，4 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.33.0 K100_AI 64G 32x TP32 mlx

总计 32 卡，4 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2 BF16 vLLM 0.28.1 K100_AI 64G 32x TP32 mlx

总计 32 卡，4 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-5.2 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port 5001 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --gpu-memory-utilization 0.95 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

> `--gpu-memory-utilization 0.95` 用于容纳 32768 上下文的 KV cache：K100_AI 单卡 64 GB 下权重占 49.3 GiB、CUDA Graph 占 1.8 GiB，默认 `0.92` 只剩 1.79 GiB 可用 KV，而 32768 需要 2.95 GiB，会报 `ValueError: ... KV cache is needed, which is larger than the available KV cache memory`；取 0.95 后可用 KV 为 3.68 GiB（40,512 tokens）。若需保留默认 `0.92`，可将 `--max-model-len` 降至 16384。

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --gpu-memory-utilization 0.95 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

> `--gpu-memory-utilization 0.95` 用于容纳 32768 上下文的 KV cache：K100_AI 单卡 64 GB 下权重占 49.3 GiB、CUDA Graph 占 1.8 GiB，默认 `0.92` 只剩 1.79 GiB 可用 KV，而 32768 需要 2.95 GiB，会报 `ValueError: ... KV cache is needed, which is larger than the available KV cache memory`；取 0.95 后可用 KV 为 3.68 GiB（40,512 tokens）。若需保留默认 `0.92`，可将 `--max-model-len` 降至 16384。

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --moe-backend aiter \
    --attention-backend FLASHMLA_SPARSE \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.21 BW1000 64G 16x TP16 mlx

以下示例为双节点部署，请将 `<master_node_ip>` 替换为主节点 IP。

#### Node 0

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --moe-backend aiter \
    --attention-backend FLASHMLA_SPARSE \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45 \
    --master-addr <master_node_ip> \
    --nnodes 2 \
    --node-rank 0

```

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --moe-backend aiter \
    --attention-backend FLASHMLA_SPARSE \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45 \
    --master-addr <master_node_ip> \
    --nnodes 2 \
    --node-rank 1 \
    --headless

```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2
    }' \
    --kv-cache-dtype fp8_ds_mla
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.18 BW1000 64G 16x PP2TP8 mlx

以下示例为双节点PP+MTP部署。

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    -tp 8 \
    -pp 2 \
    --max-model-len 56320 \
    --gpu-memory-utilization 0.92 \
    --max-num-batched-tokens 8192 \
    --kv-cache-dtype fp8_ds_mla \
    --speculative_config '{"method": "mtp", "num_speculative_tokens": 2}' \
    --no-async-scheduling \
    --nnodes 2 \
    --node-rank 0 \
    --master-addr <node1_ip>
```

#### Node 2

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
    --trust-remote-code \
    --dtype bfloat16 \
    -tp 8 \
    -pp 2 \
    --max-model-len 56320 \
    --gpu-memory-utilization 0.92 \
    --max-num-batched-tokens 8192 \
    --kv-cache-dtype fp8_ds_mla \
    --speculative_config '{"method": "mtp", "num_speculative_tokens": 2}' \
    --no-async-scheduling \
    --nnodes 2 \
    --node-rank 1 \
    --master-addr <node1_ip> \
    --headless
```

### GLM-5.2-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export USE_LIGHTOP_TOPK=1
export USE_LIGHTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1

vllm serve hygon/GLM-5.2-Channel-INT4-w4a8 \
  -q slimquant_w4a8_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-num-batched-tokens 16384 \
  --kv-cache-dtype fp8_ds_mla \
  -cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_w4a8_marlin"}'
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"quantization":"slimquant_marlin"}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --attention-backend FLASHMLA_SPARSE \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.21 BW1100 144G 16x TP8+DP8EP8 mlx

#### P node

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export GPU_MAX_HW_QUEUES=4

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{
    "method":"deepseek_mtp",
    "num_speculative_tokens":2,
    "quantization":"slimquant_marlin"
  }' \
  --kv-cache-dtype fp8_ds_mla \
  --enable-lightly-cp \
  --enable-lightly-cplb \
  --attention-backend FLASHMLA_SPARSE \
  --enforce-eager \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer"}'
```

#### D node

```bash
export GPU_MAX_HW_QUEUES=4

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  -dp 8 \
  -tp 1 \
  -q slimquant_marlin \
  --enable-expert-parallel \
  --all2all_backend=deepep_low_latency \
  --disable-custom-all-reduce \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --enable-chunked-prefill \
  --max-model-len 16384 \
  --max-num-seqs 32 \
  --max-num-batched-tokens 128 \
  --no-enable-prefix-caching \
  --block-size 64 \
  --gpu-memory-utilization 0.90 \
  --kv-cache-dtype fp8_ds_mla \
  --speculative_config '{"method":"mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}'
```

#### Mooncake Connector Proxy

P、D 服务就绪后启动代理：

```bash
python3 "<vllm_source_dir>/examples/disaggregated/mooncake_connector/mooncake_connector_proxy.py" \
  --host 0.0.0.0 \
  --prefill "http://<p_node_ip>:8000" \
  --decode "http://<d_node_ip>:8000"
```

通过代理端口发送请求：

```bash
curl "http://<proxy_ip>:8000/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/GLM-5.2-Channel-FP8-w8a8",
    "messages": [
      {"role": "user", "content": "中国的首都是哪里？"}
    ],
    "max_tokens": 128
  }'
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla
```

### GLM-5.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=0
export USE_FUSED_SILU_MUL_QUANT=0

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export USE_LIGHTOP_TOPK=1
export USE_LIGHTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1

vllm serve hygon/GLM-5.2-Channel-FP8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-num-batched-tokens 16384 \
  --kv-cache-dtype fp8_ds_mla \
  -cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_marlin"}'
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"FLASHMLA_SPARSE"}' \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 32x TP32EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 32x TP32EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --attention-backend FLASHMLA_SPARSE \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 16x TP16 mlx

以下示例为双节点部署，请根据实际情况修改 `<node1_ip>`。

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --attention-backend FLASHMLA_SPARSE \
    --nnodes 2 \
    --node-rank 0 \
    --master-addr <node1_ip> \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45
```

#### Node 2

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --attention-backend FLASHMLA_SPARSE \
    --nnodes 2 \
    --node-rank 1 \
    --master-addr <node1_ip> \
    --headless \
    --enable-auto-tool-choice \
    --tool-call-parser glm47 \
    --reasoning-parser glm45
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 8 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 16x TP16 mlx

以下示例为双节点部署，请根据实际情况修改 `<node1_ip>`。

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --nnodes 2 \
    --node-rank 0 \
    --master-addr <node1_ip>
```

#### Node 2

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 8192 \
    -tp 16 \
    --gpu-memory-utilization 0.92 \
    --max-num-seqs 64 \
    --block-size 64 \
    --speculative_config '{
        "method":"deepseek_mtp",
        "num_speculative_tokens":2,
        "quantization":"slimquant_marlin"
    }' \
    --kv-cache-dtype fp8_ds_mla \
    --nnodes 2 \
    --node-rank 1 \
    --master-addr <node1_ip> \
    --headless
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export USE_LIGHTOP_TOPK=1
export USE_LIGHTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.92 \
  --disable-log-requests \
  --max-num-batched-tokens 16384 \
  --kv-cache-dtype fp8_ds_mla \
  -cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_marlin"}'
```

### GLM-5.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15 BW1100 144G 24x TP8+DP16EP16 mlx

以下示例中 `10.16.1.36` 为 P 节点，也是代理节点，`10.16.1.42` 是 D node 0 的主节点，实际部署时请根据实际情况修改。

#### P node

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTEMFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export VLLM_USE_FLASH_MLA=1
export VLLM_DISABLE_DSA=0
export USE_LIGHTTOP_TOPK=1
export USE_LIGHTTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1
export VLLM_USE_DP_CONNECTOR=1
export VLLM_HOST_IP=$(hostname -I | awk '{print $1}')
export NCCL_SOCKET_IFNAME=enp33s0f3u1
export GLOO_SOCKET_IFNAME=enp33s0f3u1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_TOPO_FILE_FORCE=/mnt/glm5_pd/topo_400g.conf

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.9 \
  --disable-log-requests \
  --max-num-batched-tokens 16384 \
  --kv-cache-dtype fp8_ds_mla \
  -cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_marlin"}' \
  --enable-lightly-cp --enable-lightly-cplb \
  --enforce-eager \
  --kv-transfer-config '{"kv_connector":"DuSwiftConnectorDp","kv_role":"kv_producer","kv_buffer_size":"1e4","kv_port":"21002","kv_connector_extra_config":{"proxy_ip":"10.16.1.36","proxy_port":"30001","http_port":"8000","send_type":"PUT_ASYNC","instance_ip":"10.16.1.36"}}'
```

#### D node 0

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTEMFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=0
export USE_FUSED_SILU_MUL_QUANT=1

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export VLLM_USE_FLASH_MLA=1
export VLLM_DISABLE_DSA=0
export USE_LIGHTOP_TOPK=1
export USE_LIGHTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1
export VLLM_HOST_IP=$(hostname -I | awk '{print $1}')
export NCCL_SOCKET_IFNAME=enp33s0f3u1
export GLOO_SOCKET_IFNAME=enp33s0f3u1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1

export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0

export ROCSHMEM_HEAP_SIZE=4000000000
export ROCSHMEM_TOPO_FILE_FORCE=/mnt/glm5_pd/topo.config
export USE_SPE_MQP=1
export ROCSHMEM_SQ_SIZE=1024
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=256

export VLLM_MOE_DP_CHUNK_SIZE=128
export VLLM_ALL2ALL_BACKEND=deepep_low_latency
export VLLM_USE_DP_CONNECTOR=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -dp 16 \
  -tp 1 \
  --block-size 64 \
  --enable-expert-parallel \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.88 \
  --disable-log-requests \
  --max-num-batched-tokens 128 \
  --kv-cache-dtype fp8_ds_mla \
  --cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_marlin"}' \
  --kv-transfer-config '{"kv_connector": "DuSwiftConnectorDp", "kv_role": "kv_consumer", "kv_buffer_size": "1e9", "kv_port": "21003", "kv_connector_extra_config": {"proxy_ip": "10.16.1.36", "proxy_port": "30001", "http_port": "8000", "send_type": "PUT_ASYNC", "instance_ip": "10.16.1.42"}}' \
  --data-parallel-size-local 8 \
  --data-parallel-address 10.16.1.42 \
  --data-parallel-rpc-port 1127 \
  --data-parallel-start-rank 0 \
  --disable-custom-all-reduce
```

#### D node 1

```bash

export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTEMFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0

export USE_FUSED_RMS_QUANT=0
export USE_FUSED_SILU_MUL_QUANT=1

export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTTOP_MOE_SUM_MUL_ADD=0
export VLLM_USE_LIGHTTOP_RMS_ROPE_CONCAT=0
export VLLM_USE_V32_ENCODE=1
export VLLM_USE_FLASH_MLA=1
export VLLM_DISABLE_DSA=0
export USE_LIGHTTOP_TOPK=1
export USE_LIGHTTOP_PER_TOKEN_GROUP_QUANT_FP8=1
export USE_LIGHTTOP_CONVERT_REQ_INDEX_TO_GLOBAL_INDEX=1
export VLLM_HOST_IP=$(hostname -I | awk '{print $1}')
export NCCL_SOCKET_IFNAME=enp33s0f3u1
export GLOO_SOCKET_IFNAME=enp33s0f3u1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1

export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0

export ROCSHMEM_HEAP_SIZE=4000000000
export ROCSHMEM_TOPO_FILE_FORCE=/mnt/glm5_pd/topo.config
export USE_SPE_MQP=1
export ROCSHMEM_SQ_SIZE=1024
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=256

export VLLM_MOE_DP_CHUNK_SIZE=128
export VLLM_ALL2ALL_BACKEND=deepep_low_latency
export VLLM_USE_DP_CONNECTOR=1

vllm serve hygon/GLM-5.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  -dp 16 \
  -tp 1 \
  --block-size 64 \
  --enable-expert-parallel \
  --max-model-len 72000 \
  --gpu-memory-utilization 0.88 \
  --disable-log-requests \
  --max-num-batched-tokens 128 \
  --kv-cache-dtype fp8_ds_mla \
  -cc '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 2, "quantization": "slimquant_marlin"}' \
  --kv-transfer-config '{"kv_connector": "DuSwiftConnectorDp", "kv_role": "kv_consumer", "kv_buffer_size": "1e9", "kv_port": "21003", "kv_connector_extra_config": {"proxy_ip": "10.16.1.36", "proxy_port": "30001", "http_port": "8000", "send_type": "PUT_ASYNC", "instance_ip": "10.16.1.42"}}' \
  --data-parallel-size-local 8 \
  --data-parallel-address 10.16.1.42 \
  --data-parallel-rpc-port 1127 \
  --data-parallel-start-rank 8 \
  --disable-custom-all-reduce \
  --headless
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-5.2-Channel-INT4-w4a8",
    messages=[
        {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
        {"role": "user", "content": "请分析一下当前中国 AI 芯片产业的发展现状"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "hygon/GLM-5.2-Channel-INT4-w4a8",
  "messages": [
    {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
    {"role": "user", "content": "中国的首都是哪里？"}
  ],
  "max_tokens": 128
  }'
```

### GLM-5.2 BF16（vLLM 0.28.1）

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ZhipuAI/GLM-5.2",
    "messages": [{"role": "user", "content": "中国的首都是什么？"}],
    "max_tokens": 400
  }'
```

### PD 分离

vLLM PD 分离模式下，客户端请求直接发送到 P 节点的代理端口（示例中为 `10.16.1.36:30001`）。

```python
from openai import OpenAI

client = OpenAI(base_url="http://10.16.1.36:30001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-5.2-Channel-INT8-w8a8",
    messages=[
        {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
        {"role": "user", "content": "请分析一下当前中国 AI 芯片产业的发展现状"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://10.16.1.36:30001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "hygon/GLM-5.2-Channel-INT8-w8a8",
  "messages": [
    {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
    {"role": "user", "content": "中国的首都是哪里？"}
  ],
  "max_tokens": 128
  }'
```

