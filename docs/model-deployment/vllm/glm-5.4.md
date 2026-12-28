# GLM-5.4 on vLLM

## 模型简介

[GLM-5.4](https://www.modelscope.cn/models/ZhipuAI/GLM-5.4) 的 Channel INT4 W4A8 文本模型采用 PD 分离时，Prefill 和 Decode 各用 8 张卡，共 16 张卡。单机 8 卡混合服务使用 **DP8EP8 (IFB)**。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| GLM-5.4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 16卡(PD分离) | prefill (CP8EP8)<br>decode (DP8EP8) | mlx | [prefill](#prefillglm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-cp8ep8-mlx)<br>[decode](#decodeglm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |
|  | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8卡 | DP8EP8 (IFB) | mlx | [IFB](#ifbglm-54-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-8x-dp8ep8-mlx) |

## 部署准备

从 [HCU vLLM 镜像列表（内网）](http://10.16.1.152:5000/v2/hcu/base_env/vllm/tags/list) 获取 vLLM 0.33.0 镜像（DTK 26.10、Python 3.12）。mlx 环境请选择符合 `0.33.0-ubuntu22.04-dtk2610-py3.12-YYYYMMDD-HHMM` 格式且时间戳最新的标签。以 `20261227-2226` 为例，在宿主机执行以下命令。

```bash
docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261227-2226
```

本指南的八卡验证使用 `20261223-2223` 构建。保留镜像自带的 `sgl-kernel`，确认 FlashMLA、DeepGEMM、DeepEP 和 LightOP 可用。

PD 分离时，Prefill 和 Decode 各用一个独立的 8 卡容器，分别完成以下准备步骤。IFB 只需一个 8 卡容器。将 W4A8 权重放到当前目录的 `GLM-5.4-Channel-INT4-w4a8/`。

安装配套的 [Plugin](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_glm54_W4A8_FP8) 和 [Adapter](https://github.com/HYGON-AI/adapter-das/tree/proj_033_glm54_W4A8_FP8)。Plugin 安装时统一编译 C4、FP8 Decode 和 IPC 算子。

```bash
python3 -m pip install --force-reinstall --no-cache-dir --no-build-isolation --no-deps \
  'git+https://github.com/HYGON-AI/vllm-plugin-das.git@proj_033_glm54_W4A8_FP8#subdirectory=adapter_extension'

git clone --depth 1 --branch proj_033_glm54_W4A8_FP8 https://github.com/HYGON-AI/adapter-das.git
python3 -m pip install --no-build-isolation --no-deps -e ./adapter-das/packaging/hcu-adapter
```

在终端一启动权重预加载。默认使用 08 专家布局，看到 `Weight cache daemon READY` 后保持运行。若复用自定义 IPC 目录，启动服务时用 `--model-loader-extra-config` 的 `socket_dir` 指定同一目录。

```bash
MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8" bash adapter-das/examples/glm5.4-w4a8/preload.sh
```

## 启动命令

在各容器的终端二设置模型路径，执行对应的启动命令。Adapter 自动选择 Runner 并启用 LightOP。

PD 分离示例仅覆盖两端各自的八卡起服，端到端服务还需配置请求路由和跨实例 KV 传输。

```bash
export MODEL="$PWD/GLM-5.4-Channel-INT4-w4a8"
```

### prefill(GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x CP8EP8 mlx)

适用于 128K 共享前缀追加 16K 后缀。相同前缀命中缓存后，完整后缀走 C4 和 08 DeepEP。

```bash
export GPU_MAX_HW_QUEUES=8
export VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=3600

vllm serve "$MODEL" \
  --served-model-name glm54 \
  --host 127.0.0.1 \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --scheduler-cls hcu_adapter.features.glm54.pcp_scheduler.FixedPrefixScheduler \
  --no-async-scheduling \
  --enforce-eager \
  --dtype bfloat16 \
  --max-model-len 147457 \
  --max-num-batched-tokens 65536 \
  --max-num-seqs 64 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --enable-prompt-tokens-details \
  --disable-custom-all-reduce \
  --kv-cache-memory-bytes 12365332480 \
  --gpu-memory-utilization 0.8 \
  --load-format glm54_ipc
```

### decode(GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx)

Decode 使用 FP8 KV、FlashMLA 和 vLLM 整步 HIP Graph。保留 `--kv-cache-memory-bytes`，自动显存探测可能因预留槽位不足而启动失败。

单请求输入和输出合计上限为 148,480 个 token。每卡最多调度 16 条序列，按当前 KV 容量，每卡约能容纳 1 条无共享前缀的满长请求。DP 整模已验证的最长输入为 4,101 个 token。

```bash
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=1800

vllm serve "$MODEL" \
  --served-model-name glm54 \
  --host 127.0.0.1 \
  --api-server-count 1 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --no-async-scheduling \
  --max-model-len 148480 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 512 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --enable-prompt-tokens-details \
  --disable-custom-all-reduce \
  --kv-cache-memory-bytes 11274289152 \
  --gpu-memory-utilization 0.80 \
  --load-format glm54_ipc \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY","cudagraph_num_of_warmups":1,"cudagraph_capture_sizes":[1,2,4,8,12,16]}'
```

### IFB(GLM-5.4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x DP8EP8 mlx)

同一服务混跑 Prefill 和 Decode，支持 MTP3 和工具调用。输入和输出合计上限为 32K，八卡已测 32,740 token 输入。DSA 索引另占显存。暂不支持 KV 卸载、跨实例传输、DBO 或 `--ubatch-size` 大于 1。按请求关闭思考时，传入 `"chat_template_kwargs":{"enable_thinking":false}`。

```bash
vllm serve "$MODEL" \
  --served-model-name glm54 \
  --host 127.0.0.1 \
  -dp 8 \
  --enable-expert-parallel \
  --api-server-count 1 \
  --load-format glm54_ifb \
  --max-model-len 32K \
  --max-num-seqs 8 \
  --max-num-batched-tokens 256 \
  --gpu-memory-utilization 0.8 \
  --kv-cache-memory-bytes 4G \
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
