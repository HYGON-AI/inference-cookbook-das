# GLM-5.3 on vLLM

## 模型简介

本文提供 GLM-5.3 系列模型在 BW1100、BW1000、K100_AI 上的 vLLM 0.28.1 部署命令，具体权重规格和支持平台见模型列表。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/GLM-5.3-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |
| [hygon/GLM-5.3-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-dp8ep8-mlx) |
| [hygon/GLM-5.3-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | EP8PCP8+DP8EP8 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-16x-ep8pcp8dp8ep8-mlx) |
| | FP8 W8A8 | 0.28.1 | BW1100 | 96G | 16 | EP8PCP8+DP8EP8 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-ep8pcp8dp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.3-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-16x-pp2tp8ep8-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-pp2tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | 0.28.1 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a16](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a16) | INT4 W4A16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a16](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a16) | INT4 W4A16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a16](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a16) | INT4 W4A16 | 0.33.0 | BW1000 | 64G | 16 | TP8DP2EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0330-bw1000-64g-16x-tp8dp2ep16-mlx) |
|  | INT4 W4A16 | 0.28.1 | BW1000 | 64G | 16 | TP8DP2EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0281-bw1000-64g-16x-tp8dp2ep16-mlx) |
| [hygon/GLM-5.3-Channel-INT4-w4a16](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a16) | INT4 W4A16 | 0.33.0 | K100_AI | 64G | 16 | TP8DP2EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0330-k100_ai-64g-16x-tp8dp2ep16-mlx) |
|  | INT4 W4A16 | 0.28.1 | K100_AI | 64G | 16 | TP8DP2EP16 | mlx | [**`>_`**](#glm-53-channel-int4-w4a16-int4-w4a16-vllm-0281-k100_ai-64g-16x-tp8dp2ep16-mlx) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-16x-pp2tp8ep8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-16x-pp2tp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/GLM-5.3-Flash-Channel-FP8-w8a8`。

第二批平台支持：BW1000 不支持以下 FP8 权重模型，仅提供 BW1100 命令：`hygon/GLM-5.3-Channel-FP8-w8a8`。

## 启动命令

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --data-parallel-size 8 \
  --data-parallel-size-local 8 \
  --enable-expert-parallel \
  --all2all-backend allgather_reducescatter \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend aiter \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --max-model-len 262144 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --compilation-config '{"cudagraph_mode":"FULL_AND_PIECEWISE"}'
```

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 8x DP8EP8 mlx

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --data-parallel-size 8 \
  --data-parallel-size-local 8 \
  --enable-expert-parallel \
  --all2all-backend allgather_reducescatter \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend aiter \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --max-model-len 262144 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 64 \
  --compilation-config '{"cudagraph_mode":"FULL_AND_PIECEWISE"}'
```

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 16x EP8PCP8+DP8EP8 mlx

#### P node

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --prefill-context-parallel-size 8 \
  --decode-context-parallel-size 1 \
  --data-parallel-size 1 \
  --data-parallel-size-local 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend deep_gemm \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --enforce-eager \
  --language-model-only \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 32 \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer"}'
```

#### D node

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --data-parallel-size 8 \
  --data-parallel-size-local 8 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend deep_gemm \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --language-model-only \
  --max-model-len 262144 \
  --max-num-batched-tokens 128 \
  --max-num-seqs 32 \
  --compilation-config '{"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}'
```

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x EP8PCP8+DP8EP8 mlx

#### P node

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --prefill-context-parallel-size 8 \
  --decode-context-parallel-size 1 \
  --data-parallel-size 1 \
  --data-parallel-size-local 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend deep_gemm \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --enforce-eager \
  --language-model-only \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 32 \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer"}'
```

#### D node

```bash
export VLLM_HCU_INDEXER_KCACHE_LAYOUT=normal

vllm serve hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --data-parallel-size 8 \
  --data-parallel-size-local 8 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend deep_gemm \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --reasoning-parser glm45 \
  --language-model-only \
  --max-model-len 262144 \
  --max-num-batched-tokens 128 \
  --max-num-seqs 32 \
  --compilation-config '{"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer"}'
```

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/GLM-5.3-Channel-FP8-w8a8 \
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

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.3-Channel-FP8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-FP8-w8a8 \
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

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.3-Channel-FP8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-FP8-w8a8 \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype fp8_ds_mla \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

两个节点须设置相同的 `MASTER_PORT`，并使用可用端口（如 5001）。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

两个节点须设置相同的 `MASTER_PORT`，并使用可用端口（如 5001）。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

两个节点须设置相同的 `MASTER_PORT`，并使用可用端口（如 5001）。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

两个节点须设置相同的 `MASTER_PORT`，并使用可用端口（如 5001）。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-prefix-caching \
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

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT4-w4a8 \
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
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.33.0 BW1000 64G 16x TP8DP2EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 和 `DATA_PARALLEL_ADDRESS` 均填写 rank 0 节点地址，`MASTER_PORT` 和 `DATA_PARALLEL_RPC_PORT` 分别使用两个不同的可用端口。每个变量的取值须在所有节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.28.1 BW1000 64G 16x TP8DP2EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 和 `DATA_PARALLEL_ADDRESS` 均填写 rank 0 节点地址，`MASTER_PORT` 和 `DATA_PARALLEL_RPC_PORT` 分别使用两个不同的可用端口。每个变量的取值须在所有节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --api-server-count 1 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95 \
  --host 0.0.0.0
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.95 \
  --host 0.0.0.0 \
  --headless
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.33.0 K100_AI 64G 16x TP8DP2EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT4-w4a16 INT4 W4A16 vLLM 0.28.1 K100_AI 64G 16x TP8DP2EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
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

vllm serve hygon/GLM-5.3-Channel-INT4-w4a16 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --data-parallel-size 2 \
  --data-parallel-size-local 1 \
  --data-parallel-backend mp \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --data-parallel-address "${DATA_PARALLEL_ADDRESS}" \
  --data-parallel-rpc-port "${DATA_PARALLEL_RPC_PORT}" \
  --headless \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash
vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0
export VLLM_PP_LAYER_PARTITION=38,40

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

`--tokenizer-mode glm5_next` 需要镜像内的 vLLM 已注册该模式（如 0.33.0+das.29071fe.dtk2610 未注册，会报 `No tokenizer registered for tokenizer_mode='glm5_next'`），未注册时使用默认 `auto` 即可。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

`--tokenizer-mode glm5_next` 需要镜像内的 vLLM 已注册该模式（如 0.28.1+das.29071fe.dtk2610 未注册，会报 `No tokenizer registered for tokenizer_mode='glm5_next'`），未注册时使用默认 `auto` 即可。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

`--tokenizer-mode glm5_next` 需要镜像内的 vLLM 已注册该模式（如 0.33.0+das.29071fe.dtk2610 未注册，会报 `No tokenizer registered for tokenizer_mode='glm5_next'`），未注册时使用默认 `auto` 即可。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

`--tokenizer-mode glm5_next` 需要镜像内的 vLLM 已注册该模式（如 0.28.1+das.29071fe.dtk2610 未注册，会报 `No tokenizer registered for tokenizer_mode='glm5_next'`），未注册时使用默认 `auto` 即可。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --gpu-memory-utilization 0.96 \
  --max-model-len 163840 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，`MASTER_ADDR` 为 rank 0 节点地址，所有节点使用相同的 `MASTER_ADDR` 和 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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

vllm serve hygon/GLM-5.3-Channel-INT8-w8a8 \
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
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser glm47 \
  --reasoning-parser glm47 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/GLM-5.3-Flash-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```

### GLM-5.3-Channel-INT8-w8a8（vLLM 0.28.1）

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/GLM-5.3-Channel-INT8-w8a8",
    "messages": [{"role": "user", "content": "中国的首都是什么？"}],
    "max_tokens": 400
  }'
```

### GLM-5.3-Channel-INT4-w4a8（vLLM 0.28.1）

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/GLM-5.3-Channel-INT4-w4a8",
    "messages": [{"role": "user", "content": "中国的首都是什么？"}],
    "max_tokens": 400
  }'
```
