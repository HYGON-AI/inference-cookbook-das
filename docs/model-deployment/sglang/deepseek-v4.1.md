# DeepSeek-V4.1 on SGLang

## 模型简介

DeepSeek-V4.1 是 DeepSeek 系列的混合专家模型。本页汇总 DeepSeek-V4.1 系列模型在 HCU 平台上使用 SGLang 的部署方式。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8](https://modelscope.cn/models/hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8) | FP8 W8A8 | 0.5.18 | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v41-flash-1017-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | 0.5.18 | BW1100 | 144G | 16 | CP8EP8+DP8EP8 | mlx | [**`>_`**](#deepseek-v41-flash-1017-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-16x-cp8ep8dp8ep8-mlx) |

## 启动命令

### DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

按节点调整 `ens65f0np0` 和 [IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

DeepEP 配置参考 [deepep.json](./configs/deepseek-v4.1/deepep.json)，将 `<CONFIG_DIR>` 替换为实际配置目录。

```bash
export NCCL_SOCKET_IFNAME=ens65f0np0
export GLOO_SOCKET_IFNAME=ens65f0np0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_USE_AITER_AG=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_USE_LIGHTOP_PAGED_MQA_LOGITS_FP4=1
export SGLANG_USE_LIGHTOP_DSV41_PAGED_INDEXER=1
export NCCL_IB_HCA=mlx5_0
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1

sglang serve \
  --model-path hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 \
  --tp-size 8 \
  --trust-remote-code \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --cuda-graph-backend-prefill disabled \
  --skip-server-warmup \
  --mem-fraction-static 0.85 \
  --max-running-requests 32 \
  --cuda-graph-max-bs-decode 32 \
  --speculative-algorithm DSPARK \
  --speculative-dspark-block-size 5 \
  --reasoning-parser auto \
  --tool-call-parser auto \
  --chunked-prefill-size 32768 \
  --dist-init-addr 127.0.0.1:10748 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 8 \
  --moe-a2a-backend deepep \
  --deepep-config "<CONFIG_DIR>/deepep.json" \
  --deepep-mode auto \
  --moe-runner-backend deep_gemm \
  --speculative-moe-a2a-backend none \
  --speculative-moe-runner-backend triton \
  --disable-radix-cache
```

### DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 16x CP8EP8+DP8EP8 mlx

按节点调整 `ens14f0` 和 [IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。EPLB 配置参考 [EPLB](../../optimization/static-eplb-sglang.md)。

#### Prefill

```bash
export PYTHONPATH="<SGLANG_SOURCE_DIR>/python${PYTHONPATH:+:$PYTHONPATH}"
export NCCL_SOCKET_IFNAME=ens14f0
export GLOO_SOCKET_IFNAME=ens14f0
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_USE_AITER_AG=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_USE_LIGHTOP_PAGED_MQA_LOGITS_FP4=1
export SGLANG_USE_LIGHTOP_DSV41_PAGED_INDEXER=1
export NCCL_SIMPLE_CHANNELS=32
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_HCU_FUSED_MHC_BOUNDARY=1
export SGLANG_HCU_ROCBLAS_NN=1
export SGLANG_LIGHTOP_DEQUANTIZE_K_CACHE_PAGED=1
export NCCL_IB_HCA=mlx5_3
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_3
export MC_ALLOWED_IBV_DEVICES=mlx5_3
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_HCU_MEGA_MOE_RUNTIME=deep_gemm
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=4096
export SGLANG_HCU_DSV41_BF16_MAIN_PROJ_PREPACK=1
export SGLANG_OPT_DSV41_CP_LOCAL_COMPRESSOR_PROJECTION=1

sglang serve \
  --model-path hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 \
  --tp-size 8 \
  --host 0.0.0.0 \
  --port "<P_PORT>" \
  --trust-remote-code \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --skip-server-warmup \
  --mem-fraction-static 0.80 \
  --max-running-requests 64 \
  --cuda-graph-max-bs-decode 32 \
  --reasoning-parser auto \
  --tool-call-parser auto \
  --chunked-prefill-size 32768 \
  --dist-init-addr "<P_node0_ip>:<P_DIST_PORT>" \
  --speculative-algorithm DSPARK \
  --speculative-dspark-block-size 5 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --dp 1 \
  --attn-cp-size 8 \
  --enable-decoder-swa-bounded-replay \
  --enable-cp-cache-layer-split \
  --moe-a2a-backend megamoe \
  --max-prefill-tokens 32768 \
  --speculative-moe-a2a-backend megamoe \
  --disaggregation-ib-device mlx5_3 \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --cuda-graph-backend-prefill disabled \
  --disable-radix-cache \
  --init-expert-location "<path_to_eplb>" \
  --ep-num-redundant-experts 32 \
  --ep-dispatch-algorithm lp
```

#### Decode

```bash
export NCCL_SOCKET_IFNAME=ens14f0
export GLOO_SOCKET_IFNAME=ens14f0
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_USE_AITER_AG=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_USE_LIGHTOP_PAGED_MQA_LOGITS_FP4=1
export SGLANG_USE_LIGHTOP_DSV41_PAGED_INDEXER=1
export NCCL_SIMPLE_CHANNELS=32
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_HCU_FUSED_MHC_BOUNDARY=1
export SGLANG_HCU_ROCBLAS_NN=1
export SGLANG_LIGHTOP_DEQUANTIZE_K_CACHE_PAGED=1
export NCCL_IB_HCA=mlx5_3
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_3
export MC_ALLOWED_IBV_DEVICES=mlx5_3
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_HCU_MEGA_MOE_RUNTIME=deep_gemm
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=256
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export SGLANG_OPT_DSV41_SMALL_OP_FUSION=1

sglang serve \
  --model-path hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 \
  --tp-size 8 \
  --host 0.0.0.0 \
  --port "<D_PORT>" \
  --trust-remote-code \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --skip-server-warmup \
  --mem-fraction-static 0.85 \
  --max-running-requests 256 \
  --cuda-graph-max-bs-decode 32 \
  --reasoning-parser auto \
  --tool-call-parser auto \
  --chunked-prefill-size 32768 \
  --dist-init-addr "<D_node0_ip>:<D_DIST_PORT>" \
  --speculative-algorithm DSPARK \
  --speculative-dspark-block-size 5 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-attention-local-control-broadcast \
  --enable-dp-lm-head \
  --ep 8 \
  --moe-a2a-backend megamoe \
  --speculative-moe-a2a-backend megamoe \
  --disaggregation-ib-device mlx5_3 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --cuda-graph-backend-prefill disabled \
  --disable-radix-cache \
  --init-expert-location "<path_to_eplb>" \
  --ep-num-redundant-experts 32 \
  --ep-dispatch-algorithm static
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" 8998 \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>"
```

## API 调用

### IFB

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```

### PD 分离

```bash
curl "http://<router_ip>:<ROUTER_PORT>/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```
