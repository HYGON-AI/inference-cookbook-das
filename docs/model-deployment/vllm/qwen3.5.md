# Qwen3.5 on vLLM

## 模型简介

Qwen3.5 是 Qwen3 系列的增强版本，在推理能力、代码生成、多语言理解等方面进一步提升。

## 模型列表

| 模型 | 量化方式 | 框架版本 | DCU型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen3.5-0.8B](https://www.modelscope.cn/models/Qwen/Qwen3.5-0.8B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen35-08b-bw1100-96g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-08b-bw1000-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-08b-bw100-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-08b-k100_ai-64g-tp1-mlx-1x-vllm-0281) |
| [Qwen/Qwen3.5-4B](https://www.modelscope.cn/models/Qwen/Qwen3.5-4B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1100-96g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1000-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw100-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-k100_ai-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1000-64g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-k100_ai-64g-tp1-mlx-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1000-64g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-k100_ai-64g-tp1-mlx-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-bw1000-64g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-4b-k100_ai-64g-tp1-mlx-1x-vllm-018-hotfix) |
| [Qwen/Qwen3.5-9B](https://www.modelscope.cn/models/Qwen/Qwen3.5-9B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1100-96g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1000-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw100-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-k100_ai-64g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1000-64g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-k100_ai-64g-tp1-mlx-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1000-64g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-k100_ai-64g-tp1-mlx-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-bw1000-64g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-9b-k100_ai-64g-tp1-mlx-1x-vllm-018-hotfix) |
| [Qwen/Qwen3.5-27B](https://www.modelscope.cn/models/Qwen/Qwen3.5-27B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen35-27b-bw1100-96g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-bw1000-64g-tp2-mlx-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-bw100-64g-tp2-mlx-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-k100_ai-64g-tp2-mlx-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-27b-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-bw1000-64g-tp2-mlx-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-k100_ai-64g-tp2-mlx-2x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-27b-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-bw1000-64g-tp2-mlx-2x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-k100_ai-64g-tp2-mlx-2x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-27b-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-bw1000-64g-tp2-mlx-2x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-k100_ai-64g-tp2-mlx-2x-vllm-018-hotfix) |
| [hygon/Qwen3.5-27B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.5-27B-Channel-FP8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen35-27b-channel-fp8-bw1100-96g-tp2-mlx-2x-vllm-0281) |
| [Qwen/Qwen3.5-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3.5-35B-A3B) | BF16 | 0.28.1 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1100-144g-tp1-mlx-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1100-96g-tp2-mlx-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1000-64g-tp2ep2-mlx-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw100-64g-tp2ep2-mlx-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen35-35b-a3b-k100_ai-64g-tp2ep2-mlx-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1000-64g-tp2-mlx-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-k100_ai-64g-tp2-mlx-2x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1000-64g-tp2-mlx-2x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-k100_ai-64g-tp2-mlx-2x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-bw1000-64g-tp2-mlx-2x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-k100_ai-64g-tp2-mlx-2x-vllm-018-hotfix) |
| [hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1100-96g-tp1-mlx-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1000-64g-tp1-mlx-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw100-64g-tp1-mlx-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-k100_ai-64g-tp1-mlx-1x-vllm-0281) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1000-64g-tp1-mlx-1x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-k100_ai-64g-tp1-mlx-1x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1000-64g-tp1-mlx-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-k100_ai-64g-tp1-mlx-1x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-bw1000-64g-tp1-mlx-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-int8-w8a8-k100_ai-64g-tp1-mlx-1x-vllm-018-hotfix) |
| [hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-0281) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-bw1100-96g-tp2-mlx-2x-vllm-0281) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-021) |
|  | FP8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-018) |
|  | FP8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen35-35b-a3b-channel-fp8-w8a8-bw1100-144g-tp1-mlx-1x-vllm-018-hotfix) |
| [Qwen/Qwen3.5-122B-A10B](https://www.modelscope.cn/models/Qwen/Qwen3.5-122B-A10B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4EP4 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1100-96g-tp4ep4-mlx-4x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1000-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-122b-a10b-bw100-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-122b-a10b-k100_ai-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1100-144g-tp4-mlx-4x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1000-64g-tp8-mlx-8x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-k100_ai-64g-tp8-mlx-8x-vllm-021) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1100-144g-tp4-mlx-4x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1000-64g-tp8-mlx-8x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-k100_ai-64g-tp8-mlx-8x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1100-144g-tp4-mlx-4x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-bw1000-64g-tp8-mlx-8x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-122b-a10b-k100_ai-64g-tp8-mlx-8x-vllm-018-hotfix) |
| [hygon/Qwen3.5-122B-A10B-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-122B-A10B-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1100-96g-tp2ep2-mlx-2x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4EP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1000-64g-tp4ep4-mlx-4x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4EP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw100-64g-tp4ep4-mlx-4x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4EP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-k100_ai-64g-tp4ep4-mlx-4x-vllm-0281) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1100-144g-tp2-mlx-2x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1000-64g-tp4-mlx-4x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-k100_ai-64g-tp4-mlx-4x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1100-144g-tp2-mlx-2x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1000-64g-tp4-mlx-4x-vllm-018) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-k100_ai-64g-tp4-mlx-4x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1100-144g-tp2-mlx-2x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-bw1000-64g-tp4-mlx-4x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-w8a8-int8-k100_ai-64g-tp4-mlx-4x-vllm-018-hotfix) |
| [hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-bw1100-96g-tp4-mlx-4x-vllm-0281) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-bw1100-144g-tp4-mlx-2x-vllm-021) |
|  | FP8 W8A8 | 0.18 | BW1100 | 144G | 2 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-bw1100-144g-tp4-mlx-2x-vllm-018) |
|  | FP8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 2 | TP4 | mlx | [**`>_`**](#qwen35-122b-a10b-channel-fp8-w8a8-bw1100-144g-tp4-mlx-2x-vllm-018-hotfix) |
| [Qwen/Qwen3.5-397B-A17B](https://www.modelscope.cn/models/Qwen/Qwen3.5-397B-A17B) | BF16 | 0.28.1 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-bw1100-144g-tp8-mlx-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 16 | TP16 | mlx | [**`>_`**](#qwen35-397b-a17b-bw1100-96g-tp16-mlx-16x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#qwen35-397b-a17b-bw1000-64g-tp16-mlx-16x-vllm-0281) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 16 | TP16 | mlx | [**`>_`**](#qwen35-397b-a17b-k100_ai-64g-tp16-mlx-16x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-bw1100-144g-tp8-mlx-8x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 16 | TP16 | mlx | [**`>_`**](#qwen35-397b-a17b-bw1000-64g-tp16-mlx-16x-vllm-021) |
| [hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-bw1100-96g-tp8ep8-mlx-8x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-bw1000-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-bw100-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-int8-w8a8-k100_ai-64g-tp8ep8-mlx-8x-vllm-0281) |
|  | INT8 W8A8 | 0.21 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1100-144g-tp8-mlx-8x-vllm-021) |
|  | INT8 W8A8 | 0.21 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1000-64g-tp8-mlx-8x-vllm-021) |
|  | INT8 W8A8 | 0.21 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-k100_ai-64g-tp8-mlx-8x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1000-64g-tp8-mlx-8x-vllm-018) |
|  | INT8 W8A8 | 0.18 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-k100_ai-64g-tp8-mlx-8x-vllm-018) |
|  | INT8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1100-144g-tp8-mlx-8x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1100-144g-tp8-mlx-8x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-bw1000-64g-tp8-mlx-8x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-w8a8-int8-k100_ai-64g-tp8-mlx-8x-vllm-018-hotfix) |
| [hygon/Qwen3.5-397B-A17B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-FP8) | FP8 W8A8 | 0.28.1 | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-fp8-bw1100-144g-tp4-mlx-4x-vllm-0281) |
|  | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-fp8-bw1100-96g-tp8-mlx-8x-vllm-0281) |
|  | FP8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-fp8-bw1100-144g-tp4-mlx-4x-vllm-021) |
|  | FP8 W8A8 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-fp8-bw1100-144g-tp4-mlx-4x-vllm-018) |
|  | FP8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen35-397b-a17b-channel-fp8-bw1100-144g-tp4-mlx-4x-vllm-018-hotfix) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Qwen3.5-27B-Channel-FP8`、`hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8`、`hygon/Qwen3.5-397B-A17B-Channel-FP8`。

第二批平台支持：BW1000 不支持以下 FP8 权重模型，仅提供 BW1100 命令：`hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8`。

## 启动命令

### Qwen3.5-0.8B BW1100 96G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-0.8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-0.8B BW1000 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-0.8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.85
```

