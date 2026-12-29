# Qwen4 on vLLM

## 模型简介

Qwen4 系列模型面向长上下文推理与工具调用场景，支持 vLLM 部署。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B) | BF16 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen4-35b-a3b-bf16-vllm-033-bw1000-64g-2x-tp2-mlx) |
| Qwen4-35B-A3B-W8A8 | W8A8 | [0.33](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen4-35b-a3b-w8a8-w8a8-vllm-033-bw1100-96g-1x-tp1-mlx) |
|  | W8A8 | [0.33](../docker_images.md) | BW1000 | 64G | 2 | DP2EP2 | mlx | [**`>_`**](#qwen4-35b-a3b-w8a8-w8a8-vllm-033-bw1000-64g-2x-dp2ep2-mlx) |
|  | W8A8 | [0.33](../docker_images.md) | BW1000 | 64G | 4 | DP2EP2+DP2EP2 | mlx | [**`>_`**](#qwen4-35b-a3b-w8a8-w8a8-vllm-033-bw1000-64g-4x-dp2ep2dp2ep2-mlx) |
| Qwen4-35B-A3B-W4A8 | W4A8 | [0.33](../docker_images.md) | BW1000 | 64G | 1 | IFB | shca(sf_b090) | [**`>_`**](#qwen4-35b-a3b-w4a8-vllm-033-bw1000-64g-1x-ifb-shcasf_b090) |
|  | W4A8 | [0.33](../docker_images.md) | BW1000 | 64G | 4 | DP2EP2+DP2EP2 | shca(sf_b090) | [**`>_`**](#qwen4-35b-a3b-w4a8-vllm-033-bw1000-64g-4x-dp2ep2dp2ep2-shcasf_b090) |
|  | W4A8 | [0.33](../docker_images.md) | BW1100 | 144G | 1 | IFB | mlx | [**`>_`**](#qwen4-35b-a3b-w4a8-vllm-033-bw1100-144g-1x-ifb-mlx) |
| Qwen4-35B-A3B-FP8 | FP8 | [0.33](../docker_images.md) | BW1100 | 96G | 1 | IFB | mlx | [**`>_`**](#qwen4-35b-a3b-fp8-vllm-033-bw1100-96g-1x-ifb-mlx) |

## 启动命令

### Qwen4-35B-A3B BF16 vLLM 0.33 BW1000 64G 2x TP2 mlx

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

### Qwen4-35B-A3B-W8A8 W8A8 vLLM 0.33 BW1100 96G 1x TP1 mlx
```bash
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve Qwen4-35B-A3B-W8A8 \
  -tp 1 \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-ck \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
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

### Qwen4-35B-A3B-W8A8 W8A8 vLLM 0.33 BW1000 64G 2x DP2EP2 mlx
```bash
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1

vllm serve /models/Qwen4-35B-A3B-w8a8-compressed-tensors-ple-mtp \
  -tp 1 \
  -dp 2 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --moe-backend aiter \
  --gdn-prefill-backend hcu-ck \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --trust-remote-code \
  --engram-config.cpu_offload=true \
  --engram-config.embedding_across_dp=true \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-seqs 64 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE"}' \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --all2all-backend allgather_reducescatter
```

### Qwen4-35B-A3B-W8A8 W8A8 vLLM 0.33 BW1000 64G 4x DP2EP2+DP2EP2 mlx

> - DMTP 投机解码权重下载：[piggyshen/Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)
> - 同机 1P1D（P 占 2 卡，D 占 2 卡）默认使用 Mooncake HIP IPC 传递 KV（`MC_USE_HIP_IPC=1`、`mooncake_protocol=hip`）；跨机部署时去掉 `MC_USE_HIP_IPC=1` 并将 `mooncake_protocol` 改为 `rdma`。

#### P node

```bash
export HIP_VISIBLE_DEVICES=0,1
export VLLM_HOST_IP=<p_node_ip>
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18990
export VLLM_DP_MASTER_PORT=29500
export MC_USE_HIP_IPC=1
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_QWEN4_DMTP=1
export VLLM_HCU_DMTP_FP8_ATTN=1
export VLLM_KV_CACHE_LAYOUT=BLHNC
export VLLM_HCU_PREFILL_EP_IDLE=1
export VLLM_HCU_PREFILL_DELAYER=1
export VLLM_HCU_PREFILL_DELAYER_MAX_WAIT_MS=30

vllm serve Qwen4-35B-A3B-W8A8 \
  -tp 1 \
  -dp 2 \
  --enable-expert-parallel \
  --enable-ep-weight-filter \
  --engram-config.embedding_across_dp=true \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --gdn-prefill-backend hcu-ck \
  --host 0.0.0.0 \
  --port 8010 \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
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
export VLLM_HOST_IP=<d_node_ip>
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18999
export VLLM_DP_MASTER_PORT=29600
export MC_USE_HIP_IPC=1
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_HCU_PLE_PREFETCH_STREAM=1
export VLLM_HCU_QWEN4_DMTP=1
export VLLM_HCU_DMTP_FP8_ATTN=1
export VLLM_KV_CACHE_LAYOUT=BLHNC

vllm serve Qwen4-35B-A3B-W8A8 \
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
  --host 0.0.0.0 \
  --port 8011 \
  --served-model-name qwen4 \
  --default-chat-template-kwargs '{"enable_thinking": false}' \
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
export VLLM_HCU_MOONCAKE_FIRST_TOKEN=1

python3 -u "<vllm_plugin_das_dir>/examples/disaggregated_serving_mooncake/mooncake_connector_proxy_hcu.py" \
  --host 0.0.0.0 \
  --port 9645 \
  --prefill "http://<p_node_ip>:8010" 18990 \
  --decode "http://<d_node_ip>:8011"
```

### Qwen4-35B-A3B W4A8 vLLM 0.33 BW1000 64G 1x IFB shca(sf_b090)

> 镜像：`42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261223-2223`
>
> 模型：[Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors](https://modelscope.cn/models/hygon/Qwen4-35B-A3B-Channel-w4a8-compressed-tensors)
>
> DMTp draft：[Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)

**W4A8 插件安装**：

```bash
git clone --depth 1 --branch proj_033_qwen4_35B_A3B_FP8_W4A8 https://github.com/HYGON-AI/vllm-plugin-das.git
cd vllm-plugin-das
python3 -m pip wheel --no-deps --no-build-isolation --wheel-dir ./dist ./adapter_extension
python3 -m pip uninstall -y hcu-vllm-das-plugin
python3 -m pip install --no-deps --force-reinstall ./dist/hcu_vllm_das_plugin-0.33.0-py3-none-any.whl
```

```bash
unset HCU_QWEN4_CT_DEEPEP_LL HCU_QWEN4_CT_DEEPEP_HT
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_GDN_PREFILL_BACKEND=hcu-ck
export VLLM_HCU_QWEN4_DMTP_KV_DTYPE=fp8_e5m2
export VLLM_HCU_QWEN4_MTP_LOCAL_ARGMAX=0

vllm serve /model/Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors \
  --served-model-name Qwen4-35B-A3B-GPTQ-W4A8 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.93 \
  --tensor-parallel-size 1 \
  --numa-bind \
  --disable-flashinfer-autotune \
  --kv-cache-dtype fp8_e5m2 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"dflash","model":"Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --engram-config '{"cpu_offload": true}' \
  --prefix-match-unit 32 \
  --prefix-cache-retention-interval 2144 \
  --enable-mamba-shared-prefix-checkpoint \
  --renderer-num-workers 1
```

> current reviewed 代码默认已开启 W8QSA e5m2 与 PAD_G12，且旧自研库（qsa_gate/fast_qsa_select/fast_metadata）门控默认为0，因此无需再显式设置 `VLLM_HCU_QSA_PAD_G12` / `VLLM_HCU_QWEN4_W8A8_QSA` / 旧库 disable env；主 KV cache 统一使用 `fp8_e5m2`（不再使用旧 W4A8 QSA 的 `fp8_e4m3` 路径）。

> **IFB 下何时使用 `--long-prefill-token-threshold 64 --long-prefill-token-threshold-adaptive`：** 默认不启用；长 prompt 高并发（如 `pcg_agent80`，~33.6k tokens）开 adaptive 会压缩 prefill chunk，TTFT 反而恶化。
> 仅当 IFB 并发 > 1、多个长请求同时到达且更看重 TPOT / decode 不被长 prefill 饿死时才加回；代价是 TTFT 变长、总吞吐略降。

### Qwen4-35B-A3B FP8 vLLM 0.33 BW1100 96G 1x IFB mlx

> 镜像：`42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261223-2223`

```bash
vllm serve /model/Qwen4-35B-A3B-w8a8-fp8-compressed-tensors \
  --served-model-name Qwen4-35B-A3B-FP8 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.93 \
  --tensor-parallel-size 1 \
  --numa-bind \
  --disable-flashinfer-autotune \
  --kv-cache-dtype fp8_e4m3 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --engram-config '{"cpu_offload": true}' \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --renderer-num-workers 1
```

> FP8 MoE 使用 `--moe-backend triton`；AITER FP8 MoE 在 HCU 上不可用。本配方使用 MTP3，不需要设置 DMTP 相关环境变量。

### Qwen4-35B-A3B W4A8 vLLM 0.33 BW1000 64G 4x DP2EP2+DP2EP2 shca(sf_b090)

> 镜像：`42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261223-2223`
>
> 模型：[Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors](https://modelscope.cn/models/hygon/Qwen4-35B-A3B-Channel-w4a8-compressed-tensors)
>
> DMTp draft：[Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)

**W4A8 插件安装**：

```bash
git clone --depth 1 --branch proj_033_qwen4_35B_A3B_FP8_W4A8 https://github.com/HYGON-AI/vllm-plugin-das.git
cd vllm-plugin-das
python3 -m pip wheel --no-deps --no-build-isolation --wheel-dir ./dist ./adapter_extension
python3 -m pip uninstall -y hcu-vllm-das-plugin
python3 -m pip install --no-deps --force-reinstall ./dist/hcu_vllm_das_plugin-0.33.0-py3-none-any.whl
```

#### P node

```bash
unset HCU_QWEN4_CT_DEEPEP_LL
export HCU_QWEN4_CT_DEEPEP_HT=1
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_GDN_PREFILL_BACKEND=hcu-ck
export VLLM_HCU_QWEN4_DMTP_KV_DTYPE=fp8_e5m2
export VLLM_HCU_QWEN4_MTP_LOCAL_ARGMAX=0

vllm serve /model/Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors \
  --served-model-name Qwen4-35B-A3B-GPTQ-W4A8 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.93 \
  --tensor-parallel-size 1 \
  --data-parallel-size 2 \
  --numa-bind \
  --master-port 38731 \
  --data-parallel-rpc-port 38732 \
  --api-server-count 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_high_throughput \
  --expert-placement-strategy linear \
  --disable-flashinfer-autotune \
  --kv-cache-dtype fp8_e5m2 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method": "mtp", "num_speculative_tokens": 3, "index_share_for_mtp_iteration": true}' \
  --max-num-batched-tokens 8192 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --engram-config '{"cpu_offload": true}' \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --long-prefill-token-threshold 64 \
  --long-prefill-token-threshold-adaptive \
  --scheduler-cls hcu_vllm_das.qwen4.prefix_admission_scheduler.HybridPrefillAsyncScheduler \
  --renderer-num-workers 1 \
  --enforce-eager
```

#### D node

```bash
export HCU_QWEN4_CT_DEEPEP_LL=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_IPC_MNVL_NPES=4
unset HCU_QWEN4_CT_DEEPEP_HT
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_GDN_PREFILL_BACKEND=hcu-ck
export VLLM_HCU_QWEN4_DMTP_KV_DTYPE=fp8_e5m2
export VLLM_HCU_QWEN4_MTP_LOCAL_ARGMAX=0

vllm serve /model/Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors \
  --served-model-name Qwen4-35B-A3B-GPTQ-W4A8 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.93 \
  --tensor-parallel-size 1 \
  --data-parallel-size 2 \
  --numa-bind \
  --master-port 38731 \
  --data-parallel-rpc-port 38732 \
  --api-server-count 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --expert-placement-strategy linear \
  --disable-flashinfer-autotune \
  --kv-cache-dtype fp8_e5m2 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend deep_gemm \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method": "mtp", "num_speculative_tokens": 3, "index_share_for_mtp_iteration": true}' \
  --max-num-batched-tokens 512 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --engram-config '{"cpu_offload": true}' \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --long-prefill-token-threshold 64 \
  --long-prefill-token-threshold-adaptive \
  --scheduler-cls hcu_vllm_das.qwen4.prefix_admission_scheduler.HybridPrefillAsyncScheduler \
  --renderer-num-workers 1
```

#### D node (DMTp)

> - DMTP 投机解码权重下载：[piggyshen/Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)
> - 需要上面的 `shca(sf_b090)` `20261223-2223` 镜像与支持 DMTp 的 `vllm-plugin-das` 分支。
> - target 与 DMTp draft 统一使用 `--kv-cache-dtype fp8_e5m2`；DMTp 仍设置 `VLLM_HCU_QWEN4_DMTP_KV_DTYPE=fp8_e5m2`。

```bash
export HCU_QWEN4_CT_DEEPEP_LL=1
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_IPC_MNVL_NPES=4
unset HCU_QWEN4_CT_DEEPEP_HT
export VLLM_HCU_QSA_FUSED_PREPARE=flash_attn
export VLLM_HCU_GDN_PREFILL_BACKEND=hcu-ck
export VLLM_HCU_QWEN4_DMTP_KV_DTYPE=fp8_e5m2
export VLLM_HCU_QWEN4_MTP_LOCAL_ARGMAX=0

vllm serve /model/Qwen4-35B-A3B-w4a8-GPTQ-compressed-tensors \
  --served-model-name Qwen4-35B-A3B-GPTQ-W4A8 \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --gpu-memory-utilization 0.93 \
  --tensor-parallel-size 1 \
  --data-parallel-size 2 \
  --numa-bind \
  --master-port 38731 \
  --data-parallel-rpc-port 38732 \
  --api-server-count 1 \
  --enable-expert-parallel \
  --all2all-backend deepep_low_latency \
  --expert-placement-strategy linear \
  --disable-flashinfer-autotune \
  --kv-cache-dtype fp8_e5m2 \
  --attention-config.indexer_kv_dtype fp8 \
  --attention-backend FLASH_ATTN \
  --moe-backend deep_gemm \
  --enable-auto-tool-choice \
  --tool-call-parser qwen4 \
  --reasoning-parser qwen4 \
  --speculative-config '{"method":"dflash","model":"Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 512 \
  --max-num-seqs 128 \
  --safetensors-load-strategy eager \
  --engram-config '{"cpu_offload": true}' \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --long-prefill-token-threshold 64 \
  --long-prefill-token-threshold-adaptive \
  --scheduler-cls hcu_vllm_das.qwen4.prefix_admission_scheduler.HybridPrefillAsyncScheduler \
  --renderer-num-workers 1
```


### Qwen4-35B-A3B W4A8 vLLM 0.33 BW1100 144G 1x IFB mlx

> 镜像：沿用上文 vLLM 0.33.0 镜像体系（mlx 节点使用不带 `sf_b090` 后缀的版本，实测于 `20261227-2226` 镜像）
>
> 模型：[hygon/Qwen4-35B-A3B-Channel-w4a8-compressed-tensors](https://modelscope.cn/models/hygon/Qwen4-35B-A3B-Channel-w4a8-compressed-tensors)
>
> DMTP draft：[piggyshen/Qwen4_35B_A3B_dmtp](https://www.modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp)
>
> 插件：与上文 BW1000 W4A8 相同，安装 `vllm-plugin-das` 的 `proj_033_qwen4_35B_A3B_FP8_W4A8` 分支；BW1100（`gfx938`）使用 `--kv-cache-dtype fp8_e4m3` 并需设置 `HCU_INT8_HIP_GEMM=0`，144G 显存保留完整多模态视觉编码器。

```bash
export VLLM_ENGINE_READY_TIMEOUT_S=1800
export HCU_INT8_HIP_GEMM=0
export VLLM_HCU_QWEN4_DMTP=1
export VLLM_HCU_DMTP_FP8_ATTN=1

HIP_VISIBLE_DEVICES=0 vllm serve hygon/Qwen4-35B-A3B-Channel-w4a8-compressed-tensors \
  --served-model-name Qwen/Qwen4-35B-A3B \
  --tokenizer-mode qwen4 \
  --trust-remote-code \
  --enable-prefix-caching \
  --prefix-match-unit 32 \
  --enable-mamba-shared-prefix-checkpoint \
  --tensor-parallel-size 1 \
  --moe-backend aiter \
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
  --speculative-config '{"method":"dflash","model":"piggyshen/Qwen4_35B_A3B_dmtp","num_speculative_tokens":3}'
```


## API 调用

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
