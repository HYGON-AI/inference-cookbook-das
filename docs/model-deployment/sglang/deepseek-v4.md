# DeepSeek-V4 on SGLang

## 模型简介

DeepSeek-V4 是 DeepSeek 系列的混合专家模型。本页汇总 DeepSeek-V4 系列模型在 HCU 平台上使用 SGLang 的部署方式.

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-sglang-0518-bw100-64g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | 0.5.18 | BW1100 | 144G | 24 | CP8EP8+DP16EP16 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-24x-cp8ep8dp16ep16-mlx) |
| [hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 8 | CP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-8x-cp8ep8-mlx) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-8x-dp8ep8-mlx) |
|  | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 16 | CP8EP8+DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-16x-cp8ep8dp8ep8-mlx) |
|  | FP8 W8A8 | 0.5.12 | scaleX40 | 144G | 16 | CP8EP8+DP8EP8 | shca | [**`>_`**](#deepseek-v4-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0512-scalex40-144g-16x-cp8ep8dp8ep8-shca) |
| [hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-8x-dp8ep8-mlx) |
|  | INT8 W8A8 | 0.5.18 | BW1000 | 64G | 24 | CP8EP8+DP16EP16 |  | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-24x-cp8ep8dp16ep16) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-sglang-0518-bw100-64g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel) | INT4 W4A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-sglang-0518-bw1000-64g-8x-dp8ep8-mlx) |
|  | INT4 W4A8 | 0.5.18 | BW1000 | 64G | 24 | CP8EP8+DP16EP16 |  | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-sglang-0518-bw1000-64g-24x-cp8ep8dp16ep16) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v4-flash-0731-w4a8-int4-channel-attn-w8a8-int8-channel-int4-w4a8-sglang-0518-bw100-64g-8x-dp8ep8-mlx) |
| [hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 16 | PP2TP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1100-144g-16x-pp2tp8-mlx) |
|  | INT8 W8A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 32 | PP4TP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-sglang-0518-bw1000-64g-32x-pp4tp8-mlx) |
| | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 16 | PP2TP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1100-144g-16x-pp2tp8-mlx) |
|  | INT8 W8A8 | [0.5.12](../docker_images.md) | BW1000 | 64G | 32 | PP4TP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-int8-w8a8-int8-w8a8-sglang-0512-bw1000-64g-32x-pp4tp8-mlx) |
| [hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.18](../docker_images.md) | BW1100 | 144G | 16 | PP2CP8EP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-144g-16x-pp2cp8ep8-mlx) |
| | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 16 | PP2CP8EP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-16x-pp2cp8ep8-mlx) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | BW1100 | 144G | 16 | PP2TP8 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-16x-pp2tp8-mlx) |
|  | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 16 | DP16EP16 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-16x-dp16ep16-mlx-mttp-212) |
|  | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 16 | DP16EP16 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-16x-dp16ep16-mlx-mttp-314) |
|  | FP8 W8A8 | 0.5.12 | BW1100 | 144G | 32 | PP2CP8EP8+DP16EP16 | mlx | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-bw1100-144g-32x-pp2cp8ep8dp16ep16-mlx) |
|  | FP8 W8A8 | [0.5.12](../docker_images.md) | scaleX40-3G | 144G | 32 | PP2CP8EP8+DP16EP16 | shca | [**`>_`**](#deepseek-v4-pro-channel-fp8-w8a8-fp8-w8a8-sglang-0512-scalex40-3g-144g-32x-pp2cp8ep8dp16ep16-shca) |

## DeepEP 配置

以下 `ep_config.json` 仅作为参考配置。使用时请将其保存为 `ep_config.json`，并根据实际保存路径设置启动命令中的 `--deepep-config` 参数。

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
## EPLB配置参考：[EPLB](../../optimization/static-eplb-sglang.md)。

## HIPBLASLt

 [`ep16.config`](./configs/deepseek-v4/ep16.config) 部署时请下载该文件，将其放到主节点和从节点均可访问的位置，并把 `HIPBLASLT_TUNING_OVERRIDE_FILE=/XXX/ep16.config` 中的 `/XXX/ep16.config` 替换为文件的实际绝对路径。

该配置基于 **64 CU** 环境生成，其他 CU 配置不建议直接使用，可需要根据实际生成对应配置。

## topo 配置

[`topo.config`](./configs/deepseek-v4/topo.config) 是拓扑映射参考。部署时请下载该文件，将其放到主节点和从节点均可访问的位置，并将 `ROCSHMEM_TOPO_FILE_FORCE=/XXXXX/topo.config` 中的路径替换为文件的实际绝对路径。文件中的 PCI 设备地址、IB 网卡名称和映射编号仅适用于生成该配置的环境，使用前必须按照实际硬件拓扑修改。

## 启动命令

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

```bash
ulimit -l unlimited
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3737418240
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_GROUPGEMM=true
export SGLANG_USE_LIGHTOP=1
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_NSA_FUSE_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DSV4_MODE=2604
export SGLANG_DSV4_DEEPEP_TP_SHARD_QUANT=0
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.84 \
  --quantization slimquant_marlin \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 8x DP8EP8 mlx

```bash
ulimit -l unlimited
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3737418240
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_GROUPGEMM=true
export SGLANG_USE_LIGHTOP=1
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_NSA_FUSE_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DSV4_MODE=2604
export SGLANG_DSV4_DEEPEP_TP_SHARD_QUANT=0
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.84 \
  --quantization slimquant_marlin \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW100 64G 8x DP8EP8 mlx

```bash
ulimit -l unlimited
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3737418240
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_GROUPGEMM=true
export SGLANG_USE_LIGHTOP=1
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_NSA_FUSE_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DSV4_MODE=2604
export SGLANG_DSV4_DEEPEP_TP_SHARD_QUANT=0
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.84 \
  --quantization slimquant_marlin \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 8x DP8EP8 mlx

节点 IP、网卡等请按实际环境填写。

```bash
ulimit -l unlimited
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3737418240
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_SOCKET_IFNAME=ens47f0np0
export GLOO_SOCKET_IFNAME=ens47f0np0
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_GROUPGEMM=true
export SGLANG_USE_LIGHTOP=1
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_NSA_FUSE_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DSV4_MODE=2604
export SGLANG_DSV4_DEEPEP_TP_SHARD_QUANT=0
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --tp 8 \
  --dp 8 \
  --host <node_ip> \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --deepep-config /xxxx/ep_config.json \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.84 \
  --quantization slimquant_marlin \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 64
```

### DeepSeek-V4-Flash-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 8x DP8EP8 mlx

节点 IP、网卡等请按实际环境填写。

```bash
ulimit -l unlimited
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3737418240
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_SOCKET_IFNAME=ens47f0np0
export GLOO_SOCKET_IFNAME=ens47f0np0
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export GPU_MAX_HW_QUEUES=3
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_OPT_DEEPGEMM_HC_PRENORM=0
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_GROUPGEMM=true
export SGLANG_USE_LIGHTOP=1
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_NSA_FUSE_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DSV4_MODE=2604
export SGLANG_DSV4_DEEPEP_TP_SHARD_QUANT=0
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export PYTORCH_HIP_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-INT8-w8a8 \
  --tp 8 \
  --dp 8 \
  --host <node_ip> \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --deepep-config /xxxx/ep_config.json \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --mem-fraction-static 0.84 \
  --quantization slimquant_marlin \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 64
```

### DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

按实际保存路径设置 `--deepep-config`。

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 32 \
  --mem-fraction-static 0.90 \
  --speculative-algorithm DSPARK \
  --speculative-draft-model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 8 \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --deepep-config /xxx/deepep_config.json \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --moe-runner-backend deep_gemm \
  --enable-metrics \
  --disable-radix-cache
```

### DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 24x CP8EP8+DP16EP16 mlx

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

#### P node

```bash
export NCCL_SOCKET_IFNAME=xxx
export GLOO_SOCKET_IFNAME=xxx
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <P_node_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --disable-radix-cache \
  --model-loader-extra-config='{"enable_multithread_load": true, "num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 32 \
  --mem-fraction-static 0.8 \
  --speculative-algorithm DSPARK \
  --speculative-draft-model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --disable-cuda-graph \
  --max-total-tokens 131072 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --enable-metrics \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --dp 1 \
  --attn-cp-size 8 \
  --enable-dp-attention \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --deepep-config /xxxx/ep_config.json \
  --moe-runner-backend deep_gemm \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998
```

#### D node 0

```bash
export NCCL_SOCKET_IFNAME=xxx
export GLOO_SOCKET_IFNAME=xxx
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node0_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --disable-radix-cache \
  --model-loader-extra-config='{"enable_multithread_load": true, "num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 32 \
  --mem-fraction-static 0.8 \
  --speculative-algorithm DSPARK \
  --speculative-draft-model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --dp 16 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 16 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode auto \
  --deepep-config /xxxx/ep_config.json \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --enable-metrics \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <D_node0_ip>:5000
```

#### D node 1

说明：`--dist-init-addr` 填写 D node 0 的 IP，下面示例使用 `<D_node0_ip>`。

```bash
export NCCL_SOCKET_IFNAME=xxx
export GLOO_SOCKET_IFNAME=xxx
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node1_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --disable-radix-cache \
  --model-loader-extra-config='{"enable_multithread_load": true, "num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 32 \
  --mem-fraction-static 0.8 \
  --speculative-algorithm DSPARK \
  --speculative-draft-model-path hygon/DeepSeek-V4-Flash-0731-Channel-FP8-w8a8 \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 32 \
  --context-length 32768 \
  --dp 16 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 16 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode auto \
  --deepep-config /xxxx/ep_config.json \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --enable-metrics \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <D_node0_ip>:5000
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node_ip>:30000 \
  --decode http://<D_node0_ip>:30000 \
  --policy cache_aware \
  --port 30001
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

```bash
export SGLANG_HEALTH_CHECK_TIMEOUT=180
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export GPU_MAX_HW_QUEUES=3
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_KERNEL_BATCH_CEILING=100
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HSA_NO_SCRATCH_RECLAIM=1
export HSA_SCRATCH_SINGLE_LIMIT=1073741824
export K3_USE_ASM_TAIL_REDUCE=0
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DSV4_CHANNEL_FP8_SCALE=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
unset SGLANG_USE_AITER
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-dense-tp-size=1 \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --cuda-graph-max-bs 32 \
  --page-size 256 \
  --max-running-requests 32 \
  --mem-fraction-static 0.92 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --disable-chunked-prefix-cache \
  --max-total-tokens 1048576 \
  --kv-cache-dtype bfloat16
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 8x CP8EP8 mlx

```bash
export SGLANG_HEALTH_CHECK_TIMEOUT=360
export NCCL_SOCKET_IFNAME=xxx
export GLOO_SOCKET_IFNAME=xxx
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1 #按照实际
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1 #按照实际
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export GPU_MAX_HW_QUEUES=2
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800

sglang serve \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --disable-cuda-graph \
  --disable-chunked-prefix-cache \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --disable-custom-all-reduce \
  --deepep-config /xxxxx/ep_config.json \
  --mem-fraction-static 0.88 \
  --init-expert-location  /xxx/expert_distribution.pt  \ #见上述EPLB配置参考
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 64 \
  --eplb-algorithm deepseek_vec \
  --kv-cache-dtype bfloat16 \
  --host <host_ip>
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 8x DP8EP8 mlx

```bash
export SGLANG_HEALTH_CHECK_TIMEOUT=180
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1 #按照实际
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1 #按照实际
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export GPU_MAX_HW_QUEUES=3
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_KERNEL_BATCH_CEILING=100
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HSA_NO_SCRATCH_RECLAIM=1
export HSA_SCRATCH_SINGLE_LIMIT=1073741824
export K3_USE_ASM_TAIL_REDUCE=0
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DSV4_CHANNEL_FP8_SCALE=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
unset SGLANG_USE_AITER
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800

sglang serve \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-dense-tp-size=1 \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --cuda-graph-max-bs 128 \
  --page-size 256 \
  --max-running-requests 256 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --disable-chunked-prefix-cache \
  --deepep-config /xxxxx/ep_config.json \
  --kv-cache-dtype bfloat16
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 16x CP8EP8+DP8EP8 mlx

以下示例为 1P1D 部署，P、D 节点各使用 8 张卡。节点 IP、网卡等请按实际环境填写。

P/D 分布式初始化地址分别填写 `<P_node_ip>:<P_dist_port>` 和 `<D_node_ip>:<D_dist_port>`，Router 连接 `<P_node_ip>:<P_service_port>` 和 `<D_node_ip>:<D_service_port>`。

#### P node

```bash
#!/usr/bin/env bash
export SGLANG_HEALTH_CHECK_TIMEOUT=360
export NCCL_SOCKET_IFNAME=xxxxx
export GLOO_SOCKET_IFNAME=xxxxx
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export GPU_MAX_HW_QUEUES=2
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
sglang serve \
  --tp-size 8 \
  --numa-node 0 0 0 0 1 1 1 1 \
  --disaggregation-mode prefill \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_1,mlx5_8,mlx5_9 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --host "<P_node_ip>" \
  --port "<P_service_port>" \
  --dist-init-addr "<P_node_ip>:<P_dist_port>" \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --disable-cuda-graph \
  --disable-chunked-prefix-cache \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --disable-custom-all-reduce \
  --deepep-config /xxxx/ep_config.json \
  --mem-fraction-static 0.88 \
  --init-expert-location /xxx/expert_distribution.pt  \ #见上述EPLB配置参考
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 64 \
  --eplb-algorithm deepseek_vec \
  --kv-cache-dtype bfloat16
```

#### D node

```bash
#!/usr/bin/env bash
export SGLANG_HEALTH_CHECK_TIMEOUT=180
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=xxxxx
export GLOO_SOCKET_IFNAME=xxxxx
export UCX_NET_DEVICES=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export GPU_MAX_HW_QUEUES=3
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_D2H_HSAAPI_COPY_THRESHOLD=512
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_H2D_DIRECT_COPY_THRESHOLD=32768
export HIP_H2D_DISABLE_COPY_BUFFER=0
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_KERNEL_BATCH_CEILING=100
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HSA_NO_SCRATCH_RECLAIM=1
export HSA_SCRATCH_SINGLE_LIMIT=1073741824
export K3_USE_ASM_TAIL_REDUCE=0
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DSV4_CHANNEL_FP8_SCALE=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
unset SGLANG_USE_AITER
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800

sglang serve \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --disaggregation-mode decode \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_1,mlx5_8,mlx5_9 \
  --host "<D_node_ip>" \
  --port "<D_service_port>" \
  --dist-init-addr "<D_node_ip>:<D_dist_port>" \
  --tp 8 \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-dense-tp-size=1 \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --chunked-prefill-size 32768 \
  --cuda-graph-max-bs 128 \
  --page-size 256 \
  --max-running-requests 256 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --disable-chunked-prefix-cache \
  --deepep-config /xxxxx/ep_config.json \
  --kv-cache-dtype bfloat16
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node_ip>:<P_service_port>" \
  --decode "http://<D_node_ip>:<D_service_port>" \
  --host 0.0.0.0 \
  --port <router_port>
```

### DeepSeek-V4-Flash-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 scaleX40 144G 16x CP8EP8+DP8EP8 shca

#### P node 0

```bash
source /opt/dtk/env.sh

export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1

export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824

export SGLANG_ENABLE_SPEC_V2=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true

export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0

export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export ROCSHMEM_IB_GID_INDEX=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_HOST_IP=$(hostname -I 2>/dev/null | awk '{print $1}')
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1

export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH

export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072

export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

export USE_DCU_CUSTOM_ALLREDUCE=0

export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1

sglang serve \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-radix-cache \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --init-expert-location /mnt/dpsk-flash/expert_distribution_recorder_1781606718.3198578.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 64 \
  --eplb-algorithm deepseek_vec \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --host <P_node0_ip> \
  --port <port1> \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 2 \
  --node-rank 0 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --disable-cuda-graph \
  --kv-cache-dtype bfloat16 \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --page-size 256 \
  --mem-fraction-static 0.8 \
  --deepep-config deepep_config.json
```

#### P node 1

```bash
source /opt/dtk/env.sh

export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1

export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824

export SGLANG_ENABLE_SPEC_V2=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true

export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_TOPK_TRANSFORM_512_TORCH=0

export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export ROCSHMEM_IB_GID_INDEX=0
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_HOST_IP=$(hostname -I 2>/dev/null | awk '{print $1}')
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1

export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH

export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072

export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

export USE_DCU_CUSTOM_ALLREDUCE=0

export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1

sglang serve \
  --disable-cuda-graph \
  --skip-server-warmup \
  --disable-radix-cache \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --init-expert-location /mnt/dpsk-flash/expert_distribution_recorder_1781606718.3198578.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 64 \
  --eplb-algorithm deepseek_vec \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --host <P_node1_ip> \
  --port <port1> \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 2 \
  --node-rank 1 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --disable-cuda-graph \
  --kv-cache-dtype bfloat16 \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --page-size 256 \
  --mem-fraction-static 0.8 \
  --deepep-config deepep_config.json
```

#### D node 0

```bash
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export MC_ENABLE_DEST_DEVICE_AFFINITY=1

export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export GPU_MAX_HW_QUEUES=3
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_KERNEL_BATCH_CEILING=100
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HSA_NO_SCRATCH_RECLAIM=1
export HSA_SCRATCH_SINGLE_LIMIT=1073741824
export K3_USE_ASM_TAIL_REDUCE=0
export ROCSHMEM_HEAP_SIZE=3737418240
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DSV4_CHANNEL_FP8_SCALE=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
unset SGLANG_USE_AITER

export HSA_ENABLE_COREDUMP=1
export PYTORCH_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export GPU_FORCE_BLIT_COPY_SIZE=16

export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1

export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1

sglang serve \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --tp-size 8 \
  --ep-size 8 \
  --dp-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --host <D_node0_ip> \
  --port <port1> \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 2 \
  --node-rank 0 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-dense-tp-size=1 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --chunked-prefill-size 32768 \
  --cuda-graph-max-bs 64 \
  --page-size 256 \
  --max-running-requests 256 \
  --kv-cache-dtype bfloat16 \
  --mem-fraction-static 0.8 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --deepep-config deepep_config.json
```

#### D node 1

```bash
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1200
export MC_ENABLE_DEST_DEVICE_AFFINITY=1

export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export GPU_MAX_HW_QUEUES=3
export HIP_D2H_DIRECT_COPY_THRESHOLD=512
export HIP_D2H_DISABLE_COPY_BUFFER=0
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export HIP_H2D_HSAAPI_COPY_THRESHOLD=32768
export HIP_KERNEL_BATCH_CEILING=100
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export HSA_NO_SCRATCH_RECLAIM=1
export HSA_SCRATCH_SINGLE_LIMIT=1073741824
export K3_USE_ASM_TAIL_REDUCE=0
export ROCSHMEM_HEAP_SIZE=3737418240
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_DSV4_CHANNEL_FP8_SCALE=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
unset SGLANG_USE_AITER

export HSA_ENABLE_COREDUMP=1
export PYTORCH_ALLOC_CONF=expandable_segments:True
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export GPU_FORCE_BLIT_COPY_SIZE=16

export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1

export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_VISIBLE_DEVICES=0,1,2,3
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1

sglang serve \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8 \
  --tp-size 8 \
  --ep-size 8 \
  --dp-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --host <D_node1_ip> \
  --port <port1> \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 2 \
  --node-rank 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-dense-tp-size=1 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --chunked-prefill-size 32768 \
  --cuda-graph-max-bs 64 \
  --page-size 256 \
  --max-running-requests 256 \
  --kv-cache-dtype bfloat16 \
  --mem-fraction-static 0.8 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --deepep-config deepep_config.json
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node0_ip>:<port1> \
  --decode http://<D_node0_ip>:<port1> \
  --host 0.0.0.0 \
  --port <router_port>
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 24x CP8EP8+DP16EP16

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

以下示例为 PD 分离部署：P 节点使用 8 张卡（CP8EP8），D 节点使用 2 个节点共 16 张卡（EP16DP16）。节点 IP、网卡等请按实际环境填写，`--dist-init-addr` 填写对应分组 node0 的 IP。
#### P node 0

```bash
export PYTORCH_ALLOC_CONF=expandable_segments:True
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_GROUPGEMM=true
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_USE_AITER_AG=0
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:$LD_LIBRARY_PATH
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --trust-remote-code \
  --quantization slimquant_marlin \
  --host <P_node0_ip> \
  --port 30000 \
  --tp 8 \
  --dp 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --ep 8 \
  --moe-dense-tp-size 1 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode normal \
  --deepep-config /xxx/deepep-config.json \
  --dist-init-addr <P_node0_ip>:5123 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --max-total-tokens 950000 \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --disable-cuda-graph \
  --max-running-requests 16 \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 131072 \
  --mem-fraction-static 0.87 \
  --swa-full-tokens-ratio 0.9 \
  --kv-cache-dtype auto \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --disable-flashinfer-autotune \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --model-loader-extra-config "{\"enable_multithread_load\": \"true\",\"num_threads\": 64}"
```

#### D node 0

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:${LD_LIBRARY_PATH:-}
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export HSA_USE_SVM=0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_ENABLE_UNIFIED_RADIX_TREE=1
export SGLANG_EXPERIMENTAL_DSV4_DECODE_RADIX_CACHE=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node0_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --max-running-requests 128 \
  --mem-fraction-static 0.88 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.55 \
  --quantization slimquant_marlin \
  --dp 16 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 16 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode auto \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <D_node0_ip>:5123 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --disaggregation-decode-enable-radix-cache
```

#### D node 1

与 D node 0 相同，仅将 `--node-rank` 改为 `1`，`--dist-init-addr` 仍填写 D node 0 的 IP。

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:${LD_LIBRARY_PATH:-}
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export HSA_USE_SVM=0
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_ENABLE_UNIFIED_RADIX_TREE=1
export SGLANG_EXPERIMENTAL_DSV4_DECODE_RADIX_CACHE=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node1_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --max-running-requests 128 \
  --mem-fraction-static 0.88 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.55 \
  --quantization slimquant_marlin \
  --dp 16 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --ep 16 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode auto \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <D_node0_ip>:5123 \
  --disaggregation-mode decode \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --disaggregation-decode-enable-radix-cache
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node0_ip>:30000 \
  --decode http://<D_node0_ip>:30000 \
  --host 0.0.0.0 \
  --port 30001 \
  --policy round_robin \
  --health-check-endpoint /v1/models \
  --request-timeout-secs 18000 \
  --worker-startup-timeout-secs 18000
```

### DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW100 64G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-Channel-INT8-w8a8 \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 SGLang 0.5.18 BW1100 144G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export SGLANG_USE_W4A8_CONTIGUOUS_HIPC=1
export SGLANG_USE_W4A8_MASKED_HIPC=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 SGLang 0.5.18 BW1000 64G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export SGLANG_USE_W4A8_CONTIGUOUS_HIPC=1
export SGLANG_USE_W4A8_MASKED_HIPC=1
sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 SGLang 0.5.18 BW1000 64G 24x CP8EP8+DP16EP16

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

以下示例为 PD 分离部署：P 节点使用 8 张卡（CP8EP8），D 节点使用 2 个节点共 16 张卡（EP16DP16）。节点 IP、网卡等请按实际环境填写，`--dist-init-addr` 填写对应分组 node0 的 IP。
#### P node 0

```bash
export PYTORCH_ALLOC_CONF=expandable_segments:True
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_USE_LIGHTOP=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_GROUPGEMM=true
export SGLANG_USE_FP8_W8A8_MOE=0
unset SGLANG_DEEPEP_BF16_DISPATCH
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export USE_DCU_CUSTOM_ALLREDUCE=0
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_USE_AITER_AG=0
export SGLANG_W4A8_EP_USE_GROUPGEMM=true
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_DSV4_HCU_USE_BF16_FLASH_MLA=0
export SGLANG_DSV4_HCU_USE_LIGHTOP_BF16_GATHER=0
export SGLANG_USE_W4A8_CONTIGUOUS_HIPC=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export SGLANG_LIGHTOP_TOPK=1
export SGL_USE_LIGHTOP_TOPK_BACKAND=2
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export W8A8_SUPPORT_METHODS=3
export SGLANG_LIGHTOP_DEQUANTIZE_K_CACHE_PAGED=1
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_3
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:$LD_LIBRARY_PATH

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --trust-remote-code \
  --quantization slimquant_marlin \
  --host <P_node0_ip> \
  --port 30000 \
  --tp 8 \
  --dp 1 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --ep 8 \
  --moe-dense-tp-size 1 \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode normal \
  --deepep-config /xxx/deepep_config.json \
  --dist-init-addr <P_node0_ip>:5125 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --max-total-tokens 950000 \
  --disaggregation-mode prefill \
  --disaggregation-transfer-backend mooncake \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --disable-cuda-graph \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 131072 \
  --mem-fraction-static 0.75 \
  --swa-full-tokens-ratio 0.55 \
  --kv-cache-dtype auto \
  --disable-flashinfer-autotune \
  --model-loader-extra-config "{\"enable_multithread_load\": \"true\",\"num_threads\": 64}" \
  --tokenizer-worker-num 8
```

#### D node 0

```bash
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=1610612736
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_USE_W4A8_MASKED_HIPC=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export HSA_USE_SVM=0
export SGLANG_GROUPGEMM=true
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:${LD_LIBRARY_PATH:-}

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dp 16 \
  --ep 16 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <D_node0_ip>:5123 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node0_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --model-loader-extra-config '{"enable_multithread_load":"true","num_threads":64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --max-total-tokens 950000 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --mem-fraction-static 0.85 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --max-running-requests 160 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.15 \
  --quantization slimquant_marlin \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --tokenizer-worker-num 16 \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --enable-dp-attention-local-control-broadcast
```

#### D node 1

说明：`--dist-init-addr` 填写 D node 0 的 IP；D node 1 的 `--host` 使用自身 IP，`--node-rank` 为 `1`。

```bash
unset SGLANG_PD_HIDDEN_POOL_TOKENS
unset SGLANG_PD_HIDDEN_RECV_POOL_TOKENS
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=120
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_DISAGGREGATION_ALL_CP_RANKS_TRANSFER=1
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=1610612736
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_USE_W4A8_MASKED_HIPC=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export NCCL_IB_HCA=shca_0,shca_1,shca_2,shca_3
export NCCL_NET_PLUGIN=shca
export NCCL_PLUGIN_P2P=ib
export NCCL_SOCKET_IFNAME=ib0
export GLOO_SOCKET_IFNAME=ib0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export HSA_USE_SVM=0
export SGLANG_GROUPGEMM=true
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export LD_LIBRARY_PATH=/usr/lib64:/usr/local/lib/python3.10/dist-packages/mooncake:/usr/local/lib/python3.10/dist-packages/mooncake_transfer_engine_shca.libs:${LD_LIBRARY_PATH:-}

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 16 \
  --dp 16 \
  --ep 16 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <D_node0_ip>:5123 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --port 30000 \
  --host <D_node1_ip> \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --served-model-name hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --model-loader-extra-config '{"enable_multithread_load":"true","num_threads":64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --max-total-tokens 950000 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --mem-fraction-static 0.85 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --max-running-requests 160 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.15 \
  --quantization slimquant_marlin \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --moe-runner-backend deep_gemm \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --tokenizer-worker-num 16 \
  --disaggregation-bootstrap-port 8998 \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_3 \
  --enable-dp-attention-local-control-broadcast
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node0_ip>:30000 \
  --decode http://<D_node0_ip>:30000 \
  --host 0.0.0.0 \
  --port 30001 \
  --policy round_robin \
  --health-check-endpoint /v1/models \
  --request-timeout-secs 18000 \
  --worker-startup-timeout-secs 18000
```

### DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel INT4 W4A8 SGLang 0.5.18 BW100 64G 8x DP8EP8 mlx

```bash
export SGLANG_TORCH_PROFILER_DIR=/home/proj_dpsk-v4/profile
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=true
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_USE_AITER_AG=0
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=0
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=0
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_APPLY_CONFIG_BACKUP=none
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=1
export SGLANG_DSV4_HCU_INT8_INDEX_K_CACHE=1
export SGLANG_LIGHTOP_TOPK=1
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=1
export SGLANG_USE_LIGHTOP_EP_SCATTER=1
export SGLANG_USE_LIGHTOP_EP_GATHER=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_OPT_FP8_WO_A_GEMM=0
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_DSPARK_CONFIDENCE_RELAY_LAG_STEPS=2
export SGLANG_DSPARK_OPT_MARKOV_W2_TP_SHARD=1
export SGLANG_DSPARK_ENABLE_MULTI_STREAM=1
export SGLANG_DSPARK_FAST_KERNEL=1
export SGLANG_DSPARK_FAST_SAMPLING=1
export SGLANG_USE_LIGHTOP_W4A8_MARLIN_MOE=false
export SGLANG_USE_W4A8_CONTIGUOUS_HIPC=1
export SGLANG_USE_W4A8_MASKED_HIPC=1

sglang serve \
  --reasoning-parser deepseek-v4 \
  --tool-call-parser deepseekv4 \
  --tp-size 8 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --model-path hygon/DeepSeek-V4-Flash-0731-W4A8-INT4-Channel-Attn-W8A8-INT8-Channel \
  --model-loader-extra-config '{"enable_multithread_load": "true","num_threads": 64}' \
  --trust-remote-code \
  --chunked-prefill-size 32768 \
  --disable-flashinfer-autotune \
  --skip-server-warmup \
  --cuda-graph-max-bs 8 \
  --mem-fraction-static 0.9 \
  --speculative-algorithm DSPARK \
  --speculative-num-steps 1 \
  --speculative-eagle-topk 1 \
  --max-running-requests 128 \
  --enable-metrics \
  --swa-full-tokens-ratio 0.9 \
  --moe-runner-backend deep_gemm \
  --quantization slimquant_marlin \
  --dp 8 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --moe-a2a-backend deepep \
  --speculative-moe-a2a-backend deepep \
  --speculative-moe-runner-backend deep_gemm \
  --tokenizer-worker-num 8
```

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1100 144G 16x PP2TP8 mlx

#### Node 0

~~~bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_0:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_ROCM_USE_AITER_MOE=false
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA=false
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL=false
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER=false
export SGLANG_DISABLED_MODEL_ARCHS=midashenglm
export SGLANG_DEBUG_DSV4_LOAD=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr "<node0_ip>:5000" \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4
~~~

#### Node 1

~~~bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_0:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_ROCM_USE_AITER_MOE=false
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA=false
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL=false
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER=false
export SGLANG_DISABLED_MODEL_ARCHS=midashenglm
export SGLANG_DEBUG_DSV4_LOAD=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr "<node0_ip>:5000" \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4
~~~

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.18 BW1000 64G 32x PP4TP8 mlx

#### Node 0

~~~bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr "<node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 0 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.89 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
~~~

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

~~~bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr "<node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 1 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.89 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
~~~

#### Node 2

~~~bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr "<node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 2 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.89 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
~~~

#### Node 3

~~~bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr "<node0_ip>:5000" \
  --nnodes 4 \
  --node-rank 3 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.89 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
~~~

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1100 144G 16x PP2TP8 mlx

#### Node 0

```bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --host 0.0.0.0 \
  --port <port1>
```

#### Node 1

```bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --host 0.0.0.0 \
  --port <port1>
```

### DeepSeek-V4-Pro-Channel-INT8-w8a8 INT8 W8A8 SGLang 0.5.12 BW1000 64G 32x PP4TP8 mlx

节点 IP、网卡等请按实际环境填写。

#### Node 0

```bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 0 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.90 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
```

#### Node 1

```bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 1 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.90 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
```

#### Node 2

```bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 2 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.90 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
```

#### Node 3

```bash
export GLOO_SOCKET_IFNAME=ens66f1np1
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_TIMEOUT=600000
export TORCH_DIST_INIT_TIMEOUT=60000
export GPU_MAX_HW_QUEUES=2
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_AITER=0
export SGLANG_ROCM_USE_AITER_MOE=0
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_TOPK_IDS_POSTPROCESS=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_FUSED_DPSKV4_QNORM_ROPE_KV_ROPE_QUANT=0
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=0
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0

sglang serve \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 3 \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-INT8-w8a8 \
  --tp 8 \
  --pp-size 4 \
  --attention-backend flashmla \
  --kv-cache-dtype auto \
  --mem-fraction-static 0.90 \
  --chunked-prefill-size 3072 \
  --quantization compressed-tensors \
  --moe-runner-backend triton \
  --cuda-graph-max-bs 128 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 16}'
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.18 BW1100 144G 16x PP2CP8EP8 mlx

