# MAGI-2 在 BW1000 上部署

[MAGI-2](https://github.com/SandAI-org/MAGI-2) 是 Sand.ai 发布的音视频生成模型，支持文生视频（T2V）、首帧图生视频（I2V）和参考生视频（R2V）。模型可在一次推理中同时生成视频和对应的音频。

本文介绍如何使用官方源码和 HCU 适配补丁，在单机 8 张 BW1000 上部署 MAGI-2。

## 1. 拉取镜像

在宿主机执行以下命令。

```bash
docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:magi2-hcu-ubuntu22.04-dtk26.10-torch2.13-py3.12
```

## 2. 准备目录并启动容器

按[官方说明](https://github.com/SandAI-org/MAGI-2/blob/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c/README.md#checkpoints)准备模型并整理目录。官方 BF16 DiT 权重可从[魔搭 sand-ai/MAGI-2](https://www.modelscope.cn/models/sand-ai/MAGI-2) 下载。

我们提供了 MAGI-2 的 **INT8（W8A8）量化模型**。使用 INT8 量化模型时，请从[魔搭 hygon/MAGI-2-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/MAGI-2-Channel-INT8-w8a8) 下载量化权重，替换 `ckpt/base/` 下的 BF16 DiT 权重及索引文件，其余组件保持不变。

```text
ckpt/
├── base/                                  # DiT 权重及索引，官方 BF16 模型或 INT8 量化模型
├── turbo_vae/                             # MAGI-2-TurboVAED
├── text_encoder/                          # Qwen3.5-27B
├── vae/Wan2.2_VAE.pth
└── ear_vae/pretrained_weight/ear_vae_44k.pyt
```

在宿主机的 `ckpt/` 上一级目录执行以下命令启动容器。

```bash
docker run -itd \
  --device=/dev/kfd \
  --device=/dev/dri \
  --cap-add=SYS_PTRACE \
  --security-opt seccomp=unconfined \
  --group-add video \
  --privileged=true \
  --shm-size=32G \
  --ulimit memlock=-1:-1 \
  -v /opt/hyhal:/opt/hyhal:ro \
  -v "$PWD/ckpt":/ckpt:ro \
  -e MAGI2_CKPT_ROOT=/ckpt \
  --name magi2_hcu \
  harbor.sourcefind.cn:5443/hcu/admin/base/custom:magi2-hcu-ubuntu22.04-dtk26.10-torch2.13-py3.12

docker exec -it magi2_hcu bash
```

`MAGI2_CKPT_ROOT` 填写容器内实际挂载的权重根目录，本例为 `/ckpt`。

## 3. 获取部署材料

以下命令在容器内执行。

```bash
mkdir -p /workspace
cd /workspace
git clone https://github.com/HYGON-AI/inference-cookbook-das.git
```

## 4. 拉取官方代码并应用补丁

补丁基于 [SandAI-org/MAGI-2 的提交 `7d76568`](https://github.com/SandAI-org/MAGI-2/commit/7d76568cc97cae2c9788b4173a9a31cbf7e2f91c) 制作。

```bash
cd /workspace
git clone https://github.com/SandAI-org/MAGI-2.git
git -C MAGI-2 checkout --detach 7d76568cc97cae2c9788b4173a9a31cbf7e2f91c

PATCH=/workspace/inference-cookbook-das/docs/model-deployment/diffusion/magi-2/patches/magi2-hcu.patch
git -C MAGI-2 apply --check "$PATCH"
git -C MAGI-2 apply --index "$PATCH"
```

## 5. 安装模型依赖

```bash
cd /workspace/MAGI-2
python3 -m pip install --no-cache-dir -r requirements-hcu.txt \
  -i https://pypi.tuna.tsinghua.edu.cn/simple/
```

## 6. 执行推理

我们支持官方原始 BF16 模型和 INT8（W8A8）量化模型。为兼顾精度和推理性能，推荐使用 **INT8（W8A8）量化模型**。

INT8（W8A8）量化模型建议在配备 **512 GB 及以上主机内存**的服务器上运行，原始 BF16 模型建议在配备 **1 TB 及以上主机内存**的服务器上运行。

HCU 脚本默认使用 INT8（W8A8）量化模型和 FlashAttention。为进一步提高推理速度，量化模型还支持 Sparge Attention。

请确保 `${MAGI2_CKPT_ROOT}/base/` 下的 DiT 权重与所选推理精度一致。

以下示例默认运行官方 5 条样本，生成的视频保存在 **`output/demo/`**。对比不同配置时，可通过 `OUTPUT_DIR` 指定不同目录，避免覆盖同名视频。

**INT8（W8A8）量化模型 + FlashAttention**

```bash
bash scripts/run_demo_hcu.sh
```

**INT8（W8A8）量化模型 + Sparge Attention**

```bash
bash scripts/run_demo_hcu.sh --sparge --sparge-topk 0.5
```

**原始 BF16 模型 + FlashAttention**

```bash
PRECISION=bf16 bash scripts/run_demo_hcu.sh
```

## 7. 常用参数与推荐配置

| HCU 脚本环境变量 | 默认值 | 说明 |
|---|---|---|
| `PRECISION` | `int8` | `int8` 使用 W8A8 量化模型，`bf16` 使用官方原始模型 |
| `RESOLUTION` | `720p` | 视频分辨率，可选 `540p` 或 `720p` |
| `FPS` | `25` | 视频帧率，可选 `12.5` 或 `25` |
| `SEED` | `42` | 随机种子 |
| `SAMPLES` | `assets/demo_samples.json` | 推理样本文件，默认包含 2 条图生视频和 3 条文生视频样本 |
| `OUTPUT_DIR` | `output/demo` | 视频保存目录 |

| 命令行参数 | 默认值 | 说明 |
|---|---|---|
| `--seconds` | `10` | 视频时长，单位为秒 |
| `--sparge` | 关闭 | 启用 Sparge Attention，当前仅适用于INT8量化模型 |
| `--sparge-topk` | `1.0` | 控制注意力计算的稀疏程度，取值范围为 `(0, 1]`。数值越小，稀疏程度越高，计算量越低。例如，`0.5` 表示保留约 50% 的 KV 块参与注意力计算。 |
| `--resident-budget-gib` | INT8 为 `36`，BF16 为 `22` | 每张卡用于常驻 DiT 权重的显存预算，单位为 GiB |
| `--pinned-offload-budget-gib` | `0` | 每个进程用于缓存 INT8 路由专家权重的主机锁页内存预算，单位为 GiB |

### INT8（W8A8）推荐配置

单机 8 卡、1 TB 主机内存下，建议使用 `--pinned-offload-budget-gib 31.5`，并按下表手动设置常驻显存。

| 时长 | 视频规格 | 常驻显存参数 |
|---|---|---|
| 10 秒 | TI2V 540p 或 720p，12.5 或 25 FPS<br>R2V 720p，25 FPS | `--resident-budget-gib 42` |

使用 BF16 模型时，请省略 `--pinned-offload-budget-gib`。
