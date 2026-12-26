# Qwen3-Omni on vLLM-Omni

## 模型简介

Qwen3-Omni-30B-A3B-Instruct 是通义千问的全模态 MoE 模型，总参数量为 30B，每次推理激活约 3B 参数。本文使用 `thinker-only` 流水线处理音频和文本请求，只返回文本，不启动语音生成阶段。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Instruct) | BF16 | [0.29.0](../docker_images.md) | BW1000 | 64G | 2 | IFB TP2 | mlx | [**`>_`**](#bw1000-2x-tp2-mlx) |
| [Qwen/Qwen3-Omni-30B-A3B-Instruct](https://modelscope.cn/models/Qwen/Qwen3-Omni-30B-A3B-Instruct) | BF16 | [0.29.0](../docker_images.md) | BW1100 | 144G | 1 | IFB TP1 | mlx | [**`>_`**](#bw1100-1x-tp1-mlx) |

## 部署准备

在 HCU 版 vLLM-Omni [0.29.0](../docker_images.md) 环境中，选择下方一种配置，在同一目录创建 YAML 并启动服务。请先确认所选设备空闲。若使用本地权重，请把启动命令和请求中的模型名同步替换为本地路径。

如需指定物理卡，在启动服务前设置 `HIP_VISIBLE_DEVICES`。例如，使用物理卡 2、3 时执行 `export HIP_VISIBLE_DEVICES=2,3`，双卡 YAML 中仍使用逻辑编号 `devices: "0,1"` 和 `tensor_parallel_size: 2`。如果运行环境已经分配可见设备，无需重复设置。

## 启动命令

### BW1000 2x TP2 mlx

#### 配置文件准备

```bash
cat > ./qwen3_omni_moe_thinking_tp2.yaml <<'YAML'
pipeline: qwen3_omni_moe_thinker_only
distributed_executor_backend: mp
enable_prefix_caching: false
trust_remote_code: true

stages:
  - stage_id: 0
    devices: "0,1"
    tensor_parallel_size: 2
    max_num_seqs: 128
    gpu_memory_utilization: 0.9
    enforce_eager: false
    async_scheduling: false
    moe_backend: aiter
    attention_backend: FLASH_ATTN_CLASSIC
    default_sampling_params:
      temperature: 0.4
      top_p: 0.9
      top_k: 1
      max_tokens: 2048
      seed: 42
      detokenize: true
      repetition_penalty: 1.05
YAML
```

#### 启动服务

```bash
export VLLM_HCU_USE_CUSTOM_OPS=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_FLASH_ATTN_UNIFIED=1
export VLLM_HCU_USE_AITER_MOE_CONFIG=1
export VLLM_HCU_USE_AITER_SAMPLER=1

vllm serve Qwen/Qwen3-Omni-30B-A3B-Instruct \
  --omni \
  --host 0.0.0.0 \
  --deploy-config ./qwen3_omni_moe_thinking_tp2.yaml
```

### BW1100 1x TP1 mlx

#### 配置文件准备

```bash
cat > ./qwen3_omni_moe_thinking_tp1.yaml <<'YAML'
pipeline: qwen3_omni_moe_thinker_only
distributed_executor_backend: mp
enable_prefix_caching: false
trust_remote_code: true

stages:
  - stage_id: 0
    devices: "0"
    tensor_parallel_size: 1
    max_num_seqs: 128
    gpu_memory_utilization: 0.9
    enforce_eager: false
    async_scheduling: false
    moe_backend: aiter
    attention_backend: FLASH_ATTN_CLASSIC
    default_sampling_params:
      temperature: 0.4
      top_p: 0.9
      top_k: 1
      max_tokens: 2048
      seed: 42
      detokenize: true
      repetition_penalty: 1.05
YAML
```

#### 启动服务

```bash
export VLLM_HCU_USE_CUSTOM_OPS=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_FLASH_ATTN_UNIFIED=1
export VLLM_HCU_USE_AITER_MOE_CONFIG=1
export VLLM_HCU_USE_AITER_SAMPLER=1

vllm serve Qwen/Qwen3-Omni-30B-A3B-Instruct \
  --omni \
  --host 0.0.0.0 \
  --deploy-config ./qwen3_omni_moe_thinking_tp1.yaml
```

## 服务检查

服务启动后，在另一个终端检查健康状态和模型名称。

```bash
curl --fail http://127.0.0.1:8000/health
curl --fail http://127.0.0.1:8000/v1/models
```

## API 调用

### 纯文本

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")
response = client.chat.completions.create(
    model="Qwen/Qwen3-Omni-30B-A3B-Instruct",
    messages=[{"role": "user", "content": "你好，请用一句话介绍你自己。"}],
    max_tokens=128,
)
print(response.choices[0].message.content)
```

也可以直接使用 `curl`：

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3-Omni-30B-A3B-Instruct",
    "messages": [{"role": "user", "content": "你好，请用一句话介绍你自己。"}],
    "max_tokens": 128
  }'
```

### 音频理解

在客户端安装 `openai` Python 包，并将待识别的 WAV 文件保存为当前目录下的 `audio.wav`。示例将音频编码为 Base64，无需服务端访问本地文件。

```python
import base64
from openai import OpenAI

with open("audio.wav", "rb") as f:
    audio_b64 = base64.b64encode(f.read()).decode()

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3-Omni-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "请描述这段音频中的内容。"},
                {
                    "type": "audio_url",
                    "audio_url": {"url": f"data:audio/wav;base64,{audio_b64}"},
                },
            ],
        }
    ],
    max_tokens=2048,
)

print(response.choices[0].message.content)
```

## 关键配置说明

| 配置 | 作用 |
| --- | --- |
| `VLLM_HCU_USE_CUSTOM_OPS=1` | 启用 HCU 定制算子，替换通用实现。 |
| `VLLM_ROCM_USE_AITER=1` | 启用 AITER 算子库，加速注意力等计算。 |
| `VLLM_ROCM_USE_AITER_MOE=1` | 对 MoE 层启用 AITER 实现，Qwen3-Omni-30B-A3B 的专家计算量较大，该开关影响明显。 |
| `VLLM_HCU_USE_FLASH_ATTN=1` | 使用 FlashAttention 后端。 |
| `VLLM_HCU_USE_FLASH_ATTN_UNIFIED=1` | 使用统一 FlashAttention 路径。 |
| `VLLM_HCU_USE_AITER_MOE_CONFIG=1` | 启用 AITER MoE 的调优配置。 |
| `VLLM_HCU_USE_AITER_SAMPLER=1` | 启用 AITER sampler 路径；是否实际调用随机采样内核取决于请求采样参数及回退条件。 |
| `devices` / `tensor_parallel_size` | BW1000 使用 `"0,1"` 与 `2`；BW1100 使用 `"0"` 与 `1`，两者必须一致。 |
| `moe_backend: aiter` | MoE 层使用 AITER 后端，与 `VLLM_ROCM_USE_AITER_MOE` 配套。 |
| `attention_backend: FLASH_ATTN_CLASSIC` | 指定注意力后端为 FlashAttention classic。 |
| `gpu_memory_utilization: 0.9` | KV cache 与权重可使用的显存比例。 |
| `default_sampling_params` | 部署时设置的默认采样参数。客户端可以在请求中覆盖这些值。 |