DeepEP 配置与专家排布文件须与当前模型及并行配置匹配。

#### Node 0

~~~bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_0:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_ROCM_USE_AITER_MOE=false
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA=false
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL=false
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER=false
export SGLANG_DISABLED_MODEL_ARCHS=midashenglm
export SGLANG_DEBUG_DSV4_LOAD=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=2610612736
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --ep-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr "<node0_ip>:5000" \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.85 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --deepep-config /xxx/ep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --init-expert-location "<path_to_eplb>" \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4
~~~

#### Node 1

`--dist-init-addr` 中的 `<node0_ip>` 请替换为 Node 0 的实际 IP。

~~~bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_0,mlx5_1,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_0:1,mlx5_1:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f0np0
export GLOO_SOCKET_IFNAME=ens61f0np0
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE=false
export SGLANG_OPT_USE_FUSED_HASH_TOPK=true
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_TOPK_TRANSFORM_512_TORCH=false
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK=false
export SGLANG_JIT_DEEPGEMM_PRECOMPILE=0
export SGLANG_ROCM_USE_AITER_MOE=false
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=0
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA=false
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL=false
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER=false
export SGLANG_DISABLED_MODEL_ARCHS=midashenglm
export SGLANG_DEBUG_DSV4_LOAD=0
export SGLANG_APPLY_CONFIG_BACKUP=none
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=2610612736
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --ep-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr "<node0_ip>:5000" \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.85 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --deepep-config /xxx/ep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --init-expert-location "<path_to_eplb>" \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4
~~~

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 16x PP2CP8EP8 mlx

