| 框架 | 版本号 | 适用硬件 | 网卡类型 | 支持的模型 | 推荐镜像 |
| --- | --- | --- | --- | --- | --- |
| SGLang | custom | BW1100 | mlx | hygon/DeepSeek-V4.1-Flash-1214-Channel-FP8-w8a8 | `docker pull 42.228.13.241:5000/hcu/base_env/sglang:0.5.22-ubuntu22.04-dtk2610-py3.12-20261215-2203` |
| SGLang | 0.5.18 | BW1100 | mlx | hygon/GLM-5.3-Flash-Channel-FP8-w8a8<br>hygon/GLM-5.3-Flash-W8A8-INT8<br>hygon/GLM-5.3-Flash-W4A8-INT4 | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:sglang0.5.18-ubuntu22.04-dtk26041-py3.10-20261210-1421-glm53-flash` |
| SGLang | 0.5.18 | YH32 | mlx | hygon/GLM-5.3-Flash-Channel-FP8-w8a8 | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:sglang0.5.18-ubuntu22.04-dtk26041-py3.10-20261210-1421-glm53-flash` |
| SGLang | 0.5.18 | BW1000 | shca(sf_b075) | hygon/GLM-5.3-Flash-W4A8-INT4 | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:sglang0.5.18-ubuntu22.04-dtk26041-py3.10-sf_b075-20261210-1421-glm53-flash` |
| SGLang | 0.5.18 | BW1000 | shca(sf_b075) | hygon/Hy4-preview-Channel-INT4-w4a8 | `docker pull 10.16.1.152:5000/jenkins/model_test_env/sglang:0.5.18-ubuntu22.04-dtk26041-py3.10-sf_b075-20261027-0342` |
| SGLang | 0.5.18 | BW1100 | mlx | hygon/DeepSeek-V4.1-Flash-1017-Channel-FP8-w8a8 | `docker pull harbor.sourcefind.cn:5443/hcu/admin/base/custom:sglang0.5.18-ubuntu22.04-dtk26041-py3.10-20261218-1237-dpskv4.1-flash-1017-fp8` |
| SGLang | 1.0.1 | BW1000 | 无要求 | MiniMaxAI/MiniMax-H3-Image | `docker pull 42.228.13.241:5000/hcu/base_env/sglang:1.0.0.dev0-ubuntu22.04-dtk2610-py3.12-sf_b090-20261222-2204` |
