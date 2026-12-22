# HY4 Flash on vLLM

## 模型简介

HY4 Flash 是 Hy 系列模型。本文档提供其 Channel INT4 W4A8 权重在 vLLM 上的 BW1000 部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/Hy4-flash-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-flash-Channel-INT4-w4a8) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#hy4-flash-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 20 | TP1PCP8EP8+TP2DP2 | shca(sf_b075) | [**`>_`**](#hy4-flash-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1000-64g-20x-tp1pcp8ep8tp2dp2-shcasf_b075) |

## 启动命令

### Hy4-flash-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

单机四卡 TP4，使用 AITER MoE、DFLY 5 token 投机解码和 Engram CPU offload。以下命令面向 BW1000（gfx936 / 80 CU / 64 GiB），Prefill 和 Decode 在同一个实例内执行。

以下命令均在已配置好 HCU 设备和驱动访问的容器内执行，使用前确认 GPU 0–3 可用。权重从 ModelScope 下载：[hygon/Hy4-flash-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-flash-Channel-INT4-w4a8)。

```bash
pip install modelscope
modelscope download --model hygon/Hy4-flash-Channel-INT4-w4a8 --local_dir /data/models/Hy4-flash-Channel-INT4-w4a8
```

确保容器内的 `/data/models/Hy4-flash-Channel-INT4-w4a8` 为完整模型目录，包含配置、分词器和全部 safetensors 权重。权重约 198 GiB，共 148 个 safetensors 分片，模型和工作目录应位于容量足够的存储上。Engram CPU offload 会使用主机内存，需要预留足够的可用内存。

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export HCU_AITER_AR=1
export VLLM_USE_MODELSCOPE=1

vllm serve hygon/Hy4-flash-Channel-INT4-w4a8 \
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
  --additional-config '{"hyv4_flash_engram_cpu_offload":true}'