#### Node 0

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=xxxxx
export GLOO_SOCKET_IFNAME=xxxxx
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --trust-remote-code \
  --model-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --ep-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --disable-radix-cache \
  --deepep-config /xxx/ep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --init-expert-location /xxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --host 0.0.0.0 \
  --port <port1>
```

#### Node 1

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=xxxxx
export GLOO_SOCKET_IFNAME=xxxxx
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export TVM_FFI_DISABLE_TORCH_C_DLPACK=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1

sglang serve \
  --trust-remote-code \
  --model-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --ep-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --disable-radix-cache \
  --deepep-config /xxx/ep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --max-total-tokens 1048576 \
  --kv-cache-dtype fp8_e4m3 \
  --init-expert-location /xxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --host 0.0.0.0 \
  --port <port1>
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 16x PP2TP8 mlx

#### Node 0

```bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --kv-cache-dtype fp8_e4m3 \
  --host 0.0.0.0 \
  --port <port1>
```

#### Node 1

```bash
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_TORCH_PROFILER_DIR="/home/work/prof"
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_HEAP_SIZE=3173741824
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export GPU_MAX_HW_QUEUES=2

sglang serve \
  --trust-remote-code \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --pp-size 2 \
  --tp-size 8 \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 1800 \
  --watchdog-timeout 3600 \
  --chunked-prefill-size 16384 \
  --mem-fraction-static 0.93 \
  --max-running-requests 128 \
  --disable-flashinfer-autotune \
  --max-total-tokens 1048576 \
  --tool-call-parser deepseekv4 \
  --reasoning-parser deepseek-v4 \
  --kv-cache-dtype fp8_e4m3 \
  --host 0.0.0.0 \
  --port <port1>
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 16x DP16EP16 mlx [MTTP 212]

