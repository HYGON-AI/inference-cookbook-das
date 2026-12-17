# Qwen3 on vLLM

## 模型简介

Qwen3 是阿里通义千问第三代大语言模型，支持 0.6B ~ 235B 多种参数规模，原生支持思考模式（thinking mode）和工具调用。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-06b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-06b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.15 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-bf16-vllm-015-bw1000-64g-1x-tp1-mlx) |
| [hygon/Qwen3-0.6B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-0.6B-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-0.6B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-0.6B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-06b-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-17b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-17b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.21 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.21 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-17b-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-4b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-4b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-4B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-4B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.21 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.21 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-4B-Thinking-2507-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Thinking-2507-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-4B-Thinking-2507-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Thinking-2507-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-4b-thinking-2507-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-8b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-8b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-8B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-8B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-8b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-14b-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-14b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-14b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0330-bw1100-96g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0281-bw1100-96g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0281-bw100-64g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0330-k100_ai-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-30b-a3b-bf16-vllm-0281-k100_ai-64g-2x-tp2ep2-mlx) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-32b-bf16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-32b-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-hotfix-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-32b-bf16-vllm-018-hotfix-k100_ai-64g-2x-tp2-mlx) |
| Qwen3-32B.w8a8 | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-32bw8a8-int8-w8a8-vllm-021-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32bw8a8-int8-w8a8-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-32bw8a8-int8-w8a8-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-32bw8a8-int8-w8a8-vllm-018-k100_ai-64g-4x-tp4-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.21 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.21 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-hotfix-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-018-hotfix-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.15 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-bf16-vllm-015-bw1000-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8) | INT8 W8A8 | 0.28.1 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.21 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.21 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-int8-w8a8-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.28.1 | BW1100 | 144G | 4 | TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0281-bw1100-144g-4x-tp4ep4-mlx) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0330-bw1000-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0281-bw1000-64g-16x-pp2tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8EP8 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0330-bw1000-64g-16x-pp2tp8ep8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8EP8 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0281-bw1000-64g-16x-pp2tp8ep8-shcasf_b075) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.33.0 | K100_AI | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0330-k100_ai-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-0281-k100_ai-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-021-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-021-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-021-k100_ai-64g-8x-tp8-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-018-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-018-hotfix-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-018-hotfix-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | 0.15 | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-015-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | 0.15 | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-015-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | 0.15 | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-instruct-2507-bf16-vllm-015-k100_ai-64g-8x-tp8-mlx) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | 0.33.0 | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0330-bw1100-96g-4x-tp4-mlx) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw1100-96g-4x-tp4-mlx) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | FP16 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | FP16 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-021-bw1100-144g-4x-tp4-mlx) |
|  | FP16 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-021-bw1000-64g-4x-tp4-mlx) |
|  | FP16 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-next-80b-a3b-instruct-fp16-vllm-021-k100_ai-64g-4x-tp4-mlx) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-mlx) |
|  | W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | 0.33.0 | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0330-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | 0.33.0 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0330-k100_ai-64g-16x-tp16ep16-mlx) |
|  | W8A8 | 0.28.1 | K100_AI | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0281-k100_ai-64g-16x-tp16ep16-mlx) |
| [Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic](https://www.modelscope.cn/models/Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic) | FP8 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-fp8-dynamic-fp8-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic](https://www.modelscope.cn/models/Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-fp8-dynamic-fp8-vllm-0281-bw1100-96g-8x-tp8-mlx) |
|  | FP8 | 0.21 | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#qwen3-coder-480b-a35b-instruct-fp8-dynamic-fp8-vllm-021-bw1100-144g-8x-tp8-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0330-bw1000-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0281-bw1000-64g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | 0.33.0 | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0330-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8EP8 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0281-bw100-64g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | 0.33.0 | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0330-k100_ai-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-0281-k100_ai-64g-8x-tp8ep8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-021-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-021-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-021-k100_ai-64g-8x-tp8-mlx) |
| | BF16 | [0.18](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-018-bw1100-144g-4x-tp4-mlx) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-018-bw1000-64g-8x-tp8-mlx) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | 64G | 8 | TP8 | mlx | [**`>_`**](#qwen3-235b-a22b-bf16-vllm-018-k100_ai-64g-8x-tp8-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-144g-2x-tp2-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1100-96g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1100-96g-4x-tp4-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | PP2TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-pp2tp4ep4-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | PP2TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-pp2tp4ep4-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | BW1000 | 64G | 8 | PP2TP4EP4 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0330-bw1000-64g-8x-pp2tp4ep4-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | PP2TP4EP4 | shca(sf_b075) | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-pp2tp4ep4-shcasf_b075) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | 64G | 8 | PP2TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-pp2tp4ep4-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.33.0 | K100_AI | 64G | 8 | PP2TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0330-k100_ai-64g-8x-pp2tp4ep4-mlx) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | 64G | 8 | PP2TP4EP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-0281-k100_ai-64g-8x-pp2tp4ep4-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1100-144g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-021-bw1000-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-021-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | 0.18 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1100-144g-2x-tp2-mlx) |
|  | INT8 W8A8 | 0.18 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-018-bw1000-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | 0.18 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-018-k100_ai-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1100-144g-2x-tp2-mlx) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-int8-w8a8-vllm-018-hotfix-bw1000-64g-4x-tp4-mlx) |
|  | INT8 W8A8 | 0.15 | BW1100 | 144G | 4 |  | mlx | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100-4x-vllm-015) |
| [hygon/Qwen3-235B-A22B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-FP8-w8a8) | FP8 | 0.33.0 | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-fp8-w8a8-fp8-vllm-0330-bw1100-96g-4x-tp4-mlx) |
| [hygon/Qwen3-235B-A22B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-FP8-w8a8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-channel-fp8-w8a8-fp8-vllm-0281-bw1100-96g-4x-tp4-mlx) |
|  | FP8 | [0.21](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-fp8-vllm-021-bw1100-144g-4x-tp4-mlx) |
|  | FP8 | 0.18 | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-fp8-vllm-018-bw1100-144g-4x-tp4-mlx) |
|  | FP8 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-fp8-vllm-018-hotfix-bw1100-144g-4x-tp4-mlx) |
|  | FP8 | 0.15 | BW1100 | 144G | 4 | TP4 | mlx | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-fp8-vllm-015-bw1100-144g-4x-tp4-mlx) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Qwen3-0.6B-Channel-FP8`、`hygon/Qwen3-4B-Channel-FP8`、`hygon/Qwen3-4B-Thinking-2507-Channel-FP8`、`hygon/Qwen3-8B-Channel-FP8`。

## 启动命令

### Qwen3-0.6B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-0.6B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen3-0.6B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3
```

