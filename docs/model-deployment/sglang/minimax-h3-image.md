# MiniMax-H3-Image on SGLang Diffusion

本文提供 MiniMax-H3-Image 在单张 BW1000 上的文生图（T2I）和图片编辑（I2I）示例。

**Docker 镜像**（[Daily #6134](../sglang_custom_docker_images.md)）

```text
42.228.13.241:5000/hcu/base_env/sglang:1.0.0.dev0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261222-2204
```

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [MiniMaxAI/MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) | BF16 | [1.0.1](../sglang_custom_docker_images.md) | BW1000 | 64G | 1 | TP1 | 无要求 | [**`>_`**](#minimax-h3-image-bf16-sglang-101-bw1000-64g-1x-t2ii2i-tp1) |

## 启动 Server

### MiniMax-H3-Image BF16 SGLang 1.0.1 BW1000 64G 1x T2I/I2I TP1

T2I 和 I2I 共用一个服务。单卡启用 CPU 卸载，参考图编码使用 FP32，文本编码、DiT 和 VAE 解码使用 BF16。

确保容器内仅一张 BW1000 可见。将完整模型权重放在当前工作目录的 `MiniMaxAI/MiniMax-H3-Image/` 下，保留其中的 `text_encoder/` 子目录。

**宿主机内存**：`snapshot-offload` 会在 CPU 端保留文本编码器和 DiT 的权重快照。使用 Daily #6134 串行执行下方示例时，单个 worker 的 RSS 峰值约 151 GiB，整个容器的内存峰值约 156 GiB（含文件缓存）。建议每个单卡实例预留 192 GiB 可用主机内存，并检查容器内存限额。该建议包含运行余量，最低需求未测定。

```bash
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export HCU_ADAPTER_HOST=sglang HCU_FA_IMPL=vendor HCU_AITER_AR=0
export SGLANG_PLUGINS=hcu_diffusion SGLANG_DIFFUSION_PLATFORM_OVERRIDE=hcu
export SGLANG_HCU_MINIMAX_H3_IMAGE_VAE_TILE_BATCH_8=1
export SGLANG_HCU_MINIMAX_H3_IMAGE_REFERENCE_PADDING=1
export SGLANG_HCU_MINIMAX_H3_IMAGE_CONTIGUOUS_FFN=1

sglang serve \
  --model-path MiniMaxAI/MiniMax-H3-Image \
  --trust-remote-code \
  --backend sglang \
  --num-gpus 1 \
  --tp-size 1 \
  --ulysses-degree 1 \
  --ring-degree 1 \
  --encoder-parallel auto \
  --component-paths.text_encoder MiniMaxAI/MiniMax-H3-Image/text_encoder \
  --component-attention-backends.text_encoder torch_sdpa \
  --component-attention-backends.transformer fa \
  --component-residency transformer=snapshot-offload,text_encoder=snapshot-offload,video_vae=component-offload \
  --minimax-h3-adaln-online true \
  --warmup-mode off \
  --host 127.0.0.1 \
  --output-path ./outputs
```

## 性能参考

常驻服务默认开启条件缓存。重复使用相同提示词或参考图时，缓存命中可省去相应的编码计算。复现下表时，在上面的 `sglang serve` 命令末尾追加 `--disable-conditioning-cache`，排除跨请求缓存复用的影响。

单张 BW1000（64 GiB），BF16，输出 2048×2048，6 步。以下为 Daily #6134 预热后串行请求的端到端耗时，每个样例测 2 次取中位数。实测显存峰值约 63.8 GiB，建议独占该卡。

| 场景 | 参考图分辨率 | 单张耗时 |
| --- | --- | --- |
| 文生图（T2I） | — | 约 8.6–8.9 秒 |
| 图片编辑（I2I） | 1024×1024 | 约 13.8 秒 |
| 图片编辑（I2I） | 2048×2048 | 约 20.9 秒 |

首次请求包含预热。本次测试中，服务就绪后首次文生图约 203 秒，随后首次编辑 2048×2048 参考图约 33 秒。

## API 调用

服务就绪后，在同一容器内另开终端，按顺序执行以下命令。

```bash
curl -fsS "http://127.0.0.1:30000/health"

save_png() {
  python3 -c 'import base64, json, pathlib, sys
data = json.load(sys.stdin)["data"][0]["b64_json"]
pathlib.Path(sys.argv[1]).write_bytes(base64.b64decode(data, validate=True))' "$1"
}
```

### T2I 文生图

生成红色陶瓷茶壶，保存为 `result.png`。

```bash
curl -fsS "http://127.0.0.1:30000/v1/images/generations" \
  -H 'Content-Type: application/json' \
  -d '{
    "prompt": "A studio photograph of a red ceramic teapot on a light wooden table, soft daylight, plain cream background, no text.",
    "size": "2048x2048", "num_inference_steps": 6, "seed": 42,
    "generator_device": "cpu", "n": 1, "quality": "exact",
    "response_format": "b64_json", "output_format": "png"
  }' | save_png result.png
```

### I2I 图片编辑

将 `result.png` 中的茶壶改为蓝色，保存为 `edit.png`。

```bash
curl -fsS "http://127.0.0.1:30000/v1/images/edits" \
  -F 'image=@result.png;type=image/png' \
  -F 'prompt=Change the red ceramic teapot to cobalt blue. Keep the teapot shape, wooden table, cream background, light and camera angle.' \
  -F 'size=2048x2048' -F 'num_inference_steps=6' -F 'seed=43' \
  -F 'generator_device=cpu' -F 'n=1' -F 'quality=exact' \
  -F 'response_format=b64_json' -F 'output_format=png' \
  | save_png edit.png
```
