# GLM-5.4 on vLLM

## 模型简介

[GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型可用 **DP8EP8 (IFB)** 部署单机 8 卡混合服务。本文还提供 Prefill 和 Decode 各自的 8 卡起服示例。两端独立运行，尚未完成 16 卡端到端 PD 联调。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8+8 卡（独立起服） | prefill (CP8EP8)<br>decode (DP8EP8) | mlx | [**`>_`**](#pd-两端独立起服示例) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8卡 | DP8EP8 (IFB) | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |

## 部署准备

```bash
docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261223-2223
```

在容器内选择一个可写的空目录，将模型挂载或软链接到该目录下的 `GLM-5.4-Channel-INT4-w4a8`。两个终端都从这个工作目录执行命令，保持可见卡顺序一致。分别部署 Prefill 和 Decode 时，两端各在自己的 8 卡容器中执行以下步骤。

在终端一安装 [Plugin #850](https://github.com/HYGON-AI/vllm-plugin-das/pull/850) 和 [Adapter #465](https://github.com/HYGON-AI/adapter-das/pull/465)。安装完成后保留 `adapter-das` 目录。

```bash
git init vllm-plugin-das &&
git -C vllm-plugin-das fetch --depth 1 https://github.com/HYGON-AI/vllm-plugin-das.git refs/pull/850/head &&
git -C vllm-plugin-das checkout --detach FETCH_HEAD &&
git init adapter-das &&
git -C adapter-das fetch --depth 1 https://github.com/HYGON-AI/adapter-das.git refs/pull/465/head &&
git -C adapter-das checkout --detach FETCH_HEAD &&
python3 -m pip install --force-reinstall --no-cache-dir --no-build-isolation --no-deps \
  ./vllm-plugin-das/adapter_extension -e ./adapter-das/packaging/hcu-adapter
```

预加载和推理服务需使用相同的系统用户、临时目录和可见卡顺序。使用默认 IPC 目录时，两个终端均无需设置 `GLM54_IPC_DIR`。自定义目录须使用绝对路径，归当前用户所有，权限为 `0700`，且不能是符号链接。

- **复用已有权重**时，确认模型、卡序和 08 布局一致，运行 `curl -fsS http://127.0.0.1:8053/health` 确认预加载服务就绪，再跳过下方命令。健康检查通过后，仍需核对预加载使用的 IPC 目录。
- **首次预加载**时，在终端一运行下方命令。看到 `Weight cache daemon READY` 后保持运行。

```bash
MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8" bash adapter-das/examples/glm5.4-w4a8/preload.sh
```

## 启动命令

在同一容器的终端二设置与预加载一致的模型路径。若终端一指定了 `GLM54_IPC_DIR`，启动 Prefill、Decode 或 IFB 前，务必在终端二导出相同的绝对路径。否则服务会在默认目录查找 socket，无法绑定已加载的权重。

```bash
export MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8"
# 仅使用自定义 IPC 目录时，取消下一行注释并替换为预加载时的实际路径
# export GLM54_IPC_DIR="/path/to/your/ipc-dir"
```

### PD 两端独立起服示例

以下两个实例各自处理请求。当前示例不提供跨实例请求路由或 KV 传输。需要在同一服务中完成提示词处理和生成时，请使用下方的 8 卡 IFB 命令。

两端都按每个 token 640 字节分配缓存，但 Prefill C4 和 Decode 主模型分别按 612 和 576 字节连续存储，DSA 索引也各自独立分配。仅复制 vLLM 注册的 KV 块无法恢复完整历史。端到端部署还需适配 KV 格式转换、DSA 索引迁移，并验证 MTP 预测层的历史恢复。

请勿设置 `--kv-transfer-config` 或 `--kv-offloading-size`。Adapter 会拒绝通用 KV 传输和卸载配置。专用的 `Glm54DecodeBenchConnector` 仅用于 Decode 零历史压测。

#### Prefill（8 卡，CP8EP8）

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --max-model-len 147457 \
  --max-num-batched-tokens 65536 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.8 \
  --load-format glm54_ipc
```

#### Decode（8 卡，DP8EP8）

以下独立 Decode 命令在未配置 KV 传输时自动启用 FP8 KV、MTP3 和前缀缓存。启动后可在各 rank 的日志中查看 `GLM54 paged MTP3`。

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  --api-server-count 1 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --max-model-len 148480 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 512 \
  --enable-prompt-tokens-details \
  --gpu-memory-utilization 0.8 \
  --load-format glm54_ipc
```

### GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  -dp 8 \
  --enable-expert-parallel \
  --api-server-count 1 \
  --load-format glm54_ifb \
  --max-model-len 32K \
  --max-num-seqs 8 \
  --max-num-batched-tokens 256 \
  --gpu-memory-utilization 0.8 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --reasoning-parser glm47 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47
```

## API 调用

在目标实例所在容器的新终端验证在线生成。测试 Prefill 时将 `max_tokens` 设为 1。

```bash
curl -sS http://127.0.0.1:8000/v1/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm54","prompt":"The capital of France is","temperature":0,"max_tokens":16}'
```

单次请求只能检查一个 DP rank。验证 **8 卡 IFB** 时，请在服务空闲时从工作目录运行以下命令。脚本向 rank 0–7 分别发送相同的贪心请求，比较原始 token ID 并检查异常的 `[gMASK]` 输出。逐卡一致时会打印 `Greedy token IDs match across all eight DP ranks`，随后继续检查混批、流式与非流式响应、工具调用和 MTP 指标。请等脚本正常退出。

```bash
python3 adapter-das/examples/glm5.4-w4a8/check_ifb.py --base http://127.0.0.1:8000
```

以下示例仅验证上方独立 Decode 实例的本地前缀缓存。DP8EP8 各 rank 独立缓存前缀。将相同请求发往同一 rank，下面两次的 `cached_tokens` 应依次为 0 和 512。

```bash
python3 - <<'PY'
import uuid
import requests

data = dict(model="glm54", prompt=list(range(1000, 1513)), max_tokens=8,
            temperature=0, cache_salt=uuid.uuid4().hex)
for _ in range(2):
    r = requests.post("http://127.0.0.1:8000/v1/completions", json=data,
                      headers={"X-Data-Parallel-Rank": "2"}, timeout=300)
    r.raise_for_status()
    print(r.json()["usage"]["prompt_tokens_details"]["cached_tokens"])
PY
```
