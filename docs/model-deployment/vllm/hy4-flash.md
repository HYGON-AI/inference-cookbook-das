# Hy4 Flash on vLLM

## 模型简介

Hy4 Flash 是 Hy 系列模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/Hy4-flash-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-flash-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#hy4-flash-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 20 | 2P1D | shca(sf_b075) | [**`>_`**](#hy4-flash-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-20x-2p1d-shcasf_b075) |

## 环境

```text
镜像：10.16.1.152:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261224-2223
```

在每个容器中安装插件：

```bash
if [[ ! -d /opt/vllm-plugin-das ]]; then
  git clone --depth 1 --branch proj_033_hy4_flash_w4a8 \
    https://github.com/HYGON-AI/vllm-plugin-das.git /opt/vllm-plugin-das
fi
mkdir -p /wheels
python3 -m pip wheel --no-deps --no-build-isolation \
  --wheel-dir /wheels /opt/vllm-plugin-das/adapter_extension
python3 -m pip install --no-deps /wheels/hcu_vllm_das_plugin-*.whl
```

## 启动命令

### Hy4-flash-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8  # <=8MiB 走 AITER Custom AllReduce，更大走默认通信

vllm serve hygon/Hy4-flash-Channel-INT4-w4a8 \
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
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}' \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,144,192,256,320,384]}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true}'
```

### Hy4-flash-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 20x 2P1D shca(sf_b075)

P 使用 2 台节点，每台 8 卡；D 使用 1 台节点、4 卡。P、D 服务端口为 `8000`，Proxy 端口为 `8001`。将 `<模型目录>`、`<P0_IP>`、`<P1_IP>`、`<D_IP>` 换成实际值。每台 P 先启动 owner，再启动 vLLM。P 节点需预留至少 118 GiB 主存。

#### P0 owner

owner 负责把 Engram 表加载到本机共享内存，供随后启动的 P 服务挂载。

```bash
export MODEL_DIR="<模型目录>"
export OWNER_DIR=/tmp/hy4-flash-p0
export RUN_ID=1234567890abcdef1234567890abcdef  # 共享 Engram 配对 ID，须与本机 P 服务一致
install -d -m 700 "$OWNER_DIR"
HIP_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=8 \
  python3 -m hcu_vllm_das.models.hy_v4_flash.shared_engram \
  --model "$MODEL_DIR" --socket "$OWNER_DIR/owner.sock" --run-id "$RUN_ID"
```

#### P0

保持 owner 运行，另开终端启动：

```bash
export MODEL_ID=hygon/Hy4-flash-Channel-INT4-w4a8
export MODEL_DIR="<模型目录>"
export P_IP="<P0_IP>"
export OWNER_DIR=/tmp/hy4-flash-p0
export RUN_ID=1234567890abcdef1234567890abcdef  # 共享 Engram 配对 ID，须与本机 owner 一致
export HF_CONFIG_DIR=/tmp/hy4-flash-hf-config
export VLLM_USE_MODELSCOPE=1
mkdir -p "$HF_CONFIG_DIR"
python3 - <<'PY'
import json, os
from pathlib import Path
src = Path(os.environ["MODEL_DIR"]) / "config.json"
dst = Path(os.environ["HF_CONFIG_DIR"]) / "config.json"
c = json.loads(src.read_text())
c["text_config"]["flash_deepep_ht"] = True
dst.write_text(json.dumps(c))
PY
printf 'Y\n' > /sys/module/hycu/parameters/no_system_mem_limit

export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8  # <=8MiB 走 AITER Custom AllReduce，更大走默认通信
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP=1
export HCU_HY4_FLASH_EXPERIMENTAL_HT_PREFILL_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP_EP_HT=1
export HCU_HY4_FLASH_EXPERIMENTAL_MEGAMOE=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP=$P_IP
export OMP_NUM_THREADS=8

numactl --interleave=all vllm serve "$MODEL_ID" \
  --host 0.0.0.0 --port 8000 \
  --tensor-parallel-size 1 \
  --master-port 29821 \
  --data-parallel-rpc-port 29823 \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --dtype bfloat16 \
  --max-model-len 262144 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --max-num-scheduled-tokens 8192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-memory-bytes 17179869184 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --enable-prefix-caching \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"PIECEWISE","custom_ops":["none"],"cudagraph_capture_sizes":[1,2,4,8,16,32,64],"inductor_compile_config":{"benchmark_combo_kernel":false}}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_pcp":true,"hyv4_flash_engram_shared":{"socket":"'"$OWNER_DIR"'/owner.sock","run_id":"'"$RUN_ID"'"},"hy4_flash_pcp_ep_ht":true,"hy4_flash_megamoe":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2},"kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --hf-config-path "$HF_CONFIG_DIR"