#### Node 0

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export HIPBLASLT_TUNING_OVERRIDE_FILE=/XXX/ep16.config
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/XXX/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.89 \
  --trust-remote-code \
  --chunked-prefill-size 16384 \
  --speculative-algo EAGLE \
  --speculative-num-steps 2 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --host 0.0.0.0 \
  --port <port1>
```

#### Node 1

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export HIPBLASLT_TUNING_OVERRIDE_FILE=/XXX/ep16.config
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/XXX/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=128
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path /hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <node0_ip>:<port0> \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.89 \
  --trust-remote-code \
  --chunked-prefill-size 16384 \
  --speculative-algo EAGLE \
  --speculative-num-steps 2 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 2 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --host 0.0.0.0 \
  --port <port1>
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 16x DP16EP16 mlx [MTTP 314]

#### Node 0

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export HIPBLASLT_TUNING_OVERRIDE_FILE=/xxxxx/ep16.config
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=2684354560
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxxxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes 2 \
  --node-rank 0 \
  --dist-init-addr <node0_ip>:<port0>  \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.89 \
  --trust-remote-code \
  --chunked-prefill-size 16384 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 8 \
  --max-running-requests 128 \
  --skip-server-warmup \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --host 0.0.0.0 \
  --port <port1>
```

#### Node 1

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export HIPBLASLT_TUNING_OVERRIDE_FILE=/xxxxx/ep16.config
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=2684354560
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_TOPO_FILE_FORCE=/xxxxx/topo.config
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=ens61f1np1
export GLOO_SOCKET_IFNAME=ens61f1np1
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_FUSED_DPSKV4_SILU_MUL_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes 2 \
  --node-rank 1 \
  --dist-init-addr <node0_ip>:<port0>  \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.89 \
  --trust-remote-code \
  --chunked-prefill-size 16384 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 8 \
  --max-running-requests 128 \
  --skip-server-warmup \
  --moe-a2a-backend deepep \
  --deepep-mode auto \
  --host 0.0.0.0 \
  --port <port1>
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 BW1100 144G 32x PP2CP8EP8+DP16EP16 mlx


