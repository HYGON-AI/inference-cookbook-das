# Mooncake RDMA 拓扑标定

Mooncake Store 可通过 `topo_mooncake.json` 为各 CPU NUMA 节点和 HIP 设备选择首选 RDMA 网卡。标定脚本在两端运行传输测试，按实测带宽生成拓扑。

## 标定准备

将 [calibrate_mooncake_topology.py](../model-deployment/sglang/scripts/calibrate_mooncake_topology.py) 放到源端和目标端的部署容器中。确认两端可以通过 RDMA 数据面互通，并使用一致的 CPU NUMA 编号、HIP 设备编号和网卡名称。将两端用于标定的 RDMA 网卡名称以逗号分隔，填入 `<RDMA_DEVICES>`。

## 生成拓扑配置

在目标端启动标定服务，保持运行。

```bash
MC_TE_FILTERS="<RDMA_DEVICES>" python3 calibrate_mooncake_topology.py
```

在源端运行标定。将 `<TARGET_IP>` 替换为目标端的数据面 IP，并使用尚未创建的结果目录。

```bash
MC_TE_FILTERS="<RDMA_DEVICES>" python3 calibrate_mooncake_topology.py "<TARGET_IP>" -o ./mc-results && \
  cp ./mc-results/topology-best.json ./topo_mooncake.json
```

若只生成 `topology-best.partial.json`，查看 `mc-results/report.md`，解决失败项后重新标定。标定结束后，在目标端按 Ctrl+C 退出。

## 使用拓扑配置

将生成的 `topo_mooncake.json` 放到 Mooncake Store 容器可读的配置目录，并将 `MC_CUSTOM_TOPO_JSON` 设为该文件的路径。
