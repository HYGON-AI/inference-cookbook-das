# Qwen3-VL on vLLM

## 模型简介

Qwen3-VL 是阿里云推出的新一代多模态视觉语言模型（Vision-Language Model, VLM），支持文本、图像、视频等多模态输入，并具备更强的视觉理解、推理、Agent 操作与长上下文能力。
相比 Qwen2.5-VL，Qwen3-VL 在以下方面进一步增强：

- 更强的视觉推理能力（Chart / OCR / GUI / DocQA）
- 更高效的视频理解与长视频处理
- 更优秀的多图关联分析能力
- 支持更长上下文与更高分辨率输入
- 更适合 Agent 场景（屏幕理解、工具调用、GUI 操作）
- 更优的推理吞吐与推理稳定性

结合 vLLM 可实现高吞吐、低延迟的多模态在线推理服务。

---

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | ---- | --- | --- | -------- |
| [Qwen/Qwen3-VL-2B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-2B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-2B-Instruct-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-2B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-2B-Instruct-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-instruct-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Thinking) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Thinking) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-2B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-2B-Thinking) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-2B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-2B-Thinking-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-2B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-2B-Thinking-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-2b-thinking-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-4B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-4B-Instruct-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-4B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-4B-Instruct-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-instruct-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Thinking) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Thinking) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-4B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-4B-Thinking) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | BF16 | 0.28.1 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.28.1 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.21 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.21 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-8B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-8B-Instruct-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-8B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-8B-Instruct-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-instruct-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0330-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 1 | TP1 | shca(sf_b075) | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0281-bw100-64g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-8B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-8B-Thinking) | BF16 | 0.33.0 | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0330-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-021-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-021-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-k100_ai-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-hotfix-bw1000-64g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-bf16-vllm-018-hotfix-k100_ai-64g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-8B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-8B-Thinking-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-channel-fp8-fp8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-8B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-8B-Thinking-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-8b-thinking-channel-fp8-fp8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0330-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2EP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0281-bw100-64g-2x-tp2ep2-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0330-k100_ai-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2EP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-0281-k100_ai-64g-2x-tp2ep2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-hotfix-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-30B-A3B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-30B-A3B-Thinking) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-hotfix-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-30b-a3b-thinking-bf16-vllm-018-hotfix-k100_ai-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-32B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | BF16 | 0.28.1 | BW1100 | 144G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-bw1100-144g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-32B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0330-bw1100-96g-1x-tp1-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx) |
| [Qwen/Qwen3-VL-32B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0330-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-bw1000-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-32B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0330-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 2 | TP2 | shca(sf_b075) | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-bw100-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-32B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-32B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0330-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | 64G | 2 | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-0281-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-021-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-021-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-021-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-k100_ai-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 1x | TP1 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-hotfix-bw1100-144g-1x-tp1-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-hotfix-bw1000-64g-2x-tp2-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 2x | TP2 | mlx | [**`>_`**](#qwen3-vl-32b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-2x-tp2-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | BF16 | 0.33.0 | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0330-bw1100-96g-8x-tp8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | BF16 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0281-bw1100-96g-8x-tp8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0330-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0281-bw1000-64g-16x-pp2tp8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | BF16 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8 | shca(sf_b075) | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0330-bw1000-64g-16x-pp2tp8-shcasf_b075) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | PP2TP8 | shca(sf_b075) | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0281-bw1000-64g-16x-pp2tp8-shcasf_b075) |
| [Qwen/Qwen3-VL-235B-A22B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Instruct) | BF16 | 0.33.0 | K100_AI | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0330-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 16 | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-0281-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-021-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-021-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-hotfix-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-hotfix-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-bf16-vllm-018-hotfix-k100_ai-64g-16x-pp2tp8-mlx) |
| [hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8) | FP8 | 0.33.0 | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-channel-fp8-fp8-vllm-0330-bw1100-96g-4x-tp4-mlx) |
| [hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 4 | TP4 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-instruct-channel-fp8-fp8-vllm-0281-bw1100-96g-4x-tp4-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Thinking) | BF16 | 0.33.0 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0330-bw1100-96g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Thinking) | BF16 | 0.28.1 | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Thinking) | BF16 | 0.33.0 | BW1000 | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0330-bw1000-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | 0.28.1 | BW1000 | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0281-bw1000-64g-16x-pp2tp8ep8-mlx) |
| [Qwen/Qwen3-VL-235B-A22B-Thinking](https://www.modelscope.cn/models/Qwen/Qwen3-VL-235B-A22B-Thinking) | BF16 | 0.33.0 | K100_AI | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0330-k100_ai-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | 0.28.1 | K100_AI | 64G | 16 | PP2TP8EP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-0281-k100_ai-64g-16x-pp2tp8ep8-mlx) |
|  | BF16 | 0.21 | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-021-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | 0.21 | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-021-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.21 | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-021-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.18 | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | 0.18 | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | 0.18 | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-k100_ai-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | 144G | 8x | TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-hotfix-bw1100-144g-8x-tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-hotfix-bw1000-64g-16x-pp2tp8-mlx) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | 64G | 16x | PP2TP8 | mlx | [**`>_`**](#qwen3-vl-235b-a22b-thinking-bf16-vllm-018-hotfix-k100_ai-64g-16x-pp2tp8-mlx) |
| [hygon/Qwen3-VL-4B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-4B-Thinking-Channel-FP8) | FP8 W8A8 | 0.33.0 | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-channel-fp8-fp8-w8a8-vllm-0330-bw1100-96g-1x-tp1-mlx) |
| [hygon/Qwen3-VL-4B-Thinking-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-VL-4B-Thinking-Channel-FP8) | FP8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 1 | TP1 | mlx | [**`>_`**](#qwen3-vl-4b-thinking-channel-fp8-fp8-w8a8-vllm-0281-bw1100-96g-1x-tp1-mlx) |
---

### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8`、`hygon/Qwen3-VL-2B-Instruct-Channel-FP8`、`hygon/Qwen3-VL-2B-Thinking-Channel-FP8`、`hygon/Qwen3-VL-4B-Instruct-Channel-FP8`、`hygon/Qwen3-VL-8B-Instruct-Channel-FP8`、`hygon/Qwen3-VL-8B-Thinking-Channel-FP8`。

第二批平台支持：BW1000 不支持以下 FP8 权重模型，仅提供 BW1100 命令：`hygon/Qwen3-VL-4B-Thinking-Channel-FP8`。

## 启动命令

### Qwen3-VL-2B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Instruct-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-2B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Instruct-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-2B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-2B-Thinking BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-2B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-2B-Thinking-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-2B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-2B-Thinking-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-2B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Instruct-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-4B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Instruct-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-4B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --reasoning-parser qwen3
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --reasoning-parser qwen3
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-4B-Thinking BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-4B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-VL-8B-Instruct BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-8B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Instruct-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-8B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Instruct-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-8B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```



### Qwen3-VL-8B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```



### Qwen3-VL-8B-Thinking BF16 vLLM 0.33.0 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-VL-8B-Thinking BF16 vLLM 0.28.1 BW1000 64G 1x TP1 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-VL-8B-Thinking BF16 vLLM 0.28.1 BW100 64G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```


### Qwen3-VL-8B-Thinking BF16 vLLM 0.33.0 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking BF16 vLLM 0.28.1 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --reasoning-parser qwen3
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.21 BW1000 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --reasoning-parser qwen3
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.21 K100_AI 64G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18 BW1000 64G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18 K100_AI 64G 1x TP1 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18-hotfix BW1000 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-8B-Thinking BF16 vLLM 0.18-hotfix K100_AI 64G 1x TP1 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-8B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-8B-Thinking-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-8B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-8B-Thinking-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-8B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.33.0 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.28.1 BW1000 64G 2x TP2EP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.28.1 BW100 64G 2x TP2EP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 2x TP2EP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18 BW1000 64G 2x TP2 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18 K100_AI 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-30B-A3B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18 BW1000 64G 2x TP2 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18 K100_AI 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18-hotfix BW1000 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-30B-A3B-Thinking BF16 vLLM 0.18-hotfix K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-30B-A3B-Thinking \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 BW1100 144G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 102400 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-model-len 102400 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.33.0 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 BW1000 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.33.0 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 BW1000 64G 2x TP2 shca(sf_b075)

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 BW100 64G 2x TP2 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 2 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend TRITON_ATTN \
  --enable-prefix-caching \
  --max-model-len 32768 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-32B-Instruct BF16 vLLM 0.21 BW1100 144G 1x TP1 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.21 BW1000 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --max-model-len 32768 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.21 K100_AI 64G 2x TP2 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --max-model-len 32768 \
  --attention-backend TRITON_ATTN
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18 BW1100 144G 1x TP1 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 1 \
  --trust-remote-code 
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18 BW1000 64G 2x TP2 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18 K100_AI 64G 2x TP2 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 1x TP1 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-32B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 2x TP2 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-32B-Instruct \
  -tp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.33.0 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.28.1 BW1100 96G 8x TP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.33.0 BW1000 64G 16x PP2TP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.28.1 BW1000 64G 16x PP2TP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.33.0 BW1000 64G 16x PP2TP8 shca(sf_b075)

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.28.1 BW1000 64G 16x PP2TP8 shca(sf_b075)

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.33.0 K100_AI 64G 16x PP2TP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.28.1 K100_AI 64G 16x PP2TP8 mlx

在各节点分别执行对应命令；`MASTER_ADDR` 为 rank 0 节点地址，各节点使用相同的 `MASTER_PORT`。数据并行地址和端口占位符如有使用，也应在各节点保持一致。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.21 BW1000 64G 16x PP2TP8 mlx

主节点

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr <主节点ip> \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}'
```

从节点

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr <主节点ip> \
  --headless \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}'
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.21 K100_AI 64G 16x PP2TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18 BW1000 64G 16x PP2TP8 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18 K100_AI 64G 16x PP2TP8 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18-hotfix BW1100 144G 8x TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18-hotfix BW1000 64G 16x PP2TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-235B-A22B-Instruct BF16 vLLM 0.18-hotfix K100_AI 64G 16x PP2TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Instruct \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Instruct-Channel-FP8 FP8 vLLM 0.33.0 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Instruct-Channel-FP8 FP8 vLLM 0.28.1 BW1100 96G 4x TP4 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-235B-A22B-Instruct-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 4 \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.33.0 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.28.1 BW1100 96G 8x TP8EP8 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.33.0 BW1000 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.28.1 BW1000 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend FLASH_ATTN \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e5m2 \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.33.0 K100_AI 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.28.1 K100_AI 64G 16x PP2TP8EP8 mlx

总计 16 卡，2 个节点；各节点执行对应 rank 命令，MASTER_ADDR 和 MASTER_PORT 在所有节点设置为相同值。

#### rank 0

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

#### rank 1

```bash
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  --trust-remote-code \
  --tensor-parallel-size 8 \
  --pipeline-parallel-size 2 \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr "${MASTER_ADDR}" \
  --master-port "${MASTER_PORT}" \
  --enable-expert-parallel \
  --dtype bfloat16 \
  --safetensors-load-strategy prefetch \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}' \
  --attention-backend TRITON_ATTN \
  --moe-backend triton \
  --enable-prefix-caching \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64 \
  --headless
