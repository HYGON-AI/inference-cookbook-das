# Z-Image-Turbo on vLLM-Omni

## 模型简介

Z-Image-Turbo 支持根据文本提示词生成图像。以下示例使用 vLLM-Omni 在单张 BW1100 上运行离线推理或启动在线服务。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [Tongyi-MAI/Z-Image-Turbo](https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo) | BF16 | [0.29.0](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#z-image-turbo-bf16-vllm-omni-0290-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#z-image-turbo-bf16-vllm-omni-021-bw1100-144g-1x-tp1-mlx) |

## 启动命令

### Z-Image-Turbo BF16 vLLM-Omni 0.29.0 BW1100 144G 1x TP1 mlx

#### 离线推理

```bash
cd vllm-omni/examples/offline_inference/text_to_image

python text_to_image.py \
  --model Tongyi-MAI/Z-Image-Turbo \
  --prompt "a cup of coffee on the table" \
  --seed 42 \
  --guidance-scale 0.0 \
  --num-images-per-prompt 1 \
  --num-inference-steps 9 \
  --height 1024 \
  --width 1024 \
  --output outputs/coffee.png
```

#### 在线服务

```bash
vllm serve Tongyi-MAI/Z-Image-Turbo \
  --omni \
  --port 8190
```

### Z-Image-Turbo BF16 vLLM-Omni 0.21 BW1100 144G 1x TP1 mlx

#### 离线推理

```bash
cd vllm-omni/examples/offline_inference/text_to_image

python text_to_image.py \
  --model Tongyi-MAI/Z-Image-Turbo \
  --prompt "a cup of coffee on the table" \
  --seed 42 \
  --guidance-scale 0.0 \
  --num-images-per-prompt 1 \
  --num-inference-steps 9 \
  --height 1024 \
  --width 1024 \
  --output outputs/coffee.png
```

#### 在线服务

```bash
vllm serve Tongyi-MAI/Z-Image-Turbo \
  --omni \
  --port 8190
```

## API 调用

### IFB

使用 0.29.0 或 0.21 启动在线服务后，运行以下命令，将生成的图像保存为 `smoke.png`。

```bash
curl -s http://127.0.0.1:8190/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Tongyi-MAI/Z-Image-Turbo",
    "prompt": "a cup of coffee on the table",
    "size": "1024x1024",
    "response_format": "b64_json"
  }' | python3 -c "import sys,json,base64; open('smoke.png','wb').write(base64.b64decode(json.load(sys.stdin)['data'][0]['b64_json']))"
```
