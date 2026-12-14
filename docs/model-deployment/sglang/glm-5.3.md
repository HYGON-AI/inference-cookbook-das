# GLM-5.3

GLM-5.3 是智谱（Z.ai）推出的开放权重大语言模型，属于 GLM-5 系列，重点强化了编程、复杂推理和智能体任务能力。它采用 MoE（混合专家）架构，并与 GLM-5.2 使用相同基础模型，主要通过后训练提升效果，适合代码生成、调试、长流程任务规划和工具调用等场景。

## 模型列表

| 模型权重 | 量化方式 | SGLang 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | -------- | -------- |
| [hygon/GLM-5.3-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-FP8-w8a8) | FP8 W8A8 | 0.5.18 | scaleX40-3G | 144G | 8 | IFB | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-scalex40-3g-8x-sglang-0518) |
|                                                                                                 | FP8 W8A8 | 0.5.18 | scaleX40-3G | 144G | 24 | 1P1D | [**`>_`**](#glm-53-channel-fp8-w8a8-pd-scalex40-3g-24x-sglang-0518) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB(TP8) | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-bw1100-8x-sglang-0518-tp8) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB(DP8EP8) | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-bw1100-8x-sglang-0518-dp8ep8) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-53-channel-int8-w8a8-ifb-bw1100-8x-sglang-0518) |
| [hygon/GLM-5.3-Flash-W4A8-INT4](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-W4A8-INT4) | INT4 W4A8 | 0.5.18 | BW1100 | — | 17 | EPD (EP8) | [**`>_`**](#glm-53-flash-w4a8-int4-epd-bw1100-mlx-sglang-0518) |
|   | INT4 W4A8 | 0.5.18 | BW1100 | — | 25 | EPD (EP16) | [**`>_`**](#glm-53-flash-w4a8-int4-epd-bw1100-mlx-sglang-0518) |

## 启动命令

### GLM-5.3-Channel-FP8-w8a8 IFB scaleX40-3G 8x SGLang 0.5.18

#### node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export LIGHTOP_SPARSE_MQA_GROUP6_ROWS_PER_CTA=3
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export NCCL_IB_DISABLE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_BUFFER_EXTRA_SIZE=0
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export GPU_MAX_HW_QUEUES=3
export ROCSHMEM_GDR_DISABLE_XDP=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=4737418240
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --random-seed 536624121 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<ifb_node0_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<ifb_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 8 \
  --dp-size 8 \
  --ep-size 8 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.86 \
  --chunked-prefill-size 32768 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 8 \
  --max-running-requests 8 \
  --speculative-draft-lm-head-vp-size 8
```

#### node 1

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export LIGHTOP_SPARSE_MQA_GROUP6_ROWS_PER_CTA=3
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export NCCL_IB_DISABLE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_BUFFER_EXTRA_SIZE=0
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export GPU_MAX_HW_QUEUES=3
export ROCSHMEM_GDR_DISABLE_XDP=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=4737418240
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --random-seed 536624121 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<ifb_node1_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<ifb_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 1 \
  --tp-size 8 \
  --dp-size 8 \
  --ep-size 8 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.86 \
  --chunked-prefill-size 32768 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 8 \
  --max-running-requests 8 \
  --speculative-draft-lm-head-vp-size 8
```

### GLM-5.3-Channel-FP8-w8a8 PD scaleX40-3G 24x SGLang 0.5.18

#### DeepEP 配置

以下 `ep_config.json` 为参考配置。将其保存为文件，并将 P 节点命令中的 `<deepep_config_path>` 替换为该文件的实际路径。

```json
{
  "normal_dispatch": {
    "num_sms": 48,
    "num_max_nvl_chunked_send_tokens": 6,
    "num_max_nvl_chunked_recv_tokens": 256,
    "num_max_rdma_chunked_send_tokens": 6,
    "num_max_rdma_chunked_recv_tokens": 128
  },
  "normal_combine": {
    "num_sms": 48,
    "num_max_nvl_chunked_send_tokens": 4,
    "num_max_nvl_chunked_recv_tokens": 256,
    "num_max_rdma_chunked_send_tokens": 6,
    "num_max_rdma_chunked_recv_tokens": 128
  }
}
```

#### EPLB 配置参考：[EPLB](../../optimization/static-eplb-sglang.md)

#### P node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<p_node0_ip>" \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --enable-dsa-cache-layer-split \
  --context-length 1048576 \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.9 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 512 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --disable-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --disaggregation-ib-device "<ib_device>" \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --deepep-config "<deepep_config_path>"
```

#### P node 1

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<p_node1_ip>" \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 1 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --enable-dsa-cache-layer-split \
  --context-length 1048576 \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.9 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 512 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --disable-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --disaggregation-ib-device "<ib_device>" \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --deepep-config "<deepep_config_path>"
```

#### D node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export FLASH_MLA_SPARSE_DECODE_DISABLE_SPLITKV=0
export FLASH_MLA_SPARSE_PAGE64_SPECIALIZE=1
export FLASH_MLA_SPARSE_DECODE_NUM_SM_PARTS=32
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export MC_GID_INDEX=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<d_node0_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 0 \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.92 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --speculative-draft-lm-head-vp-size 16 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47
```

#### D node 1

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export FLASH_MLA_SPARSE_DECODE_DISABLE_SPLITKV=0
export FLASH_MLA_SPARSE_PAGE64_SPECIALIZE=1
export FLASH_MLA_SPARSE_DECODE_NUM_SM_PARTS=32
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export MC_GID_INDEX=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<d_node1_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 1 \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.92 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --speculative-draft-lm-head-vp-size 16 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47
```

#### D node 2

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export FLASH_MLA_SPARSE_DECODE_DISABLE_SPLITKV=0
export FLASH_MLA_SPARSE_PAGE64_SPECIALIZE=1
export FLASH_MLA_SPARSE_DECODE_NUM_SM_PARTS=32
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export MC_GID_INDEX=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<d_node2_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 2 \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.92 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --speculative-draft-lm-head-vp-size 16 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47
```

#### D node 3

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES="glibc.rtld.optional_static_tls=0x40000"
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export FLASH_MLA_SPARSE_DECODE_DISABLE_SPLITKV=0
export FLASH_MLA_SPARSE_PAGE64_SPECIALIZE=1
export FLASH_MLA_SPARSE_DECODE_NUM_SM_PARTS=32
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ibv_devices>"
export HSA_ENABLE_COREDUMP=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=2
export MC_GID_INDEX=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --host "<d_node3_ip>" \
  --tokenizer-worker-num 16 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 3 \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --enable-dp-lm-head \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --context-length 1048576 \
  --dtype bfloat16 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.92 \
  --chunked-prefill-size -1 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --speculative-draft-lm-head-vp-size 16 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47
```

#### Router

Router 连接 P node 0、D node 0 的默认服务端口 `30000`，自身监听 `30001`。将 `<p_node0_ip>`、`<d_node0_ip>` 替换为对应节点实际 IP。

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<p_node0_ip>:30000" \
  --decode "http://<d_node0_ip>:30000" \
  --policy round_robin \
  --port 30001
```

### GLM-5.3-Channel-FP8-w8a8 IFB BW1100 8x SGLang 0.5.18 (TP8)

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export SGLANG_USE_AITER_AR=0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_OPT_USE_TOPK_V2=0

sglang serve \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.8 \
  --chunked-prefill-size 8192 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 16 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4
```

### GLM-5.3-Channel-FP8-w8a8 IFB BW1100 8x SGLang 0.5.18 (DP8EP8)

```bash
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_TORCH_PROFILER_DIR=/mnt/profiling
export HSA_ENABLE_COREDUMP=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export AMDGCN_USE_BUFFER_OPS=0
export ROCSHMEM_IB_GID_INDEX=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_HOST_IP=$(hostname -I 2>/dev/null | awk '{print $1}')
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_USE_AITER_AR=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_OPT_USE_TOPK_V2=false

sglang serve \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --moe-a2a-backend deepep \
  --moe-dense-tp-size 1 \
  --enable-dp-lm-head \
  --enable-dp-attention \
  --deepep-mode auto \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --cuda-graph-max-bs 32 \
  --max-running-requests 64 \
  --model-path hygon/GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --pp-size 1 \
  --dp-size 8 \
  --ep-size 8 \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 100000 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.9 \
  --chunked-prefill-size 16384
```

### GLM-5.3-Channel-INT8-w8a8 IFB BW1100 8x SGLang 0.5.18

```bash
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export SGLANG_USE_AITER_AR=0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_OPT_USE_TOPK_V2=0

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --page-size 64 \
  --kv-cache-dtype fp8_e4m3 \
  --chunked-prefill-size 16384 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 32 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --quantization slimquant_marlin \
  --mem-fraction-static 0.9
```

### GLM-5.3-Flash-W4A8-INT4 EPD BW1100 mlx SGLang 0.5.18

在 Encoder、Prefill 和 Decode 的启动环境中设置 `SGLANG_USE_MODELSCOPE=1`。

Encoder、Prefill 分别使用 1 卡和 8 卡的 INT8 权重。Decode 使用 INT4 权重，可选单节点 8 卡或双节点 16 卡。Router 在 Prefill 节点启动。

EP8 使用 3 个节点，EP16 使用 4 个节点。

#### 部署准备

- 测试使用 SGLang 镜像标签 `0.5.18-ubuntu22.04-dtk26041-py3.10-20261210-1421-glm`。
- 将 [INT8 权重](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-W8A8-INT8) 和 INT4 权重分别挂载至 `/models/GLM-5.3-Flash-W8A8-INT8`、`/models/GLM-5.3-Flash-W4A8-INT4`。
- 按实际环境替换命令中的 IP、端口和网口。原配置为 Encoder 18080、Prefill 和 Decode 8080、Router 31025、分布式通信 20000 和 Bootstrap 8998。连接同一个服务的命令要使用同一地址和端口。按节点确认 GPU、IB 网卡与 NUMA 映射。
- 将 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 放在 Prefill 容器可读的位置，将 `<CONFIG_DIR>` 改为该文件所在目录。

Decode 使用镜像内 `/opt/dtk/tuning/int4` 下的调优文件。

#### Encoder

先启动 Encoder。

```bash
set -eo pipefail
export E_PORT="<E_PORT>"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="${IB_DEVICES}"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="${SOCKET_IFNAME}"
export GLOO_SOCKET_IFNAME="${SOCKET_IFNAME}"
export NCCL_IB_HCA="${IB_DEVICES}"
export ROCSHMEM_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export HIP_VISIBLE_DEVICES="${ENCODER_GPU:-0}"
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
ulimit -s 67108864

export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
export SGLANG_DISABLE_CUDNN_CHECK=1
export W8A8_SUPPORT_METHODS=1
export SGLANG_MM_BUFFER_SIZE_MB=512
export SGLANG_VLM_CACHE_SIZE_MB=10240
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENCODER_IMAGE_PROCESSOR_USE_GPU=1
export SGLANG_ENCODER_MM_LOAD_WORKERS=8
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export MOONCAKE_PROTOCOL=rdma
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SERVED_MODEL_NAME=glm-vlm-epd
export ENCODER_TP="${ENCODER_TP:-1}"
export ENCODER_MEM_FRACTION="${ENCODER_MEM_FRACTION:-0.60}"
export ENCODER_TRANSFER_BACKEND=mooncake
export EPD_RDMA_DEVICES=${IB_DEVICES}
export NCCL_SOCKET_IFNAME=${SOCKET_IFNAME}
export GLOO_SOCKET_IFNAME=${NCCL_SOCKET_IFNAME}
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp-size "${ENCODER_TP}" \
  --served-model-name "${SERVED_MODEL_NAME}" \
  --host 0.0.0.0 \
  --port "${E_PORT}" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend "${ENCODER_TRANSFER_BACKEND}" \
  --disaggregation-ib-device "${EPD_RDMA_DEVICES}" \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static "${ENCODER_MEM_FRACTION}" \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

Encoder 就绪后启动 Prefill。

```bash
set -eo pipefail
export E_HOST="<E_node0_ip>"
export P_HOST="<P_node0_ip>"
export E_PORT="<E_PORT>"
export P_PORT="<P_PORT>"
export BOOTSTRAP_PORT="<BOOTSTRAP_PORT>"
export EP_CONFIG="<CONFIG_DIR>/ep_config.json"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="${IB_DEVICES}"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="${SOCKET_IFNAME}"
export GLOO_SOCKET_IFNAME="${SOCKET_IFNAME}"
export NCCL_IB_HCA="${IB_DEVICES}"
export ROCSHMEM_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
ENCODER_ARGS=(--language-only --encoder-urls "http://${E_HOST}:${E_PORT}" --encoder-transfer-backend mooncake)
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
unset NCCL_MIN_NCHANNELS
unset NCCL_MAX_NCHANNELS
export NCCL_SIMPLE_CHANNELS=32
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=${IB_DEVICES}
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_REUSE_W8A8_INT8_EP_MOE_WORKSPACE=0
export SGLANG_DSA_HCU_MQA_LOGITS_WORKSPACE_GB=1
export SGLANG_ENABLE_LOGITS_PROCESSER_CHUNK=1
export SGLANG_LOGITS_PROCESSER_CHUNK_SIZE=1024
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export SGLANG_DSA_KPOOL_AITER_TOPK=1
export SGLANG_KERNEL_KPOOL_TOPK_SORT_WRITEBACK=1
export SGLANG_USE_HICACHE_OPTIMIZATION_KERNEL=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_SCHEDULER_MAX_RECV_PER_POLL=8
export SGLANG_UVICORN_WORKER_STARTUP_TIMEOUT=1800
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=600
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  "${ENCODER_ARGS[@]}" \
  --host "${P_HOST}" \
  --port "${P_PORT}" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "${BOOTSTRAP_PORT}" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "${IB_DEVICES}" \
  --mem-fraction-static "${P_MEM_FRACTION:-0.85}" \
  --mamba-full-memory-ratio 0.9 \
  --max-running-requests 16 \
  --max-mamba-cache-size 96 \
  --mamba-radix-cache-strategy extra_buffer \
  --page-size 64 \
  --cuda-graph-backend-decode disabled \
  --enable-single-batch-overlap \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --attention-backend dsa \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --kv-cache-dtype fp8_e4m3 \
  --quantization w8a8_int8 \
  --enable-dsa-cache-layer-split \
  --mla-kv-prefetch-ring-size 1 \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-hierarchical-cache \
  --hicache-size 25 \
  --hicache-write-policy write_through \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --grammar-backend xgrammar \
  --glm-adaptive-max-tokens \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=8 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --deepep-config "${EP_CONFIG}"
```

#### Decode EP8

仅在单节点 Decode 方案使用。

```bash
set -eo pipefail
export E_HOST="<E_node0_ip>"
export D0_HOST="<D_node0_ip>"
export E_PORT="<E_PORT>"
export D_PORT="<D_PORT>"
export DIST_PORT="<DIST_PORT>"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="${IB_DEVICES}"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="${SOCKET_IFNAME}"
export GLOO_SOCKET_IFNAME="${SOCKET_IFNAME}"
export NCCL_IB_HCA="${IB_DEVICES}"
export ROCSHMEM_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
ENCODER_ARGS=(--language-only --encoder-urls "http://${E_HOST}:${E_PORT}" --encoder-transfer-backend mooncake)
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export W8A8_SUPPORT_METHODS=3
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
unset PRINT_MOE_ARGS
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
unset ROCSHMEM_DISABLE_HDP_FLUSH
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=96
export ROCSHMEM_HEAP_SIZE=1073741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=96
export ROCSHMEM_ALLOWED_IBV_DEVICES=${IB_DEVICES}
export ROCSHMEM_IB_GID_INDEX=0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_REUSE_W8A8_INT8_EP_MOE_WORKSPACE=65536
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0

export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/int4/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/int4/hipblaslt.config"

sglang serve \
  --nnodes 1 \
  --node-rank 0 \
  --dist-init-addr "${D0_HOST}:${DIST_PORT}" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  "${ENCODER_ARGS[@]}" \
  --random-seed 648620208 \
  --host "${D0_HOST}" \
  --port "${D_PORT}" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 \
  --mem-fraction-static 0.80 \
  --context-length 1048576 \
  --page-size 64 \
  --dtype bfloat16 \
  --max-mamba-cache-size 320 \
  --mamba-scheduler-strategy no_buffer \
  --tp-size 8 \
  --dp-size 8 \
  --ep-size 8 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --linear-attn-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --quantization slimquant_w4a8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "${IB_DEVICES}" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --grammar-backend xgrammar \
  --glm-adaptive-max-tokens \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-kda-replayssm-spec
```

#### Decode EP16 rank 0

仅在双节点 Decode 方案使用，与 rank 1 配套。

```bash
set -eo pipefail
export E_HOST="<E_node0_ip>"
export D0_HOST="<D_node0_ip>"
export E_PORT="<E_PORT>"
export D_PORT="<D_PORT>"
export DIST_PORT="<DIST_PORT>"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="${IB_DEVICES}"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="${SOCKET_IFNAME}"
export GLOO_SOCKET_IFNAME="${SOCKET_IFNAME}"
export NCCL_IB_HCA="${IB_DEVICES}"
export ROCSHMEM_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
ENCODER_ARGS=(--language-only --encoder-urls "http://${E_HOST}:${E_PORT}" --encoder-transfer-backend mooncake)
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export W8A8_SUPPORT_METHODS=3
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
unset PRINT_MOE_ARGS
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
unset ROCSHMEM_DISABLE_HDP_FLUSH
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=96
export ROCSHMEM_HEAP_SIZE=1073741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=96
export ROCSHMEM_ALLOWED_IBV_DEVICES=${IB_DEVICES}
export ROCSHMEM_IB_GID_INDEX=0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_REUSE_W8A8_INT8_EP_MOE_WORKSPACE=65536
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0

export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/int4/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/int4/hipblaslt.config"

sglang serve \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr "${D0_HOST}:${DIST_PORT}" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  "${ENCODER_ARGS[@]}" \
  --random-seed 648620208 \
  --host "${D0_HOST}" \
  --port "${D_PORT}" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 \
  --mem-fraction-static 0.80 \
  --context-length 1048576 \
  --page-size 64 \
  --dtype bfloat16 \
  --max-mamba-cache-size 320 \
  --mamba-scheduler-strategy no_buffer \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --linear-attn-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --quantization slimquant_w4a8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "${IB_DEVICES}" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --grammar-backend xgrammar \
  --glm-adaptive-max-tokens \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-kda-replayssm-spec
```

#### Decode EP16 rank 1

仅在双节点 Decode 方案使用，与 rank 0 配套。

```bash
set -eo pipefail
export E_HOST="<E_node0_ip>"
export D0_HOST="<D_node0_ip>"
export D1_HOST="<D_node1_ip>"
export E_PORT="<E_PORT>"
export D_PORT="<D_PORT>"
export DIST_PORT="<DIST_PORT>"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="${IB_DEVICES}"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="${SOCKET_IFNAME}"
export GLOO_SOCKET_IFNAME="${SOCKET_IFNAME}"
export NCCL_IB_HCA="${IB_DEVICES}"
export ROCSHMEM_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="${IB_DEVICES}"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
ENCODER_ARGS=(--language-only --encoder-urls "http://${E_HOST}:${E_PORT}" --encoder-transfer-backend mooncake)
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export NCCL_MIN_NCHANNELS=16
export NCCL_MAX_NCHANNELS=16
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export W8A8_SUPPORT_METHODS=3
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_GRAPH_USE_CMD_CACHE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
unset PRINT_MOE_ARGS
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
unset ROCSHMEM_DISABLE_HDP_FLUSH
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=96
export ROCSHMEM_HEAP_SIZE=1073741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=96
export ROCSHMEM_ALLOWED_IBV_DEVICES=${IB_DEVICES}
export ROCSHMEM_IB_GID_INDEX=0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_REUSE_W8A8_INT8_EP_MOE_WORKSPACE=65536
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0

export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/int4/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/int4/hipblaslt.config"

sglang serve \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr "${D0_HOST}:${DIST_PORT}" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  "${ENCODER_ARGS[@]}" \
  --random-seed 648620208 \
  --host "${D1_HOST}" \
  --port "${D_PORT}" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 \
  --mem-fraction-static 0.80 \
  --context-length 1048576 \
  --page-size 64 \
  --dtype bfloat16 \
  --max-mamba-cache-size 320 \
  --mamba-scheduler-strategy no_buffer \
  --tp-size 16 \
  --dp-size 16 \
  --ep-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --linear-attn-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --quantization slimquant_w4a8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "${IB_DEVICES}" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --grammar-backend xgrammar \
  --glm-adaptive-max-tokens \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-kda-replayssm-spec
```

#### Router

Prefill 和所选的 Decode 就绪后启动 Router。

```bash
set -euo pipefail
export P_HOST="<P_node0_ip>"
export D0_HOST="<D_node0_ip>"
export P_PORT="<P_PORT>"
export D_PORT="<D_PORT>"
export BOOTSTRAP_PORT="<BOOTSTRAP_PORT>"
export ROUTER_HOST=0.0.0.0
export ROUTER_PORT="<ROUTER_PORT>"
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://${P_HOST}:${P_PORT}" "${BOOTSTRAP_PORT}" \
  --decode "http://${D0_HOST}:${D_PORT}" \
  --host "${ROUTER_HOST}" \
  --port "${ROUTER_PORT}" \
  --request-timeout-secs 64000 \
  --policy round_robin \
  --pool-idle-timeout-secs 4
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://<ifb_node0_ip>:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="GLM-5.3-Channel-FP8-w8a8",
    messages=[{"role": "user", "content": "你好"}],
    max_tokens=2048,
)
```

```bash
curl "http://<ifb_node0_ip>:30000/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "GLM-5.3-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```

### PD 分离

PD 分离模式下，客户端请求发送到 SGLang Router。将 `<router_ip>` 替换为 Router 所在节点的 IP，服务端口为 `30001`。

```python
from openai import OpenAI

client = OpenAI(base_url="http://<router_ip>:30001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="GLM-5.3-Channel-FP8-w8a8",
    messages=[{"role": "user", "content": "你好"}],
    max_tokens=2048,
)
```

```bash
curl "http://<router_ip>:30001/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "GLM-5.3-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```
