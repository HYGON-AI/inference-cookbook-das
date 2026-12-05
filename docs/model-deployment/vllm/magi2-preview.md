# MAGI-2-preview on vLLM-Omni

## 模型简介

MAGI-2-preview 是支持文本生成视频、图像生成视频及同步音频生成的多模态模型。本文提供 BW1000 上基于 vLLM-Omni 的单机在线服务部署与 API 调用示例。

## 模型列表

| 模型权重 | 量化方式 | vLLM-Omni 版本 | 推荐硬件 | 显存&nbsp;(GB) | 卡数 | 部署方式 | 启动命令 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [sand-ai/MAGI-2-preview](https://huggingface.co/sand-ai/MAGI-2-preview) | BF16 | 0.33.0rc1 | BW1000 | 64G | 8 | IFB（在线服务） | [**`>_`**](#magi-2-preview-ifb-bw1000-8x-vllm-033) |
|  | BF16 | 0.33.0rc1 | BW1000 | 64G | 4 | IFB（在线服务） | [**`>_`**](#magi-2-preview-ifb-bw1000-4x-vllm-033) |

### MAGI-2-preview IFB BW1000 8x vLLM 0.33

八卡：TP1/SP8，40 层 DiT 在当前请求去噪阶段驻留，decode 前释放；CPU prepack=0。适用于 272p 与 540p，避免八份全模型 CPU 预打包缓存。

```bash
export MAGI2_ROCM_TWO_STAGE_MOE=1
export MAGI2_ROCM_MHC_STREAM_MIX=1
export MAGI2_DETERMINISTIC=0
export OMP_NUM_THREADS=8
export VLLM_CUDART_SO_PATH=/opt/dtk/cuda/cuda-12/targets/x86_64-linux/lib/libcudart.so
export HF_HUB_OFFLINE=1
export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=5400
export VLLM_OMNI_DLO_DP_WAVE_TIMEOUT=5400
export VLLM_OMNI_DLO_PIN_STAGING_MEMORY=1
export VLLM_OMNI_DLO_DEFER_PREFETCH=1
export TORCHINDUCTOR_COMPILE_THREADS=1
export CUDA_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export VLLM_OMNI_DLO_CPU_PREPACK_GIB=0

vllm serve sand-ai/MAGI-2-preview \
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

四卡：TP1/SP4，采用 CPU 预打包;每 worker 64 GiB 数据预算，四份缓存最高 256 GiB

```bash
export MAGI2_ROCM_TWO_STAGE_MOE=0
export MAGI2_ROCM_MHC_STREAM_MIX=0
export MAGI2_DETERMINISTIC=0
export OMP_NUM_THREADS=8
export VLLM_CUDART_SO_PATH=/opt/dtk/cuda/cuda-12/targets/x86_64-linux/lib/libcudart.so
export HF_HUB_OFFLINE=1
export VLLM_OMNI_VIDEO_SYNC_TIMEOUT=3600
export VLLM_OMNI_DLO_DP_WAVE_TIMEOUT=3600
export VLLM_OMNI_DLO_PIN_STAGING_MEMORY=1
export VLLM_OMNI_DLO_DEFER_PREFETCH=1
export TORCHINDUCTOR_COMPILE_THREADS=1
export CUDA_VISIBLE_DEVICES=0,1,2,3
export HIP_VISIBLE_DEVICES=0,1,2,3
export VLLM_OMNI_DLO_CPU_PREPACK_GIB=64

vllm serve sand-ai/MAGI-2-preview \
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

- 主机内存需包含 CPU cache、mmap 页缓存、辅助组件与 staging；同时监控设备显存和主机 `MemAvailable`。不要将四卡的 64 GiB/worker 全量预打包直接推广到八卡。

- 两阶段 MoE 的 route 输出和 hidden scratch 各有 1 GiB 独立预算，超限或不支持输入会回退原路径；这不是整模型显存上限。