### Qwen3.5-0.8B BW100 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-0.8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.85
```

### Qwen3.5-0.8B K100_AI 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-0.8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-4B BW1100 96G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-4B BW1000 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-4B BW100 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-4B K100_AI 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-4B BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-4B BW1000 64G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-4B K100_AI 64G TP1 mlx 1x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-4B BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-4B BW1000 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-4B K100_AI 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-4B BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-4B BW1000 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-4B K100_AI 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-9B BW1100 96G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-9B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-9B BW1000 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-9B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.85
```


### Qwen3.5-9B BW100 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-9B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --gpu-memory-utilization 0.85
```


### Qwen3.5-9B K100_AI 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-9B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-9B BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-9B BW1000 64G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-9B K100_AI 64G TP1 mlx 1x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-9B BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-9B BW1000 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-9B K100_AI 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-9B BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-9B BW1000 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-9B K100_AI 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-9B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-27B BW1100 96G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-27B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-27B BW1000 64G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-27B BW100 64G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-27B K100_AI 64G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-27B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-27B BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-27B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-27B BW1000 64G TP2 mlx 2x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-27B K100_AI 64G TP2 mlx 2x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-27B BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-27B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-27B BW1000 64G TP2 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-27B K100_AI 64G TP2 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-27B BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-27B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-27B BW1000 64G TP2 mlx 2x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-27B K100_AI 64G TP2 mlx 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-27B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-27B-Channel-FP8 BW1100 96G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-27B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B BW1100 144G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-35B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B BW1100 96G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-35B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B BW1000 64G TP2EP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-35B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B BW100 64G TP2EP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-35B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B K100_AI 64G TP2EP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-35B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B BW1000 64G TP2 mlx 2x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B K100_AI 64G TP2 mlx 2x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B BW1000 64G TP2 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B K100_AI 64G TP2 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3.5-35B-A3B BW1000 64G TP2 mlx 2x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3.5-35B-A3B K100_AI 64G TP2 mlx 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-35B-A3B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1100 96G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1000 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW100 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 K100_AI 64G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1000 64G TP1 mlx 1x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 K100_AI 64G TP1 mlx 1x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1000 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 K100_AI 64G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 BW1000 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-35B-A3B-Channel-INT8-w8a8 K100_AI 64G TP1 mlx 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-35B-A3B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 BW1100 96G TP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-35B-A3B-Channel-FP8-w8a8 BW1100 144G TP1 mlx 1x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-35B-A3B-Channel-FP8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-122B-A10B BW1100 96G TP4EP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-122B-A10B \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B BW1000 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-122B-A10B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B BW100 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-122B-A10B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B K100_AI 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-122B-A10B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B BW1100 144G TP4 mlx 4x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B BW1000 64G TP8 mlx 8x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B K100_AI 64G TP8 mlx 8x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B BW1100 144G TP4 mlx 4x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B BW1000 64G TP8 mlx 8x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B K100_AI 64G TP8 mlx 8x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B BW1100 144G TP4 mlx 4x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3.5-122B-A10B BW1000 64G TP8 mlx 8x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3.5-122B-A10B K100_AI 64G TP8 mlx 8x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-122B-A10B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1100 96G TP2EP2 mlx 2x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1000 64G TP4EP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW100 64G TP4EP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B-W8A8-INT8 K100_AI 64G TP4EP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1100 144G TP2 mlx 2x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1000 64G TP4 mlx 4x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-W8A8-INT8 K100_AI 64G TP4 mlx 4x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1100 144G TP2 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1000 64G TP4 mlx 4x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-122B-A10B-W8A8-INT8 K100_AI 64G TP4 mlx 4x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1100 144G TP2 mlx 2x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-122B-A10B-W8A8-INT8 BW1000 64G TP4 mlx 4x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-122B-A10B-W8A8-INT8 K100_AI 64G TP4 mlx 4x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-122B-A10B-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 BW1100 96G TP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 BW1100 144G TP4 mlx 2x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 BW1100 144G TP4 mlx 2x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-122B-A10B-Channel-FP8-w8a8 BW1100 144G TP4 mlx 2x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-122B-A10B-Channel-FP8-w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-397B-A17B BW1100 144G TP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B BW1100 96G TP16 mlx 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3.5-397B-A17B BW1000 64G TP16 mlx 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3.5-397B-A17B K100_AI 64G TP16 mlx 16x vLLM 0.28.1

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-397B-A17B \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --no-async-scheduling \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3.5-397B-A17B BW1100 144G TP8 mlx 8x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-397B-A17B \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --moe-backend triton
```

