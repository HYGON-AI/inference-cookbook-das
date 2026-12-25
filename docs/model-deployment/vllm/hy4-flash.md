# HY4 Flash on vLLM

本文提供 HY4 Flash Channel INT4 W4A8 在 BW1000 上的 TP4 IFB 和 20 卡 2P1D 部署命令。地址、网卡名和模型路径按实际环境替换。

## 模型列表

| 模型 | 量化 | 镜像 / vLLM | 硬件 | 卡数 | 部署 |
|---|---|---|---|---:|---|
| [hygon/Hy4-flash-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-flash-Channel-INT4-w4a8) | INT4 W4A8 | DTK26.10 / vLLM 0.33.0 | BW1000，64 GiB | 4 | TP4 IFB |
| 同上 | INT4 W4A8 | DTK26.10 / vLLM 0.33.0 | BW1000，64 GiB | 20 | 2P1D：P=TP1/PCP8/EP8，D=TP2/DP2 |

## 环境和依赖

HY4 Flash 尚未合入主线，不能直接使用当前主线最新镜像。使用已验证镜像：

```text
42.228.13.241:5000/hcu/base_env/vllm:0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b075-20261208-2254
```

环境要求：Python 3.12、Torch 2.13.0、DTK 26.10、BW1000/gfx936/80 CU/64 GiB，以及支持 DTK26.10 的驱动。模型约 198 GiB：

```bash
python3 -m pip install modelscope
modelscope download --model hygon/Hy4-flash-Channel-INT4-w4a8 \
  --local_dir /data/models/Hy4-flash-Channel-INT4-w4a8
```

将模型目录挂载为容器内 /model。P 节点还需约 118 GiB 共享 Engram 主存。RDMA 设备以下统一写作 shca_0，实际名称以 ibv_devinfo -l 为准。

## 安装代码和 wheel

P、D 使用同一个插件分支和提交：

```bash
git clone --branch proj_033_hy4_flash_w4a8 \
  https://github.com/HYGON-AI/vllm-plugin-das.git /opt/vllm-plugin-das
git -C /opt/vllm-plugin-das checkout --detach df438be973c4e6ac62ec88aa099f854c083e1f6b
python3 -m pip install --no-deps --no-build-isolation \
  /opt/vllm-plugin-das/adapter_extension
```

P 容器安装匹配 Torch 2.13.0 的两个 wheel：

```bash
python3 -m pip install --no-deps \
  /wheels/deepgemm-2.1.0+dtk2610.torch2130.2612111218.g1b0abc-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl
python3 -m pip install --no-deps \
  /wheels/deep_ep_shca-1.1.1+dtk2610.torch2130.2612081001.ga6e619-cp312-cp312-linux_x86_64.whl
```

镜像应已有 AITER 0.1.9+dtk2610.torch2130.2612071641.g1de16f。如果插件 wheel 不可用，可从上述提交源码构建：

```bash
python3 -m pip wheel --no-deps --no-build-isolation \
  --wheel-dir /wheels /opt/vllm-plugin-das/adapter_extension
python3 -m pip install --no-deps /wheels/hcu_vllm_das_plugin-*.whl
```

P 端还要应用 PCP Core 补丁，D 端不要应用：

```bash
VLLM_ROOT=$(python3 -c 'from pathlib import Path; import importlib.util; print(Path(importlib.util.find_spec("vllm").origin).parent.parent)')
PATCH=/opt/vllm-plugin-das/experiments/hy4_flash_pcp_20261209/core033_pcp_global_write.patch
git -C "$VLLM_ROOT" apply --check "$PATCH" && git -C "$VLLM_ROOT" apply "$PATCH"
```

## 4 卡 TP4 IFB

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_AITER_AR=1
vllm serve /model \
  --served-model-name hy4-flash-int4-w4a8 \
  --tensor-parallel-size 4 --dtype bfloat16 \
  --max-model-len 98304 --max-num-seqs 64 \
  --max-num-batched-tokens 8192 --max-num-scheduled-tokens 8192 \
  --gpu-memory-utilization 0.85 --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE --moe-backend aiter \
  --enable-prefix-caching --generation-config vllm --reasoning-parser hy_v4 \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}' \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,144,192,256,320,384]}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true}'
