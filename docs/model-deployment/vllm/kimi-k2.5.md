# Kimi-K2.5 on vLLM

## 模型简介

Kimi-K2.5 是月之暗面（Moonshot AI）推出的新一代大语言模型，以超长上下文和强大的信息处理能力著称。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [moonshotai/Kimi-K2.5](https://www.modelscope.cn/models/moonshotai/Kimi-K2.5) | INT4 W4A16 | 0.28.1 | BW1100 | 144G | 8 | TP8EP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0281-bw1100-144g-8x-tp8ep8-mlx) |
| [moonshotai/Kimi-K2.5](https://www.modelscope.cn/models/moonshotai/Kimi-K2.5) | INT4 W4A16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
|  | INT4 W4A16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [moonshotai/Kimi-K2.5](https://www.modelscope.cn/models/moonshotai/Kimi-K2.5) | INT4 W4A16 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A16 | 0.28.1 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [moonshotai/Kimi-K2.5](https://www.modelscope.cn/models/moonshotai/Kimi-K2.5) | INT4 W4A16 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A16 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A16 | 0.21 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | INT4 W4A16 | 0.18 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | INT4 W4A16 | 0.15 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#kimi-k25-int4-w4a16-vllm-015-bw1100-144g-8x-tp8-mlx) |

## 启动命令

### Kimi-K2.5 INT4 W4A16 vLLM 0.28.1 BW1100 144G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --no-async-scheduling \
  --max-model-len 57344 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.92
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --no-async-scheduling \
  --max-model-len 57344 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.92
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

双节点部署，每个节点 8 卡，总计 16 卡。两个节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`，分别执行对应 rank 命令。

#### rank 0

```bash
vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

双节点部署，每个节点 8 卡，总计 16 卡。两个节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`，分别执行对应 rank 命令。

#### rank 0

```bash
vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

双节点部署，每个节点 8 卡，总计 16 卡。两个节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`，分别执行对应 rank 命令。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

双节点部署，每个节点 8 卡，总计 16 卡。两个节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`，分别执行对应 rank 命令。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1
export VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve moonshotai/Kimi-K2.5 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser kimi_k2 \
  --reasoning-parser kimi_k2 \
  --cpu-offload-gb 0 \
  --no-async-scheduling \
  --max-model-len 65536 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve moonshotai/Kimi-K2.5 \
    -tp 8 \
    --trust-remote-code   \
    --dtype bfloat16  \
    --max-model-len 65536  \
    --enable-prefix-caching \
    --gpu-memory-utilization 0.90 \
    --max-num-batched-tokens 16384 \
    --kv-cache-dtype fp8_e4m3 \
    --moe-backend aiter
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
rm -rf ~/.cache
rm -rf ~/.triton
export VLLM_HCU_USE_AITER_W4A16_MOE=1

vllm serve moonshotai/Kimi-K2.5 \
    -tp 8 \
    --trust-remote-code   \
    --dtype bfloat16  \
    --max-model-len 65536  \
    --enable-prefix-caching \
    --gpu-memory-utilization 0.90 \
    --max-num-batched-tokens 16384 \
    --kv-cache-dtype fp8_e4m3
```

### Kimi-K2.5 INT4 W4A16 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash
rm -rf ~/.cache
rm -rf ~/.triton
export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export VLLM_USE_LIGHTOP=1
export VLLM_USE_PIECEWISE=1
export VLLM_1D_MROPE=1
export USE_FUSED_RMS_QUANT=0 
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1
export VLLM_W8A8_BACKEND=3
export VLLM_USE_FLASH_ATTN_FP8=1
export VLLM_USE_CAT_MLA=1 
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=0 
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve moonshotai/Kimi-K2.5 \
  -tp 8 \
  --trust-remote-code   \
  --dtype bfloat16  \
  --max-model-len 65536  \
  --disable-log-requests  \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --kv-cache-dtype fp8_e4m3
```


## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json"  \
  -d '{
      "model": "moonshotai/Kimi-K2.5", 
      "messages": [{"role": "user", "content": "中国的首都是什么？"}], 
      "temperature": 0, 
      "max_tokens": 400
  }'
```
