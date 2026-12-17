# DeepSeek-R1 on vLLM

## 模型简介

DeepSeek-R1 是 DeepSeek 推出的推理强化模型，面向复杂推理、数学与代码场景，通过强化学习提升模型的思维链推理能力。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [unsloth/DeepSeek-R1-BF16](https://www.modelscope.cn/models/unsloth/DeepSeek-R1-BF16) | BF16 | 0.28.1 | BW1100 | 144G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-bf16-bf16-vllm-0281-bw1100-144g-16x-tp16ep16-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 32 | TP32EP32 | mlx | [**`>_`**](#deepseek-r1-bf16-bf16-vllm-0281-bw1100-96g-32x-tp32ep32-mlx) |
|  | BF16 | 0.28.1 | BW1000 | 64G | 32 | TP32EP32 | mlx | [**`>_`**](#deepseek-r1-bf16-bf16-vllm-0281-bw1000-64g-32x-tp32ep32-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 32 | TP32EP32 | shca(sf_b075) | [**`>_`**](#deepseek-r1-bf16-bf16-vllm-0281-bw1000-64g-32x-tp32ep32-shcasf_b075) |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | FP16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | FP16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | FP16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | FP16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | FP16 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | FP16 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | FP16 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-021-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                   | FP16 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-021-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                   | FP16 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-021-k100_ai-64g-4x-tp4-mlx) |
|                                                                                                                   | FP16 | [0.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-018-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                   | FP16 | [0.18](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-018-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                   | FP16 | [0.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-qwen-32b-fp16-vllm-018-k100_ai-64g-4x-tp4-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Llama-70B) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Llama-70B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Llama-70B) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Llama-70B) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [deepseek-ai/DeepSeek-R1-Distill-Llama-70B](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-R1-Distill-Llama-70B) | FP16 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-fp16-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-fp16-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-021-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                     | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-021-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                     | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|                                                                                                                     | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-018-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                     | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-018-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                     | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-bf16-vllm-018-k100_ai-64g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-021-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                                             | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-021-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                                             | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|                                                                                                                                             | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-018-bw1100-144g-2x-tp2-mlx) |
|                                                                                                                                             | INT8 W8A8 | [0.18](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-018-bw1000-64g-4x-tp4-mlx) |
|                                                                                                                                             | INT8 W8A8 | [0.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-distill-llama-70b-quantizedw8a8-int8-w8a8-vllm-018-k100_ai-64g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-8x-tp8ep8-mlx) |
| [hygon/DeepSeek-R1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-16x-tp16ep16-mlx) |
| [hygon/DeepSeek-R1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| [hygon/DeepSeek-R1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| [hygon/DeepSeek-R1-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|                                                                                                              | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-16x-tp16-mlx) |
|                                                                                                              | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|                                                                                                              | INT8 W8A8 | [0.18](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-16x-tp16-mlx) |
|                                                                                                              | INT8 W8A8 | [0.15](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
|                                                                                                              | INT8 W8A8 | [0.15](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-channel-int8-w8a8-int8-w8a8-vllm-015-bw1000-64g-16x-tp16-mlx) |
| [hygon/DeepSeek-R1-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-Channel-FP8-w8a8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-0330-bw1100-96g-16x-tp16-mlx) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-16x-tp16-mlx) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|                                                                                                             | FP8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|                                                                                                             | FP8 W8A8 | [0.15](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-channel-fp8-w8a8-fp8-w8a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-W4A8-V2_6](https://www.modelscope.cn/models/hygon/DeepSeek-R1-W4A8-V2_6) | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-W4A8-V2_6](https://www.modelscope.cn/models/hygon/DeepSeek-R1-W4A8-V2_6) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-W4A8-V2_6](https://www.modelscope.cn/models/hygon/DeepSeek-R1-W4A8-V2_6) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0330-bw1000-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
| [hygon/DeepSeek-R1-W4A8-V2_6](https://www.modelscope.cn/models/hygon/DeepSeek-R1-W4A8-V2_6) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0330-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [hygon/DeepSeek-R1-W4A8-V2_6](https://www.modelscope.cn/models/hygon/DeepSeek-R1-W4A8-V2_6) | INT4 W4A8 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|                                                                                              | INT4 W4A8 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-021-bw1000-64g-8x-tp8-mlx) |
|                                                                                              | INT4 W4A8 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|                                                                                              | INT4 W4A8 | 0.18 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-018-bw1100-144g-8x-tp8-mlx) |
|                                                                                              | INT4 W4A8 | 0.18 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-v2_6-int4-w4a8-vllm-018-bw1000-64g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-16x-tp16-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-16x-tp16-mlx) |
| [hygon/DeepSeek-R1-0528-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-pp2tp8-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-pp2tp8-mlx) |
| [hygon/DeepSeek-R1-0528-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-16x-pp2tp8-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-pp2tp8-shcasf_b075) |
| [hygon/DeepSeek-R1-0528-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-16x-tp16-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16 | mlx | [**`>_`**](#deepseek-r1-0528-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-16x-tp16-mlx) |
| [hygon/DeepSeek-R1-0528-W4A8-V2](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-W4A8-V2) | INT4 W4A8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-W4A8-V2](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-W4A8-V2) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-W4A8-V2](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-W4A8-V2) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0330-bw1000-64g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-W4A8-V2](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-W4A8-V2) | INT4 W4A8 | 0.33.0 | BW1000 | 64G | 8 | TP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0330-bw1000-64g-8x-tp8-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8 | shca(sf_b075) | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8-shcasf_b075) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0281-bw100-64g-8x-tp8-mlx) |
| [hygon/DeepSeek-R1-0528-W4A8-V2](https://www.modelscope.cn/models/hygon/DeepSeek-R1-0528-W4A8-V2) | INT4 W4A8 | 0.33.0 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0330-k100_ai-64g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-0281-k100_ai-64g-8x-tp8-mlx) |
|  | INT4 W4A8 | 0.21 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
|                                      | INT4 W4A8 | 0.21 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-021-bw1000-64g-8x-tp8-mlx) |
|                                      | INT4 W4A8 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-018-bw1100-144g-4x-tp4-mlx) |
|                                      | INT4 W4A8 | [0.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-0528-w4a8-v2-int4-w4a8-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | W4A8 | [0.15] | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-w4a8-vllm-015-bw1100-144g-8x-tp8-mlx) |
|  | W4A8 | [0.15] | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#deepseek-r1-w4a8-w4a8-vllm-015-bw1000-64g-8x-tp8-mlx) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/DeepSeek-R1-Channel-FP8-w8a8`。

