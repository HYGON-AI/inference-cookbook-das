# Mooncake RDMA 拓扑标定

Mooncake Store 可通过 `topo_mooncake.json` 为各 CPU NUMA 节点和 HIP 设备选择首选 RDMA 网卡。标定脚本在两端运行传输测试，按实测带宽生成拓扑。

## 标定准备

将 [calibrate_mooncake_topology.py](../model-deployment/sglang/scripts/calibrate_mooncake_topology.py) 放到两端的部署容器中。用 `ls /sys/class/infiniband` 查看网卡名，选出两端都能使用的 RDMA 网卡。两端应使用一致的 CPU NUMA 编号、HIP 设备编号和网卡列表。

## 生成拓扑配置

在目标端进入脚本所在目录，复制以下命令。按提示输入网卡名，例如 `mlx5_0,mlx5_1`。看到「目标端已就绪」后保持终端运行。

```bash
read -r -p '参与标定的 RDMA 网卡（逗号分隔）: ' rdma_devices &&
  [ -n "$rdma_devices" ] &&
  MC_TE_FILTERS="$rdma_devices" python3 calibrate_mooncake_topology.py
```

在源端进入脚本所在目录，复制以下命令。输入和目标端相同的网卡列表，再输入目标端的 RDMA 数据面 IP。`mc-results` 须为新目录。

```bash
read -r -p '参与标定的 RDMA 网卡（逗号分隔）: ' rdma_devices &&
  read -r -p '目标端的 RDMA 数据面 IP: ' target_ip &&
  [ -n "$rdma_devices" ] && [ -n "$target_ip" ] &&
  MC_TE_FILTERS="$rdma_devices" python3 calibrate_mooncake_topology.py "$target_ip" -o ./mc-results &&
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

若只生成 `topology-best.partial.json`，查看 `mc-results/report.md`，解决失败项后重新标定。标定结束后，在目标端按 Ctrl+C 退出。

## 使用拓扑配置

将生成的 `topo_mooncake.json` 放到 Mooncake Store 容器可读的配置目录，并将 `MC_CUSTOM_TOPO_JSON` 设为该文件的路径。
