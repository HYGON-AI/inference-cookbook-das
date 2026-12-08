# DeepSeek-V3.1 on vLLM

## 模型简介

DeepSeek-V3.1 是深度求索推出的混合推理 MoE 大模型（总参数约 671B，激活约 37B），支持 thinking / non-thinking 切换，并强化工具调用与 Agent 能力。
**DeepSeek-V3.1-Terminus** 是官方于 2025-09 发布的 V3.1 更新版：在保持原有能力的基础上，改善中英混杂与异常字符问题，并进一步优化 Code Agent / Search Agent 表现；开源权重为 FP8（UE8M0）格式。

## 模型列表

| 模型权重                                                                                                 | 量化方式 | vLLM 镜像                  | 推荐硬件 | 硬件显存 | 卡数 | 部署方式 | 启动命令                                                          |
| -------------------------------------------------------------------------------------------------------- | -------- | -------------------------- | -------- | --- | ---- | -------- | ----------------------------------------------------------------- |
| DeepSeek-V3.1-Terminus-fp8（本地 Channel 权重） | FP8 W8A8 | 0.28.1                     | BW1100 | 144G | 8    | IFB      | [**`>_`**](#deepseek-v31-terminus-ifb-bw1100-8x-vllm-0281) |
|  | FP8 W8A8 | 0.28.1 | BW1100 | 96G | 16 | IFB | [**`>_`**](#deepseek-v31-terminus-ifb-bw110096g-16x-vllm-0281) |
| [deepseek-ai/DeepSeek-V3.1-Terminus](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-V3.1-Terminus) | FP8 W8A8 | [0.21](../docker_images.md) | BW1100   | 144G | 8    | IFB      | [**`>_`**](#deepseek-v31-terminus-ifb-bw1100-8x-vllm-021)  |

## 启动命令

vLLM 0.28.1 的以下单节点及双节点命令使用 Channel FP8 权重，示例路径为 `/public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8`，请按实际部署环境替换为容器内可见的模型路径。该权重配置为 `compressed-tensors`，权重采用 `channel` 量化；不要替换成配置为 `fp8`、`weight_block_size: [128, 128]` 的原生权重，否则与 `slimquant_marlin` 参数不匹配。主模型和 MTP 均显式指定 `slimquant_marlin`。

### DeepSeek-V3.1-Terminus IFB BW1100 8x vLLM 0.28.1

```bash
vllm serve /public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"quantization":"slimquant_marlin"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v31 \
  --reasoning-parser deepseek_v3 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-V3.1-Terminus IFB BW1100（96G） 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
vllm serve /public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"quantization":"slimquant_marlin"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v31 \
  --reasoning-parser deepseek_v3 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
vllm serve /public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"quantization":"slimquant_marlin"}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v31 \
  --reasoning-parser deepseek_v3 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-V3.1-Terminus IFB BW1100 8x vLLM 0.21

```bash
vllm serve deepseek-ai/DeepSeek-V3.1-Terminus \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":3,"quantization":"slimquant_marlin"}' \
  --no-enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASHMLA
```

## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="/public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8",
    messages=[
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=2048,
    temperature=0.7,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "/public4/opendas/DL_DATA/llm-models/DeepSeek-V3.1-Terminus-fp8",
    "messages": [
      {"role": "system", "content": "你是一个专业的编程助手。"},
      {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
    ],
    "max_tokens": 2048
  }'
```
