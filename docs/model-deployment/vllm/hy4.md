# Hy4 on vLLM

## 模型简介

Hy4-preview 是 Hy 系列模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/Hy4-preview-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Hy4-preview-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#hy4-preview-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#hy4-preview-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-tp16-mlx) |
|  | FP8 W8A8 | 0.25.1 | BW1100 | 144G | 8 | TP8/PP8 | mlx | [**`>_`**](#hy4-preview-channel-fp8-w8a8-fp8-w8a8-vllm-0251-bw1100-144g-8x-tp8pp8-mlx) |
| [hygon/Hy4-preview-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-preview-Channel-INT4-w4a8) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#hy4-preview-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| Hy4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1101 | 144G | 8 | TP8 | mlx | [**`>_`**](#hy4-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1101-144g-8x-tp8) |
| Hy4-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1101 | 144G | 32（P 16 + D 16） | PCP16/EP16 + DP16/EP16 | mlx | [**`>_`**](#hy4-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1101-144g-32x-pd-分离-mlx) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Hy4-preview-Channel-FP8-w8a8`。

## 启动命令

### Hy4-preview-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/Hy4-preview-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --reasoning-parser hy_v4 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Hy4-preview-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/Hy4-preview-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --reasoning-parser hy_v4 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export NCCL_CROSS_NIC=0

vllm serve hygon/Hy4-preview-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --reasoning-parser hy_v4 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Hy4-preview-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.25.1 BW1100 144G 8x TP8/PP8 mlx

#### TP 方式

```bash
export VLLM_USE_V2_MODEL_RUNNER=1

vllm serve hygon/Hy4-preview-Channel-FP8-w8a8 \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 1 \
  --no-enable-expert-parallel \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 8192 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --default-chat-template-kwargs '{"reasoning_effort":"no_think"}' \
  --reasoning-parser hy_v4 \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --compilation-config '{"cudagraph_capture_sizes":[1,16]}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}'
```

#### PP 方式

```bash
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_PP_LAYER_PARTITION=9,8,12,8,12,8,12,9

vllm serve hygon/Hy4-preview-Channel-FP8-w8a8 \
  --tensor-parallel-size 1 \
  --pipeline-parallel-size 8 \
  --no-enable-expert-parallel \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 8192 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --default-chat-template-kwargs '{"reasoning_effort":"no_think"}' \
  --reasoning-parser hy_v4 \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --compilation-config '{"cudagraph_capture_sizes":[1,16]}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}'
```

### Hy4-preview-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
vllm serve hygon/Hy4-preview-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA_SPARSE \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser hy_v4 \
  --reasoning-parser hy_v4 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Hy4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1101 144G 8x TP8

单机使用 8 张 BW1301_LC（gfx938、64 CU）卡，TP=8，DP=1，PP=1。

在 vLLM 容器内的仓库根目录执行。将 `Hy4-Channel-INT4-w4a8` 权重目录放在仓库根目录，或者创建同名符号链接。下列方式均加载原始 INT4 W4A8 权重，通过 [TP8 适配](configs/hy4/tp8/) 使用 AITER MoE 和 FLASHMLA_SPARSE，以纯文本模式提供服务。

#### 环境准备

以下步骤适用于本节的 TP8 和后面的 PD 分离部署。先在宿主机拉取 vLLM 0.33.0 基础镜像。

```bash
docker pull 42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261130-2219
```

进入容器后，安装指定版本的 deepgemm。

```bash
pip uninstall deepgemm -y
pip install https://pypi.sourcefind.cn/packages/customer/2610/56d/9e0b0330c7dc9/deepgemm-2.1.0%2Bdtk2610.torch2130.2612031525.g1c322d-cp312-cp312-manylinux_2_28_x86_64.whl
```

在最新的 `vllm-plugin-das` 仓库根目录执行以下命令安装插件。

```bash
git clone -b v0.33.0 https://github.com/HYGON-AI/vllm-plugin-das.git
cd vllm-plugin-das
python3 -m pip wheel --no-deps --no-build-isolation \
  --wheel-dir ./dist ./adapter_extension
python3 -m pip install --no-deps ./dist/hcu_vllm_das_plugin-*.whl
```

在最新的 `adapter-das` 仓库根目录执行以下命令安装 Adapter。

```bash
git clone https://github.com/HYGON-AI/adapter-das.git
cd adapter-das
bash packaging/build.sh
pip install --no-deps dist/sgl_kernel-*.whl dist/hcu_adapter-*.whl
```

#### 起服务指令

使用 `FULL_DECODE_ONLY` CUDA Graph，上下文上限为 8,192 tokens。

```bash
export HCU_ADAPTER_HOST=vllm
export VLLM_PLUGINS=hcu_adapter
export HCU_ADAPTER_VLLM_REQUIRED_CAPABILITIES=hy4-ct-w4a8,hy4-vl,hy4-tp8
export HCU_ADAPTER_VLLM_REQUIRED_EXTENSIONS=das_hcu_hy4_tp8
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_WORKER_MULTIPROC_METHOD=spawn
export VLLM_HCU_USE_CUSTOM_OPS=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export GPU_MAX_HW_QUEUES=4
export VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128
export TOKENIZERS_PARALLELISM=false

vllm serve hygon//Hy4-Channel-INT4-w4a8 \
  --served-model-name Hy4-Channel-INT4-w4a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --quantization hcu_hy4_tp8_w4a8 \
  --tensor-parallel-size 8 \
  --moe-backend aiter \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype auto \
  --max-model-len 8192 \
  --max-num-batched-tokens 2048 \
  --max-num-seqs 8 \
  --gpu-memory-utilization 0.85 \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --default-chat-template-kwargs '{"reasoning_effort":"no_think"}' \
  --no-async-scheduling \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY"}' \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5}'

```


### Hy4-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1101 144G 32x PD 分离 mlx

P node 和 D node 各使用 16 张卡。两端需安装支持 Hy4 PCP Mooncake 和 DFly 的 HCU Adapter、vLLM 0.33.0 插件及 Mooncake RDMA 组件，并使用同一份带 DFly 草稿层的 Hy4 VL INT4 W4A8 权重。

#### 环境准备

在启动 P、D 服务前，先在宿主机拉取 vLLM 0.33.0 基础镜像。

```bash
docker pull 42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261130-2219
```

进入容器后，安装指定版本的 deepgemm。

```bash
pip uninstall deepgemm -y
pip install https://pypi.sourcefind.cn/packages/customer/2610/56d/9e0b0330c7dc9/deepgemm-2.1.0%2Bdtk2610.torch2130.2612031525.g1c322d-cp312-cp312-manylinux_2_28_x86_64.whl
```

在最新的 `vllm-plugin-das` 仓库根目录执行以下命令安装插件。

```bash
git clone -b v0.33.0 https://github.com/HYGON-AI/vllm-plugin-das.git
cd vllm-plugin-das
python3 -m pip wheel --no-deps --no-build-isolation \
  --wheel-dir ./dist ./adapter_extension
python3 -m pip install --no-deps ./dist/hcu_vllm_das_plugin-*.whl
```

在最新的 `adapter-das` 仓库根目录执行以下命令安装 Adapter。

```bash
git clone https://github.com/HYGON-AI/adapter-das.git
cd adapter-das
bash packaging/build.sh
pip install --no-deps dist/sgl_kernel-*.whl dist/hcu_adapter-*.whl
```

#### 公共配置

在对应容器的仓库根目录执行。P、D 和压测容器的该目录中需有名为 `Hy4-Channel-INT4-w4a8` 的权重目录或符号链接。将 `P_NODE_IP`、`D_NODE_IP` 和 `RDMA_IFACE` 改为实际的 RoCE 地址和网口。P 使用 `29320`，D 使用 `29330`，代理在 P node 使用 `29340`。


#### P node

P 端需使用支持 `hy4_megamoe_prefill_max_rows` 的插件构建。离线专家映射见 [r16.json](configs/hy4/r16.json)。

```bash
export P_NODE_IP="<P node RoCE IP>"
export RDMA_IFACE="<P node RDMA_IFACE>"

export HCU_ADAPTER_HOST=vllm
export VLLM_PLUGINS=hcu_adapter
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_WORKER_MULTIPROC_METHOD=spawn
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
export NCCL_SOCKET_IFNAME="$RDMA_IFACE"
export GLOO_SOCKET_IFNAME="$RDMA_IFACE"
export ROCSHMEM_GDR_DISABLE_XDP=1
export DEEP_EP_NORMAL_MNVL=1
export GPU_MAX_HW_QUEUES=4
export VLLM_HCU_USE_CUSTOM_OPS=1
export TOKENIZERS_PARALLELISM=false

export VLLM_HOST_IP="$P_NODE_IP"
export VLLM_MOONCAKE_BOOTSTRAP_PORT=29920
export VLLM_DEEPEP_BUFFER_SIZE_MB=1536
export HCU_VLLM_HY4_IHC_LAUNCH=1
export HCU_VLLM_HY4_DENSE_FUSION=1
export HCU_VLLM_HY4_HT_INT8_DISPATCH=1
export VLLM_HCU_ENABLE_BYTELEVEL_DETOKENIZER_TAIL=1
export VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=192
export VLLM_SHARED_EXPERTS_STREAM_TOKEN_THRESHOLD=4096
export VLLM_HCU_SPARSE_MLA_PREFILL_WORKSPACE_DEDUP=1
export VLLM_HCU_ENABLE_TRITON_CP_GATHER=1
export LIGHTOP_MQA_LOGITS_BETA=1
export HY4_MEGA_FUSE_EPLB=1
export W4A8_HANG_FIX=1

vllm serve hygon/Hy4-Channel-INT4-w4a8 \
  --served-model-name Hy4-Channel-INT4-w4a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --quantization compressed-tensors \
  --host 0.0.0.0 \
  --port 29320 \
  --tensor-parallel-size 1 \
  --prefill-context-parallel-size 16 \
  --enable-expert-parallel \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype auto \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5}' \
  --max-model-len 135168 \
  --max-num-batched-tokens 49152 \
  --gpu-memory-utilization 0.85 \
  --enable-prefix-caching \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --default-chat-template-kwargs '{"reasoning_effort":"no_think"}' \
  --enforce-eager \
  --no-async-scheduling \
  --scheduler-cls hcu_vllm_das.models.hy4_standard.pcp_scheduler.HYV4PCPProducerScheduler \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma"}}' \
  --additional-config '{"hcu_static_eplb":{"expert_map_path":"docs/model-deployment/vllm/configs/hy4/r16.json","num_redundant_experts":16},"hy4_megamoe_prefill_max_rows":3072}' \
  --renderer-num-workers 4
```

#### D node

`synthetic_acceptance_length=4.5` 是本次压测使用的 DFly 合成接受长度。

```bash
export D_NODE_IP="<D node RoCE IP>"
export RDMA_IFACE="<D node RDMA_IFACE>"

export HCU_ADAPTER_HOST=vllm
export VLLM_PLUGINS=hcu_adapter
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_WORKER_MULTIPROC_METHOD=spawn
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
export NCCL_SOCKET_IFNAME="$RDMA_IFACE"
export GLOO_SOCKET_IFNAME="$RDMA_IFACE"
export ROCSHMEM_GDR_DISABLE_XDP=1
export DEEP_EP_NORMAL_MNVL=1
export GPU_MAX_HW_QUEUES=4
export VLLM_HCU_USE_CUSTOM_OPS=1
export TOKENIZERS_PARALLELISM=false

export VLLM_HOST_IP="$D_NODE_IP"
export VLLM_MOONCAKE_BOOTSTRAP_PORT=29930
export HCU_ADAPTER_VLLM_REQUIRED_CAPABILITIES=hy4-ct-w4a8,hy4-vl,hy4-dfly,hy4-pcp-dfly
export VLLM_DEEPEP_BUFFER_SIZE_MB=4096
export HCU_VLLM_HY4_IHC_LAUNCH=1
export HCU_VLLM_HY4_DENSE_FUSION=1
export HCU_VLLM_HY4_FUSED_ROUTING=1
export VLLM_HCU_ENABLE_BYTELEVEL_DETOKENIZER_TAIL=0
export HCU_VLLM_HY4_LL_TUNING=1
export HCU_VLLM_HY4_STANDARD_DECODE_GRAPH=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=1

vllm serve hygon/Hy4-Channel-INT4-w4a8 \
  --served-model-name Hy4-Channel-INT4-w4a8 \
  --trust-remote-code \
  --dtype bfloat16 \
  --quantization compressed-tensors \
  --host 0.0.0.0 \
  --port 29330 \
  --tensor-parallel-size 1 \
  --data-parallel-size 16 \
  --data-parallel-size-local 16 \
  --data-parallel-address 127.0.0.1 \
  --data-parallel-rpc-port 29331 \
  --api-server-count 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --moe-backend deep_gemm \
  --attention-backend FLASHMLA_SPARSE \
  --kv-cache-dtype auto \
  --speculative-config '{"method":"dfly","enforce_eager":true,"num_speculative_tokens":5}' \
  --max-model-len 135168 \
  --max-num-batched-tokens 72 \
  --max-num-seqs 11 \
  --gpu-memory-utilization 0.90 \
  --enable-prefix-caching \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --default-chat-template-kwargs '{"reasoning_effort":"no_think"}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake","kv_role":"kv_consumer","kv_connector_extra_config":{"mooncake_protocol":"rdma"}}' \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_AND_PIECEWISE","cudagraph_capture_sizes":[1,2,4,6,12,18,24,30,36,42,48,54,60,66]}'
```

#### Proxy

在 P node 的另一个终端执行。P 和 D 的健康检查通过后，使用仓库中的 [proxy.py](configs/hy4/proxy.py) 启动代理。

```bash
curl -fsS "http://${P_NODE_IP}:29320/health" &&
curl -fsS "http://${D_NODE_IP}:29330/health" &&
HCU_ADAPTER_HOST=none VLLM_PLUGINS=none python -I docs/model-deployment/vllm/configs/hy4/proxy.py \
  --host 0.0.0.0 --port 29340 \
  --prefill "http://${P_NODE_IP}:29320" 29920 \
  --decode "http://${D_NODE_IP}:29330"
```

#### 压测

在 P node 的压测终端执行。将 `HY4_BENCH_SCRIPT` 设置为本次测试的 `bench_hy4_cookbook_variable.sh`，将 `HY4_BENCH_DATA_DIR` 设置为包含 `warmup/input.jsonl` 和 `bench/input.jsonl` 的数据目录。预热 146 条，下发 2.55 RPS。正式测试 1,200 条，下发 2.90 RPS，并发上限 176，每条输出 1,200 tokens。

```bash
export no_proxy='*' NO_PROXY='*' HCU_ADAPTER_HOST=none VLLM_PLUGINS=none HIP_VISIBLE_DEVICES=-1
curl -fsS --max-time 10 http://127.0.0.1:29340/health &&
bash "$HY4_BENCH_SCRIPT" \
  --data-dir "$HY4_BENCH_DATA_DIR" \
  --out "results/hy4_pd_$(date +%Y%m%d_%H%M%S)/raw" \
  --model Hy4-Channel-INT4-w4a8 --served-model-name Hy4-Channel-INT4-w4a8 \
  --host 127.0.0.1 --port 29340 \
  --warmup-rate 2.55 --request-rate 2.90 --max-concurrency 176 \
  --p-metrics-url http://127.0.0.1:29320/metrics \
  --d-metrics-url "http://${D_NODE_IP}:29330/metrics" \
  --trust-remote-code
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/Hy4-preview-Channel-FP8-w8a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```

### Hy4-Channel-INT4-w4a8 单机 TP8

在服务所在容器内执行。`/health` 返回 HTTP 200 后发起对话请求，预期回复 `北京`。

```bash
curl -fsS http://127.0.0.1:8000/health &&
curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"Hy4-Channel-INT4-w4a8","messages":[{"role":"user","content":"中国的首都是哪里？只回答城市名。"}],"temperature":0,"max_tokens":24}'
```

### PD 分离

在 P node 上通过代理发起请求。

```bash
curl -fsS http://127.0.0.1:29340/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"Hy4-Channel-INT4-w4a8","messages":[{"role":"user","content":"中国的首都是哪里？"}],"max_tokens":128}'
```
