# FLUX.2 Klein 9B on SGLang Diffusion

`black-forest-labs/FLUX.2-klein-9B` 是四步蒸馏版图像模型。本页在 K150（gfx92a，64 GiB）单卡验证了 BF16 文生图、单参考图编辑，以及官方 FP8 DiT 权重的文生图。BW1101（gfx938）单卡验证了官方 FP8 DiT 权重搭配 FP8 FlashAttention 的文生图。两套配置的 DiT、文本编码器和 VAE 均常驻 GPU。

## 模型列表

| 模型权重 | 量化方式 | SGLang 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| [black-forest-labs/FLUX.2-klein-9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B) | BF16 | HCU 0.5.18 | K150 | 1 | Online | [**`>_`**](#bf16-online-k150-1x) |
| [black-forest-labs/FLUX.2-klein-9b-fp8](https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-fp8) | DiT FP8 W8A8，文本编码器/VAE BF16 | HCU 0.5.18 + FLUX.2 FP8 loader | K150 | 1 | Online | [**`>_`**](#fp8-online-k150-1x) |
| [black-forest-labs/FLUX.2-klein-9b-fp8](https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-fp8) | DiT FP8 W8A8 + FP8 FA，文本编码器/VAE BF16 | 1.0.0 + HCU 插件 | BW1101 | 1 | Online | [**`>_`**](#fp8-fa-online-bw1101-1x) |

## 环境与依赖

### BW1101 单卡

使用 Python 3.12、SGLang 1.0.0、HCU PyTorch 2.13.0、HCU Adapter 0.5.0 和支持 E4M3FN 输入、BF16 输出的海光 flash-attn 2.8.4。实测 flash-attn 构建为 `2.8.4+dtk2610.torch2130.2612151946.gc4d69b`。在已安装这些依赖并提供 `hipcc` 的海光环境中，安装包含此开关的 [HCU 插件版本](https://github.com/FrankXu0908/sglang-plugin-das/tree/36490c59bc6fcb03b1cb800122efb748b6ecc84a)。

```bash
python -m pip install --no-deps --force-reinstall \
  'git+https://github.com/FrankXu0908/sglang-plugin-das.git@36490c59bc6fcb03b1cb800122efb748b6ecc84a'
```

将模型目录挂载到 `/models`，可写输出目录挂载到 `/outputs`。

### K150 单卡

**Draft：等待包含本次适配的新镜像。当前镜像不能直接按本页复现 FP8 部署，尚无完成镜像验收的推荐拉取命令。** 下文启动参数和实测数据来自源码适配环境，不能将其视为当前发布镜像已经支持。

实测环境为 Python 3.10、HCU PyTorch 2.11.0、DTK 26.10.1、SGLang HCU 0.5.18。新镜像需要包含以下两个改动：

- [SGLang 官方 packed FLUX.2 FP8 权重加载支持 #763](https://github.com/HYGON-AI/sglang-das/pull/763)，对应源码 `f5b7d86257dba630da0d2bf07521dab42a395dac`。
- [DeepGEMM scalar scale 支持 #6](https://github.com/HYGON-AI/deepgemm-das/pull/6)，对应源码 `5b77a9a9d2efcc5ef66e96a23caf5d3d4a0e85a4`，并配套与 PyTorch/DTK 匹配的 native binary。

容器需要映射 `/dev/kfd`、`/dev/mkfd`、`/dev/dri`，只读挂载宿主机 `/opt/hyhal`。将模型目录挂载到 `/models`，可写输出目录挂载到 `/outputs`。模型实测使用 DeepGEMM 2.1.0 native binary 配套上述 Python 修复，未对完整新镜像做部署验收。

## 下载模型

按模型仓库要求完成 Hugging Face 登录后下载。FP8 运行仍需 BF16 模型目录提供配置、文本编码器和 VAE。

```bash
hf auth login
hf download black-forest-labs/FLUX.2-klein-9B \
  --local-dir /models/FLUX.2-klein-9B
hf download black-forest-labs/FLUX.2-klein-9b-fp8 \
  flux-2-klein-9b-fp8.safetensors \
  --local-dir /models/FLUX.2-klein-9b-fp8
```

## 启动服务

### BF16 Online K150 1x

选择一张空闲卡。默认服务端口为 30000，输出目录为容器内 `/outputs`，对应上面挂载的宿主机 `outputs` 目录。

```bash
export HIP_VISIBLE_DEVICES=0

sglang serve \
  --model-type diffusion \
  --model-path /models/FLUX.2-klein-9B \
  --served-model-name black-forest-labs/FLUX.2-klein-9B \
  --num-gpus 1 \
  --dit-precision bf16 \
  --attention-backend torch_sdpa \
  --dit-cpu-offload false \
  --dit-layerwise-offload false \
  --text-encoder-cpu-offload false \
  --vae-cpu-offload false \
  --host 0.0.0.0 \
  --output-path /outputs
```

### FP8 Online K150 1x

在完成 FP8 依赖安装后，用官方单文件替换 DiT 权重。框架加载时完成转换，无需提前生成另一份 checkpoint。以下服务使用与 BF16 相同的 API 模型名。

```bash
export HIP_VISIBLE_DEVICES=0

sglang serve \
  --model-type diffusion \
  --model-path /models/FLUX.2-klein-9B \
  --served-model-name black-forest-labs/FLUX.2-klein-9B \
  --transformer-weights-path /models/FLUX.2-klein-9b-fp8/flux-2-klein-9b-fp8.safetensors \
  --num-gpus 1 \
  --dit-precision bf16 \
  --attention-backend torch_sdpa \
  --dit-cpu-offload false \
  --dit-layerwise-offload false \
  --text-encoder-cpu-offload false \
  --vae-cpu-offload false \
  --host 0.0.0.0 \
  --output-path /outputs
```

### FP8 FA Online BW1101 1x

先按[下载模型](#下载模型)准备两个目录。加载 FP8 权重后，额外设置 `SGLANG_HCU_FLUX2_FP8_FA=1`，同时开启 QKV 前处理融合与 FP8 FlashAttention。保留 `torch_sdpa` 供其他形状使用。

```bash
export HIP_VISIBLE_DEVICES=0
export GPU_MAX_HW_QUEUES=3
export SGLANG_CACHE_DIT_ENABLED=false
export SGLANG_HCU_FLUX2_FP8_FA=1

sglang serve --model-type diffusion \
  --model-path /models/FLUX.2-klein-9B \
  --served-model-name black-forest-labs/FLUX.2-klein-9B \
  --transformer-weights-path /models/FLUX.2-klein-9b-fp8/flux-2-klein-9b-fp8.safetensors \
  --num-gpus 1 --host 127.0.0.1 --port 30000 \
  --dit-precision bf16 --attention-backend torch_sdpa \
  --enable-torch-compile false --enable-breakable-cuda-graph false \
  --use-fsdp-inference false --dit-cpu-offload false \
  --dit-layerwise-offload false --text-encoder-cpu-offload false \
  --vae-cpu-offload false --warmup-mode server \
  --warmup-resolutions 1024x1024 --warmup-steps 1 \
  --output-path /outputs
```

发送下方[文生图请求](#文生图)后，首次命中时服务日志应出现以下两行。

```text
FLUX.2 double stream fused QKV + FP8 FA active
FLUX.2 single stream fused QKV + FP8 FA active
```

仅单图、无掩码、512 个文本 token 和 4096 个图像 token 的单卡 eager 路径启用。其他形状沿用原路径。要关闭该功能，设置 `SGLANG_HCU_FLUX2_FP8_FA=0` 并重启服务。

### 检查服务

启动后从另一终端确认服务就绪。

```bash
curl -fsS http://127.0.0.1:30000/health
```

## 文生图

以下参数适用于四步蒸馏版，默认 `num_inference_steps=4`、`guidance_scale=1.0`。`guidance_scale=1.0` 不使用额外的无条件分支做 CFG 放大。显式固定参数便于重复请求。

```bash
curl -fsS http://127.0.0.1:30000/v1/images/generations \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "black-forest-labs/FLUX.2-klein-9B",
    "prompt": "雪山脚下的湖泊，松树林，清晨薄雾，电影级风景摄影。",
    "size": "1024x1024",
    "n": 1,
    "num_inference_steps": 4,
    "guidance_scale": 1.0,
    "generator_device": "cuda",
    "seed": 42,
    "output_format": "jpeg",
    "response_format": "b64_json"
  }' -o flux2-response.json

python3 - <<'PY'
import base64
import json
from pathlib import Path

response = json.loads(Path('flux2-response.json').read_text())
Path('flux2.jpg').write_bytes(base64.b64decode(response['data'][0]['b64_json']))
print('flux2.jpg')
PY
```

`flux2.jpg` 保存到运行请求命令的当前目录；服务端另保存到 `/outputs`。

## 单参考图编辑

以下接口已用 BF16 配置验证。将参考图放到请求端的 `reference.jpg`，返回结果的 Base64 解码方式与文生图相同。

```bash
curl -fsS http://127.0.0.1:30000/v1/images/edits \
  -F 'model=black-forest-labs/FLUX.2-klein-9B' \
  -F 'image=@reference.jpg' \
  -F 'prompt=Change the red ceramic mug to cobalt blue. Preserve its shape, the oak table, and the soft window light.' \
  -F 'size=1024x1024' \
  -F 'num_inference_steps=4' \
  -F 'guidance_scale=1.0' \
  -F 'seed=42' \
  -F 'response_format=b64_json' \
  -o flux2-response.json
```

## 实测规格

### BW1101 单卡文生图

SGLang 1.0.0，官方 FP8 DiT 权重，1024×1024，4 步，guidance 1.0，seed 42。预热后使用 5 条提示词各请求 3 次，单并发，每次一张。HTTP 计时包含接收完整 Base64 响应，API 推理时间取 `inference_time_s`。

| Attention 配置 | HTTP 中位数 | API 推理中位数 | PyTorch 峰值预留 |
| --- | ---: | ---: | ---: |
| BF16 SDPA | 1280.30 ms | 1104.98 ms | 26,990 MiB |
| FP8 FA + QKV 前处理融合 | 1069.13 ms | 894.79 ms | 26,990 MiB |

开启后 HTTP 中位耗时降低 16.49%。两组共 30 张 JPEG 均可完整解码为 1024×1024。FP8 Attention 会改变数值结果，固定种子也可能与 BF16 Attention 生成不同图片。

### K150 单卡实测

K150 单卡、1024×1024、4 步、guidance 1.0、seed 42、单并发、每次一张图。五条固定提示词各测三次，预热后串行请求，共每种精度 15 张，计时不含 profiler。HTTP 时间从发送请求到完整收到 Base64 响应，推理时间使用 API 的 `inference_time_s`。

| 配置 | HTTP 中位数 | API 推理中位数 | PyTorch 峰值预留 |
| --- | ---: | ---: | ---: |
| BF16 | 4.290 s | 4.132 s | 35,912 MiB |
| DiT FP8 W8A8，文本编码器/VAE BF16 | 3.232 s | 3.079 s | 27,500 MiB |

FP8 计时使用预转换为框架格式的同一官方权重；加载时转换版本另做了输出一致性验证，表中不将这项加载改动计作加速。全部计时图片均可解码为 1024×1024 JPEG。单参考图编辑另有一次 BF16 功能验证，API 推理耗时 8.152 s、峰值预留 36,520 MiB。

同种子重放可用于检查部署结果，本次最新的 20 张 FP8 输出与此前 FP8 输出逐字节一致。固定 seed 不构成跨运行环境逐位确定的保证。含“早安咖啡”标题的海报在 BF16 和 FP8 中均有错字。