### Qwen3-0.6B BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 
```

### Qwen3-0.6B BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code 
```

### Qwen3-0.6B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B BF16 vLLM 0.15 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_PIECEWISE=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --disable-log-requests \
  --dtype bfloat16 \
  --disable-cascade-attn \
  -cc '{"pass_config": {"fuse_act_quant": false}, "custom_ops": ["all"]}'
```

### Qwen3-0.6B-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-0.6B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-0.6B-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-0.6B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-1.7B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen3-1.7B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 
```

### Qwen3-1.7B BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 
```

### Qwen3-1.7B BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code
```

### Qwen3-1.7B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code
```

### Qwen3-4B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-4B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-4B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-4B-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-4B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --reasoning-parser qwen3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507 BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Thinking-2507-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-4B-Thinking-2507-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-4B-Thinking-2507-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-8B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-8B BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/Qwen3-8B-Channel-INT8-w8a8 \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-14B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-14B BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-14B BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-14B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-14B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B BF16 vLLM 0.33.0 BW1100 96G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.28.1 BW1100 96G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.28.1 BW100 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.33.0 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B BF16 vLLM 0.28.1 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-30B-A3B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-32B BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-32B BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-32B BF16 vLLM 0.18 BW1000 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-32B BF16 vLLM 0.18 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-32B BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B BF16 vLLM 0.18-hotfix BW1000 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B BF16 vLLM 0.18-hotfix K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-32B.w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen3-32B.w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN
```

