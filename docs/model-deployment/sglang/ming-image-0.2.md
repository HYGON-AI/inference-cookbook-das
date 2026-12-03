# Ming-Image-0.2-Design on SGLang Diffusion

BW1000 64 GiB 单卡使用 BF16 和 CUDA 平台语义，支持文生图和单图编辑。DiT、文本与视觉编码器、VAE 均常驻 GPU。以下请求使用 1024×1024、12 步、CFG=1。

## 模型列表

| 模型权重 | 精度 | SGLang 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| [inclusionAI/Ming-Image-0.2-Design](https://www.modelscope.cn/models/inclusionAI/Ming-Image-0.2-Design) | BF16 | 0.5.22 | BW1000 | 1 | Online | [**`>_`**](#ming-image-02-online-bw1000-1x-sglang-0522) |

## 环境

拉取 HCU SGLang 0.5.22 的最新镜像。

## 启动服务

### Ming-Image 0.2 Online BW1000 1x SGLang 0.5.22

将 `HIP_VISIBLE_DEVICES` 设为一张空闲卡，并确认默认端口 30000 可用。
`SGLANG_DIFFUSION_PLATFORM_OVERRIDE=cuda` 让 diffusion 走 CUDA 语义。
`OMP_NUM_THREADS` 和 `MKL_NUM_THREADS` 限制 CPU 算子的线程数。此配置由框架自动选择 attention，
已验证的路径会为 DiT 和文本编码器选择 `fa`。

```bash
export HIP_VISIBLE_DEVICES=0
export HCU_ADAPTER_HOST=sglang
export SGLANG_PLUGINS=hcu
export SGLANG_DIFFUSION_PLATFORM_OVERRIDE=cuda
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1

sglang serve \
  --model-type diffusion \
  --model-path /models/Ming-Image-0.2-Design \
  --served-model-name inclusionAI/Ming-Image-0.2-Design \
  --num-gpus 1 \
  --performance-mode speed \
  --warmup-mode off \
  --enable-torch-compile false \
  --enable-breakable-cuda-graph false \
  --host 0.0.0.0
```

```bash
curl -fsS http://127.0.0.1:30000/health
```

首次请求可能包含 HIP JIT 编译。做稳态计时时，先用相同分辨率和输入类型预热一次。

如需启用 `torch.compile`，在启动前设置 `SGLANG_TORCH_COMPILE_MODE=default`，
将启动命令中的 `--enable-torch-compile false` 改为 `--enable-torch-compile true`。
首次请求或输入形状变化时可能触发编译并增加延迟。

## 文生图

```bash
curl -fsS http://127.0.0.1:30000/v1/images/generations \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "inclusionAI/Ming-Image-0.2-Design",
    "prompt": "一只橘猫坐在窗边，午后阳光，写实摄影，细节清晰。",
    "size": "1024x1024",
    "n": 1,
    "num_inference_steps": 12,
    "guidance_scale": 1.0,
    "seed": 42,
    "output_format": "png",
    "response_format": "b64_json"
  }' \
  | python -S -c 'import base64, json, sys; sys.stdout.buffer.write(base64.b64decode(json.load(sys.stdin)["data"][0]["b64_json"]))' \
  > ming-cat.png
```

## 单图编辑

上传上一条请求生成的 `ming-cat.png`，结果保存为 `ming-cat-and-dog.png`。

```bash
curl -fsS http://127.0.0.1:30000/v1/images/edits \
  -F 'model=inclusionAI/Ming-Image-0.2-Design' \
  -F 'image=@ming-cat.png;type=image/png' \
  -F 'prompt=给这个橘猫加一个牧羊犬伙伴' \
  -F 'size=1024x1024' \
  -F 'num_inference_steps=12' \
  -F 'guidance_scale=1.0' \
  -F 'seed=42' \
  -F 'output_format=png' \
  -F 'response_format=b64_json' \
  | python -S -c 'import base64, json, sys; sys.stdout.buffer.write(base64.b64decode(json.load(sys.stdin)["data"][0]["b64_json"]))' \
  > ming-cat-and-dog.png
```

## 单卡文生图性能

BW1000（64 GiB）单卡，BF16、batch size 1、1024×1024、12 步、CFG=1、seed=42，
关闭 Breakable CUDA Graph 和 conditioning cache。HTTP 端到端耗时从发起请求计到完整响应接收，
计时在客户端解码 PNG 之前结束。每条提示词预热后串行测量，五条提示词等权平均。
Compile 组的第 1 条取复测后三次复用编译结果的均值，第 2–5 条取原轮稳态结果。

| 指标 | Eager | `torch.compile`（`default`） |
| --- | ---: | ---: |
| 平均 HTTP 端到端耗时 | 4.155 s/张 | 3.922 s/张 |
| 平均 DiT 去噪耗时 | 3.035 s/张 | 2.568 s/张 |
| 计时请求期间的单卡峰值显存 | 53.12 GiB | 51.76 GiB |

### 测试提示词

1. 一只橘猫坐在窗边，午后阳光，写实摄影，细节清晰。
2. 雪山脚下的湖泊，松树林，清晨薄雾，电影级风景摄影。
3. 一张简约咖啡店海报，标题文字为“早安咖啡”，奶油色背景，一杯拿铁，精美平面设计。
4. A red sports car on a coastal road at sunset, realistic automotive photography, detailed reflections.
5. An isometric illustration of a small floating island with a wooden cottage, green trees and a waterfall.