```

## 20 卡 2P1D

拓扑：两台 P 各 8 卡，TP1/PCP8/EP8/MegaMoE；一台 D 使用 4 卡 TP2/DP2/AITER/DFly5。P 服务端口为 8000，D 端口为 8000，代理运行在 D 的 8001。

### P0、P1

下面命令在两台 P 各执行一次。P1 只需把 P_IP、OWNER_DIR 和 RUN_ID 改成自己的值。

```bash
export P_IP=10.0.0.10                 # P1 改为 10.0.0.11
export OWNER_DIR=/tmp/hy4-flash-p0   # P1 改为 /tmp/hy4-flash-p1
export RUN_ID=00000000000000000000000000000001
export PYTHONPATH=/opt/vllm-plugin-das/adapter_extension/src
export HCU_ADAPTER_HOST=vllm
install -d -m 700 "$OWNER_DIR"
HIP_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=8 \
  python3 -m hcu_vllm_das.models.hy_v4_flash.shared_engram \
  --model /model --socket "$OWNER_DIR/owner.sock" --run-id "$RUN_ID"
```

保持 owner 运行，另开终端启动 P。两台 P 宿主机需要专用使用，并将 no_system_mem_limit 设为 Y。

```bash
mkdir -p /volume/hy4-flash/hf_config
python3 - <<'PY'
import json
from pathlib import Path
c = json.loads(Path('/model/config.json').read_text())
c['text_config']['flash_deepep_ht'] = True
Path('/volume/hy4-flash/hf_config/config.json').write_text(json.dumps(c))
PY
printf 'Y\n' > /sys/module/hycu/parameters/no_system_mem_limit

export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HCU_ADAPTER_HOST=vllm VLLM_USE_V2_MODEL_RUNNER=1 VLLM_SERVER_DEV_MODE=1
export VLLM_HCU_USE_CUSTOM_OPS=1 HCU_AITER_AR=1 AITER_AR_MAX_SIZE_MB=8
export AITER_AR_SMALL_MESSAGE=off HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1 HCU_HY4_FLASH_EXPERIMENTAL_PCP=1
export HCU_HY4_FLASH_EXPERIMENTAL_HT_PREFILL_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP_EP_HT=1 HCU_HY4_FLASH_EXPERIMENTAL_MEGAMOE=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621 VLLM_ENGINE_READY_TIMEOUT_S=2400
export VLLM_HOST_IP=$P_IP OMP_NUM_THREADS=8 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export NO_PROXY='*' no_proxy='*'
export PYTHONPATH=/opt/vllm-plugin-das/adapter_extension/src

numactl --interleave=all vllm serve /model --host 0.0.0.0 --port 8000 \
  --served-model-name hy4-flash-int4-w4a8 --tensor-parallel-size 1 --pipeline-parallel-size 1 \
  --data-parallel-size 1 --data-parallel-size-local 1 --master-port 29821 --data-parallel-rpc-port 29823 \
  --all2all-backend deepep_high_throughput --moe-backend deep_gemm_mega_moe --dtype bfloat16 \
  --max-model-len 262144 --max-num-seqs 16 --max-num-batched-tokens 8192 --max-num-scheduled-tokens 8192 \
  --gpu-memory-utilization 0.85 --kv-cache-memory-bytes 17179869184 --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE --enable-prefix-caching --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' --generation-config vllm --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"PIECEWISE","custom_ops":["none"],"cudagraph_capture_sizes":[1,2,4,8,16,32,64],"inductor_compile_config":{"benchmark_combo_kernel":false}}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_pcp":true,"hyv4_flash_engram_shared":{"socket":"'"$OWNER_DIR"'/owner.sock","run_id":"'"$RUN_ID"'"},"hy4_flash_pcp_ep_ht":true,"hy4_flash_megamoe":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_producer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2},"kv_connector_module_path":"hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 --enable-expert-parallel \
  --hf-config-path /volume/hy4-flash/hf_config
