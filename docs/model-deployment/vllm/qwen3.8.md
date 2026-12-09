# Qwen3.8 on vLLM

## 模型简介

Qwen3.8 系列模型面向长上下文推理与工具调用场景，支持 vLLM 部署。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | -------- | -------- |
| [Qwen/Qwen3.8-Flash-Next](https://www.modelscope.cn/models/Qwen/Qwen3.8-Flash-Next) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | IFB | [**`>_`**](#qwen38-flash-next-ifb-bw1100-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | IFB | [**`>_`**](#qwen38-flash-next-ifb-bw1000-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | IFB | [**`>_`**](#qwen38-flash-next-ifb-k100_ai-8x-vllm-0281) |
| [hygon/Qwen3.8-Flash-Next-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.8-Flash-Next-Channel-FP8) | FP8 | 0.28.1 | BW1100 | 144G | 2 | IFB | [**`>_`**](#qwen38-flash-next-channel-fp8-ifb-bw1100-2x-vllm-0281) |
|  | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | IFB | [**`>_`**](#qwen38-flash-next-channel-fp8-ifb-bw110096g-4x-vllm-0281) |
| [hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8) | W8A8 | 0.28.1 | BW1100 | 144G | 2 | IFB | [**`>_`**](#qwen38-flash-next-channel-int8-w8a8-ifb-bw1100-2x-vllm-0281) |
|  | W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | IFB | [**`>_`**](#qwen38-flash-next-channel-int8-w8a8-ifb-bw110096g-4x-vllm-0281) |
|  | W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | IFB | [**`>_`**](#qwen38-flash-next-channel-int8-w8a8-ifb-bw1000-4x-vllm-0281) |
|  | W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | IFB | [**`>_`**](#qwen38-flash-next-channel-int8-w8a8-ifb-k100_ai-4x-vllm-0281) |
| [hygon/Qwen3.8-Flash-Next-Mixed-w4a8](https://www.modelscope.cn/models/hygon/Qwen3.8-Flash-Next-Mixed-w4a8) | W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | IFB | [**`>_`**](#qwen38-flash-next-mixed-w4a8-ifb-bw1100-2x-vllm-0281) |
|  | W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | IFB | [**`>_`**](#qwen38-flash-next-mixed-w4a8-ifb-bw1000-4x-vllm-0281) |
|  | W4A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | IFB | [**`>_`**](#qwen38-flash-next-mixed-w4a8-ifb-k100_ai-4x-vllm-0281) |
| [Qwen/Qwen3.8-27B](https://www.modelscope.cn/models/Qwen/Qwen3.8-27B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen38-27b-ifb-bw1100-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-bw1000-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-bw100-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-k100_ai-2x-vllm-0281) |
|  | BF16 |  [0.21](../docker_images.md) | BW1100 | 144G | 1 | IFB | [**`>_`**](#qwen38-27b-ifb-bw1100-1x-vllm-021) |
|  | BF16 |  [0.21](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-bw1000-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-k100_ai-2x-vllm-021) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-ifb-bw1000-2x-vllm-018-hotfix) |
| [hygon/Qwen3.8-27B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.8-27B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-fp8-ifb-bw1100-1x-vllm-0281) |
| [hygon/Qwen3.8-27B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.8-27B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1100-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1000-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw100-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-k100_ai-2x-vllm-0281) |
|  | W8A8 |  [0.21](../docker_images.md) | BW1100 | 144G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1100-1x-vllm-021) |
|  | W8A8 | 0.21 | BW1000 | 64G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1000-1x-vllm-021) |
|  | W8A8 | 0.21 | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1000-2x-vllm-021) |
|  | W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-k100_ai-2x-vllm-021) |
|  | W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1000-1x-vllm-018-hotfix) |
|  | W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen38-27b-channel-int8-w8a8-ifb-bw1000-2x-vllm-018-hotfix) |



### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Qwen3.8-27B-Channel-FP8`、`hygon/Qwen3.8-Flash-Next-Channel-FP8`。

### 启动前页缓存清理（Qwen3.8-Flash-Next INT8 / W4A8）

部署 `hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8` 和 `hygon/Qwen3.8-Flash-Next-Mixed-w4a8` 模型时，由于启用了 `--engram-config.cpu_offload=true`，服务启动阶段需要为 PLE（Per-Layer Embedding）表在宿主机内存中分配大容量锁页内存（Pinned Memory，4 卡场景下各 rank 合计约需 205 GB）。若对应 NUMA 节点的物理内存被文件页缓存（Page Cache，尤其是模型权重文件读取后残留的缓存）大量占用，可能导致锁页内存分配失败或触发 OOM。

建议在启动服务前执行以下脚本清理页缓存：

- **默认模式（推荐）**：仅通过 `posix_fadvise(POSIX_FADV_DONTNEED)` 释放指定模型权重文件的页缓存，对同节点其他进程影响较小。
- **`--all` 模式**：在清理模型权重页缓存的基础上额外释放整机页缓存（`drop_caches=1`，需要 `root` 权限；不会丢失数据，但会清空宿主机其他文件的页缓存）。
- **清理后检查**：请结合所使用加速卡所属的 NUMA 节点查看 `free` 内存（常见 8 卡双路服务器中，0–3 号卡通常对应 `node 0`，4–7 号卡对应 `node 1`），4 卡部署场景建议对应 NUMA 节点空闲内存不少于 `230000 MB`（约 230 GB）。

将以下内容保存为 `clean_page_cache.sh`：

```bash
#!/usr/bin/env bash
# 启动 Qwen3.8-Flash-Next（INT8 / W4A8）模型前清理页缓存，
# 为 CPU Offload 的 PLE 表锁页内存分配（4 卡场景合计约 205 GB）预留充足的 NUMA 节点空闲内存。
#
# 用法:
#   bash clean_page_cache.sh <MODEL_DIR>          # 仅释放指定模型权重文件的页缓存（推荐）
#   bash clean_page_cache.sh <MODEL_DIR> --all    # 额外释放整机页缓存（需要 root 权限）
#   bash clean_page_cache.sh --all                # 仅释放整机页缓存（需要 root 权限）
#
# 也可通过环境变量指定模型目录:
#   MODEL_DIR=/path/to/model bash clean_page_cache.sh [--all]

set -euo pipefail

MODEL_DIR="${MODEL_DIR:-}"
DROP_ALL=false

usage() {
  cat <<'EOF'
用法:
  bash clean_page_cache.sh <MODEL_DIR> [--all]
  MODEL_DIR=/path/to/model bash clean_page_cache.sh [--all]
  bash clean_page_cache.sh --all

选项:
  <MODEL_DIR>   本地模型权重目录（包含 *.safetensors 文件）
  --all         额外清理整机页缓存（echo 1 > /proc/sys/vm/drop_caches，需要 root 权限）
  -h, --help    显示帮助信息
EOF
}

for arg in "$@"; do
  case "$arg" in
    --all)
      DROP_ALL=true
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      echo "错误: 未知参数 '$arg'" >&2
      usage >&2
      exit 1
      ;;
    *)
      MODEL_DIR="$arg"
      ;;
  esac
done

if [ -z "$MODEL_DIR" ] && [ "$DROP_ALL" = false ]; then
  echo "错误: 请指定模型权重目录 <MODEL_DIR> 或使用 --all 参数。" >&2
  usage >&2
  exit 1
fi

show_free() {
  echo "[$1] NUMA 节点空闲内存:"
  if command -v numactl >/dev/null 2>&1; then
    numactl --hardware | grep -E "^node [0-9]+ (size|free)" || true
  else
    echo "提示: 未检测到 numactl，以下为整机内存概览（free -m）:"
    free -m
  fi
}

show_free "清理前"

if [ -n "$MODEL_DIR" ]; then
  if [ ! -d "$MODEL_DIR" ]; then
    echo "错误: 模型目录不存在: $MODEL_DIR" >&2
    exit 1
  fi

  echo "正在释放模型权重页缓存: $MODEL_DIR"
  MODEL_DIR="$MODEL_DIR" python3 - <<'EOF'
import glob
import os
import sys

model_dir = os.environ["MODEL_DIR"]
files = sorted(glob.glob(os.path.join(model_dir, "*.safetensors")))
if not files:
    print(f"警告: 目录 {model_dir} 下未找到 *.safetensors 文件", file=sys.stderr)
    sys.exit(0)

for path in files:
    fd = os.open(path, os.O_RDONLY)
    try:
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    finally:
        os.close(fd)

print(f"已释放 {len(files)} 个 safetensors 文件的页缓存。")
EOF
fi

if [ "$DROP_ALL" = true ]; then
  if [ "$(id -u)" -ne 0 ]; then
    echo "警告: --all 需要 root 权限，已跳过整机页缓存清理。" >&2
  else
    echo "正在释放整机页缓存 (drop_caches=1)..."
    sync
    echo 1 > /proc/sys/vm/drop_caches
  fi
fi

show_free "清理后"
```

执行示例：

```bash
# 仅清理指定模型权重目录的页缓存（推荐）
bash clean_page_cache.sh /path/to/Qwen3.8-Flash-Next-Channel-INT8-w8a8

# 若清理后对应 NUMA 节点空闲内存仍不足 230000 MB，可加 --all 清理整机页缓存（需 root 权限）
sudo bash clean_page_cache.sh /path/to/Qwen3.8-Flash-Next-Channel-INT8-w8a8 --all
```

## 启动命令

### Qwen3.8-Flash-Next IFB BW1100 8x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_QSA_BACKEND=triton
vllm serve Qwen/Qwen3.8-Flash-Next \
  --trust-remote-code \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --tensor-parallel-size 8 \
  --moe-backend aiter \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 80 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next IFB BW1000 8x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1
vllm serve Qwen/Qwen3.8-Flash-Next \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 80 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --engram-config.cpu_offload=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next IFB K100_AI 8x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.8-Flash-Next \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 80 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --engram-config.cpu_offload=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --reasoning-parser qwen3 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.85
```

### Qwen3.8-Flash-Next-Channel-FP8 IFB BW1100 2x vLLM 0.28.1

启动环境不要预设 `VLLM_KV_CACHE_LAYOUT=HND`，由后端选择支持的布局。

```bash

vllm serve hygon/Qwen3.8-Flash-Next-Channel-FP8 \
  --trust-remote-code \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --gpu-memory-utilization 0.92 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Channel-FP8 IFB BW1100（96G） 4x vLLM 0.28.1

```bash
vllm serve hygon/Qwen3.8-Flash-Next-Channel-FP8 \
  --trust-remote-code \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --gpu-memory-utilization 0.92 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Channel-INT8-w8a8 IFB BW1100 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8 \
  -tp 2 \
  --moe-backend aiter \
  --dtype bfloat16 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Channel-INT8-w8a8 IFB BW1100（96G） 4x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8 \
  --tensor-parallel-size 4 \
  --moe-backend aiter \
  --dtype bfloat16 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Channel-INT8-w8a8 IFB BW1000 4x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8 \
  -tp 4 \
  --moe-backend aiter \
  --dtype bfloat16 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Channel-INT8-w8a8 IFB K100_AI 4x vLLM 0.28.1

```bash
export VLLM_HCU_USE_AITER_MOE_SHUFFLE=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.8-Flash-Next-Channel-INT8-w8a8 \
  --tensor-parallel-size 4 \
  --moe-backend triton \
  --dtype bfloat16 \
  --trust-remote-code \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.80
```

### Qwen3.8-Flash-Next-Mixed-w4a8 IFB BW1100 2x vLLM 0.28.1

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=3600
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve hygon/Qwen3.8-Flash-Next-Mixed-w4a8 \
  -tp 1 \
  --enable-expert-parallel \
  --moe-backend aiter \
  -dp 2 \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Mixed-w4a8 IFB BW1000 4x vLLM 0.28.1
```bash
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_ENGINE_READY_TIMEOUT_S=3600

vllm serve hygon/Qwen3.8-Flash-Next-Mixed-w4a8 \
  -tp 1 \
  --enable-expert-parallel \
  --moe-backend aiter \
  -dp 4 \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-Flash-Next-Mixed-w4a8 IFB K100_AI 4x vLLM 0.28.1

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=3600
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.8-Flash-Next-Mixed-w4a8 \
  -tp 1 \
  --enable-expert-parallel \
  --moe-backend triton \
  -dp 4 \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B IFB BW1100 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.8-27B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B IFB BW1000 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.8-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B IFB BW100 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.8-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B IFB K100_AI 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.8-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B IFB BW1100 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.8-27B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B IFB BW1000 2x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.8-27B \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B IFB K100_AI 2x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.8-27B \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B IFB BW1000 2x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.8-27B \
  -tp 2 \
  --served-model-name "$SERVED_MODEL_NAME" \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --no-enable-prefix-caching \
  --max-num-batched-tokens 10240 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.8-27B-Channel-FP8 IFB BW1100 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.8-27B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1100 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1000 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW100 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB K100_AI 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1100 1x vLLM 0.21

```bash
vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  -q slimquant_marlin \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.quantization "slimquant_marlin" \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1000 1x vLLM 0.21

```bash
vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  -q slimquant_marlin \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.quantization "slimquant_marlin" \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1000 2x vLLM 0.21

```bash
vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  -q slimquant_marlin \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.quantization "slimquant_marlin" \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB K100_AI 2x vLLM 0.21

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  -q slimquant_marlin \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.quantization "slimquant_marlin" \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1000 1x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.method mtp \
  --speculative-config.quantization "slimquant_marlin" \
  -q slimquant_marlin \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.8-27B-Channel-INT8-w8a8 IFB BW1000 2x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.8-27B-Channel-INT8-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-batched-tokens 10240 \
  --compilation-config '{"cudagraph_mode":"FULL","max_cudagraph_capture_size":2048}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  -q slimquant_marlin
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "中国的首都是哪里？"},
    ],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.8-27B",
    "max_tokens": 2048,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": [
        {"type": "text", "text": "中国的首都是哪里？"}
      ]}
    ]
  }'
```