```

`max_model_len=98304` 为输入与输出合计的上下文上限。KV cache 由 vLLM 根据显存 profile 和 `gpu_memory_utilization=0.85` 自动分配。`max_num_seqs=64` 是调度上限，实际可运行的并发还取决于请求长度和可用 KV 容量。已下载到本地目录时，也可把 `vllm serve` 后的模型 ID 换成 `/data/models/Hy4-flash-Channel-INT4-w4a8`。

### Hy4-flash-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1000 64G 20x TP1PCP8EP8+TP2DP2 shca(sf_b075)

已测范围内推荐两个独立的八卡 P 实例，每实例 TP1/PCP8/EP8、DP1/PP1，使用 MegaMoE 高吞吐；D 使用四卡 TP2/DP2、无 EP、AITER、Graph 和固定 DFly5。两个 P 的 EP 分别限制在本机八卡内，D 的专家沿四卡做 TP。实际参与 20 卡，预留三台八卡整机时成本按 24 卡计算。

此配置按文本负载验证，上下文上限为 262144。以下示例 P0/P1/D 的地址为 `10.0.0.10`、`10.0.0.11`、`10.0.0.12`，部署时替换为实际地址。HTTP 端口为 8000，代理端口为 8001，RDMA 设备示例为 `shca_0`。实际设备名以本机查询结果为准。

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

使用 DTK 26.10、Python 3.12、Torch 2.13.0、vLLM 0.33.0 的匹配镜像，DCU 为 BW1000/gfx936/80 CU/64 GiB，驱动须支持该 DTK。权重从 ModelScope 下载：[hygon/Hy4-flash-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/Hy4-flash-Channel-INT4-w4a8)，约 198 GiB。模型在各容器挂载为 `/model`，包含原始配置、分词器和完整权重。原测试每节点约 1 TiB 主存，P 的共享 Engram 表约 118 GiB，需另外预留加载与运行内存。

```bash
pip install modelscope
modelscope download --model hygon/Hy4-flash-Channel-INT4-w4a8 --local_dir /data/models/Hy4-flash-Channel-INT4-w4a8
```

将上述目录只读挂载到各容器的 `/model`。

| 组件 | 固定版本 |
| --- | --- |
| P/D 统一插件 | [df438be9](https://github.com/HYGON-AI/vllm-plugin-das/commit/df438be973c4e6ac62ec88aa099f854c083e1f6b)，两侧使用相同提交 |
| MegaMoE / DeepGEMM | `2.1.0+dtk2610.torch2130.2612111218.g1b0abc` |
| DeepEP | `1.1.1+dtk2610.torch2130.2612081001.ga6e619`，deep_ep_shca cp312 wheel |
| AITER | `0.1.9+dtk2610.torch2130.2612071641.g1de16f` |
| P Core | 同一插件提交内的 `experiments/hy4_flash_pcp_20261209/core033_pcp_global_write.patch`，在 P 专用容器中核对并应用，保留匹配的 Core 二进制 |
| Proxy | 同一插件提交内 `experiments/hy4_pd_proxy/serve_pd_fresh_20261218.py` 及其固定代理源码；基于 vLLM `5f1df80d`，含配对流清理和 P 短连接策略 |

P/D 均检出上述同一提交，并在各自容器中安装 `adapter_extension`，通过不同启动参数选择角色。普通 vLLM 0.33.0 安装不包含这套项目适配。原验证镜像版本为 `0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b075-20261208-2254`，请使用对应镜像及与上表匹配的算子包。以下命令采用 `/opt/hy4-flash-p` 和 `/opt/hy4-flash-d` 两个安装目录，两者代码版本相同。

统一适配器源码在 `fc84eabb` 上完成两台八卡 P、一台四卡 D 的整模型联测，346 个适配器文件逐一核对，原生 PD 共 44 条请求通过，HumanEval32 为 32/32，请求与评分错误均为零。交付提交 `df438be9` 补充说明和此次联测使用的代理，并保留公司分支的平台命名修订。相对联测源码，适配器仅有一个 MiniMax 报错文案差异，其余文件及所有 HY4 Flash 实现逐字节一致。两档完整负载、C=1/2/4/8/16/32 的性能复核仍在进行；下方历史性能表不代表此次统一版本已完成性能验收。

```bash
git clone --branch proj_033_hy4_flash_w4a8 https://github.com/HYGON-AI/vllm-plugin-das.git /opt/hy4-flash-p
git -C /opt/hy4-flash-p checkout --detach df438be973c4e6ac62ec88aa099f854c083e1f6b
python3 -m pip install --no-deps --no-build-isolation -e /opt/hy4-flash-p/adapter_extension
```

在两台 P 容器中，将已获取的两个 wheel 放到 `/wheels`，然后安装。保留镜像中的 Torch，不让 pip 自动替换它。

```bash
python3 -m pip install --no-deps /wheels/deepgemm-2.1.0+dtk2610.torch2130.2612111218.g1b0abc-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl
python3 -m pip install --no-deps /wheels/deep_ep_shca-1.1.1+dtk2610.torch2130.2612081001.ga6e619-cp312-cp312-linux_x86_64.whl
```

仍在两台 P 的专用容器中，应用该提交附带的 PCP Core 补丁。以下操作先检查是否已经应用，再检查补丁能否匹配当前 Core，最后核对已测 Core Python 文件及二进制的校验值。

```bash
python3 - <<'PYCORE'
import hashlib
import importlib.util
from pathlib import Path
import subprocess
site = Path(importlib.util.find_spec('vllm').origin).parent.parent
patch = Path('/opt/hy4-flash-p/experiments/hy4_flash_pcp_20261209/core033_pcp_global_write.patch')
check = subprocess.run(['git', 'apply', '--reverse', '--check', str(patch)], cwd=site, capture_output=True)
if check.returncode:
    subprocess.run(['git', 'apply', '--check', str(patch)], cwd=site, check=True)
    subprocess.run(['git', 'apply', str(patch)], cwd=site, check=True)