以下示例为 PD 部署：P 集群和 D 集群各由 2 个节点组成，每个节点使用 8 张卡，总计 32 张卡。请将节点 IP、网卡名称、DeepEP 配置和 EPLB 文件路径等替换为实际值。

同一 P 集群的主节点和从节点使用相同的 `DIST_INIT_ADDR`，均填写 `<P_node0_ip>:<P_dist_port>`；同一 D 集群的主节点和从节点也使用相同的 `DIST_INIT_ADDR`，均填写 `<D_node0_ip>:<D_dist_port>`。`<P_dist_port>` 和 `<D_dist_port>` 是分布式初始化端口，`<P_service_port>` 和 `<D_service_port>` 是服务监听端口，两类端口不要混用。Router 连接服务监听端口。

#### P node 0

说明：P 主节点使用 `NODE_RANK=0`；
```bash
#!/usr/bin/env bash
set -euo pipefail

export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1

export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export MODEL_PATH="${MODEL_PATH:-hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8}"
export TOKENIZER_PATH="${TOKENIZER_PATH:-${MODEL_PATH}}"
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_IB_GID_INDEX=0
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export NCCL_SOCKET_IFNAME=XXXX
export GLOO_SOCKET_IFNAME=XXXX
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export TP="${TP:-8}"
export PP="${PP:-2}"
export EP_SIZE="${EP_SIZE:-8}"
export NNODES="${NNODES:-2}"
export DIST_INIT_ADDR="${DIST_INIT_ADDR:-<P_node0_ip>:<P_dist_port>}"
export HOST="${HOST:-<current_node_ip>}"
export PORT="${PORT:-<P_service_port>}"
export CHUNKED_PREFILL_SIZE="${CHUNKED_PREFILL_SIZE:-16384}"
export MEM_FRACTION_STATIC="${MEM_FRACTION_STATIC:-0.93}"
export MAX_RUNNING_REQUESTS="${MAX_RUNNING_REQUESTS:-512}"
option+=" --disaggregation-mode prefill "
option+=" --disable-cuda-graph "
# option+=" --disable-radix-cache "
option+=" --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 "
option+=" --skip-server-warmup "

sglang serve  ${option} \
  --model-path "${MODEL_PATH}" \
  --tokenizer-path "${TOKENIZER_PATH}" \
  --tp-size "${TP}" \
  --pp-size "${PP}" \
  --ep-size "${EP_SIZE}" \
  --nnodes "${NNODES}" \
  --node-rank 0 \
  --dist-init-addr "${DIST_INIT_ADDR}" \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static "${MEM_FRACTION_STATIC}" \
  --trust-remote-code \
  --chunked-prefill-size "${CHUNKED_PREFILL_SIZE}" \
  --max-running-requests "${MAX_RUNNING_REQUESTS}" \
  --disable-flashinfer-autotune \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --deepep-config /xxxxx/ep_config.json \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxx/expert_distribution.pt  \ #见上述EPLB配置参考
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --host "${HOST}" \
  --port "${PORT}" \
  "$@"
```

