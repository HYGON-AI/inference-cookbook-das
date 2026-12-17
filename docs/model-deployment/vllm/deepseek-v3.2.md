# Deepseek-v3.2-w8a8 on vLLM

## 模型简介

DeepSeek V3.2 是深度求索公司于 2025 年底发布的大语言模型，基于创新的 DeepSeek Sparse Attention (DSA) 稀疏注意力机制，支持 128K 上下文。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/DeepSeek-V3.2-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v32-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-16x-tp16-mlx) |
| [hygon/DeepSeek-V3.2-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v32-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-tp16-mlx) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v32-channel-fp8-w8a8-fp8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v32-channel-fp8-w8a8-fp8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
| [hygon/DeepSeek-V3.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-16x-tp16-mlx) |
| [hygon/DeepSeek-V3.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-16x-tp16-mlx) |
| [hygon/DeepSeek-V3.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [hygon/DeepSeek-V3.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| [hygon/DeepSeek-V3.2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V3.2-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-16x-tp16-mlx) |
|  | INT8 W8A8 | 0.18.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0181-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | 0.15.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0151-bw1100-144g-8x-tp8-mlx) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/DeepSeek-V3.2-Channel-FP8-w8a8`。

## 启动命令

### DeepSeek-V3.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 16x TP16 mlx

两台节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --host 0.0.0.0 \
  --port 8000
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --host 0.0.0.0 \
  --port 8000
```

### DeepSeek-V3.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

两台节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --host 0.0.0.0 \
  --port 8000
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --host 0.0.0.0 \
  --port 8000
```

### DeepSeek-V3.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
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
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 16x TP16 mlx

两台节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --host 0.0.0.0 \
  --port 8000
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --host 0.0.0.0 \
  --port 8000
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

两台节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --host 0.0.0.0 \
  --port 8000
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --host 0.0.0.0 \
  --port 8000
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_ds_mla \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --tokenizer-mode deepseek_v32 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v32 \
  --reasoning-parser deepseek_v3 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
    -q slimquant_marlin \
    --trust-remote-code \
    --dtype bfloat16 \
    --max-model-len 65536 \
    --max-num-batched-tokens 16384 \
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
    --tool-call-parser deepseek_v32 \
    --reasoning-parser deepseek_v3
```

## 启动命令

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 16x TP16 mlx

#### Node 0

```bash
vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  -tp 16 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr <master_node_ip> \
  --host 0.0.0.0
```

#### Node 1

```bash
vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  -tp 16 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 64 \
  --block-size 64 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2,"quantization":"slimquant_marlin"}' \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr <master_node_ip> \
  --host 0.0.0.0 \
  --headless
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18.1 BW1100 144G 8x TP8 mlx

```bash
export VLLM_HCU_USE_FLASHMLA=1

vllm serve --model hygon/DeepSeek-V3.2-Channel-INT8 \
    --trust-remote-code \
    -q slimquant_marlin \
    --dtype bfloat16 \
    --max-model-len 28364 \
    -tp 8 \
    --gpu-memory-utilization 0.9 \
    --max-num-seqs 256 \
    --block-size 64 \
    --kv-cache-dtype fp8_ds_mla \
    --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3, "quantization": "slimquant_marlin"}'
```

### DeepSeek-V3.2-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1

vllm serve hygon/DeepSeek-V3.2-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --host 0.0.0.0 \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 256 \
  --block-size 64 \
  -q slimquant_marlin \
  --kv-cache-dtype fp8_ds_mla \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2, "quantization":"slimquant_marlin"}'
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-V3.2-Channel-INT8-w8a8",
    messages=[
        {"role": "user", "content": "请总结以下长文档的关键要点..."},
    ],
    max_tokens=4096,
    temperature=0,
)

print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "model": "hygon/DeepSeek-V3.2-Channel-INT8-w8a8",
        "messages": [{"role": "user", "content": "中国的首都是哪里？"}],
        "temperature": 0,
        "max_tokens": 100
    }'
```

### DeepSeek-V3.2-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15.1 BW1100 144G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7     
export ALLREDUCE_STREAM_WITH_COMPUTE=1           
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1   
export VLLM_RPC_TIMEOUT=1800000  

export VLLM_SPEC_DECODE_EAGER=0
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=8192
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=0
export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1 
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=0
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0 
export VLLM_DISABLE_DSA=0
export VLLM_USE_V32_ENCODE=1
export VLLM_USE_FLASH_MLA=1
export VLLM_USE_FLASH_ATTN_FP8=1
export VLLM_USE_CAT_MLA=1

vllm serve hygon/DeepSeek-V3.2-Channel-INT8-w8a8 \
 --dtype bfloat16 \
 --trust-remote-code \
 --max-model-len 40960 \
 -tp 8 \
 --gpu-memory-utilization 0.92 \
 --max-num-seqs 256 \
 --disable-log-requests \
 --enable-chunked-prefill \
 --max-num-batched-tokens 16384 \
 --no-enable-prefix-caching \
 -cc '{"pass_config": {"fuse_act_quant": false}}' \
 --speculative_config '{"method": "mtp", "num_speculative_tokens": 2}' \
 --kv-cache-dtype fp8_ds_mla

```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-V3.2-Channel-INT8-w8a8",
    messages=[
        {"role": "user", "content": "请总结以下长文档的关键要点..."},
    ],
    max_tokens=4096,
    temperature=0,

)
print(response.choices[0].message.content)
 
```

```bash
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json"  \
    -d '{
        "model": "hygon/DeepSeek-V3.2-Channel-INT8-w8a8", 
        "messages": [{"role": "user", "content": "中国的首都是什么？"}], 
        "temperature": 0, 
        "max_tokens": 100
    }'
```