expected = {
    'vllm/v1/attention/ops/pcp.py': '1478644dbdfabd1e0e597eb4fc2fa11f7a20b11e7fe6ba1428a72f6a10a695b5',
    'vllm/v1/worker/gpu/model_runner.py': 'e5d722a7d3a27730669b8e4d682cfb21cdfc3e4e70d115fa8195501866c8b42c',
    'vllm/v1/worker/gpu/cudagraph_utils.py': '3d0d295f7a1ec6fb1e1e4a9d49ca13f3a1c6e8ca30ea8ac735f2fae9e48bea52',
    'vllm/v1/worker/gpu/pcp_manager.py': '64cfcfc2f037a8ba7b253fbd633ada70179cf12a7d6df8f79558c76a981469f7',
    'vllm/v1/worker/utils.py': '032ded49fc6cfc9f6263e7593f0d2266bf22998fe739f0a9eb7b3d013cebc1ef',
    'vllm/_C_stable_libtorch.abi3.so': 'c1f845b150a9ff05560e4e815d36934e131f92e5bdced055f00bfbeaafdbfff5',
}
for name, value in expected.items():
    if hashlib.sha256((site/name).read_bytes()).hexdigest() != value:
        raise RuntimeError('Core differs from the tested image: ' + name)
print('PCP Core files verified')
PYCORE
```

D 容器检出并安装同一版本，保留匹配镜像中的 Core，不应用 P 的 PCP 补丁。这是角色所需的 Core 配置差异，无需切换插件分支。

```bash
git clone --branch proj_033_hy4_flash_w4a8 https://github.com/HYGON-AI/vllm-plugin-das.git /opt/hy4-flash-d
git -C /opt/hy4-flash-d checkout --detach df438be973c4e6ac62ec88aa099f854c083e1f6b
python3 -m pip install --no-deps --no-build-isolation -e /opt/hy4-flash-d/adapter_extension
```

三台容器均需有 `git`、`numactl` 和 RDMA 设备访问权限。启动前用 `python3 -m pip show torch vllm aiter` 核对上表版本，并确认模型目录、网卡和设备映射一致。P 还需核对 `python3 -m pip show deepgemm deep-ep-shca`。

两台 P 节点需要专用使用。P 的共享 Engram 会改宿主机参数 `/sys/module/hycu/parameters/no_system_mem_limit`，写入该文件需要宿主机权限。启动前在两台 P 宿主机确认初值为 `N`：

```bash
cat /sys/module/hycu/parameters/no_system_mem_limit
```

三台机器之间需要互通。至少放行并确认下列端口可达：

| 角色 | 地址示例 | 端口 | 用途 |
| --- | --- | --- | --- |
| P0 / P1 / D | `10.0.0.10` / `10.0.0.11` / `10.0.0.12` | 8000 | 各实例 HTTP 服务 |
| 代理 | `10.0.0.12` | 8001 | 客户请求入口 |
| P0 / P1 | `10.0.0.10` / `10.0.0.11` | 18621 | Mooncake bootstrap |
| D | `10.0.0.12` | 18612 | Mooncake bootstrap |

Mooncake 使用 RDMA。启动前在三台容器内查询本机设备名，选择状态为 `ACTIVE` 且 `LINK_UP` 的设备：

```bash
ibv_devinfo -l
rdma link show
```

下文命令里的 `shca_0` 只是示例。若本机设备名不同，把 P0、P1 和 D 启动参数里 `kv-transfer-config` 的 `device_name` 都改成实际名称。三台机器应使用同一类可用 RDMA 设备，并保证容器能访问对应的 `/dev/infiniband` 设备。

按下面顺序启动，前一步就绪后再做下一步。首次加载权重、编译和 Graph 捕获可能接近 40 分钟，启动命令里的 `VLLM_ENGINE_READY_TIMEOUT_S=2400` 就是按这个上限设置的。

1. 在 P0、P1 分别启动共享 Engram owner，等待终端输出 `phase=ready`。
2. 在 P0、P1 宿主机把 `no_system_mem_limit` 设为 `Y`，再启动两台 P 的 `vllm serve`。
3. 等待 `curl -f http://10.0.0.10:8000/health` 和 `curl -f http://10.0.0.11:8000/health` 成功。
4. 启动 D 的 `vllm serve`，等待 `curl -f http://10.0.0.12:8000/health` 成功。
5. 在 D 容器启动代理，等待 `curl -f http://10.0.0.12:8001/health` 成功。
6. 再通过代理发送功能请求。

