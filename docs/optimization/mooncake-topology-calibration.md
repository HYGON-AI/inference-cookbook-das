# Mooncake RDMA 拓扑标定

BW1000 的 Mooncake Store 可使用 `topo_mooncake.json` 选择各 CPU NUMA 节点和 HIP 设备的首选 RDMA 网卡。通过双端实测带宽生成该配置。

## 标定准备

将 [calibrate_mooncake_topology.py](../model-deployment/sglang/scripts/calibrate_mooncake_topology.py) 放到两端部署容器中。使用能互通的 RDMA 数据面，确认两端的 CPU NUMA 编号、HIP 编号和 `MC_TE_FILTERS` 中的网卡名称一致。示例使用八个 mlx 端口，按实际设备调整两端列表。

## 生成拓扑配置

在目标端启动标定服务，保持运行。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py
```

在源端 Mooncake Store 的工作目录中运行。将 `<D_node0_ip>` 替换为标定目标的数据面 IP，`mc-results` 使用新目录。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py "<D_node0_ip>" -o ./mc-results && \
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

若只生成 `topology-best.partial.json`，按 `mc-results/report.md` 排查失败项后重新标定。标定结束后，在目标端按 Ctrl+C 退出。

## 使用拓扑配置

将 `topo_mooncake.json` 放到 Mooncake Store 容器可读的配置目录，并将 `MC_CUSTOM_TOPO_JSON` 设为该文件的路径。
