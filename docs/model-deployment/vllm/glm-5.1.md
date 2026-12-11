# GLM-5.1 on vLLM

## 模型简介

GLM-5.1 是智谱 AI 推出的新一代大语言模型，在中文理解、长文本处理、工具调用等方面表现优异。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | -------- | -------- |
| [ZhipuAI/GLM-5.1](https://www.modelscope.cn/models/ZhipuAI/GLM-5.1) | BF16 | 0.28.1 | BW1100 | 96G | 16 | IFB | [**`>_`**](#glm-51-ifb-bw1100-16x-vllm-0281) |
|  | BF16 | 0.28.1 | BW1100 | 96G | 32 | IFB | [**`>_`**](#glm-51-ifb-bw110096g-32x-vllm-0281) |
|  | BF16 | 0.28.1 | BW1000 | 64G | 32 | IFB | [**`>_`**](#glm-51-ifb-bw1000-32x-vllm-0281) |
| [hygon/GLM-5.1-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.1-Channel-INT4-w4a8) | INT4 W4A8 | 0.28.1 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1100-8x-vllm-0281) |
|  | INT4 W4A8 | 0.28.1 | BW1100 | 96G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw110096g-8x-vllm-0281) |
|  | INT4 W4A8 | 0.28.1 | BW1000 | 64G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1000-8x-vllm-0281) |
|  | INT4 W4A8 | 0.28.1 | BW1000 | 64G | 16 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1000-16x-vllm-0281) |
|  | INT4 W4A8 | 0.28.1 | K100_AI | 64G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-k100_ai-8x-vllm-0281) |
|  | INT4 W4A8 | 0.28.1 | K100_AI | 64G | 16 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-k100_ai-16x-vllm-0281) |
|  | INT4 W4A8 | 0.21 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1100-8x-vllm-021) |
|  | INT4 W4A8 | 0.21 | BW1000 | 64G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1000-8x-vllm-021) |
|  | INT4 W4A8 | 0.18 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1100-8x-vllm-018) |
|  | INT4 W4A8 | 0.18 | BW1000 | 64G | 16 | PP2+TP8 | [**`>_`**](#glm-51-channel-int4-w4a8-pp2tp8-bw1000-16x-vllm-018) |
|  | INT4 W4A8 | 0.15| BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int4-w4a8-ifb-bw1100-8x-vllm-015) |
| [hygon/GLM-5.1-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.1-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-fp8-w8a8-ifb-bw1100-8x-vllm-0281) |
|  | FP8 W8A8 | 0.28.1 | BW1100 | 96G | 16 | IFB | [**`>_`**](#glm-51-channel-fp8-w8a8-ifb-bw110096g-16x-vllm-0281) |
|  | FP8 W8A8 | 0.21 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-fp8-w8a8-ifb-bw1100-8x-vllm-021) |
|  | FP8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-fp8-w8a8-ifb-bw1100-8x-vllm-018) |
|  | FP8 W8A8 | 0.15| BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-fp8-w8a8-ifb-bw1100-8x-vllm-015) |
| [hygon/GLM-5.1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.1-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1100-8x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1100 | 96G | 16 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw110096g-16x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 16 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1000-16x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 32 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1000-32x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-k100_ai-16x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 32 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-k100_ai-32x-vllm-0281) |
|  | INT8 W8A8 | 0.21 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1100-8x-vllm-021) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1100-8x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 24 | 1P1D | [**`>_`**](#glm-51-channel-int8-w8a8-1p1d-bw1100-24x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 16 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1000-16x-vllm-018) |
|  | INT8 W8A8 | 0.15 | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-51-channel-int8-w8a8-ifb-bw1100-8x-vllm-015) |
|  | INT8 W8A8 | 0.15 | BW1100 | 144G | 24 | 1P1D | [**`>_`**](#glm-51-channel-int8-w8a8-1p1d-bw1100-24x-vllm-015) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/GLM-5.1-Channel-FP8-w8a8`。

## 启动命令

### GLM-5.1 IFB BW1100 16x vLLM 0.28.1

总计 16 卡，2 个节点，每个节点 8 卡。各节点均需能够访问完整模型权重，并保持相同的软件环境。`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`；先在各节点设置这两个环境变量，再执行对应命令。API 请求发往 rank 0 节点。

#### rank 0

```bash
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.1 IFB BW1100（96G） 32x vLLM 0.28.1

总计 32 卡，4 个节点，每个节点 8 卡。各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`；rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_FUSED_SILU_MUL_QUANT=0

vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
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
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.1 IFB BW1000 32x vLLM 0.28.1

总计 32 卡，4 个节点，每个节点 8 卡。各节点均需能够访问完整模型权重，并保持相同的软件环境。`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`；先在各节点设置这两个环境变量，再执行对应命令。API 请求发往 rank 0 节点。

#### rank 0

```bash
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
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
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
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
vllm serve ZhipuAI/GLM-5.1 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```


### GLM-5.1-Channel-INT4-w4a8 IFB BW1100 8x vLLM 0.28.1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1100（96G） 8x vLLM 0.28.1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1000 8x vLLM 0.28.1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1000 16x vLLM 0.28.1

总计 16 卡，2 个节点，每个节点 8 卡。各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`；rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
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
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.1-Channel-INT4-w4a8 IFB K100_AI 8x vLLM 0.28.1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --gpu-memory-utilization 0.96 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

> `--gpu-memory-utilization 0.96` 用于容纳 32768 上下文的 KV cache：K100_AI 单卡 64 GB 下权重占 49.8 GiB、CUDA Graph 占 1.9 GiB，默认 `0.92` 只剩 1.35 GiB 可用 KV，而 32768 需要 3.39 GiB，会报 `ValueError: ... KV cache is needed, which is larger than the available KV cache memory`；取 0.96 后可用 KV 为 3.91 GiB（37,440 tokens）。若需保留默认 `0.92`，可将 `--max-model-len` 降至 12288。

### GLM-5.1-Channel-INT4-w4a8 IFB K100_AI 16x vLLM 0.28.1

总计 16 卡，2 个节点，每个节点 8 卡。各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`；rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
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
  --gpu-memory-utilization 0.96 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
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
  --gpu-memory-utilization 0.96 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1100 8x vLLM 0.21

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --attention-backend FLASHMLA_SPARSE \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm45
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1000 8x vLLM 0.21

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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
  --attention-backend FLASHMLA_SPARSE \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm45
```

### GLM-5.1-Channel-INT4-w4a8 IFB BW1100 8x vLLM 0.18

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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

### GLM-5.1-Channel-INT4-w4a8 PP2+TP8 BW1000 16x vLLM 0.18

以下示例为双节点PP+MTP部署。

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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

### GLM-5.1-Channel-INT4-w4a8 IFB BW1100 8x vLLM 0.15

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

vllm serve hygon/GLM-5.1-Channel-INT4-w4a8 \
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

### GLM-5.1-Channel-FP8-w8a8 IFB BW1100 8x vLLM 0.28.1

```bash
vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-FP8-w8a8 IFB BW1100（96G） 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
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

vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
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

### GLM-5.1-Channel-FP8-w8a8 IFB BW1100 8x vLLM 0.21

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{
    "method":"deepseek_mtp",
    "num_speculative_tokens":3,
    "quantization":"slimquant_marlin"
  }' \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm45
```

### GLM-5.1-Channel-FP8-w8a8 IFB BW1100 8x vLLM 0.18

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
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

### GLM-5.1-Channel-FP8-w8a8 IFB BW1100 8x vLLM 0.15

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

vllm serve hygon/GLM-5.1-Channel-FP8-w8a8 \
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

### GLM-5.1-Channel-INT8-w8a8 IFB BW1100 8x vLLM 0.28.1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-INT8-w8a8 IFB BW1100（96G） 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

### GLM-5.1-Channel-INT8-w8a8 IFB BW1000 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.1-Channel-INT8-w8a8 IFB BW1000 32x vLLM 0.28.1

总计 32 卡，4 个节点，每个节点 8 卡。各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`；rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
K100_AI \
一、GLM-5 系列（2 个脚本）
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
K100_AI \
一、GLM-5 系列（2 个脚本） \
  --headless
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
K100_AI \
一、GLM-5 系列（2 个脚本） \
  --headless
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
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
  --api-server-count 1 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
K100_AI \
一、GLM-5 系列（2 个脚本） \
  --headless
```

### GLM-5.1-Channel-INT8-w8a8 IFB K100_AI 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

### GLM-5.1-Channel-INT8-w8a8 IFB K100_AI 32x vLLM 0.28.1

总计 32 卡，4 个节点，每个节点 8 卡。各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`；rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
三、Qwen 系列（2 个脚本）
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
三、Qwen 系列（2 个脚本） \
  --headless
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
三、Qwen 系列（2 个脚本） \
  --headless
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
三、Qwen 系列（2 个脚本） \
  --headless
```

### GLM-5.1-Channel-INT8-w8a8 IFB BW1100 8x vLLM 0.21

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{
    "method":"deepseek_mtp",
    "num_speculative_tokens":3,
    "quantization":"slimquant_marlin"
  }' \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm45
```

### GLM-5.1-Channel-INT8-w8a8 IFB BW1100 8x vLLM 0.18

以下示例为单节点部署。

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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


### GLM-5.1-Channel-INT8-w8a8 1P1D BW1100 24x vLLM 0.18

以下示例中 `13.13.3.21` 为 P 节点，`13.13.3.25` 为 D node 0，`13.13.3.28` 为 D node 1，实际部署时请根据实际情况修改。

#### P node

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export VLLM_HOST_IP=13.13.3.21
export NCCL_IB_HCA=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_8,mlx5_9
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --port 30000 \
  --enforce-eager \
  --dtype bfloat16 \
  --max-num-batched-tokens 16384 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-cache-dtype fp8_ds_mla \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer"}' \
  --hf-overrides '{"use_index_cache": true, "index_topk_freq": 4}' \
  --enable-lightly-cp \
  --enable-lightly-cplb
```

#### D node 0

```bash
export VLLM_HOST_IP=13.13.3.25
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export NCCL_IB_HCA=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_8,mlx5_9
export ROCSHMEM_HEAP_SIZE=4000000000
export ROCSHMEM_TOPO_FILE_FORCE=./topo.config
export USE_SPE_MQP=1
export ROCSHMEM_SQ_SIZE=1024
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=256
export VLLM_MOE_DP_CHUNK_SIZE=128
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -dp 16 \
  -tp 1 \
  --port 30000 \
  --enable-expert-parallel \
  --disable-custom-all-reduce \
  --dtype bfloat16 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --block-size 64 \
  --gpu-memory-utilization 0.89 \
  --data-parallel-size-local 8 \
  --data-parallel-address 13.13.3.25 \
  --data-parallel-rpc-port 1127 \
  --data-parallel-start-rank 0 \
  --kv-cache-dtype fp8_ds_mla \
  -q slimquant_marlin \
  --max-num-seqs 128 \
  --max-num-batched-tokens 128 \
  --all2all_backend=deepep_low_latency \
  --speculative_config '{"method":"mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}' \
  --hf-overrides '{"use_index_cache": true, "index_topk_freq": 4}'
```

#### D node 1

```bash
export VLLM_HOST_IP=13.13.3.28
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_NET_GDR_LEVEL=7
export NCCL_SDMA_COPY_ENABLE=0
export NCCL_IB_HCA=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_8,mlx5_9
export ROCSHMEM_HEAP_SIZE=4000000000
export ROCSHMEM_TOPO_FILE_FORCE=./topo.config
export USE_SPE_MQP=1
export ROCSHMEM_SQ_SIZE=1024
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=256
export VLLM_MOE_DP_CHUNK_SIZE=128
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -dp 16 \
  -tp 1 \
  --port 30000 \
  --enable-expert-parallel \
  --disable-custom-all-reduce \
  --dtype bfloat16 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --block-size 64 \
  --gpu-memory-utilization 0.89 \
  --data-parallel-size-local 8 \
  --data-parallel-address 13.13.3.25 \
  --data-parallel-rpc-port 1127 \
  --data-parallel-start-rank 8 \
  --kv-cache-dtype fp8_ds_mla \
  -q slimquant_marlin \
  --max-num-seqs 128 \
  --max-num-batched-tokens 128 \
  --headless \
  --all2all_backend=deepep_low_latency \
  --speculative_config '{"method":"mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}' \
  --hf-overrides '{"use_index_cache": true, "index_topk_freq": 4}'
```
### GLM-5.1-Channel-INT8-w8a8 IFB BW1000 16x vLLM 0.18

以下示例为双节点部署，请根据实际情况修改 `<node1_ip>`。

#### Node 1

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

### GLM-5.1-Channel-INT8-w8a8 IFB BW1100 8x vLLM 0.15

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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

### GLM-5.1-Channel-INT8-w8a8 1P1D BW1100 24x vLLM 0.15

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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.1-Channel-INT8-w8a8 \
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

### GLM-5.1 BF16 IFB

在 rank 0 节点执行以下示例；从其他机器访问时，将 `localhost` 替换为 rank 0 节点地址。

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="ZhipuAI/GLM-5.1",
    messages=[
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=8192,
    temperature=0.7,
)
message = response.choices[0].message
print(getattr(message, "reasoning", None) or getattr(message, "reasoning_content", None) or "")
print(message.content or "")
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ZhipuAI/GLM-5.1",
    "messages": [
      {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
    ],
    "max_tokens": 8192,
    "temperature": 0.7
  }'
```

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-5.1-Channel-INT4-w4a8",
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
  "model": "hygon/GLM-5.1-Channel-INT4-w4a8",
  "messages": [
    {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
    {"role": "user", "content": "中国的首都是哪里？"}
  ],
  "max_tokens": 128
  }'
```

### PD 分离

vLLM PD 分离模式下，客户端请求发送到 P 节点服务端口，示例中为 `13.13.3.21:9351`。

```python
from openai import OpenAI

client = OpenAI(base_url="http://13.13.3.21:9351/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-5.1-Channel-INT8-w8a8",
    messages=[
        {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
        {"role": "user", "content": "请简单介绍 GLM-5.1。"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://13.13.3.21:9351/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "hygon/GLM-5.1-Channel-INT8-w8a8",
  "messages": [
    {"role": "system", "content": "你是一个有帮助的 AI 助手。"},
    {"role": "user", "content": "请简单介绍 GLM-5.1。"}
  ],
  "max_tokens": 128
  }'
```


