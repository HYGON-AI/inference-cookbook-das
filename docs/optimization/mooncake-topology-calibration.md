# Mooncake RDMA 拓扑标定

在两台具有 RDMA 通信能力的节点上，使用 [calibrate_mooncake_topology.py](../model-deployment/sglang/configs/glm-5.3-flash/calibrate_mooncake_topology.py) 测量 CPU/HIP 内存与 RDMA 网卡之间的传输性能，生成 Mooncake 拓扑配置。

两端使用同一份脚本，确认 CPU/HIP 编号及 RDMA 网卡名称一致。按实际网卡调整 `MC_TE_FILTERS`，以下以 8 个 RDMA 端口为例。

## 目标端（node2）

启动后保持运行。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py
```

## 源端（node1）

在 Mooncake Store 的脚本目录执行，将 `192.0.2.20` 替换为 node2 的数据面 IP，`mc-results` 使用新的输出目录。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py 192.0.2.20 -o ./mc-results && \
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

仅在完整标定成功后使用生成的 `topo_mooncake.json`。若只生成 `.partial.json`，排查失败项后重新标定。标定结束后在 node2 按 Ctrl+C 退出。
