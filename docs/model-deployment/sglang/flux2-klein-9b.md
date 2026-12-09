# FLUX.2 Klein 9B on SGLang Diffusion

`black-forest-labs/FLUX.2-klein-9B` 是四步蒸馏版图像模型。本页在 K150（gfx92a，64 GiB）单卡验证了 BF16 文生图、单参考图编辑，以及官方 FP8 DiT 权重的文生图。DiT、文本编码器和 VAE 均常驻 GPU。

## 模型列表

| 模型权重 | 量化方式 | SGLang 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| [black-forest-labs/FLUX.2-klein-9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B) | BF16 | HCU 0.5.18 | K150 | 1 | Online | [**`>_`**](#bf16-online-k150-1x) |
| [black-forest-labs/FLUX.2-klein-9b-fp8](https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-fp8) | DiT FP8 W8A8，文本编码器/VAE BF16 | HCU 0.5.18 + FLUX.2 FP8 loader | K150 | 1 | Online | [**`>_`**](#fp8-online-k150-1x) |

## 环境与依赖

使用 Python 3.10、HCU PyTorch 2.11.0、DTK 26.10.1 的 SGLang 0.5.18 环境。可获取的基础镜像如下，进入容器后再安装本页所列源码版本：

```bash
docker pull 42.228.13.241:5000/jenkins/model_test_env/sglang:0.5.18-ubuntu22.04-dtk26101-py3.10-20261129-0923

mkdir -p models outputs

docker run -it --name flux2-klein-9b \
  --network host --ipc host \
  --device /dev/kfd --device /dev/mkfd --device /dev/dri \
  -v /opt/hyhal:/opt/hyhal:ro \
  -v "$PWD/models:/models" \
  -v "$PWD/outputs:/outputs" \
  --entrypoint /bin/bash \
  42.228.13.241:5000/jenkins/model_test_env/sglang:0.5.18-ubuntu22.04-dtk26101-py3.10-20261129-0923
```

该基础镜像的 digest 为 `sha256:1f5f33be16e5a999d86a16fa57c02d4a5d31ae14c99a419f087b412ae497b6cb`。本页性能是在以此镜像为基础、补齐下述版本和依赖的环境中采集，不能仅凭基础镜像标签判断 FP8 支持已经就绪。HCU 依赖获取见 [SGLang HCU 安装说明](https://github.com/HYGON-AI/sglang-das/blob/release/20260825_v0.5.18/README_HCU.md)。

FP8 使用带官方 packed checkpoint 加载支持的 SGLang 源码，固定版本为 `f5b7d86257dba630da0d2bf07521dab42a395dac`。在容器中安装，保留基础环境中匹配的 HCU 算子依赖：

```bash
git clone https://github.com/FrankXu0908/sglang-das.git /opt/sglang-das
git -C /opt/sglang-das checkout f5b7d86257dba630da0d2bf07521dab42a395dac
python3 -m pip install -e '/opt/sglang-das/python[srt]' --no-deps --no-build-isolation
```

FP8 还需要 DeepGEMM 的 scalar scale 支持，固定源码为 `5b77a9a9d2efcc5ef66e96a23caf5d3d4a0e85a4`。已有包含该修复且与 PyTorch/DTK 匹配的 HCU wheel 时直接安装该 wheel；从源码安装的方法为：

```bash
git clone https://github.com/FrankXu0908/deepgemm-das.git /opt/deepgemm-das
git -C /opt/deepgemm-das checkout 5b77a9a9d2efcc5ef66e96a23caf5d3d4a0e85a4
cd /opt/deepgemm-das
python3 setup.py bdist_wheel
python3 -m pip install --no-deps dist/deepgemm-*.whl
```

模型实测使用 DeepGEMM 2.1.0 native binary 配套上述 Python 修复。源码构建方法来自 [DeepGEMM 安装说明](https://github.com/FrankXu0908/deepgemm-das/tree/5b77a9a9d2efcc5ef66e96a23caf5d3d4a0e85a4)；本页没有对新编译的 native binary 另做模型复测。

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

启动后从另一终端确认服务就绪：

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

K150 单卡、1024×1024、4 步、guidance 1.0、seed 42、单并发、每次一张图。五条固定提示词各测三次，预热后串行请求，共每种精度 15 张，计时不含 profiler。HTTP 时间从发送请求到完整收到 Base64 响应，推理时间使用 API 的 `inference_time_s`。

| 配置 | HTTP 中位数 | API 推理中位数 | PyTorch 峰值预留 |
| --- | ---: | ---: | ---: |
| BF16 | 4.290 s | 4.132 s | 35,912 MiB |
| DiT FP8 W8A8，文本编码器/VAE BF16 | 3.232 s | 3.079 s | 27,500 MiB |

FP8 计时使用预转换为框架格式的同一官方权重；加载时转换版本另做了输出一致性验证，表中不将这项加载改动计作加速。全部计时图片均可解码为 1024×1024 JPEG。单参考图编辑另有一次 BF16 功能验证，API 推理耗时 8.152 s、峰值预留 36,520 MiB。

同种子重放可用于检查部署结果，本次最新的 20 张 FP8 输出与此前 FP8 输出逐字节一致。固定 seed 不构成跨运行环境逐位确定的保证。含“早安咖啡”标题的海报在 BF16 和 FP8 中均有错字。