停止服务时，先停代理和全部 P/D worker，再停两台 P 的 owner，最后把两台 P 宿主机的 `no_system_mem_limit` 恢复为 `N`。

#### P node 0

P 使用共享 Engram owner。owner 与 vLLM 在同一容器、同一用户下运行，socket 目录权限必须为 `700`。先在容器的一个终端执行下列命令，等待 owner 输出 `phase=ready`。

```bash
export PYTHONPATH=/opt/hy4-flash-p/adapter_extension/src
export HCU_ADAPTER_HOST=vllm
install -d -m 700 /tmp/hy4-flash-p0
HIP_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=8 python3 -m hcu_vllm_das.models.hy_v4_flash.shared_engram \
  --model /model \
  --socket /tmp/hy4-flash-p0/owner.sock \
  --run-id 00000000000000000000000000000001
```

保持 owner 终端运行。确认 owner 已输出 `phase=ready` 后，在第二个终端准备 P 的运行配置，并在 P 宿主机将 `no_system_mem_limit` 设为 `Y`。该参数作用于整台宿主机，所以 P 节点需要专用使用。

```bash
mkdir -p /volume/hy4-flash/hf_config
python3 - <<'PYCONFIG'
import json
from pathlib import Path
config = json.loads(Path('/model/config.json').read_text())
config['text_config']['flash_deepep_ht'] = True
Path('/volume/hy4-flash/hf_config/config.json').write_text(json.dumps(config))
PYCONFIG
printf 'Y\n' > /sys/module/hycu/parameters/no_system_mem_limit
```

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_SERVER_DEV_MODE=1
export HCU_ADAPTER_HOST=vllm
export VLLM_HCU_USE_CUSTOM_OPS=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export AITER_AR_SMALL_MESSAGE=off
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export OMP_NUM_THREADS=8
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export NO_PROXY='*'
export no_proxy='*'
export HCU_HY4_FLASH_EXPERIMENTAL_PCP=1
export VLLM_DISABLE_COMPILE_CACHE=1
export HCU_HY4_FLASH_EXPERIMENTAL_HT_PREFILL_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP_EP_HT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=0
export HCU_HY4_FLASH_EXPERIMENTAL_MEGAMOE=1
export W4A8_BM=64
export W4A8_L1_LAYOUT=tile256
export W4A8_L1_NGROUP=1
export W4A8_HANG_FIX=1
export DG_MEGA_PEER_MEMORY=ipc
export DG_SF_DIV16_OFF=0
export HCU_HY4_FLASH_PCP_SWA512=1
export HCU_HY4_FLASH_PCP_MLA_H32=1
export HCU_HY4_FLASH_PCP_MQA_G4=1
export HCU_HY4_FLASH_IHC_PRE=2048x1
export VLLM_HOST_IP=10.0.0.10
export PYTHONPATH=/opt/hy4-flash-p/adapter_extension/src

numactl --interleave=all vllm serve /model \
  --host 0.0.0.0 \
  --served-model-name hy4-flash-int4-w4a8 \
  --tensor-parallel-size 1 \
  --pipeline-parallel-size 1 \
  --data-parallel-size 1 \
  --data-parallel-size-local 1 \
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
  --compilation-config '{"mode": 3, "cudagraph_mode": "PIECEWISE", "custom_ops": ["none"], "cudagraph_capture_sizes": [1, 2, 4, 8, 16, 32, 64], "inductor_compile_config": {"benchmark_combo_kernel": false}}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_pcp":true,"hyv4_flash_engram_shared":{"socket":"/tmp/hy4-flash-p0/owner.sock","run_id":"00000000000000000000000000000001"},"hy4_flash_pcp_ep_ht":true,"hy4_flash_megamoe":true}' \
  --kv-transfer-config '{"kv_connector": "MooncakeConnector", "kv_role": "kv_producer", "kv_connector_extra_config": {"mooncake_protocol": "rdma", "device_name": "shca_0", "num_workers": 2}, "kv_connector_module_path": "hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --hf-config-path /volume/hy4-flash/hf_config
