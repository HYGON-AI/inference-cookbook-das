# MAGI-2-preview on vLLM-Omni

## 模型简介

MAGI-2-preview 是支持文本生成视频、图像生成视频及同步音频生成的多模态模型。本文提供 BW1000 上基于 vLLM-Omni 的单机在线服务部署与 API 调用示例。

## 模型列表

| 模型权重 | 量化方式 | vLLM-Omni 版本 | 推荐硬件 | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- |
| [sand-ai/MAGI-2-preview](https://huggingface.co/sand-ai/MAGI-2-preview) | BF16 | 0.33.0rc1 定制版 | BW1000 | 8 | IFB（在线服务） | [**`>_`**](#magi-2-preview-ifb-bw1000-8x-vllm-033) |
|  | BF16 | 0.33.0rc1 定制版 | BW1000 | 4 | IFB（在线服务） | [**`>_`**](#magi-2-preview-ifb-bw1000-4x-vllm-033) |

## 部署准备

### 运行环境

使用匹配 BW1000/gfx936 的 DTK 26.10、Python 3.12、PyTorch 2.13、vLLM 0.33 定制环境，预装 vLLM-Omni、DCU FlashAttention、HCU plugin、Triton、ffmpeg 与媒体依赖。保留供应商设备库版本。

框架需包含 MAGI-2 的原生 FA、causal convolution 局部回退、CPU pin CLI、区域编译及 DLO 驻留能力。本文对应源码快照为 `63760ee1f1d9fd0020246f6be6f44982e6845c39`；截至 2026-11-27 的记录，该快照尚未推送，公开镜像发布标识待补充。当前以供应商提供的已集成环境为前提，不将该哈希作为可直接下载的公开版本。

### 模型权重

从模型卡下载完整权重，本文以容器内 `/models/MAGI-2-preview` 为例，请替换为实际目录。至少保留 `preview/`、`text_encoder/`、`vae/`、`turbo_vae/` 和 `stable-audio-open-1.0/`，约 274 GiB；另需预留编译缓存空间。本文场景不使用 1080p refiner。

### 方案选择

- 八卡：TP1/SP8，40 层 DiT 在当前请求去噪阶段驻留，decode 前释放；CPU prepack=0。适用于 272p 与 540p，避免八份全模型 CPU 预打包缓存。
- 四卡：TP1/SP4，采用 CPU 预打包，优先此前验证的 272p 短请求场景；每 worker 64 GiB 数据预算，四份缓存最高 256 GiB，不能视为整机内存上限。历史测试使用约 503 GiB 主机，整机运行期占用约 358 GiB。四卡 540p 未在本文验证。

启动前确认设备空闲、主机内存充足。八卡与四卡启动命令二选一；服务默认监听本机 8000 端口。

## 启动 Server

两组命令分别对齐各自的已验证配置，并显式设置选卡、prepack、驻留层数、timeout 和优化开关，避免继承另一方案的设置。八卡对齐 2026-11-27 的 100 步优化配置（MoE/mHC=1），四卡对齐 2026-11-18 的全 CPU 预打包短请求配置（MoE/mHC=0）。它们的提示词、权重管理策略和实验日期不同，不作强缩放比较，也不称为所有负载的全局最优。

启动前准备以下目录，或将两组命令中的路径改为本机实际目录：

- `/opt/magi2/rocblas-tuned`：供应商提供或使用匹配 DTK 在本机调优生成的完整 rocBLAS 库目录。该库不由 cookbook 下载或生成；必须先取得，再设置 `ROCBLAS_TENSILE_LIBPATH`。使用默认库时不能引用 tuned 配置的性能。
- `/data/cache/magi2-inductor`：可写的持久编译缓存目录，需挂载至容器并预先创建；性能计时排除首次读取、编译和预热，缓存不保证跨设备栈复用。

八卡所需框架包含 `63760ee1f`、`e0de75e1` 及前置修改；请使用供应商集成版本，不通过 cookbook patch 或外置入口补齐。源码中的两个优化默认关闭，但下列八卡主示例明确开启，以对齐本次优化配置。它们仍属实验选项，视频/音频感知质量未完成全面验收。

### MAGI-2-preview IFB BW1000 8x vLLM 0.33

```bash
export MAGI2_ROCM_TWO_STAGE_MOE=1
export MAGI2_ROCM_MHC_STREAM_MIX=1
export MAGI2_DETERMINISTIC=0
export TORCHINDUCTOR_CACHE_DIR=/data/cache/magi2-inductor
export ROCBLAS_TENSILE_LIBPATH=/opt/magi2/rocblas-tuned
export OMP_NUM_THREADS=8
export VLLM_CUDART_SO_PATH=/opt/dtk/cuda/cuda-12/targets/x86_64-linux/lib/libcudart.so
export HF_HUB_OFFLINE=1
export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=5400
export VLLM_OMNI_DLO_DP_WAVE_TIMEOUT=5400
export VLLM_OMNI_DLO_PIN_STAGING_MEMORY=1
export VLLM_OMNI_DLO_DEFER_PREFETCH=1
export TORCHINDUCTOR_COMPILE_THREADS=1
unset TORCH_LOGS
export CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export VLLM_OMNI_DLO_CPU_PREPACK_GIB=0

vllm serve /models/MAGI-2-preview \
  --omni \
  --no-pin-cpu-memory \
  --model-class-name Magi2Pipeline \
  --num-gpus 8 \
  --tensor-parallel-size 1 \
  --ulysses-degree 8 \
  --enable-distributed-layerwise-offload \
  --dlo-no-use-allgather \
  --dlo-resident-layers 40 \
  --custom-pipeline-args '{"magi2_aux_staging_buffer_mb":128}' \
  --host 127.0.0.1
```

### MAGI-2-preview IFB BW1000 4x vLLM 0.33

```bash
export MAGI2_ROCM_TWO_STAGE_MOE=0
export MAGI2_ROCM_MHC_STREAM_MIX=0
export MAGI2_DETERMINISTIC=0
export TORCHINDUCTOR_CACHE_DIR=/data/cache/magi2-inductor
export ROCBLAS_TENSILE_LIBPATH=/opt/magi2/rocblas-tuned
export OMP_NUM_THREADS=8
export VLLM_CUDART_SO_PATH=/opt/dtk/cuda/cuda-12/targets/x86_64-linux/lib/libcudart.so
export HF_HUB_OFFLINE=1
export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=3600
export VLLM_OMNI_DLO_DP_WAVE_TIMEOUT=3600
export VLLM_OMNI_DLO_PIN_STAGING_MEMORY=1
export VLLM_OMNI_DLO_DEFER_PREFETCH=1
export TORCHINDUCTOR_COMPILE_THREADS=1
export TORCH_LOGS=recompiles
export CUDA_VISIBLE_DEVICES=0,1,2,3
export HIP_VISIBLE_DEVICES=0,1,2,3
export VLLM_OMNI_DLO_CPU_PREPACK_GIB=64

vllm serve /models/MAGI-2-preview \
  --omni \
  --no-pin-cpu-memory \
  --model-class-name Magi2Pipeline \
  --num-gpus 4 \
  --tensor-parallel-size 1 \
  --ulysses-degree 4 \
  --enable-distributed-layerwise-offload \
  --dlo-no-use-allgather \
  --dlo-resident-layers 0 \
  --custom-pipeline-args '{"magi2_aux_staging_buffer_mb":128}' \
  --host 127.0.0.1
```

服务就绪后检查：

```bash
curl --fail --noproxy '*' http://127.0.0.1:8000/health
```

## API 调用

### 文本生成视频（272p）

同步接口返回二进制 MP4，包含视频和音轨。以下生成 10 秒、125 帧、12.5 fps 的视频：

```bash
curl --fail-with-body --noproxy '*' --max-time 5400 \
  http://127.0.0.1:8000/v1/videos/sync \
  -F 'prompt=A red fox walks through fresh snow while wind moves the pine branches.' \
  -F seconds=10 -F size=448x256 -F num_frames=125 -F fps=12.5 \
  -F num_inference_steps=100 -F seed=42 \
  -F 'extra_params={"resolution":"272p"}' \
  -o magi2-t2v.mp4
```

首次连通性检查可将 `num_inference_steps` 改为 1；该设置用于功能检查。

### 图像生成视频（540p，八卡）

准备本地参考图片 `input.jpeg`，使用 `input_reference` 上传：

```bash
curl --fail-with-body --noproxy '*' --max-time 5400 \
  http://127.0.0.1:8000/v1/videos/sync \
  -F 'prompt=A girl walks from a misty forest to a bright clearing overlooking the ocean.' \
  -F 'input_reference=@input.jpeg;type=image/jpeg' \
  -F seconds=10 -F size=896x512 -F num_frames=125 -F fps=12.5 \
  -F num_inference_steps=100 -F seed=42 \
  -F 'extra_params={"resolution":"540p"}' \
  -o magi2-i2v.mp4
```

540p 文生视频使用相同请求并删除 `input_reference`；272p 图生视频将 `size` 改为 `448x256`，`resolution` 改为 `272p`。先确认 HTTP 成功，再播放或完整解码 MP4，核对尺寸、125 帧、12.5 fps 和 44.1 kHz 音轨。

## 关键配置说明

| 配置 | 作用 |
| --- | --- |
| `--tensor-parallel-size 1`、`--ulysses-degree 4/8` | 使用序列并行分摊 token，配合 rank-local DLO 加载权重。 |
| `--dlo-resident-layers 40` | 八卡 DiT 在每请求的去噪 steps 间驻留，decode 前释放，不跨请求保留。 |
| `--no-pin-cpu-memory` | CPU 权重主副本保持 pageable；不关闭独立启用的有界 pinned staging 或 CPU prepack cache。 |
| `VLLM_OMNI_DLO_CPU_PREPACK_GIB` | 每 worker 的 CPU 预打包数据预算，四卡为 64，八卡为 0。 |
| `VLLM_OMNI_DLO_PIN_STAGING_MEMORY=1` | 启用有界锁页暂存。 |
| `VLLM_OMNI_DLO_DEFER_PREFETCH=1` | 延后 mmap 预取，配合有界暂存。 |
| `magi2_aux_staging_buffer_mb=128` | 辅助组件使用有界暂存搬运权重。 |
| `VLLM_CUDART_SO_PATH` | 指向供应商环境内 CUDA runtime 兼容库，路径需与实际环境一致。 |

## 注意事项

- 首次读取权重和区域编译耗时较长。保持原生区域编译开启，避免添加 `--enforce-eager`；可用 `TORCH_LOGS=recompiles,graph_breaks` 诊断，配置日志本身不代表实际图已执行。
- 主机内存需包含 CPU cache、mmap 页缓存、辅助组件与 staging；同时监控设备显存和主机 `MemAvailable`。不要将四卡的 64 GiB/worker 全量预打包直接推广到八卡。
- 八卡主示例在 worker 创建前已将 MoE/mHC 设为 1、确定性模式设为 0；四卡历史短请求配置明确设为 0。源码默认关闭与本次部署显式开启需区分。八卡设为 0 并重新创建 worker 可回退，但回退后不能引用开启配置的性能。四卡开启新优化后的性能尚无对应受控实测。
- 两阶段 MoE 的 route 输出和 hidden scratch 各有 1 GiB 独立预算，超限或不支持输入会回退原路径；这不是整模型显存上限。
- 匹配 DTK 的 tuned rocBLAS 是性能调优依赖，可由供应商提供或在本机生成，通过 `ROCBLAS_TENSILE_LIBPATH` 指向实际完整库目录。默认库可用于功能部署，不承诺复现实验耗时，也不要跨 DTK 复制配置。
