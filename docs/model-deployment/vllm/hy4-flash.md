# Hy4 Flash on vLLM

## 模型简介

本文提供 `Hy4-flash-Channel-INT4-w4a8` 在 BW1000 上的单机四卡 TP4 部署和客户端测试命令。Prefill 和 Decode 在同一个实例内执行，使用 AITER MoE、DFLY 5 token 投机解码和 Engram CPU offload。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 硬件 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | ---- | ---- | -------- | -------- |
| Hy4-flash-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 / DTK 26.10 | BW1000，gfx936 / 80 CU / 64 GiB | 4 | IFB，TP4 | [**`>_`**](#tp4-启动命令) |

## 环境准备

在宿主机的 `/data/models/Hy4-flash-Channel-INT4-w4a8` 准备完整模型目录，包含配置、分词器和全部 safetensors 权重。下文统一使用此路径；使用其他路径时同步调整服务端和客户端的模型路径。

权重约 198 GiB，模型和工作目录应位于容量足够的存储上。Engram CPU offload 会使用主机内存，需要预留足够的可用内存。

在本 cookbook 仓库根目录执行，准备工作目录和配套性能测试脚本：

```bash
mkdir -p /data/hy4-flash-tp4
cp docs/model-deployment/vllm/configs/hy4-flash/benchmark_tp4.py /data/hy4-flash-tp4/
```

### 创建容器

在宿主机执行，使用前确认 GPU 0–3 可用。

```bash
docker pull 42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b075-20261203-2241

docker run --ipc=host --network=host \
  --name=hy4-flash-w4a8-tp4 \
  --privileged \
  --device=/dev/kfd --device=/dev/dri \
  --group-add video \
  --cap-add=SYS_PTRACE \
  --security-opt seccomp=unconfined \
  -v /data:/data \
  -v /data/hy4-flash-tp4:/volume \
  -v /opt/hyhal:/opt/hyhal:ro \
  -v /usr/local/hyhal:/usr/local/hyhal:ro \
  --workdir /volume \
  --ulimit stack=-1:-1 \
  --ulimit memlock=-1:-1 \
  -itd 42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b075-20261203-2241 bash

docker exec -it hy4-flash-w4a8-tp4 bash
```

## TP4 启动命令

在容器内执行，使用 vLLM 默认端口 8000。

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_AITER_AR=1
set -o pipefail

vllm serve /data/models/Hy4-flash-Channel-INT4-w4a8 \
  --host 127.0.0.1 \
  --served-model-name hy4-flash-int4-w4a8 \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --max-model-len 98304 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 8192 \
  --max-num-scheduled-tokens 8192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --limit-mm-per-prompt '{"image":1,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}' \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,144,192,256,320,384]}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true}' \
  2>&1 | tee -a /volume/hy4_flash_w4a8_tp4.log
```

`max_model_len=98304` 为输入与输出合计的上下文上限。KV cache 由 vLLM 根据显存 profile 和 `gpu_memory_utilization=0.85` 自动分配。`max_num_seqs=64` 是调度上限，实际可运行的并发还取决于请求长度和可用 KV 容量。

## 客户端测试

另开终端执行 `docker exec -it hy4-flash-w4a8-tp4 bash`，以下命令均在同一容器内执行。等待服务初始化完成，再进行请求验证和性能测试。

### 请求验证

```bash
curl -f http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/v1/models

curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"hy4-flash-int4-w4a8","messages":[{"role":"user","content":"请计算 17 加 25，并给出结果。"}],"temperature":0,"max_tokens":1024}'
```

### 60K 输入 / 6K 输出性能

使用配套 [benchmark_tp4.py](configs/hy4-flash/benchmark_tp4.py)，通过镜像内 vLLM 的流式压测驱动测试：

- 每条输入 61,440 token、输出 6,144 token；直接发送随机 token ID。
- 所有请求共享 52,224 token 前缀，独立后缀 9,216 token，目标前缀命中率 85%。
- 先发送两条输出 1 token 的请求建立前缀缓存；每档并发 C 先预热 C 条完整请求，再正式测量 4C 条请求。预热和正式请求的后缀不同。
- 并发依次为 1、4、8、16，正式请求合计 116 条；请求速率为无限，`ignore_eos=true`，`temperature=0.6, top_p=0.95`。
- 每档检查请求成功数、输入输出长度和实际前缀命中率；正式阶段要求命中率在 85% 的 0.1 个百分点内。

测试时保持该实例仅接收压测请求。重复使用同一种子前，在服务空闲时重启该实例以清空前缀缓存，再重新预热；结果目录应为新目录。

```bash
HIP_VISIBLE_DEVICES= python3 -u /volume/benchmark_tp4.py \
  --base-url http://127.0.0.1:8000 \
  --model hy4-flash-int4-w4a8 \
  --tokenizer /data/models/Hy4-flash-Channel-INT4-w4a8 \
  --concurrency 1 4 8 16 \
  --seed 2026120201 \
  --output-dir /volume/performance/tp4_60k6k
```

`summary.csv` 和 `summary.json` 汇总输出吞吐、TTFT/TPOT 的均值和 P99、前缀命中率、抢占次数；`c*_measure.json` 保存逐请求结果。SLA 分别按均值和 P99 判断，两项都要求 `TTFT < 10s`、`TPOT < 40ms`。

85% 前缀命中时，每条请求新增 prefill 为 9,216 token。DFLY 一次流式返回可能包含多个 token，应查看 TPOT，不能直接用流式块间隔 ITL 代替。