```

#### P node 1

P1 与 P0 使用相同的环境准备和并行参数。P1 的 owner 同样要先等到 `phase=ready`，再启动 `vllm serve`。若 RDMA 设备名不是 `shca_0`，同步修改 P1 的 `device_name`。再次启动时使用新的 socket 目录和 run ID，确认旧 owner 已退出。P 每卡 KV 为 16 GiB。

```bash
export PYTHONPATH=/opt/hy4-flash-p/adapter_extension/src
export HCU_ADAPTER_HOST=vllm
install -d -m 700 /tmp/hy4-flash-p1
HIP_VISIBLE_DEVICES=-1 OMP_NUM_THREADS=8 python3 -m hcu_vllm_das.models.hy_v4_flash.shared_engram \
  --model /model \
  --socket /tmp/hy4-flash-p1/owner.sock \
  --run-id 00000000000000000000000000000002
```

```bash
mkdir -p /volume/hy4-flash/hf_config
python3 - <<'PYCONFIG'
import json
from pathlib import Path
config = json.loads(Path('/model/config.json').read_text())
config['text_config']['flash_deepep_ht'] = True
Path('/volume/hy4-flash/hf_config/config.json').write_text(json.dumps(config))
PYCONFIG
printf 'Y\n' > /sys/module/hycu/parameters/no_system_mem_limit
```

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_SERVER_DEV_MODE=1
export HCU_ADAPTER_HOST=vllm
export VLLM_HCU_USE_CUSTOM_OPS=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export AITER_AR_SMALL_MESSAGE=off
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18621
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export OMP_NUM_THREADS=8
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export NO_PROXY='*'
export no_proxy='*'
export HCU_HY4_FLASH_EXPERIMENTAL_PCP=1
export VLLM_DISABLE_COMPILE_CACHE=1
export HCU_HY4_FLASH_EXPERIMENTAL_HT_PREFILL_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_PCP_EP_HT=1
export VLLM_USE_BREAKABLE_CUDAGRAPH=0
export HCU_HY4_FLASH_EXPERIMENTAL_MEGAMOE=1
export W4A8_BM=64
export W4A8_L1_LAYOUT=tile256
export W4A8_L1_NGROUP=1
export W4A8_HANG_FIX=1
export DG_MEGA_PEER_MEMORY=ipc
export DG_SF_DIV16_OFF=0
export HCU_HY4_FLASH_PCP_SWA512=1
export HCU_HY4_FLASH_PCP_MLA_H32=1
export HCU_HY4_FLASH_PCP_MQA_G4=1
export HCU_HY4_FLASH_IHC_PRE=2048x1
export VLLM_HOST_IP=10.0.0.11
export PYTHONPATH=/opt/hy4-flash-p/adapter_extension/src

numactl --interleave=all vllm serve /model \
  --host 0.0.0.0 \
  --served-model-name hy4-flash-int4-w4a8 \
  --tensor-parallel-size 1 \
  --pipeline-parallel-size 1 \
  --data-parallel-size 1 \
  --data-parallel-size-local 1 \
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
  --compilation-config '{"mode": 3, "cudagraph_mode": "PIECEWISE", "custom_ops": ["none"], "cudagraph_capture_sizes": [1, 2, 4, 8, 16, 32, 64], "inductor_compile_config": {"benchmark_combo_kernel": false}}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload":true,"hy4_flash_pcp":true,"hyv4_flash_engram_shared":{"socket":"/tmp/hy4-flash-p1/owner.sock","run_id":"00000000000000000000000000000002"},"hy4_flash_pcp_ep_ht":true,"hy4_flash_megamoe":true}' \
  --kv-transfer-config '{"kv_connector": "MooncakeConnector", "kv_role": "kv_producer", "kv_connector_extra_config": {"mooncake_protocol": "rdma", "device_name": "shca_0", "num_workers": 2}, "kv_connector_module_path": "hcu_vllm_das.hy4_pcp_mooncake"}' \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --hf-config-path /volume/hy4-flash/hf_config
```

#### D node

