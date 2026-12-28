# GLM-5.4 on vLLM

## 模型简介

[GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型支持单机八卡部署。长前缀预填充选 **CP8EP8**，并发生成选 **DP8EP8**。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | CP8EP8 | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-cp8ep8-mlx) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | DP8EP8 | mlx | [**`>_`**](#glm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |

## 部署准备

使用 HCU 版 vLLM 0.33.0、DTK 26.10 和 Python 3.12，保留镜像内的 `sgl-kernel`。环境需包含 FlashMLA、DeepGEMM、DeepEP 和 LightOP。将 W4A8 权重放到当前目录的 `GLM-5.4-Channel-INT4-w4a8/`。

安装配套的 [Plugin](https://github.com/HYGON-AI/vllm-plugin-das/pull/801) 和 [Adapter](https://github.com/HYGON-AI/adapter-das/pull/448)。Plugin 安装时统一编译 C4、FP8 Decode 和 IPC 算子。

```bash
HCU_REQUIRE_GLM54_GFX938=1 python3 -m pip install \
  --force-reinstall --no-cache-dir --no-build-isolation --no-deps \
  'git+https://github.com/HYGON-AI/vllm-plugin-das.git@refs/pull/801/head#subdirectory=adapter_extension'

git clone --no-checkout --depth 1 https://github.com/HYGON-AI/adapter-das.git
git -C adapter-das fetch --depth 1 origin refs/pull/448/head
git -C adapter-das checkout --detach FETCH_HEAD
python3 -m pip install --no-build-isolation --no-deps -e ./adapter-das/packaging/hcu-adapter
```

在终端一启动 08 专家布局的权重预加载，看到 `Weight cache daemon READY` 后保持运行。

```bash
MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8" bash adapter-das/examples/glm5.4-w4a8/preload.sh --static
```

## 启动命令

在同一容器的终端二执行公共设置，然后任选一种配置。两种服务共用 0–7 号卡和预加载权重，切换时先停止当前服务并新开终端。

```bash
export MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8"
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7 HCU_ADAPTER_GLM54_W4A8=1
export VLLM_ALLOW_LONG_MAX_MODEL_LEN=1 VLLM_WORKER_MULTIPROC_METHOD=spawn OMP_NUM_THREADS=2
export NCCL_IB_DISABLE=1 LIGHTOP_MQA_LOGITS_BETA=1
```

### GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x CP8EP8 mlx

适用于 128K 共享前缀追加 16K 后缀。相同前缀命中缓存后，完整后缀走 C4 和 08 DeepEP。

```bash
export GLM54_PCP=1 VLLM_USE_V2_MODEL_RUNNER=1 GPU_MAX_HW_QUEUES=8
export VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=3600

vllm serve "$MODEL" --served-model-name glm54 --host 127.0.0.1 \
  --prefill-context-parallel-size 8 --enable-expert-parallel --distributed-executor-backend mp \
  --scheduler-cls hcu_adapter.features.glm54.pcp_scheduler.FixedPrefixScheduler \
  --no-async-scheduling --enforce-eager --dtype bfloat16 --max-model-len 147457 \
  --max-num-batched-tokens 65536 --max-num-seqs 64 --enable-chunked-prefill \
  --enable-prefix-caching --enable-prompt-tokens-details --disable-custom-all-reduce \
  --kv-cache-memory-bytes 12365332480 --gpu-memory-utilization 0.8 --load-format glm54_pcp_ipc
```

### GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx

Decode 使用 FP8 KV、FlashMLA 和 vLLM 整步 HIP Graph。保留 `--kv-cache-memory-bytes`，自动显存探测可能因预留槽位不足而启动失败。

单请求输入和输出合计上限为 148,480 个 token。每卡最多调度 16 条序列，按当前 KV 容量，每卡约能容纳 1 条无共享前缀的满长请求。DP 整模已验证的最长输入为 4,101 个 token。

```bash
export VLLM_USE_V2_MODEL_RUNNER=0 VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=1800
export ROCSHMEM_BACKEND=ipc ROCSHMEM_GDR_DISABLE_HDP=1 HIP_GRAPH_ACCUMULATE_DISPATCH=0

vllm serve "$MODEL" --served-model-name glm54 --host 127.0.0.1 --api-server-count 1 \
  --data-parallel-size 8 --enable-expert-parallel --distributed-executor-backend mp \
  --dtype bfloat16 --no-async-scheduling --max-model-len 148480 --max-num-seqs 16 \
  --max-num-batched-tokens 512 --enable-chunked-prefill --enable-prefix-caching --enable-prompt-tokens-details \
  --disable-custom-all-reduce --kv-cache-memory-bytes 11274289152 --gpu-memory-utilization 0.80 \
  --load-format glm54_dp_ipc \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY","cudagraph_num_of_warmups":1,"cudagraph_capture_sizes":[1,2,4,8,12,16]}'
```

## API 调用

在新终端验证在线生成。测试 Prefill 时将 `max_tokens` 设为 1。

```bash
curl -sS http://127.0.0.1:8000/v1/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"glm54","prompt":"The capital of France is","temperature":0,"max_tokens":16}'
```

DP8EP8 各 rank 独立缓存前缀。将相同请求发往同一 rank，下面两次的 `cached_tokens` 应依次为 0 和 512。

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