```

#### P1 owner

owner 负责把 Engram 表加载到本机共享内存，供随后启动的 P 服务挂载。

```bash
export MODEL_DIR="<模型目录>"
export OWNER_DIR=/tmp/hy4-flash-p1
export RUN_ID=1234567890abcdef1234567890abcdef  # 共享 Engram 配对 ID，须与本机 P 服务一致
install -d -m 700 "$OWNER_DIR"
HIP_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=8 \
  python3 -m hcu_vllm_das.models.hy_v4_flash.shared_engram \
  --model "$MODEL_DIR" --socket "$OWNER_DIR/owner.sock" --run-id "$RUN_ID"
```

#### P1

保持 owner 运行，另开终端启动：

```bash
export MODEL_ID=hygon/Hy4-flash-Channel-INT4-w4a8
export MODEL_DIR="<模型目录>"
export P_IP="<P1_IP>"
export OWNER_DIR=/tmp/hy4-flash-p1
export RUN_ID=1234567890abcdef1234567890abcdef  # 共享 Engram 配对 ID，须与本机 owner 一致
export HF_CONFIG_DIR=/tmp/hy4-flash-hf-config
export VLLM_USE_MODELSCOPE=1
mkdir -p "$HF_CONFIG_DIR"
python3 - <<'PY'
import json, os
from pathlib import Path
src = Path(os.environ["MODEL_DIR"]) / "config.json"
dst = Path(os.environ["HF_CONFIG_DIR"]) / "config.json"
c = json.loads(src.read_text())
c["text_config"]["flash_deepep_ht"] = True
dst.write_text(json.dumps(c))
PY
printf 'Y\n' > /sys/module/hycu/parameters/no_system_mem_limit

export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8  # <=8MiB 走 AITER Custom AllReduce，更大走默认通信
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP=1
export HCU_HY4_FLASH_EXPERIMENTAL_HT_PREFILL_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP_EP_HT=1
export HCU_HY4_FLASH_EXPERIMENTAL_MEGAMOE=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP=$P_IP
export OMP_NUM_THREADS=8

numactl --interleave=all vllm serve "$MODEL_ID" \
  --host 0.0.0.0 --port 8000 \
  --tensor-parallel-size 1 \
  --master-port 29821 \
  --data-parallel-rpc-port 29823 \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --dtype bfloat16 \
  --max-model-len 262144 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --max-num-scheduled-tokens 8192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-memory-bytes 17179869184 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --enable-prefix-caching \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"PIECEWISE","custom_ops":["none"],"cudagraph_capture_sizes":[1,2,4,8,16,32,64],"inductor_compile_config":{"benchmark_combo_kernel":false}}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_pcp":true,"hyv4_flash_engram_shared":{"socket":"'"$OWNER_DIR"'/owner.sock","run_id":"'"$RUN_ID"'"},"hy4_flash_pcp_ep_ht":true,"hy4_flash_megamoe":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2},"kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --hf-config-path "$HF_CONFIG_DIR"
```

#### D

```bash
export VLLM_USE_MODELSCOPE=1
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8  # <=8MiB 走 AITER Custom AllReduce，更大走默认通信
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_TP_DP_DFLY=1
export HCU_HY4_FLASH_EXPERIMENTAL_PD_DFLY=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18612
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP="<D_IP>"
export OMP_NUM_THREADS=8

numactl --interleave=all vllm serve hygon/Hy4-flash-Channel-INT4-w4a8 \
  --host 0.0.0.0 --port 8000 \
  --tensor-parallel-size 2 \
  --data-parallel-size 2 \
  --data-parallel-size-local 2 \
  --master-port 29812 \
  --data-parallel-rpc-port 29814 \
  --all2all-backend allgather_reducescatter \
  --moe-backend aiter \
  --dtype bfloat16 \
  --max-model-len 262144 \
  --max-num-seqs 32 \
  --max-num-batched-tokens 192 \
  --max-num-scheduled-tokens 192 \
  --gpu-memory-utilization 0.85 \
  --kv-cache-memory-bytes 25769803776 \
  --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE \
  --enable-prefix-caching \
  --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' \
  --generation-config vllm \
  --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,128,192]}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_tp_dp":true,"hy4_flash_tp_dp_graph":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2}}' \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}'
```

#### Proxy

```bash
python3 /opt/vllm-plugin-das/experiments/hy4_pd_proxy/serve_pd_fresh_20261218.py \
  --host 0.0.0.0 --port 8001 \
  --prefill "http://<P0_IP>:8000" 18621 \
  --prefill "http://<P1_IP>:8000" 18621 \
  --decode "http://<D_IP>:8000"
```

## API 调用

### IFB

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/Hy4-flash-Channel-INT4-w4a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```

### PD 分离

```bash
curl "http://<D_IP>:8001/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/Hy4-flash-Channel-INT4-w4a8", "messages": [{"role": "user", "content": "中国的首都是哪里？"}], "max_tokens": 128}'
```