D 使用 GPU 0–3，每卡 KV 为 24 GiB。以下参数对应四卡 TP2/DP2，保留 Graph 和固定 DFly5。两台 P 的 `/health` 都成功后再启动 D。若 RDMA 设备名不是 `shca_0`，同步修改下方 `device_name`。

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export VLLM_USE_V2_MODEL_RUNNER=1
export VLLM_SERVER_DEV_MODE=1
export HCU_ADAPTER_HOST=vllm
export VLLM_HCU_USE_CUSTOM_OPS=1
export HCU_AITER_AR=1
export AITER_AR_MAX_SIZE_MB=8
export AITER_AR_SMALL_MESSAGE=off
export HCU_HY4_FLASH_EXPERIMENTAL_PD=1
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD=1
export VLLM_MOONCAKE_BOOTSTRAP_PORT=18612
export VLLM_ENGINE_READY_TIMEOUT_S=2400
export OMP_NUM_THREADS=8
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
export NO_PROXY='*'
export no_proxy='*'
export HCU_HY4_FLASH_EXPERIMENTAL_PARALLEL_PD_GRAPH=1
export HCU_HY4_FLASH_EXPERIMENTAL_TP_DP_DFLY=1
export HCU_HY4_FLASH_EXPERIMENTAL_PD_DFLY=1
export VLLM_DISABLE_COMPILE_CACHE=1
export VLLM_DISABLE_SHARED_EXPERTS_STREAM=1
export HCU_HY4_FLASH_D4_SWA_H32=1
export HCU_HY4_FLASH_D4_FUSED_ROUTER=1
export HCU_HY4_FLASH_D4_SWA_SMALL_H32=1
export VLLM_HOST_IP=10.0.0.12
export PYTHONPATH=/opt/hy4-flash-d/adapter_extension/src

numactl --interleave=all vllm serve /model \
  --host 0.0.0.0 \
  --served-model-name hy4-flash-int4-w4a8 \
  --tensor-parallel-size 2 \
  --pipeline-parallel-size 1 \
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
  --compilation-config '{"mode": 3, "cudagraph_mode": "FULL_AND_PIECEWISE", "inductor_compile_config": {"benchmark_combo_kernel": false}, "cudagraph_capture_sizes": [1, 2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192]}' \
  --kernel-config '{"ir_op_priority":{"rms_norm":["native"],"fused_add_rms_norm":["native"]}}' \
  --additional-config '{"hyv4_flash_engram_cpu_offload": true, "hy4_flash_tp_dp": true, "hy4_flash_tp_dp_graph": true}' \
  --kv-transfer-config '{"kv_connector": "MooncakeConnector", "kv_role": "kv_consumer", "kv_connector_extra_config": {"mooncake_protocol": "rdma", "device_name": "shca_0", "num_workers": 2}}' \
  --speculative-config '{"method": "dfly", "num_speculative_tokens": 5, "enforce_eager": false, "kv_cache_dtype": "fp8_ds_mla"}'
```

#### Proxy

P0、P1 和 D 的 `:8000/health` 都成功后，在 D 容器另一个终端运行同一插件提交内的已测代理。该入口核对代理源码的 SHA256，并提供健康检查和模型发现接口；P 请求使用短连接，失败请求不自动重试。代理启动后，以 `curl -f http://10.0.0.12:8001/health` 返回成功作为可接收请求的标准。

```bash
python3 /opt/hy4-flash-d/experiments/hy4_pd_proxy/serve_pd_fresh_20261218.py \
  --host 0.0.0.0 \
  --port 8001 \
  --prefill http://10.0.0.10:8000 18621 \
  --prefill http://10.0.0.11:8000 18621 \
  --decode http://10.0.0.12:8000
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hy4-flash-int4-w4a8",
    messages=[
        {"role": "user", "content": "请计算 17 加 25，并给出结果。"},
    ],
    max_tokens=1024,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hy4-flash-int4-w4a8", "messages": [{"role": "user", "content": "请计算 17 加 25，并给出结果。"}], "max_tokens": 1024}'
```

### PD 分离