```

### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.21 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter \
  --kv-cache-dtype fp8_e4m3 \
  --reasoning-parser qwen3
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.21 BW1000 64G 16x PP2TP8 mlx

主节点

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --nnodes 2 \
  --node-rank 0 \
  --master-addr <主节点ip> \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}'
```

从节点

```bash
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM \
  --nnodes 2 \
  --node-rank 1 \
  --master-addr <主节点ip> \
  --headless \
  --hf-overrides '{"architectures": ["Qwen3VLMoeForConditionalGeneration"], "text_config": {"architectures": ["Qwen3VLMoeForConditionalGeneration"]}}'
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.21 K100_AI 64G 16x PP2TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_ROCM_USE_AITER=0
export VLLM_ROCM_USE_AITER_MOE=0

vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend TRITON_ATTN \
  --moe-backend triton
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18 BW1100 144G 8x TP8 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18 BW1000 64G 16x PP2TP8 mlx
```bash
export VLLM_USE_MODELSCOPE=1
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18 K100_AI 64G 16x PP2TP8 mlx
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18-hotfix BW1100 144G 8x TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18-hotfix BW1000 64G 16x PP2TP8 mlx

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```
### Qwen3-VL-235B-A22B-Thinking BF16 vLLM 0.18-hotfix K100_AI 64G 16x PP2TP8 mlx

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0
export VLLM_USE_MODELSCOPE=1
vllm serve Qwen/Qwen3-VL-235B-A22B-Thinking \
  -tp 8 \
  -pp 2 \
  --trust-remote-code 
```

