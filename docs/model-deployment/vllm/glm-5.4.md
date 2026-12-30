# GLM-5.4 on vLLM

## 模型简介

[GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型可用 **DP8EP8 (IFB)** 部署单机 8 卡混合服务。本文还提供 Prefill 和 Decode 各自的 8 卡起服示例。两端独立运行，尚未完成 16 卡端到端 PD 联调。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8+8 卡（独立起服） | prefill (CP8EP8)<br>decode (DP8EP8) | mlx | [**`>_`**](#pd-两端独立起服示例) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8卡 | DP8EP8 (IFB) | mlx | [**`>_`**](#单机-8-卡混合服务ifb) |

## 部署准备

```bash
docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261223-2223
```

在 8 卡容器内新建一个工作目录，将模型挂载或软链接到该目录下的 `GLM-5.4-Channel-INT4-w4a8`。在工作目录中安装配套的 [Plugin](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_glm54_W4A8_FP8) 和 [Adapter](https://github.com/HYGON-AI/adapter-das/tree/proj_033_glm54_W4A8_FP8)，安装后保留 `adapter-das` 目录。

请在 [Adapter #488](https://github.com/HYGON-AI/adapter-das/pull/488) 合入后执行以下安装命令。

```bash
git clone --depth 1 --branch proj_033_glm54_W4A8_FP8 https://github.com/HYGON-AI/vllm-plugin-das.git &&
git clone --depth 1 --branch proj_033_glm54_W4A8_FP8 https://github.com/HYGON-AI/adapter-das.git &&
python3 -m pip install --force-reinstall --no-cache-dir --no-build-isolation --no-deps \
  ./vllm-plugin-das/adapter_extension -e ./adapter-das/packaging/hcu-adapter
```

## 启动命令

在同一工作目录设置模型路径，选择一条命令启动服务。服务启动时直接从模型目录读取权重。

```bash
export MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8"
```

### 单机 8 卡混合服务（IFB）

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  -dp 8 \
  --enable-expert-parallel \
  --api-server-count 1 \
  --load-format glm54_ifb_direct \
  --max-model-len 32K \
  --max-num-seqs 8 \
  --max-num-batched-tokens 256 \
  --gpu-memory-utilization 0.8 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --reasoning-parser glm47 \
  --enable-auto-tool-choice \
  --tool-call-parser glm47
```

### PD 两端独立起服示例

两个实例各用 8 卡，分别处理请求。需要在同一服务中完成提示词处理和生成时，请使用上方的 8 卡 IFB 命令。

Prefill 和 Decode 的 KV 存储格式不同，DSA 索引也单独存储。当前不支持跨实例请求路由、KV 传输或卸载，请勿设置 `--kv-transfer-config` 或 `--kv-offloading-size`。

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
  --load-format glm54_direct
```

#### Decode（8 卡，DP8EP8）

以下命令显式开启 MTP3 和前缀缓存，并使用 FP8 KV。直启 MTP3 的 `--max-num-seqs` 支持每个 DP rank 设为 1、2、3、4 或 16。

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  --api-server-count 1 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --max-model-len 148480 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 512 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":true}' \
  --enable-prefix-caching \
  --enable-prompt-tokens-details \
  --gpu-memory-utilization 0.8 \
  --load-format glm54_direct
```

## API 调用

在目标实例所在容器的新终端验证在线生成。测试 Prefill 时将 `max_tokens` 设为 1。

```bash
curl -sS http://127.0.0.1:8000/v1/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm54","prompt":"The capital of France is","temperature":0,"max_tokens":16}'
```

单次请求只覆盖一个 DP rank。验证 **8 卡 IFB** 时，在服务空闲时从工作目录运行以下命令，逐卡对比 token ID、排查 `[gMASK]` 异常，并检查混批、工具调用和 MTP 指标。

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
