# GLM-5.3

GLM-5.3 是智谱（Z.ai）推出的开放权重大语言模型，属于 GLM-5 系列，重点强化了编程、复杂推理和智能体任务能力。它采用 MoE（混合专家）架构，并与 GLM-5.2 使用相同基础模型，主要通过后训练提升效果，适合代码生成、调试、长流程任务规划和工具调用等场景。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/GLM-5.3-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-FP8-w8a8) | FP8 W8A8 | 0.5.18 | scaleX40-3G | 144G | 8 | DP8EP8 | shca | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-sglang-0518-scalex40-3g-144g-8x-dp8ep8-shca) |
|                                                                                                 | FP8 W8A8 | 0.5.18 | scaleX40-3G | 144G | 24 | CP8EP8+DP16EP16 | shca | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-sglang-0518-scalex40-3g-144g-24x-cp8ep8dp16ep16-shca) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#glm-53-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
| [hygon/GLM-5.3-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-53-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-8x-tp8-mlx) |
| [hygon/GLM-5.3-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | YH32 | 144G | 25 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0518-yh32-144g-25x-cp8ep8dp16ep16-mlx) |
| [hygon/GLM-5.3-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-96g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 96G | 25 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-96g-25x-cp8ep8dp16ep16-mlx) |
| [hygon/GLM-5.3-Flash-W8A8-INT8](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-W8A8-INT8) | INT8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 96G | 25 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1100-96g-25x-cp8ep8dp16ep16-mlx) |
|  | INT8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1000 | 64G | 25 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1000-64g-25x-cp8ep8dp16ep16-mlx) |
|  | INT8 W8A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1000 | 64G | 25 | CP8EP8+DP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1000-64g-25x-cp8ep8dp16ep16-shcasf_b075) |
| [hygon/GLM-5.3-Flash-W4A8-INT4](https://www.modelscope.cn/models/hygon/GLM-5.3-Flash-W4A8-INT4) | INT4 W4A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 96G | 17 | CP8EP8+DP8EP8 | mlx | [**`>_`**](#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1100-96g-17x-cp8ep8dp8ep8-mlx) |
|  | INT4 W4A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1100 | 96G | 25 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1100-96g-25x-cp8ep8dp16ep16-mlx) |
|  | INT4 W4A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1000 | 64G | 17 | CP8EP8+DP8EP8 | shca(sf_b075) | [**`>_`**](#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1000-64g-17x-cp8ep8dp8ep8-shcasf_b075) |
|  | INT4 W4A8 | [0.5.18](../sglang_custom_docker_images.md) | BW1000 | 64G | 25 | CP8EP8+DP16EP16 | shca(sf_b075) | [**`>_`**](#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1000-64g-25x-cp8ep8dp16ep16-shcasf_b075) |

## 启动命令

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 scaleX40-3G 144G 8x DP8EP8 shca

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

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 scaleX40-3G 144G 24x CP8EP8+DP16EP16 shca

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

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 8x TP8 mlx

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

### GLM-5.3-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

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

### GLM-5.3-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 8x TP8 mlx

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

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 YH32 144G 25x CP8EP8+DP16EP16 mlx

Encoder、Prefill 和 Router 同节点，Encoder 使用 8 号卡，Prefill 使用 0–7 号卡。Decode 在另一节点使用 0–15 号卡。

按节点调整 `roce01`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
set -eo pipefail
export SOCKET_IFNAME=roce01
export NCCL_SOCKET_IFNAME=roce01
export GLOO_SOCKET_IFNAME=roce01
export IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export NCCL_IB_GID_INDEX=3
export MC_GID_INDEX=3
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export HIP_VISIBLE_DEVICES=8
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_MAX_CONCURRENT_VIDEO=4
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export MOONCAKE_PROTOCOL=rdma
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export SGLANG_MC_RDMA_POOL_MAX_BUFFERS=16
export MC_TCP_ENABLE_CONNECTION_POOL=true
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export GLM_ENABLE_ENCODER_SESSION_ID_HEADER=1
unset ROCSHMEM_TOPO_FILE_FORCE
export GPU_MAX_HW_QUEUES=3
sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tp 1 \
  --served-model-name glm-vlm-epd \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15" \
  --dtype bfloat16 \
  --enable-metrics \
  --log-requests \
  --log-requests-level 1 \
  --enable-request-time-stats-logging \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.60 \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache
```

#### Prefill

```bash
# 在P端容器内，每次启动Prefill前清缓存。
sync
echo 3 > /proc/sys/vm/drop_caches
```

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export SOCKET_IFNAME=roce01
export NCCL_SOCKET_IFNAME=roce01
export GLOO_SOCKET_IFNAME=roce01
export IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export NCCL_IB_GID_INDEX=3
export MC_GID_INDEX=3
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
NUMA_NODES=(0 0 0 0 0 0 0 0)
export NCCL_IB_DISABLE=0
export UCX_NET_DEVICES="mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1,mlx5_10:1,mlx5_11:1,mlx5_12:1,mlx5_13:1,mlx5_14:1,mlx5_15:1"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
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
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_USE_DEEPGEMM_MOE=1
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
export SGLANG_USE_MODELSCOPE=1
export DEEP_EP_NORMAL_MNVL=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_MQA_LOGITS_WORKSPACE_GB=2
export SGLANG_ENABLE_JIT_DEEPGEMM=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export SGLANG_DSA_MQA_SPLIT_BY_SEQ=1
export PREFILL_BATCH_TOKENS=52480
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export PREFILL_MAX_RUNNING_REQUESTS=24
export PREFILL_MAX_MAMBA_CACHE_SIZE=128
export SGLANG_SCHEDULER_MAX_RECV_PER_POLL=32
export SGLANG_ENABLE_DP_ATTENTION_LOCAL_CONTROL_BROADCAST=1
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export SGLANG_MC_RDMA_POOL_MAX_BUFFERS=16
export SGLANG_UVICORN_WORKER_STARTUP_TIMEOUT=1800
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=600
export SGLANG_TIMEOUT_KEEP_ALIVE=120

sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --served-model-name GLM-5.3-Flash-Channel-FP8-w8a8 \
  --host "0.0.0.0" \
  --port "<P_PORT>" \
  --language-only \
  --dist-init-addr "<P_node0_ip>:<P_DIST_PORT>" \
  --nnodes 1 \
  --node-rank 0 \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 52480 \
  --max-prefill-tokens 52480 \
  --encoder-urls "http://<P_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --nccl-port "<PREFILL_NCCL_PORT>" \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disaggregation-mode prefill \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15" \
  --disaggregation-transfer-backend mooncake \
  --mem-fraction-static 0.8 \
  --max-running-requests 24 \
  --max-mamba-cache-size 128 \
  --mamba-scheduler-strategy extra_buffer \
  --page-size 64 \
  --disable-cuda-graph \
  --enable-single-batch-overlap \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --kv-cache-dtype fp8_e4m3 \
  --numa-node 0 0 0 0 0 0 0 0 \
  --enable-hierarchical-cache \
  --hicache-size 64 \
  --hicache-write-policy write_through \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=8 \
  --deepep-config "<CONFIG_DIR>/ep_config.json" \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}'
```

#### Decode

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
set -eo pipefail
export SOCKET_IFNAME=roce01
export NCCL_SOCKET_IFNAME=roce01
export GLOO_SOCKET_IFNAME=roce01
export IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export NCCL_IB_GID_INDEX=3
export MC_GID_INDEX=3
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
NUMA_NODES=(0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1)
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_IPC_MNVL=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export NCCL_IB_DISABLE=0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export ROCSHMEM_GDR_DISABLE_XDP=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export LIGHTOP_SPARSE_MQA_GROUP6_ROWS_PER_CTA=3
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_BUFFER_EXTRA_SIZE=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export HIP_GRAPH_USE_CMD_CACHE=0
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_USE_LIGHTOP_MASK_TOPK=1
export ROCSHMEM_HEAP_SIZE=4737418240
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_TE_FILTERS="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
export ROCBLAS_TENSILE_LIBPATH=/opt/dtk/tuning/scalex40-fp8/library_gpu6
export HIPBLASLT_TUNING_OVERRIDE_FILE=/opt/dtk/tuning/scalex40-fp8/hipblaslt.config
test -d "/opt/dtk/tuning/scalex40-fp8/library_gpu6"
test -s "/opt/dtk/tuning/scalex40-fp8/hipblaslt.config"

sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<P_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --nccl-port "<PREFILL_NCCL_PORT>" \
  --served-model-name GLM-5.3-Flash-Channel-FP8-w8a8 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
  --dist-init-addr "<D_node0_ip>:<D_DIST_PORT>" \
  --nnodes 1 \
  --node-rank 0 \
  --max-running-requests 128 \
  --random-seed 42 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 12 \
  --mem-fraction-static 0.85 \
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
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1
```

#### Router

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
set -euo pipefail
export SOCKET_IFNAME=roce01
export NCCL_SOCKET_IFNAME=roce01
export GLOO_SOCKET_IFNAME=roce01
export IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export NCCL_IB_GID_INDEX=3
export MC_GID_INDEX=3
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9,mlx5_10,mlx5_11,mlx5_12,mlx5_13,mlx5_14,mlx5_15"
export NO_PROXY='*'
export no_proxy='*'
python3 -m sglang_router.launch_router \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
  --prometheus-port "<ROUTER_PROM_PORT>" \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --policy cache_aware \
  --request-timeout-secs 72000 \
  --worker-startup-timeout-secs 3600 \
  --disable-retries \
  --max-payload-size 536870912
```

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 96G 8x TP8 mlx

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=0
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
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
export GPU_MAX_HW_QUEUES=3
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0
export ROCBLAS_TENSILE_LIBPATH=/opt/dtk/tuning/IFB-fp8/library_gpu6
export SGLANG_USE_FP8_W8A8_MOE=1
export LIGHTOP_MQA_LOGITS_BETA=1

sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --random-seed 648620208 \
  --chunked-prefill-size 8192 \
  --max-prefill-tokens 32768 \
  --max-running-requests 32 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --mem-fraction-static 0.80 \
  --context-length 1048576 \
  --page-size 64 \
  --dtype bfloat16 \
  --max-mamba-cache-size 320 \
  --mamba-scheduler-strategy extra_buffer \
  --tp-size 8 \
  --cuda-graph-max-bs-decode 40 \
  --cuda-graph-bs-decode 1 2 3 4 5 6 7 8 12 16 24 32 \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --kv-cache-dtype fp8_e4m3 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 2 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 3 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --grammar-backend xgrammar \
  --glm-adaptive-max-tokens \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=8 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --enable-kda-replayssm-spec
```

### GLM-5.3-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 96G 25x CP8EP8+DP16EP16 mlx

按节点调整 `ens19f0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-fp8-pycache
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_MAX_CONCURRENT_VIDEO=4
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export SGLANG_MC_RDMA_POOL_MAX_BUFFERS=16
export MC_TCP_ENABLE_CONNECTION_POOL=true
export GLM_ENABLE_ENCODER_SESSION_ID_HEADER=1
export HIP_VISIBLE_DEVICES="0"
export GPU_MAX_HW_QUEUES=3
sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --tp-size 1 \
  --served-model-name glm-vlm-epd \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --dtype bfloat16 \
  --enable-metrics \
  --log-requests \
  --log-requests-level 1 \
  --enable-request-time-stats-logging \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.10 \
  --numa-node 0 \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-fp8-pycache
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
export SGLANG_USE_DEEPGEMM_MOE=1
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
export NCCL_IB_GID_INDEX=0
export ROCSHMEM_BOOTSTRAP_SOCKET_IFNAME=ens19f0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_UVICORN_WORKER_STARTUP_TIMEOUT=1800
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=600
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=3000
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=3000
export SGLANG_DISAGGREGATION_TRANSFER_TIMEOUT=3000
export SGLANG_HEALTH_CHECK_TIMEOUT=3001
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export SGLANG_USE_HICACHE_OPTIMIZATION_KERNEL=1
export GLM_ENABLE_ENCODER_SESSION_ID_HEADER=1
export SGLANG_HTTP_WORKER_REUSE_PORT=1
export TOKENIZERS_PARALLELISM=false
export GPU_MAX_HW_QUEUES=4
export OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=1
export HSA_USE_SVM=0
export ROCSHMEM_PRINT_TOPO=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_USE_MODELSCOPE=1
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_ENABLE_JIT_DEEPGEMM=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_SCHEDULER_MAX_RECV_PER_POLL=8
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export SGLANG_MC_RDMA_POOL_MAX_BUFFERS=16
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
sglang serve \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768  \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --nccl-port "<PREFILL_NCCL_PORT>" \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph  \
  --disable-chunked-prefix-cache \
  --disaggregation-mode prefill \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --disaggregation-transfer-backend mooncake  \
  --mem-fraction-static 0.8 \
  --max-running-requests 16 \
  --max-mamba-cache-size 96  \
  --mamba-scheduler-strategy extra_buffer \
  --page-size 64 \
  --disable-cuda-graph \
  --enable-single-batch-overlap \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-nsa-prefill-context-parallel  \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal  \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv  \
  --kv-cache-dtype fp8_e4m3 \
  --numa-node 0 0 1 1 2 2 3 3  \
  --enable-hierarchical-cache \
  --hicache-size 12 \
  --hicache-write-policy write_through  \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first \
  --speculative-algorithm EAGLE  \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6  \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=8  \
  --deepep-config "<CONFIG_DIR>/ep_config.json" \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}'
```

#### Decode rank 0

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-fp8-pycache
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export NCCL_IB_DISABLE=0
export NCCL_IB_GID_INDEX=0
export ROCSHMEM_BOOTSTRAP_SOCKET_IFNAME=ens19f0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_USE_CMD_CACHE=0
export HSA_ENABLE_COREDUMP=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_NSA_FUSE_TOPK=1
export ROCSHMEM_HEAP_SIZE=4737418240
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=96
export MC_TE_FILTERS="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_MAX_NUM_CONTEXTS=96
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=3000
export SGLANG_DISAGGREGATION_TRANSFER_TIMEOUT=3000
export SGLANG_HEALTH_CHECK_TIMEOUT=3001
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export SGLANG_USE_HICACHE_OPTIMIZATION_KERNEL=1
export GLM_ENABLE_ENCODER_SESSION_ID_HEADER=1
export SGLANG_HTTP_WORKER_REUSE_PORT=1
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=1
export ROCSHMEM_PRINT_TOPO=1
unset ROCSHMEM_DISABLE_HDP_FLUSH
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export GPU_MAX_HW_QUEUES=4
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export LIGHTOP_SPARSE_MQA_GROUP6_ROWS_PER_CTA=3
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_USE_LIGHTOP_MASK_TOPK=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_KVALLOC_KERNEL=0
export SGLANG_KDA_REPLAYSSM_DEFER_COMMIT=1
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/fp8/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/fp8/hipblaslt.config"
sglang serve \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --nccl-port "<DECODE_NCCL_PORT>" \
  --served-model-name GLM-5.3-Flash-Channel-FP8-w8a8 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
  --max-running-requests 128 \
  --random-seed 42 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 \
  --mem-fraction-static 0.85 \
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
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-linear-replayssm-spec
```

#### Decode rank 1

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-fp8-pycache
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export NCCL_IB_DISABLE=0
export NCCL_IB_GID_INDEX=0
export ROCSHMEM_BOOTSTRAP_SOCKET_IFNAME=ens19f0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export HIP_GRAPH_USE_CMD_CACHE=0
export HSA_ENABLE_COREDUMP=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_NSA_FUSE_TOPK=1
export ROCSHMEM_HEAP_SIZE=4737418240
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=96
export MC_TE_FILTERS="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_MAX_NUM_CONTEXTS=96
export SGLANG_ASSIGN_EXTEND_CACHE_LOCS=1
export SGLANG_ASSIGN_REQ_TO_TOKEN_POOL=1
export SGLANG_GET_LAST_LOC=1
export SGLANG_CREATE_FLASHMLA_KV_INDICES_TRITON=1
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=1
export SGLANG_CREATE_EXTEND_AFTER_DECODE_SPEC_INFO=1
export SGLANG_CREATE_CHUNKED_PREFIX_CACHE_KV_INDICES=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_OPT_USE_TILELANG_MHC_PRE=1
export SGLANG_OPT_USE_TILELANG_MHC_POST=1
export SGLANG_DSA_HCU_USE_LIGHTOP_DECODE_GATHER=1
export SGLANG_USE_AITER_CHUNK_GATED_DELTA_H_HIP=1
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=3000
export SGLANG_DISAGGREGATION_TRANSFER_TIMEOUT=3000
export SGLANG_HEALTH_CHECK_TIMEOUT=3001
export SGLANG_USE_AITER_AR=0
export SGLANG_CUSTOM_ALLREDUCE_INPUT_FENCE=thread0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=0
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_USE_LIGHTOP_PREFILL_DEQUANT=1
export SGLANG_USE_FUSED_SILU_MUL_CLAMP_QUANT=1
export SGLANG_USE_HICACHE_OPTIMIZATION_KERNEL=1
export GLM_ENABLE_ENCODER_SESSION_ID_HEADER=1
export SGLANG_HTTP_WORKER_REUSE_PORT=1
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=1
export RAYON_NUM_THREADS=1
export ROCSHMEM_PRINT_TOPO=1
unset ROCSHMEM_DISABLE_HDP_FLUSH
export SGLANG_MOE_COPY_WEIGHT_VIEWS_BEFORE_H2D=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export GPU_MAX_HW_QUEUES=4
export SGLANG_OPT_USE_TOPK_V2=0
export SGLANG_ENABLE_HCU_CONCAT_MLA_ABSORB_Q=1
export SGLANG_DSA_HCU_LIGHTOP_MASK_TOPK=1
export LIGHTOP_SPARSE_MQA_GROUP6_ROWS_PER_CTA=3
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_USE_LIGHTOP_MASK_TOPK=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_KVALLOC_KERNEL=0
export SGLANG_KDA_REPLAYSSM_DEFER_COMMIT=1
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/fp8/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/fp8/hipblaslt.config"
sglang serve \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --nccl-port "<DECODE_NCCL_PORT>" \
  --served-model-name GLM-5.3-Flash-Channel-FP8-w8a8 \
  --host "<D_node1_ip>" \
  --port "<D_PORT>" \
  --max-running-requests 128 \
  --random-seed 42 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 9 10 \
  --mem-fraction-static 0.85 \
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
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --disaggregation-mode decode \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 5 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 6 \
  --reasoning-parser glm45 \
  --tool-call-parser glm47 \
  --enable-cache-report \
  --enable-metrics \
  --tokenizer-worker-num=16 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 1 1 2 2 3 3 \
  --enable-linear-replayssm-spec
```

#### Router

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-fp8-pycache
export NO_PROXY='*'
export no_proxy='*'
python3 -m sglang_router.launch_router \
  --host "0.0.0.0" \
  --port "<ROUTER_PORT>" \
  --prometheus-port "<ROUTER_PROM_PORT>" \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --policy cache_aware \
  --request-timeout-secs 72000 \
  --worker-startup-timeout-secs 3600 \
  --disable-retries \
  --max-payload-size 536870912
```

### GLM-5.3-Flash-W8A8-INT8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

将 `--deepep-config` 指向容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONPYCACHEPREFIX=/tmp/glm53-pycache-fixed4
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=512
export GPU_MAX_HW_QUEUES=3
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=0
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
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --random-seed 648620208 \
  --host 0.0.0.0 \
  --port 8080 \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-max-bs 16 \
  --mem-fraction-static 0.80 \
  --context-length 1048576 \
  --page-size 64 \
  --dtype bfloat16 \
  --max-mamba-cache-size 320 \
  --mamba-scheduler-strategy extra_buffer \
  --tp-size 8 \
  --dp-size 8 \
  --ep-size 8 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --mm-enable-dp-encoder \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --attention-backend nsa \
  --nsa-prefill-backend flashmla_auto \
  --nsa-decode-backend flashmla_kv \
  --linear-attn-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --quantization w8a8_int8 \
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
  --tokenizer-worker-num=8 \
  --json-model-override-args '{"index_share_for_mtp_iteration": true}' \
  --numa-node 0 0 0 0 1 1 1 1 \
  --enable-kda-replayssm-spec \
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

### GLM-5.3-Flash-W8A8-INT8 INT8 W8A8 SGLang 0.5.18 BW1100 96G 25x CP8EP8+DP16EP16 mlx

按节点调整 `ens19f0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MOONCAKE_PROTOCOL=rdma
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int8-pycache
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true
export HIP_VISIBLE_DEVICES="0"
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp-size 1 \
  --served-model-name glm-vlm-epd \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.60 \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int8-pycache
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_SIMPLE_CHANNELS=32
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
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
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export SGLANG_DSA_MQA_SPLIT_BY_SEQ=1
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export ROCSHMEM_IB_GID_INDEX=0
export GPU_MAX_HW_QUEUES=3
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
  --mem-fraction-static 0.85 \
  --mamba-full-memory-ratio 0.9 \
  --max-mamba-cache-size 96 \
  --mamba-radix-cache-strategy extra_buffer \
  --page-size 64 \
  --enable-hierarchical-cache \
  --hicache-size 12 \
  --hicache-write-policy write_through \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first \
  --cuda-graph-backend-decode disabled \
  --linear-attn-prefill-backend flashkda \
  --enable-single-batch-overlap \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-prefill-cp \
  --max-running-requests 16 \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

#### Decode rank 0

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int8-pycache
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export ROCSHMEM_IB_GID_INDEX=0
export GPU_MAX_HW_QUEUES=3
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=0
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
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0
export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/int8/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/int8/hipblaslt.config"

sglang serve \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 10 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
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

#### Decode rank 1

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int8-pycache
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export ROCSHMEM_IB_GID_INDEX=0
export GPU_MAX_HW_QUEUES=3
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=0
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
export TOKENIZERS_PARALLELISM=false
export RAYON_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HSA_USE_SVM=0
export ROCBLAS_TENSILE_LIBPATH="/opt/dtk/tuning/int8/library_gpu6"
export HIPBLASLT_TUNING_OVERRIDE_FILE="/opt/dtk/tuning/int8/hipblaslt.config"

sglang serve \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --host "<D_node1_ip>" \
  --port "<D_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 10 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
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

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int8-pycache
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
  --prometheus-port "<ROUTER_PROM_PORT>" \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --policy cache_aware \
  --request-timeout-secs 72000 \
  --worker-startup-timeout-secs 3600 \
  --disable-retries \
  --max-payload-size 536870912
```
### GLM-5.3-Flash-W8A8-INT8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 25x CP8EP8+DP16EP16 mlx

按实际环境调整 IP、端口和 [IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。`--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
export WORK_DIR=/mnt
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SOCKET_IFNAME=ens66f0np0
export NCCL_IB_HCA="=mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_8:1,mlx5_9:1"
export MC_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HIP_VISIBLE_DEVICES="2"
export PYTHONPYCACHEPREFIX=/tmp/glm53-encoder-pycache
cd ${WORK_DIR}
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export NCCL_SOCKET_IFNAME=ens66f0np0
export GLOO_SOCKET_IFNAME=ens66f0np0
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp 1 \
  --served-model-name glm-vlm-epd \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.60 \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
export WORK_DIR=/mnt
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SOCKET_IFNAME=ens61f0np0
export NCCL_IB_HCA="=mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_8:1,mlx5_9:1"
export MC_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export ROCSHMEM_IB_GID_INDEX=0
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
unset NCCL_MIN_NCHANNELS
unset NCCL_MAX_NCHANNELS
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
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
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_TIMEOUT_KEEP_ALIVE=120
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<PREFILL_IP>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
  --mem-fraction-static 0.85 \
  --mamba-full-memory-ratio 0.9 \
  --max-mamba-cache-size 96 \
  --mamba-radix-cache-strategy extra_buffer \
  --page-size 64 \
  --cuda-graph-backend-decode disabled \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-prefill-cp \
  --max-running-requests 16 \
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
  --numa-node 0 0 0 0 1 1 1 1 \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json" \
  --enable-hierarchical-cache \
  --hicache-size 25 \
  --hicache-write-policy write_through \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first
```

#### Decode rank 0

```bash
export WORK_DIR=/mnt
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SOCKET_IFNAME=ens61f0np0
export NCCL_IB_HCA="=mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_8:1,mlx5_9:1"
export MC_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export PYTHONPYCACHEPREFIX=/tmp/glm53-pycache-fixed4
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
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
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 0 \
  --host "<DECODE_IP>" \
  --port "<D_PORT>" \
  --dist-init-addr "<DECODE_IP>:<DIST_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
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
  --numa-node 0 0 0 0 1 1 1 1 \
  --enable-kda-replayssm-spec
```

#### Decode rank 1

```bash
export WORK_DIR=/mnt
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SOCKET_IFNAME=ens61f0np0
export NCCL_IB_HCA="=mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_8:1,mlx5_9:1"
export MC_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export PYTHONPYCACHEPREFIX=/tmp/glm53-pycache-fixed4
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 1 \
  --host "<DECODE_RANK1_IP>" \
  --port "<D_PORT>" \
  --dist-init-addr "<DECODE_IP>:<DIST_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 \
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
  --numa-node 0 0 0 0 1 1 1 1 \
  --enable-kda-replayssm-spec
```

#### Router

```bash
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export SOCKET_IFNAME=ens61f0np0
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
cd /tmp
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --host "<DECODE_IP>" \
  --port "<ROUTER_PORT>" \
  --prometheus-port "<PROM_PORT>" \
  --pd-disaggregation \
  --prefill "http://<PREFILL_IP>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<DECODE_IP>:<D_PORT>" \
  --policy cache_aware \
  --request-timeout-secs 72000 \
  --worker-startup-timeout-secs 3600 \
  --disable-retries \
  --max-payload-size 536870912
```


### GLM-5.3-Flash-W8A8-INT8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 25x CP8EP8+DP16EP16 shca(sf_b075)

按实际环境调整 IP、端口、`ib0` 和 [IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。`--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
export WORK_DIR=/mnt
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export HIP_VISIBLE_DEVICES="0"
export PYTHONPYCACHEPREFIX=/tmp/glm53-encoder-pycache
cd ${WORK_DIR}
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp 1 \
  --served-model-name glm-vlm-epd \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend mooncake \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static 0.60 \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
export WORK_DIR=/mnt
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
unset NCCL_MIN_NCHANNELS
unset NCCL_MAX_NCHANNELS
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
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
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_TIMEOUT_KEEP_ALIVE=120
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<PREFILL_IP>" \
  --port "<SERVICE_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --mem-fraction-static 0.85 \
  --mamba-full-memory-ratio 0.9 \
  --max-mamba-cache-size 96 \
  --mamba-radix-cache-strategy extra_buffer \
  --page-size 64 \
  --cuda-graph-backend-decode disabled \
  --tp-size 8 \
  --ep-size 8 \
  --attn-cp-size 8 \
  --enable-prefill-cp \
  --max-running-requests 16 \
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
  --numa-node 0 3 2 1 4 7 6 5 \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json" \
  --enable-hierarchical-cache \
  --hicache-size 25 \
  --hicache-write-policy write_through \
  --hicache-io-backend kernel \
  --hicache-mem-layout layer_first
```

#### Decode rank 0

```bash
export WORK_DIR=/mnt
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export PYTHONPYCACHEPREFIX=/tmp/glm53-pycache-fixed4
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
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
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 0 \
  --host "<DECODE_IP>" \
  --port "<SERVICE_PORT>" \
  --dist-init-addr "<DECODE_IP>:<DIST_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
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
  --numa-node 0 3 2 1 4 7 6 5 \
  --enable-kda-replayssm-spec
```

#### Decode rank 1

```bash
export WORK_DIR=/mnt
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export PYTHONPYCACHEPREFIX=/tmp/glm53-pycache-fixed4
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_SCHEDULER_SKIP_ALL_GATHER=1
export SGLANG_DSA_ENABLE_MTP_PRECOMPUTE_METADATA=0
export SGLANG_USE_LEGACY_FUSED_RMS_QUANT=0
export SGLANG_USE_FUSED_RMS_QUANT=1
export SGLANG_USE_FUSED_SILU_MUL_QUANT=1
export SGLANG_DSA_KPOOL_LIGHTOP_TOPK=1
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_KDA_USE_TILELANG_VERIFY=1
export SGLANG_TIMEOUT_KEEP_ALIVE=120
cd ${WORK_DIR}
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<ENCODER_IP>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 1 \
  --host "<DECODE_RANK1_IP>" \
  --port "<SERVICE_PORT>" \
  --dist-init-addr "<DECODE_IP>:<DIST_PORT>" \
  --max-running-requests 128 \
  --disable-shared-experts-fusion \
  --disable-piecewise-cuda-graph \
  --disable-chunked-prefix-cache \
  --disable-radix-cache \
  --cuda-graph-bs 1 2 3 4 5 6 7 8 \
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
  --quantization w8a8_int8 \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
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
  --numa-node 0 3 2 1 4 7 6 5 \
  --enable-kda-replayssm-spec
```

#### Router

```bash
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
cd /tmp
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --host "<DECODE_IP>" \
  --port "<ROUTER_PORT>" \
  --prometheus-port "<PROM_PORT>" \
  --pd-disaggregation \
  --prefill "http://<PREFILL_IP>:<SERVICE_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<DECODE_IP>:<SERVICE_PORT>" \
  --policy cache_aware \
  --request-timeout-secs 72000 \
  --worker-startup-timeout-secs 3600 \
  --disable-retries \
  --max-payload-size 536870912
```

### GLM-5.3-Flash-W4A8-INT4 INT4 W4A8 SGLang 0.5.18 BW1100 96G 17x CP8EP8+DP8EP8 mlx

按节点调整 `ens19f0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export HIP_VISIBLE_DEVICES="0"
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_IMAGE_PROCESSOR_USE_GPU=1
export SGLANG_ENCODER_MM_LOAD_WORKERS=8
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp-size "1" \
  --served-model-name "glm-vlm-epd" \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend "mooncake" \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static "0.60" \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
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
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_SCHEDULER_MAX_RECV_PER_POLL=8
export SGLANG_UVICORN_WORKER_STARTUP_TIMEOUT=1800
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=600
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --mem-fraction-static "0.85" \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

#### Decode

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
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
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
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

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
  --request-timeout-secs 64000 \
  --policy round_robin \
  --pool-idle-timeout-secs 4
```

### GLM-5.3-Flash-W4A8-INT4 INT4 W4A8 SGLang 0.5.18 BW1100 96G 25x CP8EP8+DP16EP16 mlx

按节点调整 `ens19f0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export HIP_VISIBLE_DEVICES="0"
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_IMAGE_PROCESSOR_USE_GPU=1
export SGLANG_ENCODER_MM_LOAD_WORKERS=8
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp-size "1" \
  --served-model-name "glm-vlm-epd" \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend "mooncake" \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static "0.60" \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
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
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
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
export SGLANG_SCHEDULER_MAX_RECV_PER_POLL=8
export SGLANG_UVICORN_WORKER_STARTUP_TIMEOUT=1800
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=600
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
  --mem-fraction-static "0.85" \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

#### Decode rank 0

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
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
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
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

#### Decode rank 1

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME=ens19f0
export GLOO_SOCKET_IFNAME=ens19f0
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --host "<D_node1_ip>" \
  --port "<D_PORT>" \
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
  --disaggregation-ib-device "mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9" \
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

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export IB_DEVICES=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9
export PD_IB_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export SOCKET_IFNAME=ens19f0
export NCCL_SOCKET_IFNAME="ens19f0"
export GLOO_SOCKET_IFNAME="ens19f0"
export NCCL_IB_HCA="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export ROCSHMEM_IB_GID_INDEX=0
export MC_ALLOWED_IBV_DEVICES="mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9"
export MC_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MOONCAKE_PROTOCOL=rdma
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export PYTHONUNBUFFERED=1
export PYTHONPYCACHEPREFIX=/tmp/glm53-int4-pycache
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export NCCL_ASYNC_ERROR_HANDLING=1
export GPU_MAX_HW_QUEUES=3
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
  --request-timeout-secs 64000 \
  --policy round_robin \
  --pool-idle-timeout-secs 4
```

### GLM-5.3-Flash-W4A8-INT4 INT4 W4A8 SGLang 0.5.18 BW1000 64G 17x CP8EP8+DP8EP8 shca(sf_b075)

按节点调整 `ib0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export HIP_VISIBLE_DEVICES="0"
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_IMAGE_PROCESSOR_USE_GPU=1
export SGLANG_ENCODER_MM_LOAD_WORKERS=8
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export MOONCAKE_PROTOCOL=rdma
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp "1" \
  --served-model-name "glm-vlm-epd" \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend "mooncake" \
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static "0.60" \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENABLE_SPEC_V2=1
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
unset NCCL_MIN_NCHANNELS
unset NCCL_MAX_NCHANNELS
export NCCL_SIMPLE_CHANNELS=32
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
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
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
  --mem-fraction-static "0.85" \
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
  --numa-node 0 3 2 1 4 7 6 5 \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

#### Decode

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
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
export W8A8_SUPPORT_METHODS=3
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
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 1 \
  --node-rank 0 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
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
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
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
  --numa-node 0 3 2 1 4 7 6 5 \
  --enable-kda-replayssm-spec
```

#### Router

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
  --request-timeout-secs 64000 \
  --policy round_robin \
  --pool-idle-timeout-secs 4
```

### GLM-5.3-Flash-W4A8-INT4 INT4 W4A8 SGLang 0.5.18 BW1000 64G 25x CP8EP8+DP16EP16 shca(sf_b075)

按节点调整 `ib0`、[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)和 `--numa-node`。Prefill 的 `--deepep-config` 填容器内 [ep_config.json](./configs/glm-5.3-flash/ep_config.json) 的路径。

#### Encoder

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export HIP_VISIBLE_DEVICES="0"
export SGLANG_PYSPY_DUMP_BEFORE_CRASH=0
ulimit -s 67108864
export SGLANG_ENABLE_SPEC_V2=1
export HSA_ENABLE_COREDUMP=1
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
export SGLANG_ENCODER_IMAGE_PROCESSOR_USE_GPU=1
export SGLANG_ENCODER_MM_LOAD_WORKERS=8
export SGLANG_ENCODER_GLM_VIDEO_DECODE_WORKERS=4
export SGLANG_VLM_MAX_PATCHES_PER_VIT=10000
export SGLANG_VLM_MAX_IMAGES_PER_VIT=40
export MOONCAKE_PROTOCOL=rdma
export SGLANG_MC_RDMA_POOL_MAX_MB=4096
export MC_TCP_ENABLE_CONNECTION_POOL=true
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export GPU_MAX_HW_QUEUES=3

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --tp "1" \
  --served-model-name "glm-vlm-epd" \
  --host 0.0.0.0 \
  --port "<E_PORT>" \
  --trust-remote-code \
  --encoder-only \
  --encoder-transfer-backend "mooncake" \
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
  --dtype bfloat16 \
  --enable-metrics \
  --mm-attention-backend fa3 \
  --mem-fraction-static "0.60" \
  --watchdog-timeout 3600000 \
  --disable-radix-cache \
  --enable-prefix-mm-cache \
  --image-processor-backend=pil
```

#### Prefill

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENABLE_SPEC_V2=1
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
ulimit -s 67108864
unset NCCL_MIN_NCHANNELS
unset NCCL_MAX_NCHANNELS
export NCCL_SIMPLE_CHANNELS=32
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_INT8_DEEPGEMM_ASM=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=1
export W8A8_SUPPORT_METHODS=3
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
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W8A8-INT8 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --host "<P_node0_ip>" \
  --port "<P_PORT>" \
  --random-seed 42 \
  --context-length 1048576 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --disable-shared-experts-fusion \
  --cuda-graph-backend-prefill disabled \
  --disable-chunked-prefix-cache \
  --disaggregation-bootstrap-port "<BOOTSTRAP_PORT>" \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
  --mem-fraction-static "0.85" \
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
  --numa-node 0 3 2 1 4 7 6 5 \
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
  --deepep-config "<CONFIG_DIR>/ep_config.json"
```

#### Decode rank 0

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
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
export W8A8_SUPPORT_METHODS=3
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
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 0 \
  --host "<D_node0_ip>" \
  --port "<D_PORT>" \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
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
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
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
  --numa-node 0 3 2 1 4 7 6 5 \
  --enable-kda-replayssm-spec
```

#### Decode rank 1

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export PYTHONPYCACHEPREFIX=/tmp/sglang-pycache-main_glm53_flash_feature_cleanup
export IB_DEVICES=shca_0,shca_1,shca_2,shca_3
export SOCKET_IFNAME=ib0
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1
export SGLANG_ENABLE_RUNTIME_FAST_PATH=1
export SGLANG_HCU_SPEC_ASYNC_SCHEDULING=1
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_NSA_FUSE_TOPK=1
export SGLANG_DSA_FUSE_TOPK=1
unset SGLANG_KERNEL_API_LOGLEVEL
unset SGLANG_KERNEL_API_LOGDEST
export HSA_ENABLE_COREDUMP=1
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
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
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
export W8A8_SUPPORT_METHODS=3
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
unset SGLANG_SIMULATE_ACC_LEN SGLANG_SIMULATE_ACC_METHOD SGLANG_SIMULATED_EXPERT_BALANCE

sglang serve \
  --model-path hygon/GLM-5.3-Flash-W4A8-INT4 \
  --trust-remote-code \
  --language-only \
  --encoder-urls "http://<E_node0_ip>:<E_PORT>" \
  --encoder-transfer-backend mooncake \
  --random-seed 648620208 \
  --nnodes 2 \
  --node-rank 1 \
  --host "<D_node1_ip>" \
  --port "<D_PORT>" \
  --dist-init-addr "<D_node0_ip>:<DIST_PORT>" \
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
  --disaggregation-ib-device "shca_0,shca_1,shca_2,shca_3" \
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
  --numa-node 0 3 2 1 4 7 6 5 \
  --enable-kda-replayssm-spec
```

#### Router

```bash
_CFG_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
export WORK_DIR="${_CFG_DIR}"
cd "${WORK_DIR}"
export NO_PROXY='*'
export no_proxy='*'

python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_node0_ip>:<D_PORT>" \
  --host 0.0.0.0 \
  --port "<ROUTER_PORT>" \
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