## 启动命令

### DeepSeek-R1-BF16 BF16 vLLM 0.28.1 BW1100 144G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡。两个节点均需能够访问完整模型权重，并保持相同的软件环境。`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`；先在各节点设置这两个环境变量，再执行对应命令。rank 0 提供 API，其他节点使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-BF16 BF16 vLLM 0.28.1 BW1100 96G 32x TP32EP32 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-R1-BF16 BF16 vLLM 0.28.1 BW1000 64G 32x TP32EP32 mlx

总计 32 卡，4 个节点，每个节点 8 卡。四个节点均需能够访问完整模型权重，并保持相同的软件环境。`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`；先在各节点设置这两个环境变量，再执行对应命令。API 请求发往 rank 0 节点。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-BF16 BF16 vLLM 0.28.1 BW1000 64G 32x TP32EP32 shca(sf_b075)

总计 32 卡，4 个节点，每个节点 8 卡。四个节点均需能够访问完整模型权重，并保持相同的软件环境。`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`；先在各节点设置这两个环境变量，再执行对应命令。API 请求发往 rank 0 节点。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 2

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 2 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 3

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve unsloth/DeepSeek-R1-BF16 \
  --trust-remote-code \
  --tensor-parallel-size 32 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 4 \
  --node-rank 3 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --dtype bfloat16 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --max-num-seqs 1024
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.18 BW1100 144G 2x TP2 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.18 BW1000 64G 4x TP4 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --kv-cache-dtype fp8_e5m2 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Qwen-32B FP16 vLLM 0.18 K100_AI 64G 4x TP4 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B FP16 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B FP16 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --dtype float16 \
  --tensor-parallel-size 8 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --max-num-seqs 1024
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.18 BW1100 144G 2x TP2 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.18 BW1000 64G 4x TP4 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --kv-cache-dtype fp8_e5m2 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B BF16 vLLM 0.18 K100_AI 64G 8x TP8 mlx