```

### D

两台 P 的 /health 成功后，在 D 节点 GPU 0–3 启动：

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_ADAPTER_HOST=vllm VLLM_USE_V2_MODEL_RUNNER=1 VLLM_SERVER_DEV_MODE=1
export VLLM_HCU_USE_CUSTOM_OPS=1 HCU_AITER_AR=1 AITER_AR_MAX_SIZE_MB=8 AITER_AR_SMALL_MESSAGE=off
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1 HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD_GRAPH=1 HCU_HY4_FLASH_EXPERIMENTAL_TP_DP_DFLY=1
export HCU_HY4_FLASH_EXPERIMENTAL_PD_DFLY=1 VLLM_MOONCAKE_BOOTSTRAP_PORT=18612
export VLLM_ENGINE_READY_TIMEOUT_S=2400 VLLM_HOST_IP=10.0.0.12 OMP_NUM_THREADS=8
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 NO_PROXY='*' no_proxy='*'
export PYTHONPATH=/opt/vllm-plugin-das/adapter_extension/src

numactl --interleave=all vllm serve /model --host 0.0.0.0 --port 8000 \
  --served-model-name hy4-flash-int4-w4a8 --tensor-parallel-size 2 --pipeline-parallel-size 1 \
  --data-parallel-size 2 --data-parallel-size-local 2 --master-port 29812 --data-parallel-rpc-port 29814 \
  --all2all-backend allgather_reducescatter --moe-backend aiter --dtype bfloat16 \
  --max-model-len 262144 --max-num-seqs 32 --max-num-batched-tokens 192 --max-num-scheduled-tokens 192 \
  --gpu-memory-utilization 0.85 --kv-cache-memory-bytes 25769803776 --kv-cache-dtype fp8_ds_mla \
  --attention-backend FLASHMLA_SPARSE --enable-prefix-caching --language-model-only \
  --limit-mm-per-prompt '{"image":0,"video":0}' --generation-config vllm --reasoning-parser hy_v4 \
  --compilation-config '{"mode":3,"cudagraph_mode":"FULL_AND_PIECEWISE","inductor_compile_config":{"benchmark_combo_kernel":false},"cudagraph_capture_sizes":[1,2,4,6,8,12,16,24,32,48,64,96,128,192]}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_tp_dp":true,"hy4_flash_tp_dp_graph":true}' \
  --kv-transfer-config '{"kv_connector":"MooncakeConnector","kv_role":"kv_consumer","kv_connector_extra_config":{"mooncake_protocol":"rdma","device_name":"shca_0","num_workers":2}}' \
  --speculative-config '{"method":"dfly","num_speculative_tokens":5,"enforce_eager":false,"kv_cache_dtype":"fp8_ds_mla"}'
```

### PD 代理和请求

D 服务启动后，在 D 容器运行：

```bash
python3 /opt/vllm-plugin-das/experiments/hy4_pd_proxy/serve_pd_fresh_20261218.py \
  --host 0.0.0.0 --port 8001 \
  --prefill http://10.0.0.10:8000 18621 \
  --prefill http://10.0.0.11:8000 18621 \
  --decode http://10.0.0.12:8000
```

```bash
curl -f http://10.0.0.10:8000/health
curl -f http://10.0.0.11:8000/health
curl -f http://10.0.0.12:8000/health
curl -f http://10.0.0.12:8001/health
curl -fsS http://10.0.0.12:8001/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"hy4-flash-int4-w4a8","messages":[{"role":"user","content":"请计算 17 加 25，并给出结果。"}],"max_tokens":1024}'
```

停止服务时，先停代理和 P/D worker，再停 P 的 Engram owner，并将两台 P 宿主机的 no_system_mem_limit 恢复为 N。

## 说明

本页的 2P1D 配置已在两台八卡 P 和一台四卡 D 上完成原生 PD 与 HumanEval32 验证。完整性能和 SLA 结论应以项目性能报告为准；移植到其他节点时，重新确认驱动、镜像、wheel、RDMA 设备和模型路径。