### Qwen3-32B.w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 1x TP1 mlx

```bash
export VLLM_NUMA_BIND=1
export VLLM_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen3-32B.w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3
```

### Qwen3-32B.w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 1x TP1 mlx

```bash
export VLLM_NUMA_BIND=1
export VLLM_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_RANK0_NUMA=1

vllm serve Qwen3-32B.w8a8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-32B.w8a8 INT8 W8A8 vLLM 0.18 K100_AI 64G 4x TP4 mlx

```bash

export VLLM_NUMA_BIND=1
export VLLM_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen3-32B.w8a8 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18 BW1000 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18 K100_AI 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18-hotfix BW1000 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.18-hotfix K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 BF16 vLLM 0.15 BW1000 64G 2x TP2 mlx

```bash
export VLLM_USE_PD_SPLIT=0

vllm serve Qwen/Qwen3-30B-A3B \
  -tp 2 \
  --trust-remote-code \
  --dtype float16 \
  --disable-cascade-attn \
  -cc '{"pass_config": {"fuse_act_quant": false}, "custom_ops": ["all"]}'
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --quantization slimquant_marlin \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.18 BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin 
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 INT8 W8A8 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.28.1 BW1100 144G 4x TP4EP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.33.0 BW1000 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.28.1 BW1000 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.33.0 BW1000 64G 16x PP2TP8EP8 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.28.1 BW1000 64G 16x PP2TP8EP8 shca(sf_b075)

总计 16 卡，2 个节点，每个节点 8 卡；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.33.0 K100_AI 64G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.28.1 K100_AI 64G 16x PP2TP8EP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.21 BW1100 144G 4x TP4 mlx

```bash
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 4 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 40960 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```
### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.18 BW1100 144G 4x TP4 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 8 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.18-hotfix BW1100 144G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.18-hotfix BW1000 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 20480 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.15 BW1100 144G 4x TP4 mlx

```bash

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --dtype float16 \
  --trust-remote-code \
  -tp 4 \
  --disable-cascade-attn 
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.15 BW1000 64G 8x TP8 mlx

```bash

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --dtype float16 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 40960 \
  --disable-cascade-attn
```

### Qwen3-235B-A22B-Instruct-2507 BF16 vLLM 0.15 K100_AI 64G 8x TP8 mlx

```bash
export ALLREDUCE_STREAM_WITH_COMPUTE=1

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --dtype float16 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 40960 \
  --disable-cascade-attn
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.33.0 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.28.1 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --distributed-executor-backend mp \
  --dtype float16 \
  --attention-backend TRITON_ATTN \
  --disable-cascade-attn \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.21 BW1100 144G 4x TP4 mlx

```bash
vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 1024 \
  --kv-cache-dtype fp8_e4m3 \
  --trust-remote-code \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 1024 \
  --trust-remote-code \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn
```

### Qwen3-Next-80B-A3B-Instruct FP16 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
vllm serve Qwen/Qwen3-Next-80B-A3B-Instruct \
  --dtype float16 \
  --tensor-parallel-size 4 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 1024 \
  --trust-remote-code \
  --distributed-executor-backend=mp \
  --no-enable-prefix-caching \
  --disable-cascade-attn \
  --compilation-config '{"mode": 0}'
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

权重需提前准备到本地路径 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --no-enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

权重需提前准备到本地路径 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --no-enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 mlx

各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 mlx

各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.33.0 BW1000 64G 16x TP16EP16 shca(sf_b075)

各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)

各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND
export NCCL_GRAPH_MIXING_SUPPORT=1

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --all2all-backend allgather_reducescatter \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.33.0 K100_AI 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡。各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。在各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`，其中 `MASTER_ADDR` 为 rank 0 节点地址，再分别执行对应 rank 命令。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8 W8A8 vLLM 0.28.1 K100_AI 64G 16x TP16EP16 mlx

