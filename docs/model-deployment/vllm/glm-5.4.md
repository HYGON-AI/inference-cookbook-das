# GLM-5.4 on vLLM

## 模型简介

[GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型采用 PD 分离时，Prefill 和 Decode 各用 8 张卡，共 16 张卡。单机 8 卡混合服务使用 **DP8EP8 (IFB)**。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 16卡(PD分离) | prefill (CP8EP8)<br>decode (DP8EP8) | mlx | [**`>_`**](#pdglm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-16x-cp8ep8dp8ep8-mlx) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8卡 | DP8EP8 (IFB) | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |

## 部署准备

```bash
docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261227-2226
```

安装配套的 [Plugin](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_glm54_W4A8_FP8) 和 [Adapter](https://github.com/HYGON-AI/adapter-das/pull/465)。

```bash
python3 -m pip install --force-reinstall --no-cache-dir --no-build-isolation --no-deps \
  'git+https://github.com/HYGON-AI/vllm-plugin-das.git@proj_033_glm54_W4A8_FP8#subdirectory=adapter_extension'

git clone --no-checkout --depth 1 https://github.com/HYGON-AI/adapter-das.git
git -C adapter-das fetch --depth 1 origin refs/pull/465/head
git -C adapter-das checkout --detach FETCH_HEAD
python3 -m pip install --no-build-isolation --no-deps -e ./adapter-das/packaging/hcu-adapter
```

在终端一预加载权重，看到 `Weight cache daemon READY` 后保持运行。

```bash
MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8" bash adapter-das/examples/glm5.4-w4a8/preload.sh
```

## 启动命令

在终端二设置模型路径，按部署方式选择启动命令。

```bash
export MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8"
```

### PD(GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 16x CP8EP8/DP8EP8 mlx)

两端分别起服，请求路由与 KV 传输需另行配置。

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

在新终端验证在线生成。测试 Prefill 时将 `max_tokens` 设为 1。

```bash
curl -sS http://127.0.0.1:8000/v1/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm54","prompt":"The capital of France is","temperature":0,"max_tokens":16}'
```

以下示例使用上方的 Decode 命令。DP8EP8 各 rank 独立缓存前缀。将相同请求发往同一 rank，下面两次的 `cached_tokens` 应依次为 0 和 512。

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