PD 分离模式下，客户端请求发送到代理端口，示例中为 `10.0.0.12:8001`。先分别检查 P0、P1 和 D 的 HTTP 健康接口，再检查代理健康接口。

```bash
curl -f http://10.0.0.10:8000/health
curl -f http://10.0.0.11:8000/health
curl -f http://10.0.0.12:8000/health
curl -f http://10.0.0.12:8001/health
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://10.0.0.12:8001/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hy4-flash-int4-w4a8",
    messages=[
        {"role": "user", "content": "请计算 17 加 25，并给出结果。"},
    ],
    max_tokens=1024,
)
print(response.choices[0].message.content)
```

```bash
curl -fsS http://10.0.0.12:8001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hy4-flash-int4-w4a8", "messages": [{"role": "user", "content": "请计算 17 加 25，并给出结果。"}], "max_tokens": 1024}'
```

## 性能验证

沿用项目客户端，测试 61440 输入 / 6144 输出、256000 输入 / 1280 输出，APC 实际命中率为 85%，并发 C=1/2/4/8/16/32。每档先完成编译和 Graph 捕获，并做完整输出预热，预热与正式计时分开。各实例应覆盖预热，缓存状态保持一致，正式窗口关闭 profiler。

下表为原部署记录，P `7af89bac`、D `5a7cafef`、D KV24、原始 Mooncake 代理。原生 PD 44 条和 HumanEval32 32/32 已通过，每档正式请求数为 2C。判据为 TTFT P90 < 10 秒且 TPOT P90 < 40 ms，P99 作为诊断指标。命令中的 IP、路径、端口已整理为示例，移植后需重新执行功能、精度和性能验证。

| 输入 / 输出 token | 客户端 C | 正式请求 | 输出 tokens/s | 输出 TPM/参与卡 | TTFT P90 秒 | TPOT P90 ms | TPOT P99 ms | 双 P90 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 61440 / 6144 | 1 | 2 | 63.59 | 190.78 | 4.682 | 15.25 | 15.26 | 通过 |
| 61440 / 6144 | 2 | 4 | 156.07 | 468.22 | 2.486 | 12.60 | 12.79 | 通过 |
| 61440 / 6144 | 4 | 8 | 287.42 | 862.27 | 6.581 | 14.82 | 15.25 | 通过 |
| 61440 / 6144 | 8 | 16 | 286.37 | 859.11 | 3.922 | 24.11 | 35.30 | 通过 |
| 61440 / 6144 | 16 | 32 | 345.97 | 1037.92 | 6.212 | 29.70 | 57.00 | 通过 |
| 61440 / 6144 | 32 | 64 | 813.88 | 2441.65 | 9.989 | 26.78 | 52.89 | 通过 |
| 256000 / 1280 | 1 | 2 | 45.30 | 135.90 | 8.020 | 16.79 | 16.80 | 通过 |
| 256000 / 1280 | 2 | 4 | 75.28 | 225.83 | 10.109 | 24.02 | 25.94 | 未通过 |
| 256000 / 1280 | 4 | 8 | 102.21 | 306.63 | 12.884 | 33.53 | 45.69 | 未通过 |
| 256000 / 1280 | 8 | 16 | 197.69 | 593.07 | 15.952 | 28.23 | 40.53 | 未通过 |
| 256000 / 1280 | 16 | 31/32 完成 | — | — | — | — | — | 传输失败，未计正式成绩 |
| 256000 / 1280 | 32 | 64 | 361.96 | 1085.88 | 77.096 | 36.50 | 52.52 | 未通过 |

60K C32 另外两轮 TTFT P90 为 11.219、10.311 秒，三轮只有一轮通过，尚不能作为稳定满足 SLA 的容量。250K C16 原始测试有一条 KV 接收失败，表中不填写吞吐。原部署的配平推荐并不保证所有负载满足 SLA。

每参与卡输出 TPM = 输出 tokens/s × 60 ÷ 20。预留三台八卡整机时，另报输出 tokens/s × 60 ÷ 24；每节点输出 TPM = 输出 tokens/s × 60 ÷ 3。样本量有限，SLA 边界需增加请求并重复测试。
