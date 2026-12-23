# DeepSeek-V4.1 on vLLM

## 模型简介

DeepSeek-V4.1 是 DeepSeek 系列大语言模型，本文档提供其在 vLLM 上的部署示例。

## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/DeepSeek-V4.1-Flash-1017-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/DeepSeek-V4.1-Flash-1017-Channel-INT4-w4a8) | INT4 W4A8 | [0.33.0](../custom_docker_images.md) | BW1100 | 96G | 16 | CP8EP8+DP8EP8 | mlx | [**`>_`**](#deepseek-v41-flash-1017-channel-int4-w4a8-int4-w4a8-vllm-0330-bw1100-96g-16x-cp8ep8dp8ep8-mlx) |

## 启动命令

### DeepSeek-V4.1-Flash-1017-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.33.0 BW1100 96G 16x CP8EP8+DP8EP8 mlx

按实际环境调整 IP、端口、`ibs61` 和 [IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。EPLB 配置参考 [Static EPLB](../../optimization/static-eplb-vllm.md)，`expert_map_path` 填写实际 `eplb.json` 文件路径。

#### Prefill

```bash
export HCU_ADAPTER_HOST=vllm
export VLLM_PLUGINS=hcu_adapter
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export VLLM_ENGINE_READY_TIMEOUT_S=3600
export PYTHONNOUSERSITE=1
export VLLM_USE_V2_MODEL_RUNNER=1
export GLOO_SOCKET_IFNAME=ibs61
export NCCL_SOCKET_IFNAME=ibs61
export NCCL_IB_HCA=mlx5_0
export VLLM_HOST_IP="<P_ip>"
export VLLM_MOONCAKE_BOOTSTRAP_PORT="<BOOTSTRAP_PORT>"
export VLLM_HCU_DSV41_MEGAMOE_FORWARD_POOL=1
export W4A8_HANG_FIX=1
export VLLM_ROCM_USE_AITER_MOE=0
export HSA_USERPTR_FOR_PAGED_MEM=0
export ROCSHMEM_GDR_DISABLE_XDP=1
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128

vllm serve hygon/DeepSeek-V4.1-Flash-1017-Channel-INT4-w4a8 \
  --served-model-name DeepSeek-V4.1-Flash-1017 \
  --host 0.0.0.0 \
  --port "<P_PORT>" \
  --renderer-num-workers 4 \
  --prefill-context-parallel-size 8 \
  --enable-expert-parallel \
  --all2all-backend deepep_high_throughput \
  --moe-backend deep_gemm_mega_moe \
  --language-model-only \
  --enforce-eager \
  --gpu-memory-utilization 0.90 \
  --block-size 64 \
  --max-model-len 204800 \
  --prefix-cache-retention-interval 8192 \
  --max-num-seqs 256 \
  --max-num-batched-tokens 32768 \
  --enable-prompt-tokens-details \
  --no-async-scheduling \
  --swa-bounded-replay \
  --enable-layer-split \
  --enable-auto-tool-choice \
  --reasoning-parser deepseek_v41 \
  --tool-call-parser deepseek_v41 \
  --speculative-config '{
    "method": "dspark",
    "num_speculative_tokens": 5,
    "enforce_eager": true,
    "moe_backend": "deep_gemm"
  }' \
  --engram-config '{
    "cpu_offload": true,
    "dp_shared_memory": false,
    "embedding_across_dp": false,
    "use_thp": false
  }' \
  --additional-config '{
    "hcu_static_eplb": {
      "num_redundant_experts": 64,
      "static_dispatch_policy": "locality_fair",
      "expert_map_path": "<CONFIG_DIR>/eplb.json"
    },
    "hcu_dsv41_w4a8_ht_fixed_capacity": true,
    "hcu_dsv41_w4a8_ht_sender_int8": true,
    "hcu_prefill_batch_wait_ms": 8
  }' \
  --kv-transfer-config '{
    "kv_connector": "HcuLayerSplitMooncakeConnector",
    "kv_connector_module_path": "hcu_vllm_das.mooncake_layer_split",
    "kv_role": "kv_producer",
    "kv_connector_extra_config": {
      "mooncake_protocol": "rdma",
      "device_name": "mlx5_0",
      "hcu_dspark_context": true
    }
  }'
```

#### Decode

```bash
export HCU_ADAPTER_HOST=vllm
export VLLM_PLUGINS=hcu_adapter
export HIP_VISIBLE_DEVICES=0,1,2,3,4,5,6,7
export VLLM_ENGINE_READY_TIMEOUT_S=3600
export GLOO_SOCKET_IFNAME=ibs61
export NCCL_SOCKET_IFNAME=ibs61
export NCCL_IB_HCA=mlx5_0
export VLLM_HOST_IP="<D_ip>"
export VLLM_HCU_USE_CUSTOM_OPS=1
export HIP_GRAPH_ACCUMULATE_DISPATCH=0
export GPU_MAX_HW_QUEUES=3
export DEEPEP_ENABLE_LL_LAYERED_OPT=1
export ROCSHMEM_BOOTSTRAP_TIMEOUT=1200
export ROCSHMEM_MAX_NUM_CONTEXTS=48
export ROCSHMEM_DISABLE_HDP_FLUSH=1
export NO_PROXY="127.0.0.1,localhost,<P_ip>,<D_ip>"
export no_proxy="$NO_PROXY"

vllm serve hygon/DeepSeek-V4.1-Flash-1017-Channel-INT4-w4a8 \
  --numa-bind \
  --api-server-count 8 \
  --served-model-name DeepSeek-V4.1-Flash-1017 \
  --tensor-parallel-size 1 \
  --data-parallel-size 8 \
  --enable-expert-parallel \
  --moe-backend deep_gemm \
  --all2all-backend deepep_low_latency \
  --gpu-memory-utilization 0.85 \
  --block-size 64 \
  --max-num-seqs 256 \
  --cudagraph-capture-sizes 6 12 18 24 30 36 42 48 60 72 84 96 108 120 144 168 192 216 240 252 \
  --max-model-len 524288 \
  --engram-config '{
    "cpu_offload": true,
    "dp_shared_memory": false,
    "embedding_across_dp": true
  }' \
  --speculative-config '{
    "method": "dspark",
    "num_speculative_tokens": 5,
    "moe_backend": "deep_gemm",
    "enable_adaptive_verification": false
  }' \
  --reasoning-parser deepseek_v41 \
  --enable-auto-tool-choice \
  --tool-call-parser deepseek_v41 \
  --skip-mm-profiling \
  --host 0.0.0.0 \
  --port "<D_PORT>" \
  --kv-transfer-config '{
    "kv_connector": "HcuLayerSplitMooncakeConnector",
    "kv_connector_module_path": "hcu_vllm_das.mooncake_layer_split",
    "kv_role": "kv_consumer",
    "kv_load_failure_policy": "fail",
    "kv_connector_extra_config": {
      "mooncake_protocol": "rdma",
      "device_name": "mlx5_0",
      "hcu_dspark_context": true
    }
  }'
```

#### Proxy

在 Decode 节点下载 [pd_proxy.py](./scripts/deepseek-v4.1/pd_proxy.py)，确保 Prefill 的服务端口、Bootstrap 端口和 Decode 的服务端口均可跨节点访问。

```bash
python -u pd_proxy.py \
  --prefill "http://<P_ip>:<P_PORT>" "<BOOTSTRAP_PORT>" \
  --decode "http://<D_ip>:<D_PORT>" \
  --host 127.0.0.1 \
  --port "<PROXY_PORT>"
```

## API 调用

### PD 分离

```bash
curl "http://127.0.0.1:<PROXY_PORT>/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{"model": "DeepSeek-V4.1-Flash-1017", "messages": [{"role": "user", "content": "你好"}], "max_tokens": 128, "stream": true}'
```
