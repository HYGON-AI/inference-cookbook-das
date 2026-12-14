# Wan2.2-I2V on vLLM-Omni

## 模型简介

Wan2.2-I2V-A14B 是阿里通义实验室推出的图生视频（Image-to-Video）模型，基于 DiT 架构，支持从单张图片生成高质量视频。  
Wan2.2-I2V-A14B-4steps-Diffusers-bf16 是基于Wan2.2-I2V-A14B-Diffusers 架构，融合了 lightx2v/Wan2.2-Distill-Loras 的4步生成（4-Step）LoRA权重后，重新打包为完整 BF16 精度的 Diffusers 模型文件。

## 模型列表

| 模型 | 量化方式 | 框架版本 | DCU型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [hygon/Wan2.2-I2V-A14B-4steps-Diffusers-bf16](https://www.modelscope.cn/models/hygon/Wan2.2-I2V-A14B-4steps-Diffusers-bf16) | BF16 | 0.18 | BW1000 | 64G | 8 | TP2SP4VAE8 | mlx | [**`>_`**](#wan22-i2v-a14b-4steps-diffusers-bf16-bf16-vllm-018-bw1000--bw1100-64g--144g-8x-tp2sp4vae8-mlx) |
| | BF16 | 0.18 | BW1100 | 144G | 8 | TP2SP4VAE8 | mlx | [**`>_`**](#wan22-i2v-a14b-4steps-diffusers-bf16-bf16-vllm-018-bw1000--bw1100-64g--144g-8x-tp2sp4vae8-mlx) |

## 启动命令
### Wan2.2-I2V-A14B-4steps-Diffusers-bf16 BF16 vLLM 0.18 BW1000 / BW1100 64G / 144G 8x TP2SP4VAE8 mlx
### 离线推理(Offline Inference)
```bash

export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=3600

cd vllm-omni/examples/offline_inference/image_to_video

python image_to_video.py   --model hygon/Wan2.2-I2V-A14B-4steps-Diffusers-bf16  \
    --image input.png \
    --prompt "The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character." \
    --negative-prompt "色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走"  \
    --height 720 \
    --width 1280 \
    --num-frames 121 \
    --fps 24 \
    --guidance-scale 1.0 \
    --num-inference-steps 4 \
    --boundary-ratio 0.875 \
    --tensor-parallel-size 2 \
    --ulysses-degree 4  \
    --vae-patch-parallel-size 8 \
    --output i2v_output.mp4
```

> 如需优先提升推理性能，可在启动前设置 `export ENABLE_SPARSE_ATTN=1` 开启稀疏注意力；该配置可能导致生成视频质量下降，默认推荐关闭以保证效果。



### 在线推理(Online Inference)

#### 启动vllm server
```bash
export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=3600

vllm serve hygon/Wan2.2-I2V-A14B-4steps-Diffusers-bf16 \
    --omni \
    --port 8000 \
    --tensor-parallel-size 2 \
    --usp 4 \
    --vae-patch-parallel-size 8
```

> 如需优先提升推理性能，可在启动前设置 `export ENABLE_SPARSE_ATTN=1` 开启稀疏注意力；该配置可能导致生成视频质量下降，默认推荐关闭以保证效果。

#### 使用 curl 请求（Sync API）

将 `input.png` 替换为客户端本地的输入图片路径，`input_reference=@...` 会上传文件内容，无需将图片放到服务端。不要同时传入 `input_reference` 和 `image_reference`。

服务启动后，在客户端终端执行以下命令。请求完成后，视频保存到当前目录的 `wan22_i2v_output.mp4`，响应头保存到 `wan22_i2v_headers.txt`。

```bash
curl --fail-with-body -sS -X POST http://localhost:8000/v1/videos/sync \
  -H "Accept: video/mp4" \
  -D wan22_i2v_headers.txt \
  -F "prompt=The white dragon warrior stands still, eyes full of determination and strength. The camera slowly moves closer or circles around the warrior, highlighting the powerful presence and heroic spirit of the character." \
  -F "input_reference=@input.png" \
  -F "negative_prompt=色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走" \
  -F "width=1280" \
  -F "height=720" \
  -F "num_frames=121" \
  -F "fps=24" \
  -F "num_inference_steps=4" \
  -F "guidance_scale=1.0" \
  -F "guidance_scale_2=1.0" \
  -F "boundary_ratio=0.875" \
  -F "flow_shift=5.0" \
  -F 'extra_params={"sample_solver":"euler"}' \
  -F "seed=42" \
  -o wan22_i2v_output.mp4
```

对于本文使用的 4-Step 蒸馏权重，通过 `extra_params` 指定 `sample_solver=euler`，并将两个阶段的 `guidance_scale`、`guidance_scale_2` 均设为 `1.0`。不要直接套用普通 I2V 模型的 40 步配置。