#### P node 1

说明：P 从节点使用 `NODE_RANK=1`；

```bash
#!/usr/bin/env bash
set -euo pipefail

export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1

export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export MODEL_PATH="${MODEL_PATH:-hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8}"
export TOKENIZER_PATH="${TOKENIZER_PATH:-${MODEL_PATH}}"
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_IB_GID_INDEX=0
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export NCCL_SOCKET_IFNAME=XXXX
export GLOO_SOCKET_IFNAME=XXXX
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export TP="${TP:-8}"
export PP="${PP:-2}"
export EP_SIZE="${EP_SIZE:-8}"
export NNODES="${NNODES:-2}"
export DIST_INIT_ADDR="${DIST_INIT_ADDR:-<P_node0_ip>:<P_dist_port>}"
export HOST="${HOST:-<current_node_ip>}"
export PORT="${PORT:-<P_service_port>}"
export CHUNKED_PREFILL_SIZE="${CHUNKED_PREFILL_SIZE:-16384}"
export MEM_FRACTION_STATIC="${MEM_FRACTION_STATIC:-0.93}"
export MAX_RUNNING_REQUESTS="${MAX_RUNNING_REQUESTS:-512}"
option+=" --disaggregation-mode prefill "
option+=" --disable-cuda-graph "
# option+=" --disable-radix-cache "
option+=" --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 "
option+=" --skip-server-warmup "

sglang serve  ${option} \
  --model-path "${MODEL_PATH}" \
  --tokenizer-path "${TOKENIZER_PATH}" \
  --tp-size "${TP}" \
  --pp-size "${PP}" \
  --ep-size "${EP_SIZE}" \
  --nnodes "${NNODES}" \
  --node-rank 1 \
  --dist-init-addr "${DIST_INIT_ADDR}" \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static "${MEM_FRACTION_STATIC}" \
  --trust-remote-code \
  --chunked-prefill-size "${CHUNKED_PREFILL_SIZE}" \
  --max-running-requests "${MAX_RUNNING_REQUESTS}" \
  --disable-flashinfer-autotune \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --deepep-config /xxxxx/ep_config.json \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxx/expert_distribution.pt  \ #见上述EPLB配置参考
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek \
  --host "${HOST}" \
  --port "${PORT}" \
  "$@"
```

#### D node 0

说明：D 主节点使用 `NODE_RANK=0`；

```bash
#!/usr/bin/env bash
set -euo pipefail

export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false

NODE_RANK="${1:-${NODE_RANK:-0}}"
if [[ $# -gt 0 ]]; then
  shift
fi
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export HIPBLASLT_TUNING_OVERRIDE_FILE=/xxx/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export MODEL_PATH="${MODEL_PATH:-hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8}"
export TOKENIZER_PATH="${TOKENIZER_PATH:-${MODEL_PATH}}"
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HSA_ENABLE_COREDUMP=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=XXXXX
export GLOO_SOCKET_IFNAME=XXXXX
export ROCSHMEM_TOPO_FILE_FORCE=/XXXXX/topo.config
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export TP="${TP:-16}"
export PP="${PP:-1}"
export EP_SIZE="${EP_SIZE:-16}"
export DP_SIZE="${DP_SIZE:-16}"
export MOE_DENSE_TP_SIZE="${MOE_DENSE_TP_SIZE:-1}"
export NNODES="${NNODES:-2}"
export DIST_INIT_ADDR="${DIST_INIT_ADDR:-<D_node0_ip>:<D_dist_port>}"
export HOST="${HOST:-<current_node_ip>}"
export PORT="${PORT:-<D_service_port>}"
export SPEC_ALGO="${SPEC_ALGO:-EAGLE}"
export SPEC_NUM_STEPS="${SPEC_NUM_STEPS:-3}"
export SPEC_EAGLE_TOPK="${SPEC_EAGLE_TOPK:-1}"
export SPEC_NUM_DRAFT_TOKENS="${SPEC_NUM_DRAFT_TOKENS:-4}"
export CHUNKED_PREFILL_SIZE="${CHUNKED_PREFILL_SIZE:-16384}"
export MEM_FRACTION_STATIC="${MEM_FRACTION_STATIC:-0.91}"
sglang serve \
  --model-path "${MODEL_PATH}" \
  --tokenizer-path "${TOKENIZER_PATH}" \
  --tp-size "${TP}" \
  --ep-size "${EP_SIZE}" \
  --dp-size "${DP_SIZE}" \
  --moe-dense-tp-size "${MOE_DENSE_TP_SIZE}" \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes "${NNODES}" \
  --node-rank "${NODE_RANK}" \
  --dist-init-addr "${DIST_INIT_ADDR}" \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static "${MEM_FRACTION_STATIC}" \
  --trust-remote-code \
  --chunked-prefill-size "${CHUNKED_PREFILL_SIZE}" \
  --speculative-algo "${SPEC_ALGO}" \
  --speculative-num-steps "${SPEC_NUM_STEPS}" \
  --speculative-eagle-topk "${SPEC_EAGLE_TOPK}" \
  --speculative-num-draft-tokens "${SPEC_NUM_DRAFT_TOKENS}" \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 \
  --skip-server-warmup \
  --host "${HOST}" \
  --port "${PORT}" \
  "$@"
```