```bash
vllm serve deepseek-ai/DeepSeek-R1-Distill-Llama-70B \
  --dtype float16 \
  --tensor-parallel-size 8 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --dtype float16 \
  --tensor-parallel-size 8 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --max-num-seqs 1024
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 2x TP2 mlx

```bash
vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --kv-cache-dtype fp8_e4m3 \
  --tensor-parallel-size 2 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 4x TP4 mlx

```bash
vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --kv-cache-dtype fp8_e5m2 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 INT8 W8A8 vLLM 0.18 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-Distill-Llama-70B-quantized.w8a8 \
  --dtype float16 \
  --tensor-parallel-size 8 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-seqs 1024 \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}' \
  --no-enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASHMLA
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 16x TP16 mlx

#### Master node

```bash
vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 16 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.90 \
  --no-enable-prefix-caching \
  --max-model-len 65536 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 16384 \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3,"quantization": "slimquant_marlin"}' \
  --attention-backend FLASHMLA \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr <master_node_ip> \
  --reasoning-parser deepseek_r1 \
  --tool-call-parser deepseek_v3 \
  --no-async-scheduling
```

#### Worker node

```bash
vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 16 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.90 \
  --no-enable-prefix-caching \
  --max-model-len 65536 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 16384 \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3,"quantization": "slimquant_marlin"}' \
  --attention-backend FLASHMLA \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr <master_node_ip> \
  --reasoning-parser deepseek_r1 \
  --tool-call-parser deepseek_v3 \
  --no-async-scheduling \
  --headless
```
### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export VLLM_USE_OPT_CAT=1
export VLLM_HCU_USE_CAT_MLA=1
export VLLM_HCU_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_HCU_USE_FLASHMLA=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.90 \
  --no-enable-prefix-caching \
  --max-model-len 65536 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 16384 \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3,"quantization": "slimquant_marlin"}' \
  --kv-cache-dtype fp8_e4m3
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 16x TP16 mlx

#### 主节点

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export VLLM_USE_OPT_CAT=1
export VLLM_HCU_USE_CAT_MLA=1
export VLLM_HCU_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_HCU_USE_FLASHMLA=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 16 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.90 \
  --no-enable-prefix-caching \
  --max-model-len 65536 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 16384 \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3,"quantization": "slimquant_marlin"}' \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr 12.5.6.42 \
  --master-port 30000
```

#### 从节点

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export VLLM_USE_OPT_CAT=1
export VLLM_HCU_USE_CAT_MLA=1
export VLLM_HCU_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_HCU_USE_FLASHMLA=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 16 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.90 \
  --no-enable-prefix-caching \
  --max-model-len 65536 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 16384 \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 3,"quantization": "slimquant_marlin"}' \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr 12.5.6.42 \
  --headless \
  --master-port 30000
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=1
export VLLM_SPEC_DECODE_EAGER=0
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=1
export VLLM_USE_FLASH_ATTN_FP8=0
export VLLM_USE_CAT_MLA=1
export VLLM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 35000 \
  --disable-log-requests \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --no-enable-prefix-caching \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}' \
  --kv-cache-dtype fp8_e4m3
```

### DeepSeek-R1-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.15 BW1000 64G 16x TP16 mlx
ray方式启动，示例如下：

ray start --head --node-ip-address=xx.xx.xx.xx  --port=6570 --num-gpus=8 --num-cpus=16

ray start --address='xx.xx.xx.xx:6570' --num-gpus=8 --num-cpus=16

```bash
export VLLM_HOST_IP=12.12.12.41
export NCCL_SOCKET_IFNAME=ens47f0np0
export GLOO_SOCKET_IFNAME=ens47f0np0
export NCCL_IB_HCA=mlx5_0:1,mlx5_1:1,mlx5_2:1,mlx5_3:1,mlx5_4:1,mlx5_5:1,mlx6_1:1,mlx5_8:1,mlx5_9:1
export NCCL_NET_GDR_READ=1
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=1
export VLLM_SPEC_DECODE_EAGER=0
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=1
export VLLM_USE_FLASH_ATTN_FP8=0
export VLLM_USE_CAT_MLA=1
export VLLM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1

