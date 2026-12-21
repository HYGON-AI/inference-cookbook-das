# DeepSeek-V4.1 on SGLang

## 模型简介

本文介绍 DeepSeek-V4.1-Flash 的 Channel FP8 W8A8 权重在单机 8 张 BW1100 上的部署方式。两套 IFB 配置均可独立完成 Prefill 和 Decode，同一组卡只需启动其中一套。

- **CP8EP8** 适合长输入、短输出。8 张卡交错处理同一条长序列，Prefill 分块为 32,768 个 token。
- **DP8EP8** 适合并发生成。启用 DP Attention、DP LM Head 和 DSpark，草稿块大小为 5。全局 Prefill 分块为 2,048 个 token，每个 DP rank 为 256。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | ----------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8) | FP8 W8A8 | [custom](../custom_docker_images.md) | BW1100 | 144G | 8 | CP8EP8 | mlx | [**`>_`**](#deepseek-v41-flash-1214-channel-fp8-w8a8-fp8-w8a8-sglang-custom-bw1100-144g-8x-cp8ep8-mlx) |
|  | FP8 W8A8 | [custom](../custom_docker_images.md) | BW1100 | 144G | 8 | DP8EP8 | mlx | [**`>_`**](#deepseek-v41-flash-1214-channel-fp8-w8a8-fp8-w8a8-sglang-custom-bw1100-144g-8x-dp8ep8-mlx) |

## 环境准备

两套配置共用 DeepSeek-V4.1-Flash-1214 的 HCU SGLang 定制镜像（Ubuntu 22.04、DTK 26.10、Python 3.12）。

该仓库使用 HTTP。请仅在可信网络中拉取镜像，并确认宿主机 Docker 的 [`insecure-registries`](https://docs.docker.com/reference/cli/dockerd/#insecure-registries) 已包含 `42.228.13.241:5000`。

```bash
docker pull 42.228.13.241:5000/hcu/base_env/sglang:0.5.22-ubuntu22.04-dtk2610-py3.12-20261215-2203
```

拉取结果中的 `Digest` 应为 `sha256:24be83937f44083ed4faadf2eef4e51d1fc455a0185df128b8a944d1838513e9`。

- 创建容器时添加 `--cap-add SYS_NICE`，允许 Engram 查询 NUMA 内存策略。两张 Engram 表共占用约 189 GiB 主机内存，权重加载和服务进程还需额外内存。
- 1214 版对 `wo_a`、`mtp.2.markov_head.head` 和 `head` 使用 FP8 量化，`mtp.2.markov_head.embed` 保留 BF16。
- 按本机[网卡配置](../../troubleshooting/common-issues.md#ib网卡)修改 `NCCL_SOCKET_IFNAME`、`GLOO_SOCKET_IFNAME` 和 `NCCL_IB_HCA`。

## 启动命令

以下两套配置用于文本推理，沿用模型的原生上下文长度。在容器工作目录中任选一套命令执行。请确保 `hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8/` 下的配置、分词器、权重索引和 48 个分片均可读。切换配置前先停服，再用新终端进入同一目录。

### DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 FP8 W8A8 SGLang custom BW1100 144G 8x CP8EP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export OMP_NUM_THREADS=4
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1
export no_proxy=127.0.0.1,localhost
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_IFNAME=ens66f1np1
export HSA_KERNARG_POOL_SIZE=8388608
export NCCL_IB_HCA=mlx5_0,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8
export NCCL_SIMPLE_CHANNELS=32
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_PLUGINS=hcu
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=90
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_USE_AITER_AG=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_HCU_MEGA_MOE_RUNTIME=deep_gemm
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_USE_LIGHTOP_PAGED_MQA_LOGITS_FP4=1
export SGLANG_USE_LIGHTOP_DSV41_PAGED_INDEXER=1
export SGLANG_HCU_FUSED_MHC_BOUNDARY=1
export SGLANG_HCU_ROCBLAS_NN=1
export SGLANG_LIGHTOP_DEQUANTIZE_K_CACHE_PAGED=1
export SGLANG_ENABLE_DSV41_ENGRAM_HOST_TABLE=1
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=4096
export SGLANG_HCU_DSV41_BF16_MAIN_PROJ_PREPACK=1
export SGLANG_OPT_DSV41_CP_LOCAL_COMPRESSOR_PROJECTION=1
export SGLANG_DSV4_CP_OUTPUT_INPLACE=1
export SGLANG_DSV4_CP_OUTPUT_INPLACE_MAX_CYCLE=128
export SGLANG_DSV4_HC_BF16X3_MIN_ROWS=128
export SGLANG_LPLB_HIP_SOLVER=device

sglang serve \
  --model-path hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 \
  --served-model-name hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 \
  --host 127.0.0.1 \
  --dist-init-addr 127.0.0.1:23170 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-dp-size 1 \
  --attn-cp-size 8 \
  --enable-prefill-cp \
  --cp-strategy interleave \
  --chunked-prefill-size 32768 \
  --max-prefill-tokens 32768 \
  --max-running-requests 8 \
  --mem-fraction-static 0.89 \
  --cuda-graph-max-bs-decode 8 \
  --enable-decoder-swa-bounded-replay \
  --moe-a2a-backend megamoe \
  --cuda-graph-backend-prefill disabled \
  --disable-radix-cache \
  --skip-server-warmup \
  --reasoning-parser auto \
  --tool-call-parser auto \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --trust-remote-code
```

### DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 FP8 W8A8 SGLang custom BW1100 144G 8x DP8EP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export OMP_NUM_THREADS=4
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1
export no_proxy=127.0.0.1,localhost
export NCCL_SOCKET_IFNAME=ens66f1np1
export GLOO_SOCKET_IFNAME=ens66f1np1
export HSA_KERNARG_POOL_SIZE=8388608
export NCCL_IB_HCA=mlx5_0,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_6,mlx5_7,mlx5_8
export NCCL_SIMPLE_CHANNELS=32
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export HSA_USERPTR_FOR_PAGED_MEM=0
export SGLANG_PLUGINS=hcu
export SGLANG_UVICORN_WORKER_HEALTHCHECK_TIMEOUT=90
export SGLANG_OPT_SWIGLU_CLAMP_FUSION=false
export SGLANG_USE_AITER_AG=0
export SGLANG_USE_LIGHTOP=1
export SGLANG_USE_LIGHTOP_GROUP_FP8_QUANT=1
export SGLANG_USE_DEEPGEMM_MOE=1
export SGLANG_HCU_MEGA_MOE_RUNTIME=deep_gemm
export SGLANG_USE_DPSKV4_LIGHTOP_QUANT_K_CACHE=1
export SGLANG_USE_DPSKV4_LIGHTOP_RMSNORM=1
export SGLANG_DSV4_SPLIT_PREFILL_DECODE_MLA=1
export SGLANG_OPT_FLASHMLA_SPARSE_PREFILL=1
export SGLANG_DEEPEP_NUM_MAX_DISPATCH_TOKENS_PER_RANK=256
export SGLANG_USE_LIGHTOP_PAGED_MQA_LOGITS_FP4=1
export SGLANG_USE_LIGHTOP_DSV41_PAGED_INDEXER=1
export SGLANG_HCU_FUSED_MHC_BOUNDARY=1
export SGLANG_HCU_ROCBLAS_NN=1
export SGLANG_LIGHTOP_DEQUANTIZE_K_CACHE_PAGED=1
export SGLANG_ENABLE_DSV41_ENGRAM_HOST_TABLE=1
export SGLANG_RAGGED_VERIFY_MODE=static
export SGLANG_OPT_DEEPGEMM_MEGA_MOE_NUM_MAX_TOKENS_PER_RANK=256
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export SGLANG_OPT_DSV41_SMALL_OP_FUSION=1
export SGLANG_HCU_SHARED_COMBINE_OVERLAP=1

sglang serve \
  --model-path hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 \
  --served-model-name hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 \
  --host 127.0.0.1 \
  --dist-init-addr 127.0.0.1:23270 \
  --tp-size 8 \
  --ep-size 8 \
  --attn-dp-size 8 \
  --enable-dp-attention-local-control-broadcast \
  --enable-dp-lm-head \
  --speculative-algorithm DSPARK \
  --speculative-dspark-block-size 5 \
  --speculative-moe-a2a-backend megamoe \
  --chunked-prefill-size 2048 \
  --max-running-requests 256 \
  --mem-fraction-static 0.85 \
  --cuda-graph-max-bs-decode 32 \
  --tokenizer-worker-num 1 \
  --moe-a2a-backend megamoe \
  --cuda-graph-backend-prefill disabled \
  --disable-radix-cache \
  --skip-server-warmup \
  --reasoning-parser auto \
  --tool-call-parser auto \
  --dist-timeout 10000 \
  --watchdog-timeout 3600 \
  --trust-remote-code
```

## API 调用

### IFB

服务就绪后，在同一容器的另一个终端中任选一种方式验证。预期回答为 `391`。

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")
response = client.chat.completions.create(
    model="hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8",
    messages=[{"role": "user", "content": "计算 17 × 23，只回答结果。"}],
    temperature=0,
    max_tokens=768,
    extra_body={"chat_template_kwargs": {"thinking": False, "enable_thinking": False}},
)

print(response.choices[0].message.content)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8",
    "messages": [{"role": "user", "content": "计算 17 × 23，只回答结果。"}],
    "temperature": 0,
    "max_tokens": 768,
    "chat_template_kwargs": {"thinking": false, "enable_thinking": false}
  }'
```
