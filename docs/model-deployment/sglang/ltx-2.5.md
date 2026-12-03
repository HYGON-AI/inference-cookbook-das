# LTX-2.5 Distilled on SGLang Diffusion

BW1000 64 GiB 单卡运行 LTX-2.5 Distilled，同时生成视频和音频。FP8 W8A16 DiT 和 duration head 常驻 GPU，文本编码器、connectors、VAE 和 vocoder 按组件卸载。以下请求使用 960×544、24 FPS、8 步、CFG=1。

## 模型列表

| 模型权重 | 量化方式 | SGLang 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| [Lightricks/LTX-2.5-Diffusers（Distilled）](https://www.modelscope.cn/models/Lightricks/LTX-2.5-Diffusers) | DiT FP8 W8A16 | 0.5.22 | BW1000 | 1 | Online | [**`>_`**](#ltx-25-online-bw1000-1x-sglang-0522) |

## 环境

拉取 HCU SGLang 0.5.22 的最新镜像。

## 启动服务

### LTX-2.5 Online BW1000 1x SGLang 0.5.22

将 `HIP_VISIBLE_DEVICES` 设为一张空闲卡，并确认默认端口 30000 可用。
`SGLANG_DIFFUSION_PLATFORM_OVERRIDE=cuda` 让 Diffusion 走 CUDA 语义。模型目录使用 Distilled 权重。

```bash
export HIP_VISIBLE_DEVICES=0
export SGLANG_DIFFUSION_PLATFORM_OVERRIDE=cuda

sglang serve \
  --model-type diffusion \
  --model-path /models/LTX-2.5-Diffusers \
  --served-model-name Lightricks/LTX-2.5-Diffusers \
  --pipeline-class-name LTX2Pipeline \
  --num-gpus 1 \
  --component-residency \
    transformer=resident \
    text_encoder=component-offload \
    connectors=component-offload \
    vae=component-offload \
    audio_vae=component-offload \
    vocoder=component-offload \
    duration_head=resident \
  --quantization fp8 \
  --enable-torch-compile false \
  --enable-breakable-cuda-graph false \
  --warmup-mode off \
  --host 0.0.0.0
```

```bash
curl -fsS http://127.0.0.1:30000/health
```

如需启用 `torch.compile`，在启动前设置 `SGLANG_TORCH_COMPILE_MODE=default`，
将启动命令中的 `--enable-torch-compile false` 改为 `--enable-torch-compile true`。
首次请求或分辨率、帧数变化时可能触发编译并增加延迟。

## 生成视频

以下请求使用 Exact 模式生成约 5 秒的吉他演奏视频和音频。

```bash
JOB_ID=$(
  curl -fsS http://127.0.0.1:30000/v1/videos \
    -H 'Content-Type: application/json' \
    -d '{
      "model": "Lightricks/LTX-2.5-Diffusers",
      "prompt": "A cinematic medium shot of a woman sitting in a sunny garden playing an acoustic guitar. Her fingers pluck the strings in sync with a clear, audible guitar melody. Birds chirp in the background and a gentle breeze rustles the leaves. Natural lighting, smooth camera movement. Prominent acoustic guitar music and audible birdsong.",
      "width": 960,
      "height": 544,
      "num_frames": 121,
      "fps": 24,
      "num_inference_steps": 8,
      "guidance_scale": 1.0,
      "quality": "exact",
      "seed": 42
    }' \
    | python -S -c 'import json, sys; print(json.load(sys.stdin)["id"])'
)
```

在同一终端查询任务，重复执行直到 `status` 为 `completed` 或 `failed`。

```bash
curl -fsS "http://127.0.0.1:30000/v1/videos/${JOB_ID}"
```

任务完成后，响应的 `file_path` 指向服务容器内的 MP4。用下面的命令将视频下载为 `ltx-2.5.mp4`。

```bash
curl -fsS "http://127.0.0.1:30000/v1/videos/${JOB_ID}/content" -o ltx-2.5.mp4
```

已验证的 MP4 包含 960×544 的 121 帧和 48 kHz 立体声 AAC 音轨。生成对话、音乐或环境声时，在提示词中写明声音内容。

## 设置分辨率和时长

修改请求中的 `width`、`height` 和 `num_frames` 即可。
宽高按 32 像素对齐，帧数使用 `8n+1`；24 FPS 下常用设置为：

| 视频长度 | num_frames | 实际文件时长 |
| --- | ---:| ---:|
| 5 秒 | 121 | 约 5.04 秒 |
| 10 秒 | 241 | 约 10.04 秒 |
| 20 秒 | 481 | 约 20.04 秒 |

1920×1088 输出可裁为 1920×1080；3840×2176 输出可裁为 3840×2160。

## Exact 模式：支持规格与生成耗时

BW1000 64 GiB 单卡，FP8 W8A16 DiT 常驻，24 FPS、8 步、CFG=1、seed=42、
batch=1，音频开启，**eager 模式（compile 和 CG 关闭）**。
下表各单元格为服务报告的单次生成耗时；OOM 表示该规格已出现显存不足，尚无完整可用输出。

| 分辨率 | 5 秒 / 121 帧 | 10 秒 / 241 帧 | 20 秒 / 481 帧 |
|---|---:|---:|---:|
| 1920×1088 | 80.63s | 210.29s | 683.23s |
| 2560×1440 | 180.04s | 553.85s | 2108.79s |
| 3072×1728 | 321.56s | 1060.23s | OOM |
| 3840×2176 | 755.11s | 2840.71s | OOM |

表格中的耗时仅来自已完成且视频、音频检查通过的单次请求。
耗时会随提示词、缓存状态和系统负载变化；不同规格的耗时不代表严格的速度对比。
接近显存上限的规格建议串行使用，并发请求需要额外显存。

## Exact 模式：torch.compile 性能

BW1000 单卡，FP8 W8A16 DiT 常驻，其他组件的驻留设置与启动命令一致。
24 FPS、Distilled 8 步、CFG=1、seed=42、batch=1，使用上方吉他提示词并开启音频。
下表使用服务响应的 `inference_time_s`，每个规格预热 1 次后串行生成 3 次，列出均值；
eager 和 compile 使用同一张卡，CG 均关闭。

| 分辨率 / 视频长度 | eager | compile default | 耗时降低 |
|---|---:|---:|---:|
| 960×544 / 5 秒 | 16.85s | 15.25s | 9.5% |
| 960×544 / 10 秒 | 32.51s | 29.62s | 8.9% |
| 1920×1088 / 5 秒 | 77.49s | 72.20s | 6.8% |

本次从空 Inductor 缓存启动，960×544 / 5 秒首条请求耗时 **173.57 秒**，
包含首次编译开销。表中耗时不包含首次请求、客户端轮询和下载文件的时间。
上述规格的输出均通过视频、音频全长解码、实际尺寸及非静音立体声音轨检查。