vllm serve hygon/DeepSeek-R1-Channel-INT8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 16 \
  --dtype bfloat16 \
  --max-model-len 35000 \
  --disable-log-requests \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --no-enable-prefix-caching \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}'
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
    --headless
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
    --headless
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}' \
  --no-enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASHMLA
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export VLLM_USE_OPT_CAT=0
export VLLM_HCU_USE_CAT_MLA=0
export VLLM_HCU_USE_FLASHMLA=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}' \
  --no-enable-prefix-caching \
  --kv-cache-dtype fp8_e4m3
```

### DeepSeek-R1-Channel-FP8-w8a8 FP8 W8A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export NCCL_MAX_NCHANNELS=16
export NCCL_MIN_NCHANNELS=16
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=1
export VLLM_SPEC_DECODE_EAGER=0
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export USE_FUSED_RMS_QUANT=0
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_LIGHTOP_RMS_ROPE_CONCAT=1
export VLLM_USE_FLASH_ATTN_FP8=1
export VLLM_USE_CAT_MLA=1
export VLLM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1

vllm serve hygon/DeepSeek-R1-Channel-FP8-w8a8 \
  --trust-remote-code \
  -q slimquant_marlin \
  -tp 8 \
  --dtype bfloat16 \
  --max-model-len 35000 \
  --disable-log-requests \
  --gpu-memory-utilization 0.90 \
  --max-num-batched-tokens 16384 \
  --no-enable-prefix-caching \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}' \
  --speculative_config '{"method": "deepseek_mtp", "num_speculative_tokens": 2,"quantization": "slimquant_marlin"}' \
  --kv-cache-dtype fp8_e4m3
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --quantization slimquant_w4a8 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --quantization slimquant_w4a8 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.33.0 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3,"use_local_argmax_reduction":false}' \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --no-async-scheduling \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}' \
  --attention-backend FLASHMLA \
  --moe-backend aiter
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}' \
  --attention-backend FLASHMLA \
  --moe-backend aiter
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}' \
  --attention-backend FLASHMLA \
  --moe-backend aiter
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --dtype bfloat16 \
  --kv-cache-dtype fp8 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}'
```

### DeepSeek-R1-W4A8-V2_6 INT4 W4A8 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-W4A8-V2_6 \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}'
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 8x TP8 mlx

```bash

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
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
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x PP2TP8 mlx

总计 16 卡，2 个节点，每个节点 8 卡，采用 PP2×TP8（流水线并行 2、张量并行 8）。在各节点分别设置 `MASTER_ADDR` 和 `MASTER_PORT` 后执行对应命令；`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`。rank 0 提供 API，rank 1 使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x PP2TP8 mlx

总计 16 卡，2 个节点，每个节点 8 卡，采用 PP2×TP8（流水线并行 2、张量并行 8）。在各节点分别设置 `MASTER_ADDR` 和 `MASTER_PORT` 后执行对应命令；`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`。rank 0 提供 API，rank 1 使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 16x PP2TP8 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡，采用 PP2×TP8（流水线并行 2、张量并行 8）。在各节点分别设置 `MASTER_ADDR` 和 `MASTER_PORT` 后执行对应命令；`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`。rank 0 提供 API，rank 1 使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 16x PP2TP8 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡，采用 PP2×TP8（流水线并行 2、张量并行 8）。在各节点分别设置 `MASTER_ADDR` 和 `MASTER_PORT` 后执行对应命令；`MASTER_ADDR` 为 rank 0 节点可被其他节点访问的地址，各节点使用相同的 `MASTER_PORT`。rank 0 提供 API，rank 1 使用 `--headless`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export NCCL_GRAPH_MIXING_SUPPORT=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --headless \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --block-size 64 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v3 \
  --reasoning-parser deepseek_r1 \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 131072 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.33.0 BW1000 64G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.33.0 BW1000 64G 8x TP8 shca(sf_b075)

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.28.1 BW1000 64G 8x TP8 shca(sf_b075)

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.28.1 BW100 64G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASHMLA \
  --moe-backend aiter \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.33.0 K100_AI 64G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.28.1 K100_AI 64G 8x TP8 mlx

```bash
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend TRITON_MLA \
  --moe-backend triton \
  --enable-prefix-caching \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  --kv-cache-dtype fp8_e4m3 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}' \
  --attention-backend FLASHMLA \
  --moe-backend aiter
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}' \
  --attention-backend FLASHMLA \
  --moe-backend aiter
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.18 BW1100 144G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  --kv-cache-dtype fp8 \
  --max-model-len 65536 \
  --max-num-batched-tokens 8192 \
  -tp 4 \
  --gpu-memory-utilization 0.92 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}'
