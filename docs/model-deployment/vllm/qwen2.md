# Qwen2 on vLLM

## 模型简介

Qwen2 是阿里通义千问开源大语言模型系列，支持多种参数规模。本页提供 Qwen2-0.5B-Instruct、Qwen2-1.5B-Instruct、Qwen2-7B-Instruct、Qwen2-57B-A14B-Instruct、Qwen2-72B-Instruct 在 HCU 上基于 vLLM 的推理部署方案。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen2-0.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-0.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-0.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-0.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-0.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-0.5B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-05b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-1.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-1.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-1.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-1.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-1.5B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-1.5B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-15b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-7B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-7B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen2-7B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-7B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-7B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-7B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen2-7b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen2-57B-A14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [Qwen/Qwen2-57B-A14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [Qwen/Qwen2-57B-A14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [Qwen/Qwen2-57B-A14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [Qwen/Qwen2-57B-A14B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-57B-A14B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-021-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-021-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-021-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-hotfix-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-hotfix-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-57b-a14b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-4x-tp4-mlx) |
| [Qwen/Qwen2-72B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-72B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0330-bw1100-96g-2x-tp2-mlx) |
| [Qwen/Qwen2-72B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-72B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 2 | TP2 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0281-bw1100-96g-2x-tp2-mlx) |
| [Qwen/Qwen2-72B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-72B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0330-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0281-bw1000-64g-4x-tp4-mlx) |
| [Qwen/Qwen2-72B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-72B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0330-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 4 | TP4 | shca(sf_b075) | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0281-bw100-64g-4x-tp4-mlx) |
| [Qwen/Qwen2-72B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen2-72B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0330-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-0281-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | 0.21 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-021-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | 0.21 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-021-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-021-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-k100_ai-64g-4x-tp4-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 2 | TP2 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-hotfix-bw1100-144g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-hotfix-bw1000-64g-4x-tp4-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 4 | TP4 | mlx | [**`>_`**](#qwen2-72b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-4x-tp4-mlx) |

## 启动命令

### Qwen2-0.5B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-0.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-0.5B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-0.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-1.5B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-1.5B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-1.5B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-7B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype bfloat16 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-7B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-7B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-7B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-7B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen2-7B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-7B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-7B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-7B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-7B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-7B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-7B-Instruct \
  -tp 1 \
  --trust-remote-code
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_LIGHTOP_MOE_ALIGN=0

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend triton
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_LIGHTOP_MOE_ALIGN=0

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend triton
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18 BW1100 144G 2x TP2 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 2 \
  --trust-remote-code
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18 BW1000 64G 4x TP4 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18 K100_AI 64G 4x TP4 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-57B-A14B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-57B-A14B-Instruct \
  -tp 4 \
  --trust-remote-code
```

### Qwen2-72B-Instruct BF16 vLLM 0.33.0 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.28.1 BW1100 96G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.33.0 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.28.1 BW1000 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.33.0 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.28.1 BW1000 64G 4x TP4 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.28.1 BW100 64G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen2-72B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen2-72B-Instruct BF16 vLLM 0.21 BW1100 144G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-72B-Instruct BF16 vLLM 0.21 BW1000 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-72B-Instruct BF16 vLLM 0.21 K100_AI 64G 4x TP4 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```

### Qwen2-72B-Instruct BF16 vLLM 0.18 BW1100 144G 2x TP2 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 2 \
  --trust-remote-code
```

### Qwen2-72B-Instruct BF16 vLLM 0.18 BW1000 64G 4x TP4 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code
```

### Qwen2-72B-Instruct BF16 vLLM 0.18 K100_AI 64G 4x TP4 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code
```

### Qwen2-72B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-72B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen2-72B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 4x TP4 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1

vllm serve Qwen/Qwen2-72B-Instruct \
  -tp 4 \
  --trust-remote-code
```
## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="Qwen/Qwen2-7B-Instruct",
    messages=[{"role": "user", "content": "解释量子计算的基本原理"}],
    max_tokens=2048,
)
print(response.choices[0].message.content)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen2-7B-Instruct",
    "messages": [
      {"role": "user", "content": "解释量子计算的基本原理"}
    ],
    "max_tokens": 128
  }'
```
