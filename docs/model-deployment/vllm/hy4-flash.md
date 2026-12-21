# HY4 Flash on vLLM

本文记录 Hy4-flash-Channel-INT4-w4a8 在 BW1000 上的四卡 IFB，以及已测范围内推荐的 2P1D 部署。模型使用项目已有权重目录，未假定存在同名公开模型卡。

## 模型列表

| 模型权重 | 量化方式 | vLLM 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| Hy4-flash-Channel-INT4-w4a8 | INT4 W4A8 | 0.33.0 | BW1000 | 4 | IFB，TP4 | [**`>_`**](#hy4-flash-channel-int4-w4a8-ifb-bw1000-4x-vllm-0330) |
| | INT4 W4A8 | 0.33.0 | BW1000 | 20 | 2P1D，P 每实例 8 卡，D 每实例 4 卡 | [**`>_`**](#hy4-flash-channel-int4-w4a8-2p1d-bw1000-20x-vllm-0330) |

## 启动命令

### Hy4-flash-Channel-INT4-w4a8 IFB BW1000 4x vLLM 0.33.0

单机四卡 TP4，使用 AITER MoE、DFLY 5 token 投机解码和 Engram CPU offload。以下命令面向 BW1000（gfx936 / 80 CU / 64 GiB），Prefill 和 Decode 在同一个实例内执行。

#### 环境准备

以下命令均在已配置好 HCU 设备和驱动访问的容器内执行，使用前确认 GPU 0–3 可用。

确保容器内的 `/data/models/Hy4-flash-Channel-INT4-w4a8` 为完整模型目录，包含配置、分词器和全部 safetensors 权重。下文统一使用此路径；使用其他路径时同步调整服务端和客户端的模型路径。

权重约 198 GiB，模型和工作目录应位于容量足够的存储上。Engram CPU offload 会使用主机内存，需要预留足够的可用内存。

`/volume` 为容器内的可写工作目录。在容器中的本 cookbook 仓库根目录执行，准备目录和配套性能测试脚本：

```bash
mkdir -p /volume
cp docs/model-deployment/vllm/configs/hy4-flash/benchmark_tp4.py /volume/
```

#### 启动服务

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


### Hy4-flash-Channel-INT4-w4a8 2P1D BW1000 20x vLLM 0.33.0

#### 配平与适用范围

此处 2P1D 指两个独立 P 实例和一个 D 实例，部署在三个物理节点。两个 P 实例各占八卡，D 实例占四卡，共参与 20 卡。如果 D 也占用一整台八卡服务器，成本按 24 卡另计。P0、P1 分别运行独立的 PCP8/EP8 进程组，EP 不跨这两台服务器。

| 角色 | 实例数 | 每实例卡数 | Attention / 上下文并行 | MoE | Graph / 投机 | 每卡 KV |
| --- | --- | --- | --- | --- | --- | --- |
| P | 2 | 8 | TP1，PCP8，DP1，PP1 | EP8，MegaMoE 高吞吐 | PIECEWISE，P 不启用投机 | 16 GiB |
| D | 1 | 4 | TP2，DP2，PP1 | 无 EP，专家 TP4，AITER | FULL_AND_PIECEWISE，固定 DFly5 | 24 GiB |

D 的 DP2 共享四张卡，Attention TP2；专家按实际框架进程组沿四卡切分。此前八卡 TP4/DP2 的专家 TP8 属于另一套部署。两个 P 有助于缓解长输入预填充瓶颈，四卡 D 改善每参与卡效率。负载、互联或模型版本变化后需要重新比较配比。

当前配置按文本负载验证，最大模型上下文设置为 262144。下文的实测涵盖 61440/6144 和 256000/1280，不构成 1M 上下文或多模态验收。配置的调度上限也不等于达到 SLA 的用户并发。

#### 固定软件环境

在各节点独立容器中准备以下环境。安装和 Core 补丁操作应在专用容器内完成，P/D 使用各自的插件检出目录。

| 组件 | 已测版本或要求 |
| --- | --- |
| DCU | BW1000，gfx936，80 CU，每卡 64 GiB；驱动须支持 DTK 26.10 |
| Python / Torch / vLLM | Python 3.12 / Torch 2.13.0 / vLLM 0.33.0，保留与镜像匹配的 hcu-adapter 和 FlashMLA，AITER 为 `0.1.9+dtk2610.torch2130.2612071641.g1de16f` |
| P 插件 | [7af89bacb4f5c64bb3ced9991ba8702a16c804aa](https://github.com/HYGON-AI/vllm-plugin-das/commit/7af89bacb4f5c64bb3ced9991ba8702a16c804aa) |
| D 插件 | [5a7cafef9d7d8bae229d23d429e3a2dd0464e144](https://github.com/HYGON-AI/vllm-plugin-das/commit/5a7cafef9d7d8bae229d23d429e3a2dd0464e144) |
| P DeepGEMM / MegaMoE | `2.1.0+dtk2610.torch2130.2612111218.g1b0abc`，cp312 wheel |
| P DeepEP | `deep_ep_shca-1.1.1+dtk2610.torch2130.2612081001.ga6e619-cp312-cp312-linux_x86_64.whl` |
| P Core | 同一 P 插件提交的 `experiments/hy4_flash_pcp_20261209/core033_pcp_global_write.patch`；五个 Core Python 文件与 `_C_stable_libtorch.abi3.so` 的校验值见 [prefill.json](configs/hy4-flash/prefill.json) |
| 通信 | Mooncake RDMA，示例设备 `shca_0`，P 的 DeepEP 仅在本机八卡之间通信 |
| 原始测试镜像 | `0.33.0-ubuntu22.04-dtk2610-py3.12-sf_b075-20261208-2254`，与上述 Torch、算子 ABI 匹配 |

直接使用普通 vLLM 0.33.0 命令不能自动获得这些项目适配。先取得已测镜像及匹配的 wheel，再按固定提交安装插件。`prepare_pd.py` 对 P Core 和模型配置校验失败时会退出，应核对镜像与权重身份。

每个 P 有一个共享 Engram owner，避免八个 worker 各自复制主机查表。原模型四张表的共享数据约 118 GiB，还需要其他模型、进程和加载内存。原测试每台服务器有约 1 TiB 主存。容器需具备足够的共享内存、memlock、NUMA、HCU 和 RDMA 访问能力。P 启动器先加载 owner，再临时将 `hycu/no_system_mem_limit` 从 `N` 改为 `Y`，正常停止时恢复。此参数作用于宿主机，需要专用 P 节点及相应写权限。异常断电或 SIGKILL 后应核对参数和残留进程。

配套启动器从固定 [prefill.json](configs/hy4-flash/prefill.json)、[decode.json](configs/hy4-flash/decode.json) 生成完整命令，保留原并行、量化、调度、Graph、投机与优化开关。为移植改动了 IP、路径和 HTTP 端口，移除了仅用于项目检查的 worker extension。下表性能来自原部署。新打包入口经过 [CPU 检查](configs/hy4-flash/VALIDATION.md)，尚未在新节点按本文入口重新完成整模型验收。

#### P node 0

以下示例 P0、P1、D0 的业务/RDMA 地址分别为 `10.0.0.10`、`10.0.0.11`、`10.0.0.12`。请在启动命令、代理和资源映射中同时替换。各角色 HTTP 使用 8000，P bootstrap 使用 18621，D bootstrap 使用 18612，代理在 D 节点使用 8001。实际网络还需放通 RDMA 和运行时动态通信端口。

以下准备命令在 P0 容器内执行。`/opt/inference-cookbook-das` 是本仓库路径，模型挂载为 `/model`，wheel 挂载在 `/wheels`。

```bash
git clone --branch proj_033_hy4_flash_w4a8 https://github.com/HYGON-AI/vllm-plugin-das.git /opt/hy4-flash-p
git -C /opt/hy4-flash-p checkout --detach 7af89bacb4f5c64bb3ced9991ba8702a16c804aa
python3 -m pip install --no-deps --no-build-isolation -e /opt/hy4-flash-p/adapter_extension
python3 -m pip install --no-deps /wheels/deepgemm-2.1.0+dtk2610.torch2130.2612111218.g1b0abc-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl
python3 -m pip install --no-deps /wheels/deep_ep_shca-1.1.1+dtk2610.torch2130.2612081001.ga6e619-cp312-cp312-linux_x86_64.whl
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/prepare_pd.py \
  --role prefill \
  --plugin /opt/hy4-flash-p \
  --model /model \
  --output-dir /volume/hy4-flash-p0 \
  --install-core
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/launch_pd.py \
  --work-dir /volume/hy4-flash-p0 \
  --host-ip 10.0.0.10 \
  --rdma-device shca_0 \
  --allow-driver-parameter
```

`--install-core` 在已应用且校验一致时跳过，否则先执行补丁检查再安装。启动器读取模型原始配置，仅在 P 的运行配置中设置 `text_config.flash_deepep_ht=true`。原始权重和配置文件不改写。

#### P node 1

在 P1 容器重复 P0 的克隆、固定提交及三个 pip 安装命令，随后执行以下命令。两个 P 的插件、算子 wheel 和 Core 文件须一致。

```bash
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/prepare_pd.py \
  --role prefill \
  --plugin /opt/hy4-flash-p \
  --model /model \
  --output-dir /volume/hy4-flash-p1 \
  --install-core
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/launch_pd.py \
  --work-dir /volume/hy4-flash-p1 \
  --host-ip 10.0.0.11 \
  --rdma-device shca_0 \
  --allow-driver-parameter
```

#### D node

D 沿用匹配镜像中的 Core、AITER 和 FlashMLA，不安装 P 的 PCP Core 补丁。D 使用 GPU 0–3，其余卡保留空闲，统计成本时单列。

```bash
git clone --branch proj_033_hy4_flash_w4a8 https://github.com/HYGON-AI/vllm-plugin-das.git /opt/hy4-flash-d
git -C /opt/hy4-flash-d checkout --detach 5a7cafef9d7d8bae229d23d429e3a2dd0464e144
python3 -m pip install --no-deps --no-build-isolation -e /opt/hy4-flash-d/adapter_extension
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/prepare_pd.py \
  --role decode \
  --plugin /opt/hy4-flash-d \
  --model /model \
  --output-dir /volume/hy4-flash-d0
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/launch_pd.py \
  --work-dir /volume/hy4-flash-d0 \
  --host-ip 10.0.0.12 \
  --rdma-device shca_0
```

每个工作目录只启动一次，保留 `prepared.json`、`launch.json`、`server.log` 以及 P 的 `owner.log`。再次部署时使用新的目录。对同一份 prepared 配置添加 `--print-command` 可以只打印完整环境与 `vllm serve` 命令，便于检查。请先停止旧角色并核对资源，再加载替代实例。

#### Proxy

在 D 容器另一个终端执行以下命令。本节采用完整性能曲线所对应的原始代理，固定 vLLM 提交 `5f1df80d3663a236c4b30d0948dca6f83619f227`。包装层提供健康和模型发现接口。

```bash
python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/proxy.py \
  --host 0.0.0.0 \
  --port 8001 \
  --prefill http://10.0.0.10:8000 18621 \
  --prefill http://10.0.0.11:8000 18621 \
  --decode http://10.0.0.12:8000
```

原生 PD 44 条请求和 HumanEval32 的 32/32 为原部署记录。迁移后先检查各角色和代理健康、短请求、跨 P 路由及真实 KV 传输，再按项目约定执行 HumanEval32，至少 29/32、零请求及评分错误后开展正式性能比较。

## API 调用

### Hy4-flash-Channel-INT4-w4a8（TP4）

在服务所在容器的另一终端中，等待服务初始化完成后执行：

```bash
curl -f http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/v1/models

curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"hy4-flash-int4-w4a8","messages":[{"role":"user","content":"请计算 17 加 25，并给出结果。"}],"temperature":0,"max_tokens":1024}'
```


### PD 分离

```bash
curl -f http://10.0.0.10:8000/health
curl -f http://10.0.0.11:8000/health
curl -f http://10.0.0.12:8000/health
curl -f http://10.0.0.12:8001/health
curl -fsS http://10.0.0.12:8001/v1/models
curl -fsS http://10.0.0.12:8001/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"hy4-flash-int4-w4a8","messages":[{"role":"user","content":"请计算 17 加 25，并给出结果。"}],"temperature":0,"max_tokens":1024}'
```

## 性能测试

### Hy4-flash-Channel-INT4-w4a8（TP4，60K 输入 / 6K 输出）

使用配套 [benchmark_tp4.py](configs/hy4-flash/benchmark_tp4.py)，通过镜像内 vLLM 的流式压测驱动测试：

- 每条输入 61,440 token、输出 6,144 token；直接发送随机 token ID。
- 所有请求共享 52,224 token 前缀，独立后缀 9,216 token，目标前缀命中率 85%。
- 先发送两条输出 1 token 的请求建立前缀缓存；每档并发 C 先预热 C 条完整请求，再正式测量 4C 条请求。预热和正式请求的后缀不同。
- 并发依次为 1、4、8、16，正式请求合计 116 条；请求速率为无限，`ignore_eos=true`，`temperature=0.6, top_p=0.95`。
- 每档检查请求成功数、输入输出长度和实际前缀命中率；正式阶段要求命中率在 85% 的 0.1 个百分点内。

测试时保持该实例仅接收压测请求。重复使用同一种子前，在服务空闲时重启该实例以清空前缀缓存，再重新预热；结果目录应为新目录。

在服务所在容器的另一终端中执行：

```bash
HIP_VISIBLE_DEVICES= python3 -u /volume/benchmark_tp4.py \
  --base-url http://127.0.0.1:8000 \
  --model hy4-flash-int4-w4a8 \
  --tokenizer /data/models/Hy4-flash-Channel-INT4-w4a8 \
  --concurrency 1 4 8 16 \
  --seed 2026120201 \
  --output-dir /volume/performance/tp4_60k6k
```

`summary.csv` 和 `summary.json` 汇总输出吞吐、TTFT/TPOT 的均值和 P99、前缀命中率、抢占次数；`c*_measure.json` 保存逐请求结果。SLA 分别按均值和 P99 判断，两项都要求 `TTFT < 10s`、`TPOT < 40ms`。每档样本量较少，适合初步性能分析；正式 SLA 评估应增加样本量。

85% 前缀命中时，每条请求新增 prefill 为 9,216 token。DFLY 一次流式返回可能包含多个 token，应查看 TPOT，不能直接用流式块间隔 ITL 代替。

### PD 分离的完整负载测试

使用随文发布的 [benchmark_pd.py](configs/hy4-flash/benchmark_pd.py) 及同目录 `benchmark_helpers`。这是原完整输出预热与压测代码的可移植副本，修改了导入路径。P/D 的生成参数、路由、缓存检查和计时逻辑保持原样。

在 D 容器执行，按实际部署先编辑 [resources_2p1d.json](configs/hy4-flash/resources_2p1d.json) 的 URL、物理节点名和 GPU 列表。示例映射已经对应上文的三台节点和 20 卡。每轮使用新的输出目录。

```bash
HIP_VISIBLE_DEVICES=-1 python3 /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/benchmark_pd.py \
  --base-url http://10.0.0.12:8001 \
  --prefill-url http://10.0.0.10:8000 \
  --extra-prefill-url http://10.0.0.11:8000 \
  --decode-url http://10.0.0.12:8000 \
  --tokenizer /model \
  --spec-policy dfly \
  --prefill-spec-policy none \
  --input-len 61440 \
  --output-len 6144 \
  --prefix-hit-rate 0.85 \
  --concurrency 1 2 4 8 16 32 \
  --requests-per-concurrency 2 \
  --physical-nodes 3 \
  --resource-map /opt/inference-cookbook-das/docs/model-deployment/vllm/configs/hy4-flash/resources_2p1d.json \
  --seed 202612090001 \
  --generation-seed 42 \
  --stage-timeout 7200 \
  --output-dir /volume/performance/pd_60k6k
```

250K 档使用完全相同的命令，将 `--input-len` 改为 `256000`、`--output-len` 改为 `1280`，输出目录改为 `/volume/performance/pd_250k1280`。两档都测 C=1/2/4/8/16/32，C 表示整套服务的客户端在途请求数。

脚本先确认 P/D 空闲，清理服务前缀缓存，然后为全部 P 和 D 构建目标前缀。每档并发进行 2～3 轮完整输出预热，预热与正式计时独立。正式阶段发送 2C 条请求，检查完整输出、零失败、零抢占、APC 为 85% ± 0.1 个百分点和角色请求计数。首次编译或 Graph 捕获必须在正式计时前完成。请求/服务配置、预热记录和每请求数据均落盘。

`c*_measure.json` 的 `benchmark` 含 TTFT P90、TPOT P90/P99 和输出 tokens/s。当前客户判据为 TTFT P90 < 10000 ms 且 TPOT P90 < 40 ms，以 `maas_sla_customer` 为准；其他均值/P99 SLA 字段为旧诊断口径。TPOT 以逐请求除去首 token 后的生成时间计算，流式分段可能合并多个输出 token，ITL 与 TPOT 分开解释。IFB 历史脚本仍保留其原统计口径，不能直接拿旧通过标记与 PD 对照。

每参与卡输出 TPM = 输出 tokens/s × 60 ÷ 20；如果预留三台八卡整机，同时报告输出 tokens/s × 60 ÷ 24。每节点输出 TPM = 输出 tokens/s × 60 ÷ 3。样本量 2C 适用于初筛，在 SLA 边界和准备验收的并发应增加样本并重复验证。

### 已验证部署的性能与边界

下表来自固定 P `7af89bac`、D `5a7cafef`、D KV24、原始代理的完整负载记录。所有有效行实际 APC 为 85%，原生 PD 44 条和 HumanEval32 32/32 已通过，性能窗口关闭 profiler。预热不计时。两档相同并发横向比较，超过目标的点原样保留。

[结构化结果与请求清单摘要](configs/hy4-flash/verified_results.json) 保存各行指标、精度关卡、请求 manifest 校验值和统计范围。记录代表原部署，本文的路径、端口与启动器移植需要在目标环境重新确认。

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

60K C32 的上述结果是首轮。另两轮 TTFT P90 分别为 11.219 秒和 10.311 秒，TPOT P90 分别为 30.32 ms 和 33.95 ms，输出分别为 1030.92 和 910.90 tokens/s。三轮只有一轮满足双 P90，尚不能宣称 C32 稳定满足 SLA。250K C16 的原始配置曾有一条 KV 接收失败，保留失败状态。

后续连接生命周期代理实验在相同拓扑下，通过原生 PD 44 条及 HumanEval32 32/32。250K C2、C4 的 TTFT P90 为 6.059、9.412 秒，TPOT P90 为 21.84、26.84 ms，输出为 87.16、127.22 tokens/s。该实验只完成部分正式点，其余点或重复验证不能由此推断。补丁保存在 [插件代理实验目录](https://github.com/HYGON-AI/vllm-plugin-das/tree/5f21a79340391fab18e8ee9b2d1d9e7ef68202cf/experiments/hy4_pd_proxy)，本文完整曲线和默认代理仍使用原版。

此处推荐的是经过多并发比较的并行拓扑与配平，具体算子、缓存预算和代理版本的收益随工况变化。仅依据一次 C32 或高并发吞吐不能决定整体选型。需要提高 SLA 并发时，继续检查 P 端计算与排队、KV 传输、D 等待和解码长尾，并用相同负载复测。