#### D node 1

说明：D 从节点使用 `NODE_RANK=1`；

```bash
#!/usr/bin/env bash
set -euo pipefail

export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false

NODE_RANK="${1:-${NODE_RANK:-1}}"
if [[ $# -gt 0 ]]; then
  shift
fi
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1800
export HIPBLASLT_TUNING_OVERRIDE_FILE=/xxx/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export MODEL_PATH="${MODEL_PATH:-hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8}"
export TOKENIZER_PATH="${TOKENIZER_PATH:-${MODEL_PATH}}"
export HIP_VISIBLE_DEVICES="${HIP_VISIBLE_DEVICES:-0,1,2,3,4,5,6,7}"
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HSA_ENABLE_COREDUMP=1
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=XXXXX
export GLOO_SOCKET_IFNAME=XXXXX
export ROCSHMEM_TOPO_FILE_FORCE=/XXXXX/topo.config
export ROCSHMEM_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export MC_ALLOWED_IBV_DEVICES=mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9
export NCCL_IB_HCA=mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx5_6:1,mlx5_7:1,mlx5_8:1,mlx5_9:1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_ROCM_USE_AITER_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGLANG_ENABLE_HEALTH_ENDPOINT_GENERATION=0
export TP="${TP:-16}"
export PP="${PP:-1}"
export EP_SIZE="${EP_SIZE:-16}"
export DP_SIZE="${DP_SIZE:-16}"
export MOE_DENSE_TP_SIZE="${MOE_DENSE_TP_SIZE:-1}"
export NNODES="${NNODES:-2}"
export DIST_INIT_ADDR="${DIST_INIT_ADDR:-<D_node0_ip>:<D_dist_port>}"
export HOST="${HOST:-<current_node_ip>}"
export PORT="${PORT:-<D_service_port>}"
export SPEC_ALGO="${SPEC_ALGO:-EAGLE}"
export SPEC_NUM_STEPS="${SPEC_NUM_STEPS:-3}"
export SPEC_EAGLE_TOPK="${SPEC_EAGLE_TOPK:-1}"
export SPEC_NUM_DRAFT_TOKENS="${SPEC_NUM_DRAFT_TOKENS:-4}"
export CHUNKED_PREFILL_SIZE="${CHUNKED_PREFILL_SIZE:-16384}"
export MEM_FRACTION_STATIC="${MEM_FRACTION_STATIC:-0.91}"
sglang serve \
  --model-path "${MODEL_PATH}" \
  --tokenizer-path "${TOKENIZER_PATH}" \
  --tp-size "${TP}" \
  --ep-size "${EP_SIZE}" \
  --dp-size "${DP_SIZE}" \
  --moe-dense-tp-size "${MOE_DENSE_TP_SIZE}" \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --nnodes "${NNODES}" \
  --node-rank "${NODE_RANK}" \
  --dist-init-addr "${DIST_INIT_ADDR}" \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static "${MEM_FRACTION_STATIC}" \
  --trust-remote-code \
  --chunked-prefill-size "${CHUNKED_PREFILL_SIZE}" \
  --speculative-algo "${SPEC_ALGO}" \
  --speculative-num-steps "${SPEC_NUM_STEPS}" \
  --speculative-eagle-topk "${SPEC_EAGLE_TOPK}" \
  --speculative-num-draft-tokens "${SPEC_NUM_DRAFT_TOKENS}" \
  --disable-flashinfer-autotune \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency \
  --disaggregation-mode decode \
  --disaggregation-ib-device mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8,mlx5_9 \
  --skip-server-warmup \
  --host "${HOST}" \
  --port "${PORT}" \
  "$@"
```

#### Router

Router 只需填写 P node 0 和 D node 0（即 P/D rank 0）的服务地址，多节点中的其他节点无需填写。

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<P_service_port>" \
  --decode "http://<D_node0_ip>:<D_service_port>" \
  --policy cache_aware \
  --port 30001
```

### DeepSeek-V4-Pro-Channel-FP8-w8a8 FP8 W8A8 SGLang 0.5.12 scaleX40-3G 144G 32x PP2CP8EP8+DP16EP16 shca

#### P node 0

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
export HIP_VISIBLE_DEVICES=0,1,2,3
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_BUFFER_EXTRA_SIZE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export LD_LIBRARY_PATH=/usr/lib64:${LD_LIBRARY_PATH:-}
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3173741824
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 0 \
  --host <P_node0_ip> \
  --port <port1> \
  --tp-size 8 \
  --pp-size 2 \
  --ep-size 8 \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.93 \
  --chunked-prefill-size 16384 \
  --disable-flashinfer-autotune \
  --deepep-config /xxxxx/deepep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxxxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek
```

#### P node 1

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
export HIP_VISIBLE_DEVICES=0,1,2,3
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_BUFFER_EXTRA_SIZE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export LD_LIBRARY_PATH=/usr/lib64:${LD_LIBRARY_PATH:-}
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3173741824
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 1 \
  --host <P_node1_ip> \
  --port <port1> \
  --tp-size 8 \
  --pp-size 2 \
  --ep-size 8 \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.93 \
  --chunked-prefill-size 16384 \
  --disable-flashinfer-autotune \
  --deepep-config /xxxxx/deepep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxxxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek
```

#### P node 2

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
export HIP_VISIBLE_DEVICES=0,1,2,3
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_BUFFER_EXTRA_SIZE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export LD_LIBRARY_PATH=/usr/lib64:${LD_LIBRARY_PATH:-}
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3173741824
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 2 \
  --host <P_node2_ip> \
  --port <port1> \
  --tp-size 8 \
  --pp-size 2 \
  --ep-size 8 \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.93 \
  --chunked-prefill-size 16384 \
  --disable-flashinfer-autotune \
  --deepep-config /xxxxx/deepep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxxxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek
```

#### P node 3

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export SGLANG_HEALTH_CHECK_TIMEOUT=1000
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export LD_LIBRARY_PATH=/usr/lib64:$LD_LIBRARY_PATH
export HIP_VISIBLE_DEVICES=0,1,2,3
export ROCSHMEM_IPC_MNVL=1
export DEEP_EP_NORMAL_MNVL=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export HIP_BUFFER_EXTRA_SIZE=0
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export LD_LIBRARY_PATH=/usr/lib64:${LD_LIBRARY_PATH:-}
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export GPU_MAX_HW_QUEUES=2
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export SGLANG_KVALLOC_KERNEL=1
export SGLANG_SET_CPU_AFFINITY=1
export HIP_KERNEL_BATCH_CEILING=100
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_HEAP_SIZE=3173741824
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export MC_ALLOWED_IBV_DEVICES=shca_0,shca_1,shca_2,shca_4

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <P_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 3 \
  --host <P_node3_ip> \
  --port <port1> \
  --tp-size 8 \
  --pp-size 2 \
  --ep-size 8 \
  --disaggregation-mode prefill \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --disable-cuda-graph \
  --skip-server-warmup \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.93 \
  --chunked-prefill-size 16384 \
  --disable-flashinfer-autotune \
  --deepep-config /xxxxx/deepep_config.json \
  --enable-nsa-prefill-context-parallel \
  --nsa-prefill-cp-mode round-robin-split \
  --moe-a2a-backend deepep \
  --deepep-mode normal \
  --init-expert-location  /xxxxx/expert_distribution.pt \
  --ep-dispatch-algorithm static \
  --ep-num-redundant-experts 8 \
  --eplb-algorithm deepseek
