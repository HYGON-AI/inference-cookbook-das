| 框架 | 版本号 | 适用硬件 | 网卡类型 | 推荐镜像 |
| --- | --- | --- | --- | --- |
| vLLM | 0.15 | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm:0.15.1-ubuntu22.04-dtk26.04-py3.10` |
| vLLM | 0.18 | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm:0.18.1-ubuntu22.04-dtk26.04-py3.10` |
| vLLM | 0.18-hotfix | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:vllm0.18.1-hotfix-ubuntu22.04-dtk2604-py3.10` |
| vLLM | 0.21 | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm:0.21.0-ubuntu22.04-dtk2604-py3.10` |
| vLLM | 0.28.1 | BW1100 / BW1000 / BW100 / K100_AI | mlx / shca | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm:0.28.1-ubuntu22.04-dtk2610-py3.12` |
| vLLM | 0.28.1 | BW1000 | shca(sf_b075) | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm:0.28.1-ubuntu22.04-dtk2610-py3.12-sf_b075` |
| vLLM-Omni | 0.29.0 | BW1100 / BW1000 | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/vllm-omni:0.29.0-ubuntu22.04-dtk2610-py3.12` |
| SGLang | 0.5.10 | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.10rc0-ubuntu22.04-dtk26.04-py3.10` |
| SGLang | 0.5.12 | BW1100 / BW1000 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.12-ubuntu22.04-dtk2604-py3.10` |
| SGLang | 0.5.12 | scaleX40-3G | shca | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.12-ubuntu22.04-dtk26041-py3.10-scalex40-sf_b020` |
| SGLang | 0.5.18 | BW1100 / BW1000 / BW100 / K100_AI | mlx | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.18-ubuntu22.04-dtk26041-py3.10` |

*注：sf_b075 代指 Scalafabric 软件版本 b075*

> **Tips：** 更多镜像获取可见：[SourceFind 开发者平台](https://developer.sourcefind.cn/servicelist)
