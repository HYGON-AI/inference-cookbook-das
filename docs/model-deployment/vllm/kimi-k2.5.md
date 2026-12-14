# Kimi-K2.5 on vLLM

## 模型简介

Kimi-K2.5 是月之暗面（Moonshot AI）推出的新一代大语言模型，以超长上下文和强大的信息处理能力著称。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [moonshotai/Kimi-K2.5](https://www.modelscope.cn/models/moonshotai/Kimi-K2.5) | INT4 W4A16 | 0.28.1 | BW1100 | mlx | 144G | TP8EP8 | 8 | IFB | [**`>_`**](#kimi-k25-ifb-bw1100144g-mlx-tp8ep8-8x-vllm-0281) |
|  | INT4 W4A16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP8EP8 | 8 | IFB | [**`>_`**](#kimi-k25-ifb-bw110096g-mlx-tp8ep8-8x-vllm-0281) |
|  | INT4 W4A16 | 0.28.1 | BW1000 | mlx | 64G | TP16EP16 | 16 | IFB | [**`>_`**](#kimi-k25-ifb-bw100064g-mlx-tp16ep16-16x-vllm-0281) |
|  | INT4 W4A16 | 0.28.1 | K100_AI | mlx | 64G | TP16EP16 | 16 | IFB | [**`>_`**](#kimi-k25-ifb-k100_ai64g-mlx-tp16ep16-16x-vllm-0281) |
|  | INT4 W4A16 | 0.21 | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#kimi-k25-ifb-bw1100144g-mlx-tp8-8x-vllm-021) |
|  | INT4 W4A16 | 0.18 | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#kimi-k25-ifb-bw1100144g-mlx-tp8-8x-vllm-015) |
|  | INT4 W4A16 | 0.15 | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#kimi-k25-ifb-bw1100144g-mlx-tp8-8x-vllm-015) |

## 启动命令

### Kimi-K2.5 IFB BW1100(144G) mlx TP8EP8 8x vLLM 0.28.1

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

### Kimi-K2.5 IFB BW1100(96G) mlx TP8EP8 8x vLLM 0.28.1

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

### Kimi-K2.5 IFB BW1000(64G) mlx TP16EP16 16x vLLM 0.28.1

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

### Kimi-K2.5 IFB K100_AI(64G) mlx TP16EP16 16x vLLM 0.28.1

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

### Kimi-K2.5 IFB BW1100(144G) mlx TP8 8x vLLM 0.21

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

### Kimi-K2.5 IFB BW1100 8x vLLM 0.18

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

### Kimi-K2.5 IFB BW1100(144G) mlx TP8 8x vLLM 0.15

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