```

#### D node 0

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HIPBLASLT_TUNING_OVERRIDE_FILE=/mnt/rep/hyq/DeepSeek-V4-Pro/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 0 \
  --host <D_node0_ip> \
  --port <port1> \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --chunked-prefill-size 16384 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.91 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency
```

#### D node 1

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HIPBLASLT_TUNING_OVERRIDE_FILE=/mnt/rep/hyq/DeepSeek-V4-Pro/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 1 \
  --host <D_node1_ip> \
  --port <port1> \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --chunked-prefill-size 16384 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.91 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency
```

#### D node 2

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HIPBLASLT_TUNING_OVERRIDE_FILE=/mnt/rep/hyq/DeepSeek-V4-Pro/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 2 \
  --host <D_node2_ip> \
  --port <port1> \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --chunked-prefill-size 16384 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.91 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency
```

#### D node 3

```bash
export SGLANG_DSV4_REQUEST_SCOPED_C128_STATE=true
export SGLANG_OPT_USE_ONLINE_COMPRESS=false
export SGLANG_DISAGGREGATION_WAITING_TIMEOUT=1800
export PYTORCH_ALLOC_CONF=expandable_segments:True
export SGLANG_DSV4_PD_PREFILL_USE_FULL_TOKEN_POOL=true
export SGLANG_LIGHTOP_KVALLOC_KERNEL=1
export ROCSHMEM_GDR_DISABLE_XDP=1
export TRITON_HIP_CLANG_PATH=/opt/dtk/aillvm/bin/clang-18
export SGLANG_LIGHTOP_TOPK=true
export SGLANG_OPT_USE_MULTI_STREAM_OVERLAP=false
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export SGLANG_HEALTH_CHECK_TIMEOUT=10000
export HIPBLASLT_TUNING_OVERRIDE_FILE=/mnt/rep/hyq/DeepSeek-V4-Pro/ep16.config
export SGLANG_NCCL_ALL_GATHER_IN_OVERLAP_SCHEDULER_SYNC_BATCH=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HSA_ENABLE_COREDUMP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=60
export ROCSHMEM_HEAP_SIZE=3173741824
export ROCSHMEM_GDA_NUM_QPS_DEFAULT_CTX=288
export NCCL_IB_DISABLE=1
export MC_IB_GID_INDEX=0
export MC_ENABLE_DEST_DEVICE_AFFINITY=1
export NCCL_SOCKET_IFNAME=em1
export GLOO_SOCKET_IFNAME=em1
export ROCSHMEM_IB_GID_INDEX=0
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=64
export ROCSHMEM_IPC_MNVL=1
export HIP_BUFFER_EXTRA_SIZE=0
export SGLANG_SET_CPU_AFFINITY=1
export SGLANG_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export GLIBC_TUNABLES=glibc.rtld.optional_static_tls=0x40000
export HIP_KERNEL_BATCH_CEILING=100
export GPU_FORCE_BLIT_COPY_SIZE=16
export HSA_KERNARG_POOL_SIZE=8388608
export ROC_AQL_QUEUE_SIZE=131072
export SGLANG_ENABLE_SPEC_V2=1
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_OPT_CAT=1
export SGLANG_USE_FUSED_MLA_CAT=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_LINEAR_BF16_FP32_USE_BLASLT=1
export SGLANG_ROCM_USE_AITER_TILELANG_MHC=1
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_USE_FP8_W8A8_MOE=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGL_CHUNKED_PREFIX_CACHE_THRESHOLD=0
export SGLANG_DISAGGREGATION_BOOTSTRAP_TIMEOUT=1200
export SGLANG_OPT_USE_FUSED_STORE_CACHE="${SGLANG_OPT_USE_FUSED_STORE_CACHE:-false}"
export SGLANG_OPT_USE_FUSED_HASH_TOPK="${SGLANG_OPT_USE_FUSED_HASH_TOPK:-true}"
export SGLANG_OPT_SWIGLU_CLAMP_FUSION="${SGLANG_OPT_SWIGLU_CLAMP_FUSION:-false}"
export SGLANG_TOPK_TRANSFORM_512_TORCH="${SGLANG_TOPK_TRANSFORM_512_TORCH:-false}"
export SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK="${SGLANG_OPT_USE_JIT_KERNEL_FUSED_TOPK:-false}"
export SGLANG_ROCM_USE_AITER_MOE="${SGLANG_ROCM_USE_AITER_MOE:-false}"
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA="${SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA:-0}"
export SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA="${SGLANG_DSV4_SPLIT_HCA_NONSPARSE_MLA:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL="${SGLANG_DSV4_SPARSE_PREFILL_SINGLE_CALL:-false}"
export SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER="${SGLANG_DSV4_SPARSE_PREFILL_TRITON_GATHER:-false}"
export SGLANG_JIT_DEEPGEMM_PRECOMPILE="${SGLANG_JIT_DEEPGEMM_PRECOMPILE:-0}"
export SGLANG_DISABLED_MODEL_ARCHS="${SGLANG_DISABLED_MODEL_ARCHS:-midashenglm}"
export SGLANG_DEBUG_DSV4_LOAD="${SGLANG_DEBUG_DSV4_LOAD:-0}"
export SGLANG_APPLY_CONFIG_BACKUP="${SGLANG_APPLY_CONFIG_BACKUP:-none}"
export SGLANG_USE_LIGHTOP_EP_SCATTER=false
export SGLANG_USE_LIGHTOP_EP_GATHER=false
export SGLANG_USE_LIGHTOP_EP_MOE_ALIGN=false

sglang serve \
  --model-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --tokenizer-path hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8 \
  --trust-remote-code \
  --dist-init-addr <D_node0_ip>:<port0> \
  --nnodes 4 \
  --node-rank 3 \
  --host <D_node3_ip> \
  --port <port1> \
  --tp-size 16 \
  --ep-size 16 \
  --dp-size 16 \
  --moe-dense-tp-size 1 \
  --enable-dp-attention \
  --enable-dp-lm-head \
  --disaggregation-mode decode \
  --disaggregation-ib-device shca_0,shca_1,shca_2,shca_4 \
  --cuda-graph-max-bs 16 \
  --max-running-requests 256 \
  --skip-server-warmup \
  --chunked-prefill-size 16384 \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --mem-fraction-static 0.91 \
  --speculative-algo EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --disable-flashinfer-autotune \
  --context-length 1048576 \
  --moe-a2a-backend deepep \
  --deepep-mode low_latency
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill "http://<P_node0_ip>:<port1>" \
  --decode "http://<D_node0_ip>:<port1>" \
  --request-timeout-secs 600 \
  --host 0.0.0.0 \
  --port 30001 \
  --prometheus-port 29001
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你好，请介绍一下你自己。"},
    ],
    max_tokens=2048,
)

print(response.choices[0].message.content)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/DeepSeek-V4-Flash-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```

### PD 分离

PD 分离模式下，客户端请求发送到 SGLang Router，而非直接发送到 P/D 节点。示例中 Router 端口为 `30001`。

```python
from openai import OpenAI

client = OpenAI(base_url="http://<router_ip>:30001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8",
    messages=[
        {"role": "user", "content": "你好"},
    ],
    max_tokens=2048,
)

print(response.choices[0].message.content)
```

```bash
curl "http://<router_ip>:30001/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/DeepSeek-V4-Pro-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128}'
```