### Qwen3-VL-4B-Thinking-Channel-FP8 FP8 W8A8 vLLM 0.33.0 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-4B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

### Qwen3-VL-4B-Thinking-Channel-FP8 FP8 W8A8 vLLM 0.28.1 BW1100 96G 1x TP1 mlx

```bash
export VLLM_KV_CACHE_LAYOUT=HND

vllm serve hygon/Qwen3-VL-4B-Thinking-Channel-FP8 \
  --trust-remote-code \
  --tensor-parallel-size 1 \
  --attention-backend FLASH_ATTN \
  --enable-prefix-caching \
  --reasoning-parser qwen3 \
  --default-chat-template-kwargs '{"enable_thinking":true}' \
  --max-num-batched-tokens 16384 \
  --max-num-seqs 64
```

## API 调用

### IFB

#### 单张图片推理

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "请描述这张图片的内容"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://example.com/demo.jpg"
                    }
                }
            ]
        }
    ],
    max_tokens=2048,
    temperature=0.7
)

print(response.choices[0].message.content)
```

---

#### 多张图片推理

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "分析这两张图片的区别"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://example.com/image1.jpg"
                    }
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "https://example.com/image2.jpg"
                    }
                }
            ]
        }
    ],
    max_tokens=2048,
    temperature=0.7
)
```

---

#### 本地图片（Base64）

```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

b64_img = encode_image("demo.png")

response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "识别图片中的内容"
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{b64_img}"
                    }
                }
            ]
        }
    ],
    max_tokens=2048,
    temperature=0.7
)

print(response.choices[0].message.content)
```

---

#### 视频理解示例

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "总结这个视频的主要内容"
                },
                {
                    "type": "video_url",
                    "video_url": {
                        "url": "https://example.com/demo.mp4"
                    }
                }
            ]
        }
    ],
    max_tokens=4096,
    temperature=0.7
)
```

---

