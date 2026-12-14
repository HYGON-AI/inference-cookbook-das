# GLM-5.3

GLM-5.3 是智谱（Z.ai）推出的开放权重大语言模型，属于 GLM-5 系列，重点强化了编程、复杂推理和智能体任务能力。它采用 MoE（混合专家）架构，并与 GLM-5.2 使用相同基础模型，主要通过后训练提升效果，适合代码生成、调试、长流程任务规划和工具调用等场景。

## 模型列表

| 模型权重 | 量化方式 | SGLang 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | -------- | -------- |
| [hygon/GLM-5.3-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | scaleX40-3G | 144G | 8 | IFB | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-scalex40-3g-8x-sglang-0518) |
|                                                                                                 | FP8 W8A8 | [0.5.18](../docker_images.md) | scaleX40-3G | 144G | 24 | 1P1D | [**`>_`**](#glm-53-channel-fp8-w8a8-pd-scalex40-3g-24x-sglang-0518) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB(TP8) | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-bw1100-8x-sglang-0518-tp8) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB(DP8EP8) | [**`>_`**](#glm-53-channel-fp8-w8a8-ifb-bw1100-8x-sglang-0518-dp8ep8) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | IFB | [**`>_`**](#glm-53-channel-int8-w8a8-ifb-bw1100-8x-sglang-0518) |
| [hygon/GLM-5.3-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT4-w4a8) | INT4 W4A8 | 0.5.22 | scaleX40-3G | 144G | 24 | 1P1D | [**`>_`**](#glm-53-channel-int4-w4a8-pd-scalex40-3g-24x-sglang-0522) |
|  | INT4 W4A8 | 0.5.22 | BW1100 | 144G | 24 | 1P2D | [**`>_`**](#glm-53-channel-int4-w4a8-pd-bw1100-24x-sglang-0522) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | scaleX40-3G | 144G | 24 | 1P1D | [**`>_`**](#glm-53-channel-int4-w4a8-pd-scalex40-3g-24x-sglang-0518) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 24 | 1P2D | [**`>_`**](#glm-53-channel-int4-w4a8-pd-bw1100-24x-sglang-0518) |

## 启动命令

### GLM-5.3-Channel-FP8-w8a8 IFB scaleX40-3G 8x SGLang 0.5.18

#### node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
export SGLANG_DSA_FUSE_TOPK=1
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
  --prefill "http://<p_node0_ip>:30000" "<bootstrap_port>" \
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
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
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
export AMDGCN_USE_BUFFER_OPS=0
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_USE_AITER_AR=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_OPT_USE_TOPK_V2=0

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
  --served-model-name GLM-5.3-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --pp-size 1 \
  --dp-size 8 \
  --ep-size 8 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 10000 \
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
  --served-model-name GLM-5.3-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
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

### GLM-5.3-Channel-INT4-w4a8 PD scaleX40-3G 24x SGLang 0.5.22

> 基于官方 SGLang `0.5.22` 与 `HYGON-AI/adapter-das`、`HYGON-AI/sglang-plugin-das`（`release/sglang_v0.5.22` 分支）+ LightOp 纯净路径部署。以下示例为 `2×4` 卡 `1P8` Prefill + `4×4` 卡 `1D16` Decode（共 24 卡 `1P1D`）；如需 `3P1D`（40 卡），可复制 `P node 0/1` 并行部署 3 组 Prefill，并在 Router 中追加 `--prefill` 参数。
> 内置 YAML `glm53-w4a8-supernode-{prefill,decode}.yaml` 已封装全部纯 LightOp、`MEGAMOE_DCU_PEER_MEMORY=fabric`、`ROCSHMEM_IPC_MNVL=1`、`DEEPEP_ENABLE_LL_LAYERED_OPT=0` 与 `LIGHTOP_GFX938_DECODE_OPT=1` 开关；BLAS 调优路径如与本机不一致请替换为实际目录或移除对应 `HIPBLASLT_*`/`ROCBLAS_*` 变量。

#### P node 0

```bash
export HCU_CONFIG=builtin:glm53-w4a8-supernode-prefill.yaml
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=1
export NCCL_IB_HCA="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<p_node0_ip>"

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization compressed-tensors \
  --trust-remote-code \
  --host "<p_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --enable-dsa-cache-layer-split \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --page-size 64 \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.80 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 128 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --tokenizer-worker-num 8 \
  --disable-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --moe-a2a-backend megamoe \
  --deepep-mode auto \
  --disaggregation-ib-device "<ib_device>"
```

#### P node 1

```bash
export HCU_CONFIG=builtin:glm53-w4a8-supernode-prefill.yaml
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=1
export NCCL_IB_HCA="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<p_node1_ip>"

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization compressed-tensors \
  --trust-remote-code \
  --host "<p_node1_ip>" \
  --port 30000 \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 1 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --enable-dsa-cache-layer-split \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --page-size 64 \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.80 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 128 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --tokenizer-worker-num 8 \
  --disable-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --moe-a2a-backend megamoe \
  --deepep-mode auto \
  --disaggregation-ib-device "<ib_device>"
```

#### D node 0

```bash
export HCU_CONFIG=builtin:glm53-w4a8-supernode-decode.yaml
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=0
export NCCL_IB_HCA="<ib_device>"
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<d_node0_ip>"
export HIPBLASLT_TENSILE_LIBPATH=/opt/glm53/blas/lib/hipblaslt/library_gfx938
export HIPBLASLT_TUNING_OVERRIDE_FILE=/opt/glm53/tuning/accepted.config
export ROCBLAS_TENSILE_LIBPATH=/opt/glm53/tuning/rocblas/library_gpu6

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization compressed-tensors \
  --trust-remote-code \
  --host "<d_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 0 \
  --tp-size 16 \
  --moe-dense-tp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --enable-dp-lm-head \
  --deepep-mode low_latency \
  --page-size 64 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.88 \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs-decode 22 \
  --max-running-requests 352 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --speculative-draft-lm-head-vp-size 4 \
  --tokenizer-worker-num 8 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --load-balance-method round_robin
```

#### D node 1

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node1_ip>`，`--node-rank` 改为 `1`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### D node 2

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node2_ip>`，`--node-rank` 改为 `2`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### D node 3

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node3_ip>`，`--node-rank` 改为 `3`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<p_node0_ip>:30000" "<bootstrap_port>" \
  --decode "http://<d_node0_ip>:30000" \
  --prefill-policy round_robin \
  --decode-policy round_robin \
  --port 30001
```

### GLM-5.3-Channel-INT4-w4a8 PD BW1100 24x SGLang 0.5.22

> 适用于标准 8 卡 144G（`gfx938`）RDMA 服务器：`1` 台 8 卡 Prefill（`1P8`）+ `2` 台 8 卡 Decode（`1D16`）。内置 YAML `glm53-w4a8-8gpu-{prefill,decode}.yaml` 在 Prefill 侧固定单机 MegaMoE `MEGAMOE_DCU_PEER_MEMORY=ipc`（不走 `fabric`），在 Decode 侧固定 `ROCSHMEM_IPC_MNVL=0`、`ROCSHMEM_BACKEND=gda`、`DEEPEP_ENABLE_LL_LAYERED_OPT=1` 与 `LIGHTOP_GFX938_DECODE_OPT=1`。
> 若使用 SHCA 网卡请额外导出 `export ROCSHMEM_GDA_PROVIDER=shca`；Mellanox 网卡保持默认即可。若只使用 `1` 台 8 卡机跑 Decode（`1P1D` 共 16 卡），将 D 节点改为 `--nnodes 1 --node-rank 0 --tp-size 8 --dp-size 8 --ep-size 8 --speculative-draft-lm-head-vp-size 8`。

#### P node 0

```bash
export HCU_CONFIG=builtin:glm53-w4a8-8gpu-prefill.yaml
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=1
export NCCL_IB_HCA="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<p_node0_ip>"

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization compressed-tensors \
  --trust-remote-code \
  --host "<p_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 1 \
  --node-rank 0 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --enable-dsa-cache-layer-split \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --page-size 64 \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.80 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 128 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --tokenizer-worker-num 8 \
  --disable-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --moe-a2a-backend megamoe \
  --deepep-mode auto \
  --disaggregation-ib-device "<ib_device>"
```

#### D node 0

```bash
export HCU_CONFIG=builtin:glm53-w4a8-8gpu-decode.yaml
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=0
export NCCL_IB_HCA="<ib_device>"
export NCCL_IB_GID_INDEX=0
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ib_device>"
export ROCSHMEM_IB_GID_INDEX=0
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<d_node0_ip>"
export HIPBLASLT_TENSILE_LIBPATH=/opt/glm53/blas/lib/hipblaslt/library_gfx938
export HIPBLASLT_TUNING_OVERRIDE_FILE=/opt/glm53/tuning/accepted.config
export ROCBLAS_TENSILE_LIBPATH=/opt/glm53/tuning/rocblas/library_gpu6

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization compressed-tensors \
  --trust-remote-code \
  --host "<d_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 16 \
  --moe-dense-tp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --enable-dp-lm-head \
  --deepep-mode low_latency \
  --page-size 64 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.88 \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs-decode 22 \
  --max-running-requests 352 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --speculative-draft-lm-head-vp-size 8 \
  --tokenizer-worker-num 8 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --load-balance-method round_robin
```

#### D node 1

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node1_ip>`，`--node-rank` 改为 `1`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<p_node0_ip>:30000" "<bootstrap_port>" \
  --decode "http://<d_node0_ip>:30000" \
  --prefill-policy round_robin \
  --decode-policy round_robin \
  --port 30001
```

### GLM-5.3-Channel-INT4-w4a8 PD scaleX40-3G 24x SGLang 0.5.18

> 适用于 SGLang `0.5.18` W4A8 实测镜像（`sglang-glm53w4a8-20261210`）。若容器将宿主机驱动库挂载到 `/opt/hyhal`，启动前请额外导出 `LD_LIBRARY_PATH="/opt/hyhal/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"` 与 `LD_PRELOAD=/opt/hyhal/lib/libhsa-runtime64.so.1`。

#### P node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_HCA="<ib_device>"
export NCCL_IB_DISABLE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_TE_FILTERS="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<p_node0_ip>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=0
export W8A8_SUPPORT_METHODS=3
export SGLANG_GLM_OPT_PREFILL=1
export SGLANG_DSA_HCU_REUSE_SORTED_TOPK=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=8
export LIGHTOP_MQA_LOGITS_BETA=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGG_CP0_ONLY_AUX=1
export SGLANG_PREFILL_SKIP_INTERMEDIATE_LM_HEAD=1
export SGLANG_GLM_DRAFT_PREFILL_TAIL_ROWS=1
export SGLANG_PREFILL_MIN_SPLIT_TOKENS=2048
export MEGAMOE_DCU_PEER_MEMORY=fabric
export SGLANG_HCU_MEGA_MOE_RUNTIME=megamoe
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=32768
export SGLANG_HCU_W4A8_SHARED_OVERLAP=1
export MEGAMOE_W4A8_LDS_SWIZZLE=1
export MEGAMOE_W4A8_LOCAL_SCATTER=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_FORCE_FINE_GRAIN_PCIE=1
export GPU_MAX_HW_QUEUES=5

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization slimquant_w4a8_marlin \
  --trust-remote-code \
  --host "<p_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --enable-dsa-cache-layer-split \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --page-size 64 \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.80 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 128 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --tokenizer-worker-num 8 \
  --disable-cuda-graph \
  --disable-piecewise-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --moe-a2a-backend megamoe \
  --deepep-mode auto \
  --disaggregation-ib-device "<ib_device>"
```

#### P node 1

说明：同 P node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<p_node1_ip>`，`--node-rank` 改为 `1`（`--dist-init-addr` 保持 `<p_node0_ip>:5000`）。

#### D node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=0
export NCCL_IB_HCA="<ib_device>"
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ib_device>"
export ROCSHMEM_IPC_MNVL=1
export ROCSHMEM_IPC_MNVL_NPES=32
export DEEPEP_ENABLE_LL_LAYERED_OPT=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_TE_FILTERS="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<d_node0_ip>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export HIPBLASLT_TENSILE_LIBPATH=/opt/glm53/blas/lib/hipblaslt/library_gfx938
export HIPBLASLT_TUNING_OVERRIDE_FILE=/opt/glm53/tuning/accepted.config
export ROCBLAS_TENSILE_LIBPATH=/opt/glm53/tuning/rocblas/library_gpu6
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=0
export SGLANG_USE_W4A8_MASKED_HIPC=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export LIGHTOP_GFX938_DECODE_OPT=1
export SGLANG_GLM_OPT_DECODE=1
export SGLANG_GLM_HCU_GEMM=1
export SGLANG_HCU_ROPE_MAX_THREADS=2048
export SGLANG_HCU_DRAFT_CONCAT=1
export SGLANG_HCU_DRAFT_VP_AITER_GATHER=1
export SGLANG_HCU_FUSED_SILU_QUANT=1
export SGLANG_HCU_FUSED_INT8_NORM_QUANT=1
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_BUFFER_EXTRA_SIZE=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<d_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 0 \
  --tp-size 16 \
  --moe-dense-tp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --enable-dp-lm-head \
  --deepep-mode low_latency \
  --page-size 64 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --quantization slimquant_w4a8_marlin \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.88 \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 22 \
  --max-running-requests 352 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --speculative-draft-lm-head-vp-size 4 \
  --tokenizer-worker-num 8 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --load-balance-method round_robin
```

#### D node 1

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node1_ip>`，`--node-rank` 改为 `1`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### D node 2

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node2_ip>`，`--node-rank` 改为 `2`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### D node 3

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node3_ip>`，`--node-rank` 改为 `3`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<p_node0_ip>:30000" "<bootstrap_port>" \
  --decode "http://<d_node0_ip>:30000" \
  --prefill-policy round_robin \
  --decode-policy round_robin \
  --port 30001
```

### GLM-5.3-Channel-INT4-w4a8 PD BW1100 24x SGLang 0.5.18

> 适用于标准 8 卡 144G（`gfx938`）RDMA 服务器与 `sglang-glm53w4a8-20261210` 镜像：`1` 台 8 卡 Prefill（单机 MegaMoE 必须设置 `MEGAMOE_DCU_PEER_MEMORY=ipc`）+ `2` 台 8 卡 Decode（必须保持 `ROCSHMEM_IPC_MNVL=0`、`ROCSHMEM_BACKEND=gda`，并开启 `DEEPEP_ENABLE_LL_LAYERED_OPT=1` 与 `LIGHTOP_GFX938_DECODE_OPT=1`）。若改为单机 8 卡 Decode（`1P1D` 16 卡），将 D 节点改为 `--nnodes 1 --node-rank 0 --tp-size 8 --dp-size 8 --ep-size 8 --speculative-draft-lm-head-vp-size 8`。

#### P node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_HCA="<ib_device>"
export NCCL_IB_DISABLE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_TE_FILTERS="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<p_node0_ip>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=0
export W8A8_SUPPORT_METHODS=3
export SGLANG_GLM_OPT_PREFILL=1
export SGLANG_DSA_HCU_REUSE_SORTED_TOPK=1
export SGLANG_NSA_MQA_LOGITS_MEMORY_BUDGET_GB=8
export LIGHTOP_MQA_LOGITS_BETA=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGG_CP0_ONLY_AUX=1
export SGLANG_PREFILL_SKIP_INTERMEDIATE_LM_HEAD=1
export SGLANG_GLM_DRAFT_PREFILL_TAIL_ROWS=1
export SGLANG_PREFILL_MIN_SPLIT_TOKENS=2048
export MEGAMOE_DCU_PEER_MEMORY=ipc
export SGLANG_HCU_MEGA_MOE_RUNTIME=megamoe
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=32768
export SGLANG_HCU_W4A8_SHARED_OVERLAP=1
export MEGAMOE_W4A8_LDS_SWIZZLE=1
export MEGAMOE_W4A8_LOCAL_SCATTER=1
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HSA_FORCE_FINE_GRAIN_PCIE=1
export GPU_MAX_HW_QUEUES=5

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --quantization slimquant_w4a8_marlin \
  --trust-remote-code \
  --host "<p_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<p_node0_ip>:5000" \
  --nnodes 1 \
  --node-rank 0 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --moe-dense-tp-size 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --enable-dsa-cache-layer-split \
  --dsa-prefill-backend flashmla_sparse \
  --dsa-decode-backend flashmla_kv \
  --page-size 64 \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.80 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 128 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --tokenizer-worker-num 8 \
  --disable-cuda-graph \
  --disable-piecewise-cuda-graph \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<bootstrap_port>" \
  --moe-a2a-backend megamoe \
  --deepep-mode auto \
  --disaggregation-ib-device "<ib_device>"
```

#### D node 0

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_SOCKET_IFNAME="<network_interface>"
export GLOO_SOCKET_IFNAME="<network_interface>"
export NCCL_IB_DISABLE=0
export NCCL_IB_HCA="<ib_device>"
export NCCL_IB_GID_INDEX=0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export ROCSHMEM_IPC_MNVL=0
export ROCSHMEM_BACKEND=gda
export ROCSHMEM_ALLOWED_IBV_DEVICES="<ib_device>"
export ROCSHMEM_IB_GID_INDEX=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_TE_FILTERS="<ib_device>"
export MC_GID_INDEX=0
export SGLANG_HOST_IP="<d_node0_ip>"
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export HIPBLASLT_TENSILE_LIBPATH=/opt/glm53/blas/lib/hipblaslt/library_gfx938
export HIPBLASLT_TUNING_OVERRIDE_FILE=/opt/glm53/tuning/accepted.config
export ROCBLAS_TENSILE_LIBPATH=/opt/glm53/tuning/rocblas/library_gpu6
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=0
export SGLANG_USE_W4A8_MASKED_HIPC=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export LIGHTOP_GFX938_DECODE_OPT=1
export SGLANG_GLM_OPT_DECODE=1
export SGLANG_GLM_HCU_GEMM=1
export SGLANG_HCU_ROPE_MAX_THREADS=2048
export SGLANG_HCU_DRAFT_CONCAT=1
export SGLANG_HCU_DRAFT_VP_AITER_GATHER=1
export SGLANG_HCU_FUSED_SILU_QUANT=1
export SGLANG_HCU_FUSED_INT8_NORM_QUANT=1
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_BUFFER_EXTRA_SIZE=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=1
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Channel-INT4-w4a8 \
  --served-model-name GLM-5.3-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<d_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<d_node0_ip>:5000" \
  --nnodes 2 \
  --node-rank 0 \
  --tp-size 16 \
  --moe-dense-tp-size 1 \
  --dp-size 16 \
  --ep-size 16 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --enable-dp-lm-head \
  --deepep-mode low_latency \
  --page-size 64 \
  --dsa-prefill-backend flashmla_auto \
  --dsa-decode-backend flashmla_kv \
  --quantization slimquant_w4a8_marlin \
  --dtype bfloat16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --kv-cache-dtype fp8_e4m3 \
  --mem-fraction-static 0.88 \
  --chunked-prefill-size -1 \
  --cuda-graph-max-bs 22 \
  --max-running-requests 352 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --speculative-draft-lm-head-vp-size 8 \
  --tokenizer-worker-num 8 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "<ib_device>" \
  --load-balance-method round_robin
```

#### D node 1

说明：同 D node 0，将 `SGLANG_HOST_IP` 和 `--host` 改为 `<d_node1_ip>`，`--node-rank` 改为 `1`（`--dist-init-addr` 保持 `<d_node0_ip>:5000`）。

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<p_node0_ip>:30000" "<bootstrap_port>" \
  --decode "http://<d_node0_ip>:30000" \
  --prefill-policy round_robin \
  --decode-policy round_robin \
  --port 30001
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

PD 分离模式下，客户端请求发送到 SGLang Router。将 `<router_ip>` 替换为 Router 所在节点的 IP，服务端口为 `30001`；使用 INT4 W4A8 时将请求中的 `model` 替换为 `GLM-5.3-Channel-INT4-w4a8`，使用 INT8 W8A8 IFB 时替换为 `GLM-5.3-Channel-INT8-w8a8`。

```python
from openai import OpenAI

client = OpenAI(base_url="http://<router_ip>:30001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="GLM-5.3-Channel-INT4-w4a8",
    messages=[{"role": "user", "content": "你好"}],
    max_tokens=2048,
)
```

```bash
curl "http://<router_ip>:30001/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "GLM-5.3-Channel-INT4-w4a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```
