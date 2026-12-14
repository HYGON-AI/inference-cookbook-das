# Qwen3 on vLLM

## 模型简介

Qwen3 是阿里通义千问第三代大语言模型，支持 0.6B ~ 235B 多种参数规模，原生支持思考模式（thinking mode）和工具调用。

## 模型列表

| 模型权重 | 量化方式 | vLLM 镜像 | 推荐硬件 | 网卡类型 | 硬件显存 | 并行配置 | 卡数 | 部署方式 | 启动命令 |
| -------- | -------- | --------- | -------- | --- | --- | --- | ---- | -------- | -------- |
| [Qwen/Qwen3-0.6B](https://www.modelscope.cn/models/Qwen/Qwen3-0.6B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | 0.15 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-ifb-bw100064g-mlx-tp1-1x-vllm-015) |
| [hygon/Qwen3-0.6B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-0.6B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-06b-channel-fp8-kv-fp8_e4m3-tp1-pp1-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
| [Qwen/Qwen3-1.7B](https://www.modelscope.cn/models/Qwen/Qwen3-1.7B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | 0.21 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.21 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.21 | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-17b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-4B](https://www.modelscope.cn/models/Qwen/Qwen3-4B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018-hotfix) |
| [hygon/Qwen3-4B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-fp8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
| [Qwen/Qwen3-4B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | 0.21 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.21 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-4B-Thinking-2507](https://www.modelscope.cn/models/Qwen/Qwen3-4B-Thinking-2507) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
| [hygon/Qwen3-4B-Thinking-2507-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-4B-Thinking-2507-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-4b-thinking-2507-channel-fp8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
| [Qwen/Qwen3-8B](https://www.modelscope.cn/models/Qwen/Qwen3-8B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018-hotfix) |
| [hygon/Qwen3-8B-Channel-FP8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-FP8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-fp8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
| [Qwen/Qwen3-8B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-8B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-8b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-14B](https://www.modelscope.cn/models/Qwen/Qwen3-14B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-k100_ai64g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-ifb-k100_ai64g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-14B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-14B-Channel-INT8-w8a8) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw10064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-14b-channel-int8-w8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-30B-A3B](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP2EP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-ifb-bw110096g-mlx-tp2ep2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2EP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-ifb-bw100064g-mlx-tp2ep2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2EP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-ifb-bw10064g-mlx-tp2ep2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2EP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-ifb-k100_ai64g-mlx-tp2ep2-2x-vllm-0281) |
| [hygon/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | mlx | 96G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-ifb-bw110096g-mlx-tp2-2x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
| [Qwen/Qwen3-32B](https://www.modelscope.cn/models/Qwen/Qwen3-32B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32b-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-bw10064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32b-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-bw100064g-mlx-tp2-2x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32b-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-bw100064g-mlx-tp2-2x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32b-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-bw100064g-mlx-tp2-2x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-32b-ifb-k100_ai64g-mlx-tp2-2x-vllm-018-hotfix) |
| Qwen3-32B.w8a8 | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-32bw8a8-ifb-k100_ai64g-mlx-tp4-4x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32bw8a8-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-32bw8a8-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-32bw8a8-ifb-k100_ai64g-mlx-tp4-4x-vllm-018) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw100064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw10064g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-k100_ai64g-mlx-tp2-2x-vllm-0281) |
|  | BF16 | 0.21 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | BF16 | 0.21 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw100064g-mlx-tp2-2x-vllm-021) |
|  | BF16 | 0.21 | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-k100_ai64g-mlx-tp2-2x-vllm-021) |
|  | BF16 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw100064g-mlx-tp2-2x-vllm-018) |
|  | BF16 | 0.18 | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-k100_ai64g-mlx-tp2-2x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw100064g-mlx-tp2-2x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | K100_AI | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-k100_ai64g-mlx-tp2-2x-vllm-018-hotfix) |
|  | BF16 | 0.15 | BW1000 | mlx | 64G | TP2 | 2 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-ifb-bw100064g-mlx-tp2-2x-vllm-015) |
| [Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8](https://www.modelscope.cn/models/Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8) | INT8 W8A8 | 0.28.1 | BW1100 | mlx | 96G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw110096g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw100064g-mlx-tp1-1x-vllm-0281) |
|  | INT8 W8A8 | 0.28.1 | K100_AI | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-k100_ai64g-mlx-tp1-1x-vllm-0281) |
| [Qwen/Qwen3-30B-A3B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-30B-A3B-Channel-INT8-w8a8) | INT8 W8A8 | 0.21 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw1100144g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.21 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw100064g-mlx-tp1-1x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw1100144g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw100064g-mlx-tp1-1x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw1100144g-mlx-tp1-1x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP1 | 1 | IFB | [**`>_`**](#qwen3-30b-a3b-instruct-2507-w8a8-int8-ifb-bw100064g-mlx-tp1-1x-vllm-018-hotfix) |
| [Qwen/Qwen3-235B-A22B-Instruct-2507](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B-Instruct-2507) | BF16 | 0.28.1 | BW1100 | mlx | 144G | TP4EP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw1100144g-mlx-tp4ep4-4x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw110096g-mlx-tp8ep8-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP8EP8PP2 | 16 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-kv-fp8_e5m2-tp8-pp2-ifb-bw100064g-mlx-tp8ep8pp2-16x-vllm-0281) |
|  | BF16 | 0.28.1 | K100_AI | mlx | 64G | TP8EP8PP2 | 16 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-k100_ai64g-mlx-tp8ep8pp2-16x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw1100144g-mlx-tp4-4x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw100064g-mlx-tp8-8x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-k100_ai64g-mlx-tp8-8x-vllm-021) |
|  | BF16 | [0.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw1100144g-mlx-tp4-4x-vllm-018) |
|  | BF16 | 0.18 | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw100064g-mlx-tp8-8x-vllm-018) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw1100144g-mlx-tp4-4x-vllm-018-hotfix) |
|  | BF16 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw100064g-mlx-tp8-8x-vllm-018-hotfix) |
|  | BF16 | 0.15 | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw1100144g-mlx-tp4-4x-vllm-015) |
|  | BF16 | 0.15 | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-bw100064g-mlx-tp8-8x-vllm-015) |
|  | BF16 | 0.15 | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-instruct-2507-ifb-k100_ai64g-mlx-tp8-8x-vllm-015) |
| [Qwen/Qwen3-Next-80B-A3B-Instruct](https://www.modelscope.cn/models/Qwen/Qwen3-Next-80B-A3B-Instruct) | FP16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-bw110096g-mlx-tp4-4x-vllm-0281) |
|  | FP16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-bw100064g-mlx-tp4-4x-vllm-0281) |
|  | FP16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-bw10064g-mlx-tp4-4x-vllm-0281) |
|  | FP16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-k100_ai64g-mlx-tp4-4x-vllm-0281) |
|  | FP16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-bw1100144g-mlx-tp4-4x-vllm-021) |
|  | FP16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-bw100064g-mlx-tp4-4x-vllm-021) |
|  | FP16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-next-80b-a3b-instruct-ifb-k100_ai64g-mlx-tp4-4x-vllm-021) |
| Qwen3-Coder-480B-A35B-Instruct-W8A8 | W8A8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-ifb-bw110096g-mlx-tp8ep8-8x-vllm-0281) |
|  | W8A8 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP16EP16 | 16 | IFB | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-ifb-bw100064g-mlx-tp16ep16-16x-vllm-0281) |
|  | W8A8 | 0.28.1 | K100_AI | mlx | 64G | TP16EP16 | 16 | IFB | [**`>_`**](#qwen3-coder-480b-a35b-instruct-w8a8-ifb-k100_ai64g-mlx-tp16ep16-16x-vllm-0281) |
| [Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic](https://www.modelscope.cn/models/Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP8 | 8 | IFB | [**`>_`**](#qwen3-coder-480b-a35b-instruct-fp8-dynamic-ifb-bw110096g-mlx-tp8-8x-vllm-0281) |
|  | FP8 | 0.21 | BW1100 | mlx | 144G | TP8 | 8 | IFB | [**`>_`**](#qwen3-coder-480b-a35b-instruct-fp8-dynamic-ifb-bw1100144g-mlx-tp8-8x-vllm-021) |
| [Qwen/Qwen3-235B-A22B](https://www.modelscope.cn/models/Qwen/Qwen3-235B-A22B) | BF16 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw110096g-mlx-tp8ep8-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw100064g-mlx-tp8ep8-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw10064g-mlx-tp8ep8-8x-vllm-0281) |
|  | BF16 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP8EP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-k100_ai64g-mlx-tp8ep8-8x-vllm-0281) |
|  | BF16 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw1100144g-mlx-tp4-4x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw100064g-mlx-tp8-8x-vllm-021) |
|  | BF16 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-k100_ai64g-mlx-tp8-8x-vllm-021) |
| | BF16 | [0.18](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw1100144g-mlx-tp4-4x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | BW1000 | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-bw100064g-mlx-tp8-8x-vllm-018) |
|  | BF16 | [0.18](../docker_images.md) | K100_AI | mlx | 64G | TP8 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-ifb-k100_ai64g-mlx-tp8-8x-vllm-018) |
| [hygon/Qwen3-235B-A22B-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-INT8-w8a8) | INT8 W8A8 | 0.28.1 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw110096g-mlx-tp4-4x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | mlx | 64G | TP4EP4PP2 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw100064g-mlx-tp4ep4pp2-8x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | BW100 | mlx | 64G | TP4EP4PP2 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw10064g-mlx-tp4ep4pp2-8x-vllm-0281) |
|  | INT8 W8A8 | [0.28.1](../docker_images.md) | K100_AI | mlx | 64G | TP4EP4PP2 | 8 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp4ep4pp2-8x-vllm-0281) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw100064g-mlx-tp4-4x-vllm-021) |
|  | INT8 W8A8 | [0.21](../docker_images.md) | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp4-4x-vllm-021) |
|  | INT8 W8A8 | 0.18 | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-vllm-018) |
|  | INT8 W8A8 | 0.18 | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw100064g-mlx-tp4-4x-vllm-018) |
|  | INT8 W8A8 | 0.18 | K100_AI | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-k100_ai64g-mlx-tp4-4x-vllm-018) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP2 | 2 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100144g-mlx-tp2-2x-vllm-018-hotfix) |
|  | INT8 W8A8 | [0.18-hotfix](../docker_images.md) | BW1000 | mlx | 64G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw100064g-mlx-tp4-4x-vllm-018-hotfix) |
|  | INT8 W8A8 | 0.15 | BW1100 | mlx | 144G |  | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-int8-w8a8-ifb-bw1100-4x-vllm-015) |
| [hygon/Qwen3-235B-A22B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3-235B-A22B-Channel-FP8-w8a8) | FP8 | [0.28.1](../docker_images.md) | BW1100 | mlx | 96G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-channel-fp8-w8a8-ifb-bw110096g-mlx-tp4-4x-vllm-0281) |
|  | FP8 | [0.21](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-ifb-bw1100144g-mlx-tp4-4x-vllm-021) |
|  | FP8 | 0.18 | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-ifb-bw1100144g-mlx-tp4-4x-vllm-018) |
|  | FP8 | [0.18-hotfix](../docker_images.md) | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-ifb-bw1100144g-mlx-tp4-4x-vllm-018-hotfix) |
|  | FP8 | 0.15 | BW1100 | mlx | 144G | TP4 | 4 | IFB | [**`>_`**](#qwen3-235b-a22b-fp8-channelwise-ifb-bw1100144g-mlx-tp4-4x-vllm-015) |


### 0.28.1 平台支持说明

BW1000 不支持本次发版所列 FP8 权重模型；以下 FP8 权重仅提供 BW1100 启动命令：`hygon/Qwen3-0.6B-Channel-FP8`、`hygon/Qwen3-4B-Channel-FP8`、`hygon/Qwen3-4B-Thinking-2507-Channel-FP8`、`hygon/Qwen3-8B-Channel-FP8`。

## 启动命令

### Qwen3-0.6B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-0.6B IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-0.6B IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-0.6B IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-0.6B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-0.6B IFB BW1100(144G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3
```

### Qwen3-0.6B IFB BW1000(64G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 
```

### Qwen3-0.6B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code 
```

### Qwen3-0.6B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash

vllm serve Qwen/Qwen3-0.6B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-0.6B IFB BW1000(64G) mlx TP1 1x vLLM 0.15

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

### Qwen3-0.6B-Channel-FP8 (KV fp8_e4m3 TP1 PP1) IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-1.7B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-1.7B IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-1.7B IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-1.7B IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-1.7B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-1.7B IFB BW1100(144G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 
```

### Qwen3-1.7B IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 
```

### Qwen3-1.7B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code
```

### Qwen3-1.7B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-1.7B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-1.7B \
  -tp 1 \
  --trust-remote-code
```

### Qwen3-4B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-4B IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-4B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-4B-Channel-FP8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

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

### Qwen3-4B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-4B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Thinking-2507 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Thinking-2507 IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Thinking-2507 IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Thinking-2507 IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-4B-Thinking-2507 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --reasoning-parser qwen3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-4B-Thinking-2507 IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-4B-Thinking-2507 IFB BW1100(144G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507 IFB BW1000(64G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507 IFB K100_AI(64G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-4B-Thinking-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-4B-Thinking-2507-Channel-FP8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-8B IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-8B IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-8B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-8B-Channel-FP8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-8B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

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

### Qwen3-8B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-8B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B IFB K100_AI(64G) mlx TP1 1x vLLM 0.21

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

### Qwen3-14B IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-14B IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-14B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-14B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B IFB K100_AI(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-14B \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B-Channel-INT8-w8a8 IFB BW100(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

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

### Qwen3-14B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-14B-Channel-INT8-w8a8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B IFB BW1100(96G) mlx TP2EP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B IFB BW1000(64G) mlx TP2EP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B IFB BW100(64G) mlx TP2EP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B IFB K100_AI(64G) mlx TP2EP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Channel-INT8-w8a8 IFB BW1100(96G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-32B IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-32B IFB BW100(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-32B IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.21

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

### Qwen3-32B IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240
```

### Qwen3-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e5m2 \
  --max-num-batched-tokens 10240
```

### Qwen3-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-32B IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-32B \
  -tp 1 \
  --trust-remote-code \
  --kv-cache-dtype fp8_e4m3 \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B IFB BW1000(64G) mlx TP2 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-32B IFB K100_AI(64G) mlx TP2 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-32B \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-32B.w8a8 IFB K100_AI(64G) mlx TP4 4x vLLM 0.21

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

### Qwen3-32B.w8a8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18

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

### Qwen3-32B.w8a8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18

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

### Qwen3-32B.w8a8 IFB K100_AI(64G) mlx TP4 4x vLLM 0.18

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1000(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW100(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507 IFB K100_AI(64G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 IFB BW1000(64G) mlx TP2 2x vLLM 0.21

```bash
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 IFB K100_AI(64G) mlx TP2 2x vLLM 0.21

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1100(144G) mlx TP1 1x vLLM 0.18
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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1000(64G) mlx TP2 2x vLLM 0.18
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

### Qwen3-30B-A3B-Instruct-2507 IFB K100_AI(64G) mlx TP2 2x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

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

### Qwen3-30B-A3B-Instruct-2507 IFB BW1000(64G) mlx TP2 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1
vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend aiter
```

### Qwen3-30B-A3B-Instruct-2507 IFB K100_AI(64G) mlx TP2 2x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507 \
  -tp 2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-30B-A3B-Instruct-2507 IFB BW1000(64G) mlx TP2 2x vLLM 0.15

```bash
export VLLM_USE_PD_SPLIT=0

vllm serve Qwen/Qwen3-30B-A3B \
  -tp 2 \
  --trust-remote-code \
  --dtype float16 \
  --disable-cascade-attn \
  -cc '{"pass_config": {"fuse_act_quant": false}, "custom_ops": ["all"]}'
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1100(96G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1000(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB K100_AI(64G) mlx TP1 1x vLLM 0.28.1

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

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1100(144G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1000(64G) mlx TP1 1x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp  1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18

```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin 
```

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1100(144G) mlx TP1 1x vLLM 0.18-hotfix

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

### Qwen3-30B-A3B-Instruct-2507-W8A8-INT8 IFB BW1000(64G) mlx TP1 1x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-30B-A3B-Instruct-2507-W8A8 \
  -tp 1 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --q slimquant_marlin \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(144G) mlx TP4EP4 4x vLLM 0.28.1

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(96G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-235B-A22B-Instruct-2507 (KV fp8_e5m2 TP8 PP2) IFB BW1000(64G) mlx TP8EP8PP2 16x vLLM 0.28.1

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

### Qwen3-235B-A22B-Instruct-2507 IFB K100_AI(64G) mlx TP8EP8PP2 16x vLLM 0.28.1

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(144G) mlx TP4 4x vLLM 0.21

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1000(64G) mlx TP8 8x vLLM 0.21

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

### Qwen3-235B-A22B-Instruct-2507 IFB K100_AI(64G) mlx TP8 8x vLLM 0.21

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
### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(144G) mlx TP4 4x vLLM 0.18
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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1000(64G) mlx TP8 8x vLLM 0.18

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(144G) mlx TP4 4x vLLM 0.18-hotfix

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1000(64G) mlx TP8 8x vLLM 0.18-hotfix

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

### Qwen3-235B-A22B-Instruct-2507 IFB BW1100(144G) mlx TP4 4x vLLM 0.15

```bash

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --dtype float16 \
  --trust-remote-code \
  -tp 4 \
  --disable-cascade-attn 
```

### Qwen3-235B-A22B-Instruct-2507 IFB BW1000(64G) mlx TP8 8x vLLM 0.15

```bash

vllm serve Qwen/Qwen3-235B-A22B-Instruct-2507 \
  --dtype float16 \
  --trust-remote-code \
  -tp 8 \
  --gpu-memory-utilization 0.95 \
  --max-model-len 40960 \
  --disable-cascade-attn
```

### Qwen3-235B-A22B-Instruct-2507 IFB K100_AI(64G) mlx TP8 8x vLLM 0.15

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

### Qwen3-Next-80B-A3B-Instruct IFB BW1100(96G) mlx TP4 4x vLLM 0.28.1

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

### Qwen3-Next-80B-A3B-Instruct IFB BW1000(64G) mlx TP4 4x vLLM 0.28.1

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


### Qwen3-Next-80B-A3B-Instruct IFB BW100(64G) mlx TP4 4x vLLM 0.28.1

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


### Qwen3-Next-80B-A3B-Instruct IFB K100_AI(64G) mlx TP4 4x vLLM 0.28.1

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

### Qwen3-Next-80B-A3B-Instruct IFB BW1100(144G) mlx TP4 4x vLLM 0.21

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

### Qwen3-Next-80B-A3B-Instruct IFB BW1000(64G) mlx TP4 4x vLLM 0.21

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

### Qwen3-Next-80B-A3B-Instruct IFB K100_AI(64G) mlx TP4 4x vLLM 0.21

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

### Qwen3-Coder-480B-A35B-Instruct-W8A8 IFB BW1100(96G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-Coder-480B-A35B-Instruct-W8A8 IFB BW1000(64G) mlx TP16EP16 16x vLLM 0.28.1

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

### Qwen3-Coder-480B-A35B-Instruct-W8A8 IFB K100_AI(64G) mlx TP16EP16 16x vLLM 0.28.1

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

### Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic IFB BW1100(96G) mlx TP8 8x vLLM 0.28.1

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

### Qwen3-Coder-480B-A35B-Instruct-FP8-Dynamic IFB BW1100(144G) mlx TP8 8x vLLM 0.21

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

### Qwen3-235B-A22B IFB BW1100(96G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-235B-A22B IFB BW1000(64G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-235B-A22B IFB BW100(64G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-235B-A22B IFB K100_AI(64G) mlx TP8EP8 8x vLLM 0.28.1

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

### Qwen3-235B-A22B IFB BW1100(144G) mlx TP4 4x vLLM 0.21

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

### Qwen3-235B-A22B IFB BW1000(64G) mlx TP8 8x vLLM 0.21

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

### Qwen3-235B-A22B IFB K100_AI(64G) mlx TP8 8x vLLM 0.21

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

### Qwen3-235B-A22B IFB BW1100(144G) mlx TP4 4x vLLM 0.18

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

### Qwen3-235B-A22B IFB BW1000(64G) mlx TP8 8x vLLM 0.18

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

### Qwen3-235B-A22B IFB K100_AI(64G) mlx TP8 8x vLLM 0.18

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x vLLM 0.28.1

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1100(96G) mlx TP4 4x vLLM 0.28.1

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP4EP4PP2 8x vLLM 0.28.1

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW100(64G) mlx TP4EP4PP2 8x vLLM 0.28.1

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP4EP4PP2 8x vLLM 0.28.1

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x vLLM 0.21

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP4 4x vLLM 0.21

```bash

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp  4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP4 4x vLLM 0.21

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8  \
  -tp  2 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP4 4x vLLM 0.18
```bash
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp  4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --max-model-len 40960 \
  --gpu-memory-utilization 0.95
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB K100_AI(64G) mlx TP4 4x vLLM 0.18

```bash
export VLLM_HCU_USE_CUSTOM_QUANTIZATION_GEMM=0
export VLLM_HCU_USE_CUSTOM_OPS=0

vllm serve hygon/Qwen3-235B-A22B-Channel-INT8-w8a8 \
  -tp 4 \
  --gpu-memory-utilization 0.9 \
  --trust-remote-code \
  --max-num-batched-tokens 10240
```

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1100(144G) mlx TP2 2x vLLM 0.18-hotfix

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

### Qwen3-235B-A22B-Channel-INT8-w8a8 IFB BW1000(64G) mlx TP4 4x vLLM 0.18-hotfix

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

### Qwen3-235B-A22B-Channel-FP8-w8a8 IFB BW1100(96G) mlx TP4 4x vLLM 0.28.1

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

### Qwen3-235B-A22B-FP8-Channelwise IFB BW1100(144G) mlx TP4 4x vLLM 0.21

```bash
vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM \
  --moe-backend triton
```

### Qwen3-235B-A22B-FP8-Channelwise IFB BW1100(144G) mlx TP4 4x vLLM 0.18
```bash
export VLLM_HCU_USE_PD_SPLIT=1
export VLLM_HCU_USE_CUSTOM_FLASH_ATTN=1

vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 
```

### Qwen3-235B-A22B-FP8-Channelwise IFB BW1100(144G) mlx TP4 4x vLLM 0.18-hotfix

```bash
export VLLM_HCU_USE_PD_SPLIT=1

vllm serve Qwen/Qwen3-235B-A22B-FP8-Channelwise \
  -tp 4 \
  --trust-remote-code \
  --max-num-batched-tokens 10240 \
  --kv-cache-dtype fp8_e4m3 \
  --attention-backend FLASH_ATTN_CUSTOM
```

### Qwen3-235B-A22B-FP8-Channelwise IFB BW1100(144G) mlx TP4 4x vLLM 0.15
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