总计 16 卡，2 个节点，每个节点 8 卡。各节点需将同一份 W8A8 权重准备到 `/models/Qwen3-Coder-480B-A35B-Instruct-W8A8`。在各节点设置相同的 `MASTER_ADDR` 和 `MASTER_PORT`，其中 `MASTER_ADDR` 为 rank 0 节点地址，再分别执行对应 rank 命令。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --served-model-name Qwen3-Coder-480B-A35B-Instruct-W8A8 \
  --trust-remote-code \
  --tensor-parallel-size 16 \
  --enable-expert-parallel \
  --distributed-executor-backend mp \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --all2all-backend allgather_reducescatter \
  --enable-prefix-caching \
  --enable-chunked-prefill \
  --enable-auto-tool-choice \
  --tool-call-parser qwen3_coder \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic FP8 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --no-enable-prefix-caching \
  --enable-chunked-prefill \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic FP8 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --attention-backend FLASH_ATTN \
  --moe-backend triton \
  --kv-cache-dtype fp8_e4m3 \
  --block-size 64 \
  --no-enable-prefix-caching \
  --enable-chunked-prefill \
  --compilation-config '{"pass_config":{"fuse_act_quant":false}}' \
  --max-model-len 262144 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic FP8 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
vllm serve /models/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic \
  --trust-remote-code \
  --dtype bfloat16 \
  --max-model-len 262144 \
  -tp 8 \
  --gpu-memory-utilization 0.9 \
  --max-num-seqs 128 \
  --block-size 64 \
  --max-num-batched-tokens 16384 \
  --no-enable-prefix-caching \
  --enable-chunked-prefill \
  --kv-cache-dtype fp8_e4m3 \
  --moe-backend triton \
  --compilation-config '{"pass_config": {"fuse_act_quant": false}}'
```

### Qwen3-235B-A22B BF16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.33.0 BW1000 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.28.1 BW1000 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.33.0 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.28.1 BW1000 64G 8x TP8EP8 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.28.1 BW100 64G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.33.0 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --gpu-memory-utilization 0.95 \
  --max-num-batched-tokens 10240 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.28.1 K100_AI 64G 8x TP8EP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --gpu-memory-utilization 0.95 \
  --max-num-batched-tokens 10240 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B BF16 vLLM 0.21 BW1100 144G 4x TP4 mlx

```bash
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B \
  -tp 4 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B BF16 vLLM 0.21 BW1000 64G 8x TP8 mlx

```bash
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B BF16 vLLM 0.21 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-235B-A22B \
  -tp 8 \
  --trust-remote-code \
  --max-model-len 32768 \
  --max-num-batched-tokens 10240 \
  --gpu-memory-utilization 0.95 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```

### Qwen3-235B-A22B BF16 vLLM 0.18 BW1100 144G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-235B-A22B \
  --host 0.0.0.0 \
  -tp 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-model-len 32768
```

### Qwen3-235B-A22B BF16 vLLM 0.18 BW1000 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
export VLLM_ROCM_USE_AITER=1
export VLLM_ROCM_USE_AITER_MOE=1

vllm serve Qwen/Qwen3-235B-A22B \
  --host 0.0.0.0 \
  -tp 8 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-model-len 32768
```

### Qwen3-235B-A22B BF16 vLLM 0.18 K100_AI 64G 8x TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-235B-A22B \
  --host 0.0.0.0 \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --trust-remote-code \
  --max-model-len 32768
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 144G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x PP2TP4EP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x PP2TP4EP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 BW1000 64G 8x PP2TP4EP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW1000 64G 8x PP2TP4EP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 BW100 64G 8x PP2TP4EP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-model-len 40960 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.33.0 K100_AI 64G 8x PP2TP4EP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.28.1 K100_AI 64G 8x PP2TP4EP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --pipeline-parallel-size 2 \
  --enable-expert-parallel \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --enable-auto-tool-choice \
  --tool-call-parser hermes \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8  \
  -tp  2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM

```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp  4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 2x TP2 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8  \
  -tp  2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1000 64G 4x TP4 mlx
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp  4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1100 144G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8  \
  -tp  2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM

```

### Qwen3-235B-A22B-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18-hotfix BW1000 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp  4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Channel-FP8-w8a8 FP8 vLLM 0.33.0 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-Channel-FP8-w8a8 FP8 vLLM 0.28.1 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-235B-A22B-Channel-FP8-w8a8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-235B-A22B-FP8-Channelwise FP8 vLLM 0.21 BW1100 144G 4x TP4 mlx

```bash
vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend triton
```

### Qwen3-235B-A22B-FP8-Channelwise FP8 vLLM 0.18 BW1100 144G 4x TP4 mlx
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-235B-A22B-FP8-Channelwise FP8 vLLM 0.18-hotfix BW1100 144G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-FP8-Channelwise FP8 vLLM 0.15 BW1100 144G 4x TP4 mlx
```bash
export VLLM_USE_LIGHTOP=1
export LMSLIM_USE_LIGHTOP=1
export VLLM_USE_LIGHTOP_MOE_ALIGN=1
export VLLM_USE_LIGHTOP_FILL_MOE_ALIGN=1
export VLLM_USE_OPT_RESHAPE_AND_CACHE=1
export VLLM_USE_GLOBAL_CACHE13=1
export VLLM_FUSED_MOE_CHUNK_SIZE=16384
export VLLM_USE_PIECEWISE=1
export VLLM_USE_LIGHTOP_FUSED_TOPP_TOPK=1

vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --dtype bfloat16 \
  -q slimquant_marlin \
  --disable-cascade-attn \
  -cc '{"pass_config": {"fuse_act_quant": false}, "custom_ops": ["all"]}'
```




## 环境变量

| 环境变量 | 值 | 对总吞吐 | 对 TPOT | 说明 |
|---------|---|---------|---------|------|
| `VLLM_USE_PD_SPLIT` | `1`（默认） | 友好 | 不友好 | PD 分离调度，prefill 独占 step，decode 被饿死 |
| `VLLM_USE_PD_SPLIT` | `0` | 不友好 | 友好 | 混合调度，decode 不被 prefill 阻塞 |
| `VLLM_USE_PIECEWISE` | `1` | 友好 | 不友好 | 分段 CUDA Graph，适配动态 batch，吞吐稳定 |
| `VLLM_USE_PIECEWISE` | `0`（默认） | 不友好 | 友好 | 整块 CUDA Graph，执行开销小，单步延迟低 |

## API 调用

### 普通对话

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen3-8B",
    messages=[{"role": "user", "content": "解释量子计算的基本原理"}],
    max_tokens=1024,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
  "model": "Qwen/Qwen3-8B",
  "messages": [
    {"role": "user", "content": "解释量子计算的基本原理"}
  ],
  "max_tokens": 1024
  }'
```

### 思考模式（Thinking Mode）

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-8B",
    messages=[
        {"role": "user", "content": "解方程: 3x^2 - 7x + 2 = 0"},
    ],
    max_tokens=4096,
    extra_body={"chat_template_kwargs": {"enable_thinking": True}},
)

# 思考过程在 reasoning_content 中
message = response.choices[0].message
if hasattr(message, "reasoning_content"):
    print("=== 思考过程 ===")
    print(message.reasoning_content)
print("=== 最终回答 ===")
print(message.content)
```

### 工具调用（Function Calling）

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "获取指定城市的天气信息",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名称"},
            },
            "required": ["city"],
        },
    },
}]

response = client.chat.completions.create(
    model="Qwen/Qwen3-8B",
    messages=[{"role": "user", "content": "北京今天天气怎么样？"}],
    tools=tools,
    tool_choice="auto",
)
print(response.choices[0].message.tool_calls)
```

### Qwen3-Coder-480B-A35B-Instruct-W8A8（vLLM 0.28.1）

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen3-Coder-480B-A35B-Instruct-W8A8",
    "messages": [{"role": "user", "content": "中国的首都是什么？"}],
    "max_tokens": 400
  }'
```
