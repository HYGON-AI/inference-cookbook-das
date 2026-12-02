# Qwen-Image 2.1 on vLLM-Omni

## 模型简介

Qwen-Image 2.1 支持文生图和参考图编辑。本指南使用基础版权重，演示在 BW1000 和 BW1100 上部署 BF16 文生图服务。

## 模型列表

| 模型权重 | 精度 | 硬件 | 卡数 | 并行方式 |
| --- | --- | --- | ---: | --- |
| [Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1) | BF16 | BW1000 / BW1100 | 1 | TP1 |

## 部署环境

以下部署使用支持 HCU 的 vLLM-Omni v0.33 环境，源码目录为 `/vllm-omni`。请提前准备模型权重，并将命令中的 `/path/to/Qwen-Image-2.1` 替换为实际路径。

## 启动命令

### 离线推理

```bash
cd /vllm-omni

HIP_VISIBLE_DEVICES=0 python examples/offline_inference/text_to_image/text_to_image.py \
  --model /path/to/Qwen-Image-2.1 \
  --prompt "A ceramic teapot on a wooden table" \
  --width 1024 --height 1024 \
  --num-inference-steps 40 --cfg-scale 1.0 --seed 42 \
  --enforce-eager --output qwen-image-2.1.png
```

### 在线推理

```bash
cd /vllm-omni

HIP_VISIBLE_DEVICES=0 vllm serve /path/to/Qwen-Image-2.1 --omni \
  --host 127.0.0.1 --port 8091 \
  --dtype bfloat16 --num-gpus 1 --tensor-parallel-size 1 \
  --max-num-seqs 1 --diffusion-attention-backend FLASH_ATTN \
  --step-execution --enforce-eager 
```

服务就绪后，在另一个终端执行以下命令：

```bash
curl --fail --silent --show-error http://127.0.0.1:8091/v1/images/generations \
  -H 'Content-Type: application/json' \
  -d '{
    "prompt": "A ceramic teapot on a wooden table",
    "size": "1024x1024",
    "num_inference_steps": 40,
    "true_cfg_scale": 1.0,
    "seed": 42,
    "response_format": "b64_json"
  }' -o response.json

python - <<'PY'
import base64
import json
from pathlib import Path

response = json.loads(Path("response.json").read_text())
Path("qwen-image-2.1.png").write_bytes(
    base64.b64decode(response["data"][0]["b64_json"], validate=True)
)
PY
```

## 性能参考

以下为 HCU 本地 BF16 eager 文生图实测，均为单卡 TP1、batch size 1、1024×1024、40 步。

### 提示词
1. 一只橘猫坐在窗边，午后阳光，写实摄影，细节清晰。
2. 雪山脚下的湖泊，松树林，清晨薄雾，电影级风景摄影。
3. 一张简约咖啡店海报，标题文字为“早安咖啡”，奶油色背景，一杯拿铁，精美平面设计。
4. A red sports car on a coastal road at sunset, realistic automotive photography, detailed reflections.
5. An isometric illustration of a small floating island with a wooden cottage, green trees and a waterfall.

| 卡型 | 卡数 | TP | step | width | height | type | bs | time (s) | img/s |
| --- | ---: | ---: | ---: | ---: | ---: | --- |  ---:| ---: | ---: |
| BW1100 | 1 | 1 | 40 | 1024 | 1024 | BF16 |  1 | 10.965 | 0.091 |
| BW1000 | 1 | 1 | 40 | 1024 | 1024 | BF16 | 1 | 13.441 | 0.074 |