### Qwen3.5-397B-A17B BW1000 64G TP16 mlx 16x vLLM 0.21

#### Node 0

```bash
vllm serve Qwen/Qwen3.5-397B-A17B \
  -tp 16 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --moe-backend triton \
  --no-async-scheduling \
  --master-addr <master_node_ip> \
  --nnodes 2 \
  --node-rank 0
```

#### Node 1

```bash
vllm serve Qwen/Qwen3.5-397B-A17B \
  -tp 16 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --moe-backend triton \
  --no-async-scheduling \
  --master-addr <master_node_ip> \
  --nnodes 2 \
  --node-rank 1 \
  --headless
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 BW1100 96G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 BW1000 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 BW100 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-Channel-INT8-w8a8 K100_AI 64G TP8EP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3.5-397B-A17B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --gpu-memory-utilization 0.95 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1100 144G TP8 mlx 8x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1000 64G TP8 mlx 8x vLLM 0.21

```bash
vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-W8A8-INT8 K100_AI 64G TP8 mlx 8x vLLM 0.21

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --gpu-memory-utilization 0.92 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.attention_backend TRITON_ATTN \
  --max-num-seqs 128 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1000 64G TP8 mlx 8x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-397B-A17B-W8A8-INT8 K100_AI 64G TP8 mlx 8x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1100 144G TP8 mlx 8x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1100 144G TP8 mlx 8x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-397B-A17B-W8A8-INT8 BW1000 64G TP8 mlx 8x vLLM 0.18-hotfix

