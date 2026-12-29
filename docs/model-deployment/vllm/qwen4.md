# Qwen4 on vLLM

## 模型简介

Qwen4 系列模型面向长上下文推理与工具调用场景，支持 vLLM 部署。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | -------- | -------- |
| [Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B) | BF16 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw1000-2x-vllm-033) |
|  | BF16 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 1 | IFB | [**`>_`**](#qwen4-35b-a3b-ifb-bw1100-144g-1x-vllm-033) |
|  | BF16 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 2 | IFB (TP2) | [**`>_`**](#qwen4-35b-a3b-ifb-bw1100-144g-2x-tp2-vllm-033) |
| [hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors](https://modelscope.cn/models/hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors) | W8A8 | [0.33](#w8a8-bw-机器部署准备) | BW1100 | 96G | 1 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-bw1100-1x-vllm-033) |
|  | W8A8 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 1 | IFB (DFlash) | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-dflash-bw1100-144g-1x-vllm-033) |
|  | W8A8 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 1 | IFB (MTP3) | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-mtp3-bw1100-144g-1x-vllm-033) |
|  | W8A8 | [0.33](#w8a8-bw-机器部署准备) | BW1000 | 64G | 1 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-bw1000-1x-vllm-033) |
|  | W8A8 | [0.33](#w8a8-bw-机器部署准备) | BW1000 | 64G | 2 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-bw1000-2x-vllm-033) |
|  | W8A8 | [0.33](#w8a8-bw-机器部署准备) | BW1000 | 64G | 4 | 1P1D | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-1p1d-bw1000-4x-vllm-033) |
|  | W8A8 | [0.33](#w8a8-k100_ai-部署准备) | K100_AI | 64G | 1 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-k100_ai-1x-vllm-033) |
| [hygon/Qwen4-35B-A3B-channel-w8a8-slimquant](https://www.modelscope.cn/models/hygon/Qwen4-35B-A3B-channel-w8a8-slimquant) | W8A8 | [0.33](#w8a8-k100_ai-部署准备) | K100_AI | 64G | 1 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-w8a8-slimquant-ifb-k100_ai-1x-vllm-033) |
|  | W8A8 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 1 | IFB | [**`>_`**](#hygonqwen4-35b-a3b-channel-w8a8-slimquant-ifb-bw1100-144g-1x-vllm-033) |
|  | W8A8 | [0.33](#bw1100-144g-部署说明) | BW1100 | 144G | 2 | IFB (DP2EP2) | [**`>_`**](#hygonqwen4-35b-a3b-channel-w8a8-slimquant-ifb-dp2ep2-bw1100-144g-2x-vllm-033) |

## 启动命令

### Qwen4-35B-A3B IFB BW1000 2x vLLM 0.33

```bash
vllm serve Qwen/Qwen4-35B-A3B \
  --served-model-name Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --language-model-only \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 2 \
  --kv-cache-dtype fp8_e5m2 \
  --max-model-len auto \
  --moe-backend aiter \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}' \
  --max-num-batched-tokens 10240
```

### W8A8 BW 机器部署准备

BW1000 单卡 IFB、双卡 IFB（TP2）和 1P1D 部署使用 DFlash 投机解码，请下载 DMTP 权重 [piggyshen/Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)，并将启动命令中 `--speculative-config` 的 `model` 设置为容器内的权重路径。

按节点类型在宿主机上拉取 vLLM 0.33.0 镜像：

| 节点 | Docker 镜像拉取命令 |
| --- | --- |
| 811 | `docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261224-2223` |
| 其他 | `docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261224-2223` |

启动服务前，在每个运行 vLLM 的容器内拉取 [vllm-plugin-das 的 proj_033_qwen4_35B_A3B_FP8_W4A8 分支](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_qwen4_35B_A3B_FP8_W4A8)，从 `adapter_extension` 构建 wheel。构建成功后，先卸载旧插件，再用 `--no-deps` 安装新插件，保留镜像中的依赖版本。若 P、D 使用不同容器，请在两边分别执行。

```bash
(
  set -e
  git clone --single-branch --branch proj_033_qwen4_35B_A3B_FP8_W4A8 \
    https://github.com/HYGON-AI/vllm-plugin-das.git
  cd vllm-plugin-das
  python3 -m pip wheel --no-deps --no-build-isolation \
    --wheel-dir ./dist ./adapter_extension

  python3 -m pip uninstall -y hcu-vllm-das-plugin
  python3 -m pip install --no-deps ./dist/hcu_vllm_das_plugin-*.whl
)
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB BW1100 1x vLLM 0.33

启动前请先完成 [W8A8 BW 机器部署准备](#w8a8-bw-机器部署准备)。

```bash
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  -tp 1 \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-ck \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": true}' \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB BW1000 1x vLLM 0.33

启动前请先完成 [W8A8 BW 机器部署准备](#w8a8-bw-机器部署准备)。

```bash
export VLLM_SERVER_DEV_MODE=1
export VLLM_KV_CACHE_LAYOUT=BLHNC
export VLLM_HCU_MAMBA_PREFILL_CHECKPOINT=1
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_DPEP_ACT_QUANT=1

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-aiter \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking":false}' \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-model-len 262144 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 8192 \
  --enable-prefix-caching \
  --prefix-match-unit 64 \
  --enable-mamba-shared-prefix-checkpoint \
  --speculative-config '{"method":"dflash","model":"/data/models/Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --compilation-config '{
    "mode": 3,
    "cudagraph_mode": "FULL_AND_PIECEWISE",
    "cudagraph_capture_sizes": [
      4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,
      68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,
      132,136,140,144,148,152,156,160,164,168,172,176,180,184,188,192,
      196,200,204,208,212,216,220,224,228,232,236,240,244,248,252,256,
      320,384,512,640,768,896,1024,1280,1536,1792,2048
    ],
    "max_cudagraph_capture_size": 2048
  }' \
  --gpu-memory-utilization 0.95 \
  --prefix-cache-retention-interval 2176
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB BW1000 2x vLLM 0.33

启动前请先完成 [W8A8 BW 机器部署准备](#w8a8-bw-机器部署准备)。

```bash
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_KV_CACHE_LAYOUT=BLHNC

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  -tp 1 \
  -dp 2 \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-ck \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": true}' \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --speculative-config '{"method":"dflash","model":"Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","cudagraph_capture_sizes":[4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,132,136,140,144,148,152,156,160,164,168,172,176,180,184,188,192,196,200,204,208,212,216,220,224,228,232,236,240,244,248,252,256],"max_cudagraph_capture_size":256}'
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors 1P1D BW1000 4x vLLM 0.33

启动前请先完成 [W8A8 BW 机器部署准备](#w8a8-bw-机器部署准备)。

> - 同机 1P1D（P 占 2 卡，D 占 2 卡）默认使用 Mooncake HIP IPC 传递 KV（`MC_USE_HIP_IPC=1`、`mooncake_protocol=hip`）；跨机部署时去掉 `MC_USE_HIP_IPC=1` 并将 `mooncake_protocol` 改为 `rdma`。
> - vLLM 默认自动获取本机 IP。多网卡环境下，建议在 P、D 启动前分别设置 `VLLM_HOST_IP`，指定对端可访问的本机 IP。

#### P node

```bash
export HIP_VISIBLE_DEVICES=0,1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18990
export MC_USE_HIP_IPC=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_KV_CACHE_LAYOUT=BLHNC
export VLLM_HCU_PREFILL_EP_IDLE=1
export VLLM_HCU_PREFILL_DELAYER=1
export VLLM_HCU_PREFILL_DELAYER_MAX_WAIT_MS=30

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  -tp 1 \
  -dp 2 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --engram-config.embedding_across_dp=true \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --gdn-prefill-backend hcu-ck \
  --port 8010 \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": true}' \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-model-len 262144 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 10240 \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --speculative-config '{"method":"dflash","model":"Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"hip"}}'
```

#### D node

```bash
export HIP_VISIBLE_DEVICES=2,3
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18999
export MC_USE_HIP_IPC=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_KV_CACHE_LAYOUT=BLHNC

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  -tp 1 \
  -dp 2 \
  --data-parallel-rpc-port 29650 \
  --prefill-context-parallel-size 1 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --all2all-backend allgather_reducescatter \
  --engram-config.embedding_across_dp=true \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-ck \
  --port 8011 \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": true}' \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-model-len 262144 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 256 \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --speculative-config '{"method":"dflash","model":"Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","cudagraph_capture_sizes":[4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,132,136,140,144,148,152,156,160,164,168,172,176,180,184,188,192,196,200,204,208,212,216,220,224,228,232,236,240,244,248,252,256],"max_cudagraph_capture_size":256}' \
  --gpu-memory-utilization 0.95 \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer","kv_connector_extra_config":{"mooncake_protocol":"hip"}}'
```

#### Mooncake Connector Proxy

P、D 服务就绪后启动 HCU 版代理（位于 `vllm-plugin-das` 仓库）：

```bash
python3 -u "<vllm_plugin_das_dir>/examples/disaggregated_serving_mooncake/mooncake_connector_proxy_hcu.py" \
  --host 0.0.0.0 \
  --port 9645 \
  --prefill "http://<p_node_ip>:8010" 18990 \
  --decode "http://<d_node_ip>:8011"
```

### W8A8 K100_AI 部署准备

在宿主机上按权重拉取对应镜像。启动容器时映射端口（`-p 127.0.0.1:8000:8000`），以便在宿主机[验证服务](#k100_ai-服务验证)。

| 方案 | Docker 镜像拉取命令 |
| --- | --- |
| [compressed-tensors + DFlash](#hygonqwen4-35b-a3b-channel-int8-w8a8-compressed-tensors-ifb-k100_ai-1x-vllm-033)（内网） | `docker pull 10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-20261224-2223` |
| [SlimQuant + MTP](#hygonqwen4-35b-a3b-channel-w8a8-slimquant-ifb-k100_ai-1x-vllm-033) | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:vllm0.33.0-dtk2610-qwen4-35b-a3b-channel-w8a8-slimquant-1210` |

SlimQuant 使用镜像自带插件，可直接启动。**仅 compressed-tensors 需要以下两步。**

1. 下载 [DMTP 权重](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp) 并挂载到容器内的 `/data/models/Qwen4_35B_A3B_dmtp`。若挂载路径不同，请同步修改 `--speculative-config` 中的 `model`。
2. 在容器内从 [vllm-plugin-das 的 W8A8 INT8 分支](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_qwen4_35B_A3B_W8A8_INT8) 构建并重装插件。该分支已合入 [PR #786](https://github.com/HYGON-AI/vllm-plugin-das/pull/786)。

```bash
(
  set -e
  cd "$(mktemp -d)"
  git clone --depth 1 --branch proj_033_qwen4_35B_A3B_W8A8_INT8 \
    https://github.com/HYGON-AI/vllm-plugin-das.git
  cd vllm-plugin-das
  python3 -m pip wheel --no-deps --no-build-isolation \
    --wheel-dir ./dist ./adapter_extension
  python3 -m pip install --force-reinstall --no-deps ./dist/hcu_vllm_das_plugin-*.whl
)
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB K100_AI 1x vLLM 0.33

启动前请先完成 [W8A8 K100_AI 部署准备](#w8a8-k100_ai-部署准备)。

```bash
export VLLM_SERVER_DEV_MODE=1
export VLLM_KV_CACHE_LAYOUT=BLHNC
export VLLM_HCU_MAMBA_PREFILL_CHECKPOINT=1
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_QWEN4_HC_TP1=boltops
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_DPEP_ACT_QUANT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  --served-model-name qwen4 \
  --tensor-parallel-size 1 \
  --moe-backend triton \
  --gdn-prefill-backend triton \
  --default-chat-template-kwargs '{"enable_thinking":false}' \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --max-model-len 262144 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 16384 \
  --enable-prefix-caching \
  --speculative-config '{"method":"dflash","model":"/data/models/Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --compilation-config '{
    "mode": 3,
    "cudagraph_mode": "FULL_AND_PIECEWISE",
    "cudagraph_capture_sizes": [
      4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,
      68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,
      132,136,140,144,148,152,156,160,164,168,172,176,180,184,188,192,
      196,200,204,208,212,216,220,224,228,232,236,240,244,248,252,256,
      320,384,512,640,768,896,1024,1280,1536,1792,2048
    ],
    "max_cudagraph_capture_size": 2048
  }' \
  --gpu-memory-utilization 0.95
```

### hygon/Qwen4-35B-A3B-channel-w8a8-slimquant IFB K100_AI 1x vLLM 0.33

启动前请先完成 [W8A8 K100_AI 部署准备](#w8a8-k100_ai-部署准备)。

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export HCU_QWEN4_QSA_PREDECODED=0

vllm serve hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --served-model-name qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --tokenizer-mode qwen4 \
  --worker-extension-cls hcu_vllm_das.qwen4.worker_quant_audit.QuantizationAuditWorker \
  --gpu-memory-utilization 0.85 \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --tensor-parallel-size 1 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'
```

### BW1100 144G 部署说明

以下 6 组配方针对 **BW1100 144G**（mlx 节点）补齐，均保留完整多模态视觉编码器（无需 `--language-model-only`），沿用上文 [W8A8 BW 机器部署准备](#w8a8-bw-机器部署准备) 的 vLLM 0.33.0 镜像体系（非 `sf_b090` 版本，实测于 `20261227-2226` 镜像）：

- **BF16 与 SlimQuant W8A8（下述前 4 组）**：直接使用镜像自带插件，**无需**覆盖安装 `proj_033_qwen4_35B_A3B_FP8_W4A8` 分支；在 BW1100（`gfx938`）原生镜像上需设置 `VLLM_HCU_USE_CUSTOM_CAUSAL_CONV1D=0`，SlimQuant 另需 `HCU_INT8_HIP_GEMM=0`。
- **INT8 W8A8 compressed-tensors（下述后 2 组）**：按上文 [W8A8 K100_AI 部署准备](#w8a8-k100_ai-部署准备) 中的步骤安装 [vllm-plugin-das 的 `proj_033_qwen4_35B_A3B_W8A8_INT8` 分支](https://github.com/HYGON-AI/vllm-plugin-das/tree/proj_033_qwen4_35B_A3B_W8A8_INT8)插件，并设置 `HCU_INT8_HIP_GEMM=0`；使用 DFlash 投机解码时需下载草稿权重 [piggyshen/Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)。

### Qwen4-35B-A3B IFB BW1100 144G 1x vLLM 0.33

启动前请先确认 [BW1100 144G 部署说明](#bw1100-144g-部署说明)（使用镜像自带插件）。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export VLLM_HCU_USE_CUSTOM_CAUSAL_CONV1D=0

HIP_VISIBLE_DEVICES=0 vllm serve Qwen/Qwen4-35B-A3B \
  --served-model-name Qwen/Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
```

### Qwen4-35B-A3B IFB BW1100 144G 2x TP2 vLLM 0.33

启动前请先确认 [BW1100 144G 部署说明](#bw1100-144g-部署说明)（使用镜像自带插件）。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export VLLM_HCU_USE_CUSTOM_CAUSAL_CONV1D=0

HIP_VISIBLE_DEVICES=0,1 vllm serve Qwen/Qwen4-35B-A3B \
  --served-model-name Qwen/Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 2 \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 128 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
```

### hygon/Qwen4-35B-A3B-channel-w8a8-slimquant IFB BW1100 144G 1x vLLM 0.33

启动前请先确认 [BW1100 144G 部署说明](#bw1100-144g-部署说明)（使用镜像自带插件）。

```bash
export VLLM_HCU_USE_CUSTOM_CAUSAL_CONV1D=0
export HCU_INT8_HIP_GEMM=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1

HIP_VISIBLE_DEVICES=0 vllm serve hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --served-model-name qwen4 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
```

### hygon/Qwen4-35B-A3B-channel-w8a8-slimquant IFB DP2EP2 BW1100 144G 2x vLLM 0.33

启动前请先确认 [BW1100 144G 部署说明](#bw1100-144g-部署说明)（使用镜像自带插件）。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export VLLM_HCU_USE_CUSTOM_CAUSAL_CONV1D=0
export HCU_INT8_HIP_GEMM=0
export VLLM_HCU_PLE_PREFETCH_STREAM=1

HIP_VISIBLE_DEVICES=0,1 vllm serve hygon/Qwen4-35B-A3B-channel-w8a8-slimquant \
  --served-model-name qwen4 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --data-parallel-size 2 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --all2all-backend allgather_reducescatter \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 128 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB DFlash BW1100 144G 1x vLLM 0.33

启动前请先完成 [BW1100 144G 部署说明](#bw1100-144g-部署说明) 中的 `proj_033_qwen4_35B_A3B_W8A8_INT8` 插件安装与 DMTP 权重准备。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export HCU_INT8_HIP_GEMM=0
export VLLM_HCU_SKINNY_LM_HEAD=0
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_QWEN4_DMTP=1
export VLLM_HCU_DMTP_FP8_ATTN=1

HIP_VISIBLE_DEVICES=0 vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  --served-model-name qwen4 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --gdn-prefill-backend hcu-ck \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config '{"method":"dflash","model":"piggyshen/Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}'
```

### hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors IFB MTP3 BW1100 144G 1x vLLM 0.33

启动前请先完成 [BW1100 144G 部署说明](#bw1100-144g-部署说明) 中的 `proj_033_qwen4_35B_A3B_W8A8_INT8` 插件安装。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export HCU_INT8_HIP_GEMM=0
export VLLM_HCU_SKINNY_LM_HEAD=0
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1

HIP_VISIBLE_DEVICES=0 vllm serve hygon/Qwen4-35B-A3B-Channel-INT8-w8a8-compressed-tensors \
  --served-model-name qwen4 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --gdn-prefill-backend hcu-ck \
  --engram-config.cpu_offload=true \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --max-model-len 65536 \
  --max-num-seqs 128 \
  --max-num-batched-tokens 8192 \
  --gpu-memory-utilization 0.90 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
```

## API 调用

### K100_AI 服务验证

服务就绪后，在宿主机另开终端。两种方案的服务名均为 `qwen4`。

```bash
curl -fsS http://127.0.0.1:8000/v1/models

curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen4","max_tokens":2048,"messages":[{"role":"user","content":"中国的首都是哪里？"}]}'
```

模型列表中出现 `qwen4` 且 `choices[0].message.content` 包含回答，即验证通过。

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen4-35B-A3B",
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
    "model": "Qwen/Qwen4-35B-A3B",
    "max_tokens": 2048,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": [
        {"type": "text", "text": "中国的首都是哪里？"}
      ]}
    ]
  }'
```