```

### DeepSeek-R1-0528-W4A8-V2 INT4 W4A8 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_FLASHMLA=1
export LMSLIM_USE_GLOBAL_MOE_CACHE=1
export VLLM_HCU_USE_CAT_MLA=0

export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 16384 \
  --max-num-batched-tokens 8192 \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 256 \
  --speculative_config '{"method":"deepseek_mtp","num_speculative_tokens":2}'
```

### DeepSeek-R1-W4A8 W4A8 vLLM 0.15 BW1100 144G 8x TP8 mlx

```bash
rm -rf ~/.cache
rm -rf ~/.triton
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=1
export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=8192
export VLLM_CUSTOM_CACHE=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_FLASH_MLA=1
export VLLM_USE_CAT_MLA=1

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  -q slimquant_w4a8_marlin \
  -tp 8 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.90 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 8192 \
  --block-size 64 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --kv-cache-dtype fp8 \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 3, "quantization": "slimquant_w4a8_marlin"}'
```

### DeepSeek-R1-W4A8 W4A8 vLLM 0.15 BW1000 64G 8x TP8 mlx

```bash
rm -rf ~/.cache
rm -rf ~/.triton
export ALLREDUCE_STREAM_WITH_COMPUTE=1
export Allgather_Base_STREAM_WITH_COMPUTE=1
export SENDRECV_STREAM_WITH_COMPUTE=1
export HIP_KERNEL_EVENT_SYSTENFENCE=1
export VLLM_RPC_TIMEOUT=1800000
export VLLM_REJECT_SAMPLE_OPT=0
export VLLM_USE_PIECEWISE=1
export USE_FUSED_RMS_QUANT=1
export USE_FUSED_SILU_MUL_QUANT=1
export VLLM_USE_LIGHTOP_MOE_SUM_MUL_ADD=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=8192
export VLLM_CUSTOM_CACHE=1
export VLLM_USE_OPT_CAT=1
export VLLM_USE_FUSED_FILL_RMS_CAT=1
export VLLM_USE_FLASH_MLA=1

vllm serve hygon/DeepSeek-R1-0528-W4A8-V2 \
  --trust-remote-code \
  --dtype bfloat16 \
  -q slimquant_w4a8_marlin \
  -tp 8 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.90 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 8192 \
  --block-size 64 \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --kv-cache-dtype fp8_e5m2 \
  --speculative_config '{"method": "mtp", "num_speculative_tokens": 3, "quantization": "slimquant_w4a8_marlin"}'
```

## API 调用

### DeepSeek-R1-BF16 IFB

在 rank 0 节点执行以下示例；从其他机器访问时，将 `localhost` 替换为 rank 0 节点地址。

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="unsloth/DeepSeek-R1-BF16",
    messages=[
        {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"},
    ],
    max_tokens=8192,
    temperature=0.6,
    top_p=0.95,
)
message = response.choices[0].message
print(getattr(message, "reasoning", None) or getattr(message, "reasoning_content", None) or "")
print(message.content or "")
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "unsloth/DeepSeek-R1-BF16",
    "messages": [
      {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
    ],
    "max_tokens": 8192,
    "temperature": 0.6,
    "top_p": 0.95
  }'
```

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/DeepSeek-R1-0528-W4A8-V2",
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
curl http://0.0.0.0:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "hygon/DeepSeek-R1-0528-W4A8-V2",
  "messages": [
    {"role": "user", "content": "你好，请用Python写一个贪吃蛇的游戏脚本"}
  ],
  "max_tokens": 1500,
  "temperature": 0.0
  }'
```
