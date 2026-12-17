# GLM-4.7 on vLLM

## 模型简介

GLM-4.7 是智谱 AI 推出的大语言模型，支持长上下文和高效推理。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [ZhipuAI/GLM-4.7](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7) | BF16 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-47-bf16-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [ZhipuAI/GLM-4.7](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7) | BF16 | 0.33.0 | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0330-bw1100-96g-16x-tp16-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0281-bw1100-96g-16x-tp16-mlx) |
| [ZhipuAI/GLM-4.7](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7) | BF16 | 0.33.0 | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0330-bw1000-64g-16x-tp16-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0281-bw1000-64g-16x-tp16-mlx) |
| [ZhipuAI/GLM-4.7](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7) | BF16 | 0.33.0 | BW1000 | 64G | 16 | TP16 | shca(sf_b075) | [**`>_`**](#glm-47-bf16-vllm-0330-bw1000-64g-16x-tp16-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16 | shca(sf_b075) | [**`>_`**](#glm-47-bf16-vllm-0281-bw1000-64g-16x-tp16-shcasf_b075) |
| [ZhipuAI/GLM-4.7](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7) | BF16 | 0.33.0 | K100_AI | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0330-k100_ai-64g-16x-tp16-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 16 | TP16 | mlx | [**`>_`**](#glm-47-bf16-vllm-0281-k100_ai-64g-16x-tp16-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-47-bf16-vllm-021-bw1100-144g-8x-tp8-mlx) |
| [ZhipuAI/GLM-4.7-FP8](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-FP8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#glm-47-fp8-fp8-w8a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [ZhipuAI/GLM-4.7-FP8](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-FP8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#glm-47-fp8-fp8-w8a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [hygon/GLM-4.7-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-4.7-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/GLM-4.7-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-4.7-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [hygon/GLM-4.7-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-4.7-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8-mlx) |
| [hygon/GLM-4.7-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-4.7-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | TP8 | shca(sf_b075) | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-tp8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8 | shca(sf_b075) | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8-mlx) |
| [hygon/GLM-4.7-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-4.7-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.21 | BW1100 | 144G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.21 | BW1000 | 64G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.21 | K100_AI | 64G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.18 | K100_AI | 64G | 8 | TP8 | mlx | [**``>_``**](#glm-47-channel-int8-w8a8-int8-w8a8-vllm-018-k100_ai-64g-8x-tp8-mlx) |
| [ZhipuAI/GLM-4.7-Flash](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0330-bw1100-96g-2x-tp2ep2-mlx) |
| [ZhipuAI/GLM-4.7-Flash](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0281-bw1100-96g-2x-tp2ep2-mlx) |
| [ZhipuAI/GLM-4.7-Flash](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-mlx) |
| [ZhipuAI/GLM-4.7-Flash](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#glm-47-flash-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#glm-47-flash-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0281-bw100-64g-2x-tp2ep2-mlx) |
| [ZhipuAI/GLM-4.7-Flash](https://www.modelscope.cn/models/ZhipuAI/GLM-4.7-Flash) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0330-k100_ai-64g-2x-tp2ep2-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#glm-47-flash-bf16-vllm-0281-k100_ai-64g-2x-tp2ep2-mlx) |

## 启动命令

### GLM-4.7 BF16 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### GLM-4.7 BF16 vLLM 0.33.0 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.33.0 BW1000 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.28.1 BW1000 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.33.0 BW1000 64G 16x TP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.28.1 BW1000 64G 16x TP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.33.0 K100_AI 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.28.1 K100_AI 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-4.7 BF16 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0

vllm serve ZhipuAI/GLM-4.7 \
  --tensor-parallel-size 8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --speculative-config.attention_backend TRITON_ATTN \
  --compilation-config.cudagraph_mode PIECEWISE \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```

### GLM-4.7-FP8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0

vllm serve ZhipuAI/GLM-4.7-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-FP8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export VLLM_HCU_USE_FUSED_QKV_SPLIT_RMS_ROPE_KVSTORE=0

vllm serve ZhipuAI/GLM-4.7-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x TP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x TP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"attention_backend":"TRITON_ATTN"}' \
  --disable-cascade-attn \
  --compilation-config '{"cudagraph_mode":"PIECEWISE"}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  -q slimquant_marlin \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --speculative-config.quantization slimquant_marlin \
  --compilation-config.cudagraph_mode PIECEWISE \
  --attention-backend FLASH_ATTN_CUSTOM
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  -q slimquant_marlin \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --speculative-config.quantization slimquant_marlin \
  --compilation-config.cudagraph_mode PIECEWISE \
  --attention-backend FLASH_ATTN_CUSTOM
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --compilation-config.cudagraph_mode PIECEWISE
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  -q slimquant_marlin \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --speculative-config.quantization slimquant_marlin \
  --compilation-config.cudagraph_mode PIECEWISE
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  -q slimquant_marlin \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --speculative-config.quantization slimquant_marlin \
  --compilation-config.cudagraph_mode PIECEWISE
```

### GLM-4.7-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-4.7-Channel-INT8-w8a8 \
  -tp 8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --disable-cascade-attn \
  --max-model-len 74000 \
  --max-num-batched-tokens 8192 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 2 \
  --compilation-config.cudagraph_mode PIECEWISE
```

### GLM-4.7-Flash BF16 vLLM 0.33.0 BW1100 96G 2x TP2EP2 mlx

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.28.1 BW1100 96G 2x TP2EP2 mlx

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 mlx

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 mlx

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.28.1 BW100 64G 2x TP2EP2 mlx

```bash

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len -1 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.33.0 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-4.7-Flash BF16 vLLM 0.28.1 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve ZhipuAI/GLM-4.7-Flash \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-4.7-Channel-INT8-w8a8",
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
  "model": "hygon/GLM-4.7-Channel-INT8-w8a8",
  "messages": [
    {"role": "system", "content": "你是一个专业的编程助手。"},
    {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
  ],
  "max_tokens": 128
  }'
```


