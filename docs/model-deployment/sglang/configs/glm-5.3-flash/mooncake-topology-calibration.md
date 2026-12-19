# Mooncake RDMA 拓扑标定

在两台具有 RDMA 通信能力的节点上，使用 [calibrate_mooncake_topology.py](./calibrate_mooncake_topology.py) 测量 CPU/HIP 内存与 RDMA 网卡之间的传输性能，生成 Mooncake 拓扑配置。

在 Prefill 节点和 Decode 主节点各放一份脚本，确认 CPU/HIP 编号及 RDMA 网卡名称一致。按实际网卡调整 `MC_TE_FILTERS`，以下以 8 个 RDMA 端口为例。

## Decode 主节点（目标端）

启动后保持运行。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py
```

## Prefill 节点（源端）

在 Mooncake Store 的脚本目录执行，将 `192.0.2.20` 替换为 Decode 主节点的数据面 IP，`mc-results` 使用新的输出目录。

```bash
MC_TE_FILTERS=mlx5_0,mlx5_1,mlx5_2,mlx5_3,mlx5_4,mlx5_5,mlx5_8,mlx5_9 python3 calibrate_mooncake_topology.py 192.0.2.20 -o ./mc-results && \
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

仅在完整标定成功后使用生成的 `topo_mooncake.json`。若只生成 `.partial.json`，排查失败项后重新标定。标定结束后在 Decode 主节点按 Ctrl+C 退出。

## shca 网卡示例

以下为 4 个 shca 网卡的 `topo_mooncake.json` 示例。请根据实际硬件标定生成。

```json
{
  "cpu:0": [["shca_0"], ["shca_1", "shca_2", "shca_3"]],
  "cpu:1": [["shca_1"], ["shca_0", "shca_2", "shca_3"]],
  "cpu:2": [["shca_0"], ["shca_1", "shca_3", "shca_2"]],
  "cpu:3": [["shca_0"], ["shca_1", "shca_3", "shca_2"]],
  "cpu:4": [["shca_2"], ["shca_3", "shca_0", "shca_1"]],
  "cpu:5": [["shca_3"], ["shca_2", "shca_0", "shca_1"]],
  "cpu:6": [["shca_2"], ["shca_3", "shca_1", "shca_0"]],
  "cpu:7": [["shca_2"], ["shca_3", "shca_0", "shca_1"]],
  "hip:0": [["shca_0"], ["shca_2", "shca_1", "shca_3"]],
  "hip:1": [["shca_1"], ["shca_0", "shca_2", "shca_3"]],
  "hip:2": [["shca_0"], ["shca_1", "shca_3", "shca_2"]],
  "hip:3": [["shca_1"], ["shca_3", "shca_0", "shca_2"]],
  "hip:4": [["shca_2"], ["shca_0", "shca_3", "shca_1"]],
  "hip:5": [["shca_3"], ["shca_2", "shca_0", "shca_1"]],
  "hip:6": [["shca_2"], ["shca_3", "shca_0", "shca_1"]],
  "hip:7": [["shca_3"], ["shca_1", "shca_2", "shca_0"]]
}
```

在 Decode 主节点的脚本目录启动目标端（以 `/mnt` 为例）。

```bash
cd /mnt
MC_TE_FILTERS=shca_0,shca_1,shca_2,shca_3 python3 calibrate_mooncake_topology.py
```

在 Prefill 节点的 Mooncake Store 脚本目录执行，将 `192.0.2.20` 替换为 Decode 主节点的数据面 IP。

```bash
cd /mnt
MC_TE_FILTERS=shca_0,shca_1,shca_2,shca_3 python3 calibrate_mooncake_topology.py 192.0.2.20 -o ./mc-results && \
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

将生成的 `topo_mooncake.json` 与 [ep_config.json](./ep_config.json) 放在 Prefill 节点的 Mooncake Store 脚本目录。