```bash
vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3.5-397B-A17B-W8A8-INT8 K100_AI 64G TP8 mlx 8x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3.5-397B-A17B-W8A8-INT8 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3
```

### Qwen3.5-397B-A17B-Channel-FP8 BW1100 144G TP4 mlx 4x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-Channel-FP8 BW1100 96G TP8 mlx 8x vLLM 0.28.1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --mamba-cache-mode align \
  --prefix-match-unit 64 \
  --enable-mamba-fine-grained-prefix-cache \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3.5-397B-A17B-Channel-FP8 BW1100 144G TP4 mlx 4x vLLM 0.21

```bash
vllm serve hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 16384 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --max-num-seqs 128 \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3
```

### Qwen3.5-397B-A17B-Channel-FP8 BW1100 144G TP4 mlx 4x vLLM 0.18

```bash
export VLLM_HCU_USE_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_TOPK_TOPP_SAMPLER=1

vllm serve hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin"
```

### Qwen3.5-397B-A17B-Channel-FP8 BW1100 144G TP4 mlx 4x vLLM 0.18-hotfix

```bash
vllm serve hygon/Qwen3.5-397B-A17B-Channel-FP8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  -q slimquant_marlin \
  --speculative-config.method mtp \
  --speculative-config.num_speculative_tokens 3 \
  --speculative-config.quantization "slimquant_marlin" \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3.5-4B",  # 替换为实际使用的模型名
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
  "model": "Qwen/Qwen3.5-4B",
  "messages": [
    {"role": "system", "content": "你是一个专业的编程助手。"},
    {"role": "user", "content": "用 Python 实现一个高效的 LRU Cache"}
  ],
  "max_tokens": 128
  }'
```
