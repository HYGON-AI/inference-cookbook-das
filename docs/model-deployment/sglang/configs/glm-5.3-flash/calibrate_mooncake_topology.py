#!/usr/bin/env python3
# 两端各放一份本脚本，确认 CPU/HIP 编号和 RDMA 网卡名称一致。
# 1. 目标端 node2 先执行，等待就绪后保持运行
#    python3 calibrate_mooncake_topology.py
# 2. 源端 node1 在 mooncake_store.sh 所在目录执行（天龙使用 /mnt），将示例 IP 换成 node2 的数据面 IP，输出目录须为新目录
#    python3 calibrate_mooncake_topology.py 192.0.2.20 -o ./mc-results
# 3. 完整标定成功后，在 node1 同一目录执行
#    cp ./mc-results/topology-best.json ./topo_mooncake.json
#    以上命令均从脚本所在目录执行。不要使用 .partial.json。结束后在 node2 按 Ctrl+C。
"""Two-endpoint Mooncake topology calibration, like ib_write_bw.

Target: python3 calibrate_mooncake_topology.py
Source: python3 calibrate_mooncake_topology.py TARGET_IP

Each endpoint runs Mooncake transfers using HIP or NUMA memory.
"""

import argparse
import copy
import csv
import ctypes
import ctypes.util
import datetime as dt
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
import os
from pathlib import Path
import re
import signal
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from typing import Dict, List, Optional, Tuple

PROTOCOL_VERSION = 3
COUNTER_UNIT_BITS = 32.0
BITS_PER_GIGABIT = 1_000_000_000.0

class CalibrationError(RuntimeError):
    pass


def parse_mc_te_filters(value=None):
    """Mooncake comma-separated exact HCA names; empty means all devices."""
    value = os.environ.get("MC_TE_FILTERS", "") if value is None else value
    return list(dict.fromkeys(item.strip() for item in value.split(",") if item.strip()))


def select_filtered_hcas(available, filters=None):
    filters = parse_mc_te_filters() if filters is None else filters
    missing = sorted(set(filters) - set(available))
    if missing:
        raise ValueError("MC_TE_FILTERS 中的网卡不存在：" + ", ".join(missing))
    selected = set(filters)
    return sorted(name for name in available if not selected or name in selected)


def atomic_write_text(path, content):
    path = Path(path).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.parent / ("." + path.name + "." + uuid.uuid4().hex)
    descriptor = os.open(str(temporary), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            if path.exists():
                os.fchmod(stream.fileno(), path.stat().st_mode & 0o777)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def validate_topology(topology):
    if not isinstance(topology, dict) or not topology:
        raise ValueError("topology must be a non-empty JSON object")
    for location, groups in topology.items():
        if not re.fullmatch(r"(?:cpu|hip):[0-9]+", location):
            raise ValueError("invalid location: " + location)
        if not isinstance(groups, list) or len(groups) != 2:
            raise ValueError(location + ": expected [preferred, fallback]")
        names = []
        for group in groups:
            if not isinstance(group, list):
                raise ValueError(location + ": each HCA group must be an array")
            for name in group:
                if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.:-]+", name):
                    raise ValueError(location + ": invalid HCA name " + repr(name))
                names.append(name)
        if not groups[0]:
            raise ValueError(location + ": preferred HCA group is empty")
        if len(names) != len(set(names)):
            raise ValueError(location + ": duplicate HCA names")
    return topology


def byte_size(value):
    match = re.fullmatch(r"([0-9]+)\s*(B|KiB|MiB|GiB)?", str(value), re.IGNORECASE)
    if not match:
        raise ValueError("use bytes or a size such as 1MiB / 512MiB")
    powers = {"b": 0, "kib": 1, "mib": 2, "gib": 3}
    return int(match.group(1)) * 1024 ** powers[(match.group(2) or "B").lower()]


def rpc_port_is_allowed(port):
    return isinstance(port, int) and not isinstance(port, bool) and 1024 <= port <= 65535 and not 32768 <= port <= 60999


def rpc_port_range_is_allowed(port_min, port_max):
    return (
        rpc_port_is_allowed(port_min)
        and rpc_port_is_allowed(port_max)
        and port_min <= port_max
        and (port_max <= 32767 or port_min >= 61000)
    )


DETAIL_FIELDS = [
    "run_id", "location", "kind", "index", "hca", "phase", "repeat",
    "attempt", "requested_duration_s", "operation",
    "status", "throughput_gbps", "duration_s", "batch_count", "bytes",
    "cpu_numa_node", "batch_latency_mean_ms", "batch_latency_p50_ms",
    "batch_latency_p95_ms", "batch_latency_p99_ms", "batch_latency_max_ms",
    "batch_latency_over_100ms", "batch_latency_over_1000ms",
    "batch_latency_ms", "warmup_latency_ms",
    "route_verified", "selected_source_delta", "selected_target_delta",
    "source_counter_duration_s", "target_counter_duration_s", "route_error",
    "selected_source_counter_gbps", "selected_target_counter_gbps",
    "source_xmit_deltas", "source_rcv_deltas", "target_xmit_deltas",
    "target_rcv_deltas", "rpc_port", "case_dir", "error",
]


def natural_location_key(value: str) -> Tuple[int, int, str]:
    kind, _, raw_index = value.partition(":")
    order = {"cpu": 0, "hip": 1}.get(kind, 2)
    return order, int(raw_index) if raw_index.isdigit() else 10**9, value


def parse_prefixed_json(text: str, prefix: str) -> Optional[dict]:
    for line in reversed(text.splitlines()):
        if line.startswith(prefix):
            return json.loads(line[len(prefix):])
    return None


def parse_all_prefixed_json(text: str, prefix: str) -> List[dict]:
    return [
        json.loads(line[len(prefix):])
        for line in text.splitlines()
        if line.startswith(prefix)
    ]


def counter_deltas(before, after, direction):
    result = {}
    for hca in sorted(set(before) | set(after)):
        first = before.get(hca, {}).get(direction)
        second = after.get(hca, {}).get(direction)
        result[hca] = None if first is None or second is None else second - first
    return result


def route_share(deltas: Dict[str, Optional[int]], selected: str) -> float:
    positive = {key: max(0, value or 0) for key, value in deltas.items()}
    total = sum(positive.values())
    return 0.0 if total == 0 else positive.get(selected, 0) / total


def new_detail_row(
    run_id, location, hca, phase, repeat, attempt,
    requested_duration, operation, rpc_port, case_dir,
):
    kind, index = location.split(":", 1)
    row = {field: "" for field in DETAIL_FIELDS}
    row.update({
        "run_id": run_id,
        "location": location,
        "kind": kind,
        "index": index,
        "hca": hca,
        "phase": phase,
        "repeat": repeat,
        "attempt": attempt,
        "requested_duration_s": requested_duration,
        "operation": operation,
        "status": "error",
        "route_verified": False,
        "source_xmit_deltas": "{}",
        "source_rcv_deltas": "{}",
        "target_xmit_deltas": "{}",
        "target_rcv_deltas": "{}",
        "rpc_port": rpc_port,
        "case_dir": str(case_dir),
    })
    return row


def evaluate_route(
    source_before, source_after, target_before, target_after,
    operation, hca, minimum_share,
    expected_bytes=0, minimum_payload_ratio=0.8,
):
    deltas = {
        "source_xmit": counter_deltas(source_before, source_after, "xmit"),
        "source_rcv": counter_deltas(source_before, source_after, "rcv"),
        "target_xmit": counter_deltas(target_before, target_after, "xmit"),
        "target_rcv": counter_deltas(target_before, target_after, "rcv"),
    }
    selected_source = deltas["source_xmit" if operation == "write" else "source_rcv"]
    selected_target = deltas["target_rcv" if operation == "write" else "target_xmit"]
    source_share = route_share(selected_source, hca)
    target_share = route_share(selected_target, hca)
    errors = []
    for label, selected in (("source", selected_source), ("target", selected_target)):
        if any(value is None or value < 0 for value in selected.values()):
            errors.append(label + ": missing or reset counters")
        selected_bytes = (selected.get(hca) or 0) * 4
        if expected_bytes <= 0 or selected_bytes < expected_bytes * minimum_payload_ratio:
            errors.append(label + ": selected HCA traffic is below the timed payload")
    if source_share < minimum_share or target_share < minimum_share:
        errors.append("selected HCA share source={:.3f}, target={:.3f}".format(source_share, target_share))
    return {
        "deltas": deltas,
        "selected_source": selected_source,
        "selected_target": selected_target,
        "source_share": source_share,
        "target_share": target_share,
        "verified": not errors,
        "error": "; ".join(errors),
    }


def apply_route(row, route):
    row.update({
        "source_xmit_deltas": json.dumps(route["deltas"]["source_xmit"], sort_keys=True),
        "source_rcv_deltas": json.dumps(route["deltas"]["source_rcv"], sort_keys=True),
        "target_xmit_deltas": json.dumps(route["deltas"]["target_xmit"], sort_keys=True),
        "target_rcv_deltas": json.dumps(route["deltas"]["target_rcv"], sort_keys=True),
        "selected_source_delta": route["selected_source"].get(row["hca"]),
        "selected_target_delta": route["selected_target"].get(row["hca"]),
        "route_verified": route["verified"],
        "route_error": route["error"],
    })


def apply_success(row, metrics, route, source_counter_duration, target_counter_duration):
    duration = float(metrics["duration_s"])
    hca = row["hca"]
    if any(not math.isfinite(value) or value <= 0
           for value in (duration, source_counter_duration, target_counter_duration)):
        raise CalibrationError("invalid measurement duration")
    row.update({
        "throughput_gbps": float(metrics["throughput_gbps"]),
        "duration_s": duration,
        "batch_count": int(metrics["batch_count"]),
        "bytes": int(metrics["bytes"]),
        "selected_source_counter_gbps":
            (route["selected_source"].get(hca) or 0) * COUNTER_UNIT_BITS / source_counter_duration / BITS_PER_GIGABIT,
        "selected_target_counter_gbps":
            (route["selected_target"].get(hca) or 0) * COUNTER_UNIT_BITS / target_counter_duration / BITS_PER_GIGABIT,
        "source_counter_duration_s": source_counter_duration,
        "target_counter_duration_s": target_counter_duration,
        "status": "ok" if route["verified"] else "route_mismatch",
    })
    for field in (
        "cpu_numa_node", "batch_latency_mean_ms", "batch_latency_p50_ms",
        "batch_latency_p95_ms", "batch_latency_p99_ms", "batch_latency_max_ms",
        "batch_latency_over_100ms", "batch_latency_over_1000ms",
    ):
        if field in metrics:
            row[field] = metrics[field]
    for field in ("batch_latency_ms", "warmup_latency_ms"):
        if field in metrics:
            row[field] = json.dumps(metrics[field])
    if not route["verified"]:
        row["error"] = route["error"]


def wait_for_ready(process, log_path: Path, timeout: float, prefix="READY_JSON:") -> dict:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
        ready = parse_prefixed_json(text, prefix)
        if ready:
            return ready
        if process.poll() is not None:
            raise CalibrationError("process exited before " + prefix + "\n" + text[-4000:])
        time.sleep(0.25)
    raise CalibrationError("readiness timeout for " + prefix + "; log=" + str(log_path))


def validate_metrics(metrics, args):
    expected = int(metrics["batch_count"]) * args.batch_size * args.block_size
    duration = float(metrics["duration_s"])
    if expected <= 0 or int(metrics["bytes"]) != expected or not math.isfinite(duration) or duration <= 0:
        raise CalibrationError("invalid or empty measurement payload")
    metrics["throughput_gbps"] = expected * 8.0 / duration / BITS_PER_GIGABIT


def write_detail_header(path: Path):
    with path.open("w", newline="", encoding="utf-8") as stream:
        csv.DictWriter(stream, fieldnames=DETAIL_FIELDS).writeheader()


def append_detail(path: Path, row: dict):
    with path.open("a", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=DETAIL_FIELDS)
        writer.writerow({field: row.get(field, "") for field in DETAIL_FIELDS})


def successful_values(rows, location, hca, phases=None):
    return [
        float(row["throughput_gbps"])
        for row in rows
        if row["location"] == location
        and row["hca"] == hca
        and row["status"] == "ok"
        and row["throughput_gbps"] != ""
        and (phases is None or row.get("phase") in phases)
    ]


def summarize(rows, locations, hcas):
    summary = []
    rankings = {}
    for location in locations:
        scored = []
        for hca in hcas:
            values = successful_values(
                rows, location, hca, phases={"benchmark"}
            )
            item = {
                "location": location, "hca": hca, "samples": len(values),
                "median_gbps": statistics.median(values) if values else None,
                "mean_gbps": statistics.mean(values) if values else None,
                "min_gbps": min(values) if values else None,
                "max_gbps": max(values) if values else None,
                "stdev_gbps": statistics.stdev(values) if len(values) > 1 else 0.0 if values else None,
            }
            summary.append(item)
            if values:
                scored.append((item["median_gbps"], hca))
        scored.sort(key=lambda pair: (-pair[0], pair[1]))
        rankings[location] = [hca for _, hca in scored]
    return summary, rankings


def coverage_issues(rows, locations, hcas, args):
    issues = []
    for location in locations:
        for hca in hcas:
            count = len(successful_values(
                rows, location, hca, phases={"benchmark"}
            ))
            if count < args.repeats:
                issues.append(
                    "{} -> {} has {}/{} benchmark samples".format(
                        location, hca, count, args.repeats
                    )
                )
    return issues


def hardware_report_lines(hardware):
    """Render the two endpoint snapshots without comparing physical layouts."""
    def cell(value):
        if value is None or value == "":
            return "未知"
        return (str(value).replace("&", "&amp;").replace("<", "&lt;")
                .replace(">", "&gt;").replace("|", "\\|").replace("`", "\\`")
                .replace("\r", " ").replace("\n", " "))

    def table(headers, rows):
        return (["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
                + ["| " + " | ".join(cell(value) for value in row) + " |" for row in rows])

    lines = []
    for side, label in (("source", "源端"), ("target", "目标端")):
        info = (hardware or {}).get(side)
        if not info:
            continue
        nodes, hcas = info["numa_nodes"], info["hcas"]
        lines += ["", "## " + label + "硬件拓扑", "",
                  "- 主机：{}；采集时间：{}。".format(cell(info["hostname"]), cell(info["collected_at"])),
                  "- 内存总量和空闲量为启动标定时的 NUMA 快照，单位 MiB。", "",
                  "### CPU NUMA 与内存", ""]
        lines += table(["NUMA", "CPU 列表", "总内存 MiB", "空闲内存 MiB", "本地 HCA"], [
            (node["node_id"], node["cpulist"], node["mem_total_mb"], node["mem_free_mb"],
             ", ".join(hca["name"] for hca in hcas if hca["numa_node"] == node["node_id"]) or "无")
            for node in nodes])
        lines += ["", "### NUMA 距离矩阵", "", "行是内存位置所在节点，列是目标节点；数值越小，NUMA 距离越近。", ""]
        lines += table(["NUMA"] + [str(node["node_id"]) for node in nodes], [
            [node["node_id"]] + [node["distances"].get(str(other["node_id"])) for other in nodes]
            for node in nodes])
        lines += ["", "### RDMA 网卡", ""]
        lines += table(["HCA", "NUMA", "PCI 地址", "本地 CPU 列表"], [
            (hca["name"], hca["numa_node"], hca["pci_bdf"], hca["local_cpulist"]) for hca in hcas])
        lines += ["", "### RDMA 端口", ""]
        lines += table(["HCA", "端口", "状态", "物理状态", "链路速率", "链路类型"], [
            (hca["name"], port["port"], port["state"], port["phys_state"], port["rate"], port["link_layer"])
            for hca in hcas for port in hca["ports"]])
        if info["hip_devices"]:
            lines += ["", "### HIP 逻辑设备", "",
                      "HIP 库：{}。".format(cell(info["hip_library"])), ""]
            lines += table(["位置", "NUMA", "PCI 地址"], [
                (device["location"], device["numa_node"], device["pci_bdf"])
                for device in info["hip_devices"]])
        if info["warnings"]:
            lines += ["", "### 信息采集提示", ""] + ["- " + cell(item) for item in info["warnings"]]
    return lines


def write_outputs(run_dir, base, rows, locations, hcas, args, hardware=None):
    summary, rankings = summarize(rows, locations, hcas)
    missing = [location for location in locations if not rankings.get(location)]

    topology = copy.deepcopy(base)
    all_hcas = sorted({hca for groups in base.values() for group in groups for hca in group})
    for location in locations:
        ordered = rankings[location]
        if not ordered:
            continue
        unmeasured = [hca for hca in all_hcas if hca not in ordered]
        topology[location] = [[ordered[0]], ordered[1:] + unmeasured]
    all_locations = sorted(
        [item for item in base if item.startswith("cpu:") or
         (args.scope == "all" and item.startswith("hip:"))],
        key=natural_location_key,
    )
    validation_issues = coverage_issues(rows, locations, hcas, args)
    if set(locations) != set(all_locations):
        validation_issues.append("requested locations do not cover the selected scope")
    if set(hcas) != set(all_hcas):
        validation_issues.append("requested HCAs do not cover the discovered HCA set")
    if args.scope == "all" and not any(item.startswith("hip:") for item in base):
        validation_issues.append("no HIP devices discovered")
    for location in missing:
        validation_issues.append(location + ": no valid samples; initial mapping retained")
    complete = (
        set(locations) == set(all_locations)
        and set(hcas) == set(all_hcas)
        and not validation_issues
    )
    stem = "topology-cpu-best" if args.scope == "cpu" else "topology-best"
    topology_name = stem + (".json" if complete else ".partial.json")
    topology_path = run_dir / topology_name
    validate_topology(topology)
    atomic_write_text(topology_path, json.dumps(topology, indent=2, sort_keys=True) + "\n")
    atomic_write_text(run_dir / "result.json", json.dumps({
        "complete": complete, "scope": args.scope,
        "topology": topology_name, "validation_issues": validation_issues,
    }, indent=2, ensure_ascii=False) + "\n")
    summary_path = run_dir / "bandwidth-summary.csv"
    fields = [
        "location", "hca", "rank", "preferred", "samples",
        "median_gbps",
        "mean_gbps", "min_gbps", "max_gbps", "stdev_gbps",
    ]
    with summary_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for item in summary:
            ordered = rankings.get(item["location"], [])
            rank = ordered.index(item["hca"]) + 1 if item["hca"] in ordered else ""
            writer.writerow(dict(item, rank=rank, preferred=(rank == 1)))

    lines = [
        "# Mooncake CPU/HIP 拓扑带宽标定", "",
        "- 源节点：`{}`".format(args.local_ip),
        "- 目标节点：`{}`".format(args.target),
        "- 操作：`{}`".format(args.operation),
        "- 标定范围：`{}`".format(args.scope),
        "- 实测位置：`{}`（{} / {} 个位置）".format(
            ", ".join(locations), len(locations), len(all_locations)),
        "- 实测网卡：`{}`（{} / {} 张网卡）".format(
            ", ".join(hcas), len(hcas), len(all_hcas)),
        "- 独立重复：`{} x {}s`".format(args.repeats, args.duration),
        "- block：`{}`；batch：`{}`；slice：`{}`；QP：`{}`".format(
            args.block_size, args.batch_size, args.slice_size, args.qp
        ),
        "- 完成状态：`{}`".format(
            "完整" if complete else "部分完成"
        ),
        "",
    ]
    lines += [
        "",
        "## 每个位置的HCA中位带宽（Gb/s）", "",
        "| 位置 | " + " | ".join(hcas) + " | 最佳HCA |",
        "|---|" + "---:|" * len(hcas) + "---|",
    ]
    lookup = {(item["location"], item["hca"]): item for item in summary}
    for location in locations:
        values = []
        for hca in hcas:
            value = lookup[(location, hca)]["median_gbps"]
            rendered = "失败" if value is None else "{:.2f}".format(value)
            if rankings[location] and hca == rankings[location][0]:
                rendered = "**{}**".format(rendered)
            values.append(rendered)
        lines.append("| `{}` | {} | `{}` |".format(
            location, " | ".join(values), rankings[location][0] if rankings[location] else "未标定"
        ))
    lines += [
        "", "## 输出", "",
        "- `{}`：{}。".format(
            topology_name,
            "各位置按带宽中位数选择首选HCA"
            if complete else "已测位置按带宽排名，未测位置保留初始映射",
        ),
        "- `bandwidth-details.csv`：每次组合测试的原始结果、计数器和日志目录。",
        "- `bandwidth-summary.csv`：各组合中位数、均值、范围、标准差和排名。",
        "- `inventory.json`：两端设备清单及 NUMA、HIP、网卡硬件信息原始快照。",
        "",
        "- `throughput_gbps`：正式传输的应用吞吐。",
        "- `selected_*_counter_gbps`：按各端采样窗口计算的网卡带宽。",
    ]
    if validation_issues:
        lines += ["", "## 完整性问题", ""] + [
            "- " + issue for issue in validation_issues
        ]
    failed_rows = [row for row in rows if row.get("status") != "ok"]
    if failed_rows:
        lines += ["", "## 失败样本", ""] + [
            "- {} -> {}: {}（日志：{}）".format(
                row["location"], row["hca"], row.get("error", ""), row.get("case_dir", "")
            ) for row in failed_rows
        ]
    lines += hardware_report_lines(hardware)
    (run_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return topology_path


def load_library(candidates, discover_name):
    discovered = ctypes.util.find_library(discover_name)
    ordered = list(candidates) + ([discovered] if discovered else [])
    errors = []
    for candidate in dict.fromkeys(item for item in ordered if item):
        try:
            return ctypes.CDLL(candidate, use_errno=True), candidate
        except OSError as exc:
            errors.append("{}: {}".format(candidate, exc))
    raise RuntimeError("unable to load {}: {}".format(discover_name, "; ".join(errors[-3:])))


def load_hip_library():
    return load_library([
        os.environ.get("HIP_RUNTIME_LIBRARY", ""), "libamdhip64.so",
        "/opt/dtk/lib/libamdhip64.so", "/opt/dtk/hip/lib/libamdhip64.so",
        "/opt/rocm/lib/libamdhip64.so", "/opt/rocm/hip/lib/libamdhip64.so",
    ], "amdhip64")


class AllocatedBuffer:
    def __init__(self, location: str, size: int):
        self.location = location
        self.size = size
        self.kind, raw_index = location.split(":", 1)
        self.index = int(raw_index)
        self.address = 0
        self.library = None
        self.library_name = ""

    def allocate(self):
        if self.kind == "cpu":
            self._allocate_cpu()
        elif self.kind == "hip":
            self._allocate_hip()
        else:
            raise ValueError("unsupported location: " + self.location)
        if not self.address:
            raise RuntimeError("allocation returned a null pointer")
        return self.address

    def _allocate_cpu(self):
        library, name = load_library(["libnuma.so.1", "libnuma.so"], "numa")
        library.numa_available.argtypes = []
        library.numa_available.restype = ctypes.c_int
        library.numa_max_node.argtypes = []
        library.numa_max_node.restype = ctypes.c_int
        library.numa_alloc_onnode.argtypes = [ctypes.c_size_t, ctypes.c_int]
        library.numa_alloc_onnode.restype = ctypes.c_void_p
        library.numa_free.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        library.numa_free.restype = None
        if library.numa_available() < 0:
            raise RuntimeError("libnuma reports that NUMA is unavailable")
        if self.index < 0 or self.index > library.numa_max_node():
            raise ValueError("invalid NUMA node {}".format(self.index))
        # CPU affinity is set before engine creation; cpu:N selects memory.
        ctypes.set_errno(0)
        pointer = library.numa_alloc_onnode(self.size, self.index)
        allocation_errno = ctypes.get_errno()
        if not pointer:
            raise MemoryError("numa_alloc_onnode({}, {}) failed".format(self.size, self.index))
        # libnuma reports mbind failures through errno.
        if allocation_errno:
            library.numa_free(pointer, self.size)
            raise OSError(allocation_errno, "NUMA memory placement failed on node {}".format(self.index))
        ctypes.memset(pointer, 0xCC, self.size)
        self.address = int(pointer)
        self.library = library
        self.library_name = name

    def _allocate_hip(self):
        library, name = load_hip_library()
        library.hipSetDevice.argtypes = [ctypes.c_int]
        library.hipSetDevice.restype = ctypes.c_int
        library.hipMalloc.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_size_t]
        library.hipMalloc.restype = ctypes.c_int
        library.hipMemset.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_size_t]
        library.hipMemset.restype = ctypes.c_int
        library.hipDeviceSynchronize.argtypes = []
        library.hipDeviceSynchronize.restype = ctypes.c_int
        library.hipFree.argtypes = [ctypes.c_void_p]
        library.hipFree.restype = ctypes.c_int
        ret = library.hipSetDevice(self.index)
        if ret != 0:
            raise RuntimeError("hipSetDevice({}) returned {}".format(self.index, ret))
        pointer = ctypes.c_void_p()
        ret = library.hipMalloc(ctypes.byref(pointer), self.size)
        if ret != 0:
            raise MemoryError("hipMalloc({}) returned {}".format(self.size, ret))
        ret = library.hipMemset(pointer, 0xCC, self.size)
        if ret == 0:
            ret = library.hipDeviceSynchronize()
        if ret != 0:
            library.hipFree(pointer)
            raise RuntimeError("HIP buffer initialization returned {}".format(ret))
        self.address = int(pointer.value)
        self.library = library
        self.library_name = name

    def free(self):
        if not self.address or self.library is None:
            return
        if self.kind == "cpu":
            self.library.numa_free(ctypes.c_void_p(self.address), self.size)
        else:
            self.library.hipSetDevice(self.index)
            self.library.hipFree(ctypes.c_void_p(self.address))
        self.address = 0


def create_engine(local_server_name, metadata_server):
    from mooncake.engine import TransferEngine

    engine = TransferEngine()
    ret = engine.initialize(local_server_name, metadata_server, "rdma", "")
    if ret != 0:
        raise RuntimeError("TransferEngine.initialize returned {}".format(ret))
    return engine


def bind_process_to_numa_node(node):
    library, _ = load_library(["libnuma.so.1", "libnuma.so"], "numa")
    library.numa_available.argtypes = []
    library.numa_available.restype = ctypes.c_int
    library.numa_run_on_node.argtypes = [ctypes.c_int]
    library.numa_run_on_node.restype = ctypes.c_int
    if library.numa_available() < 0:
        raise RuntimeError("libnuma reports that NUMA is unavailable")
    if library.numa_run_on_node(node) != 0:
        errno = ctypes.get_errno()
        raise OSError(errno, "numa_run_on_node({}) failed".format(node))


def bind_process_to_cpu_location(location, cpu_numa_node=None):
    if cpu_numa_node is not None:
        bind_process_to_numa_node(cpu_numa_node)
        return
    kind, _, raw_index = location.partition(":")
    if kind == "cpu":
        bind_process_to_numa_node(int(raw_index))


def allocate_and_register(engine, location, size) -> AllocatedBuffer:
    buffer = AllocatedBuffer(location, size)
    buffer.allocate()
    ret = engine.register_memory(buffer.address, buffer.size, location)
    if ret != 0:
        buffer.free()
        raise RuntimeError("register_memory({}, {}, {!r}) returned {}".format(
            buffer.address, buffer.size, location, ret
        ))
    return buffer


def cleanup(engine, buffer: Optional[AllocatedBuffer]):
    if buffer is None:
        return
    try:
        engine.unregister_memory(buffer.address)
    finally:
        buffer.free()


def result_line(prefix, value):
    print(prefix + json.dumps(value, sort_keys=True), flush=True)


def read_hca_counters(hcas, infiniband_root=Path("/sys/class/infiniband")):
    result = {}
    for hca in hcas:
        ports_root = infiniband_root / hca / "ports"

        def read_port(port, name):
            try:
                return int((port / "counters" / name).read_text().strip())
            except (OSError, ValueError):
                return None

        try:
            ports = sorted(
                (path for path in ports_root.iterdir() if path.name.isdigit()),
                key=lambda path: int(path.name),
            )
        except OSError:
            ports = []

        def total(name):
            values = [read_port(port, name) for port in ports]
            return sum(values) if values and all(value is not None for value in values) else None

        result[hca] = {
            "xmit": total("port_xmit_data"),
            "rcv": total("port_rcv_data"),
        }
    return result


def run_target(args):
    bind_process_to_cpu_location(args.location, args.cpu_numa_node)
    engine = create_engine(args.local_server_name, args.metadata_server)
    buffer = None
    stopping = False

    def stop(_signum, _frame):
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)
    try:
        buffer = allocate_and_register(engine, args.location, args.buffer_size)
        rpc_port = int(engine.get_rpc_port())
        session = "{}:{}".format(args.local_server_name, rpc_port)
        result_line("READY_JSON:", {
            "address": buffer.address,
            "buffer_size": buffer.size,
            "library": buffer.library_name,
            "location": args.location,
            "cpu_numa_node": args.cpu_numa_node,
            "pid": os.getpid(),
            "rpc_port": rpc_port,
            "session": session,
        })
        while not stopping:
            time.sleep(0.2)
    finally:
        cleanup(engine, buffer)


def build_batch(base, remote_base, block_size, batch_size):
    offsets = [index * block_size for index in range(batch_size)]
    local = [base + offset for offset in offsets]
    remote = [remote_base + offset for offset in offsets]
    lengths = [block_size] * batch_size
    return local, remote, lengths


def percentile(values, percent):
    if not values:
        return None
    ordered = sorted(values)
    position = (len(ordered) - 1) * percent / 100.0
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return ordered[lower] * (1.0 - weight) + ordered[upper] * weight


def measure_transfer(
    engine, buffer, target_server_name, remote_base, operation,
    block_size, batch_size, duration, warmup_batches,
    record_batch_latency=False,
    start_file=None, start_timeout=60.0,
):
    required = block_size * batch_size
    if required > buffer.size:
        raise ValueError(
            "batch requires {} bytes, larger than buffer {}".format(required, buffer.size)
        )
    local, remote, lengths = build_batch(
        buffer.address, remote_base, block_size, batch_size
    )
    transfer = (
        engine.batch_transfer_sync_write
        if operation == "write"
        else engine.batch_transfer_sync_read
    )
    warmup_latencies = []
    for _ in range(warmup_batches):
        batch_start = time.perf_counter() if record_batch_latency else None
        ret = transfer(target_server_name, local, remote, lengths)
        if record_batch_latency:
            warmup_latencies.append((time.perf_counter() - batch_start) * 1000.0)
        if ret != 0:
            raise RuntimeError("warmup batch returned {}".format(ret))

    if start_file:
        result_line("MEASURE_READY_JSON:", {"pid": os.getpid()})
        deadline = time.monotonic() + start_timeout
        while not Path(start_file).is_file():
            if time.monotonic() >= deadline:
                raise TimeoutError("controller did not release the measurement gate")
            time.sleep(0.02)

    batch_count = 0
    batch_latencies = []
    start = time.perf_counter()
    deadline = start + duration
    while time.perf_counter() < deadline:
        batch_start = time.perf_counter() if record_batch_latency else None
        ret = transfer(target_server_name, local, remote, lengths)
        if record_batch_latency:
            batch_latencies.append((time.perf_counter() - batch_start) * 1000.0)
        if ret != 0:
            raise RuntimeError("batch transfer returned {}".format(ret))
        batch_count += 1
    elapsed = time.perf_counter() - start
    if not batch_count:
        raise RuntimeError("no timed batches completed; increase --duration")
    byte_count = batch_count * batch_size * block_size
    metrics = {
        "batch_count": batch_count,
        "batch_size": batch_size,
        "block_size": block_size,
        "bytes": byte_count,
        "duration_s": elapsed,
        "location": buffer.location,
        "operation": operation,
        "throughput_gbps": byte_count * 8.0 / elapsed / 1_000_000_000.0,
    }
    if record_batch_latency:
        rounded = [round(value, 3) for value in batch_latencies]
        metrics.update({
            "batch_latency_mean_ms": sum(batch_latencies) / len(batch_latencies),
            "batch_latency_p50_ms": percentile(batch_latencies, 50),
            "batch_latency_p95_ms": percentile(batch_latencies, 95),
            "batch_latency_p99_ms": percentile(batch_latencies, 99),
            "batch_latency_max_ms": max(batch_latencies),
            "batch_latency_over_100ms": sum(
                value >= 100.0 for value in batch_latencies
            ),
            "batch_latency_over_1000ms": sum(
                value >= 1000.0 for value in batch_latencies
            ),
            "batch_latency_ms": rounded,
            "warmup_latency_ms": [round(value, 3) for value in warmup_latencies],
        })
    return metrics


def run_initiator(args):
    required = args.block_size * args.batch_size
    if required > args.buffer_size:
        raise ValueError(
            "batch requires {} bytes, larger than buffer {}".format(required, args.buffer_size)
        )
    if not args.target_server_name:
        raise ValueError("--target-server-name is required for initiator")

    bind_process_to_cpu_location(args.location, args.cpu_numa_node)
    engine = create_engine(args.local_server_name, args.metadata_server)
    buffer = None
    try:
        buffer = allocate_and_register(engine, args.location, args.buffer_size)
        remote_base = int(engine.get_first_buffer_address(args.target_server_name))
        if remote_base == 0:
            raise RuntimeError("get_first_buffer_address returned 0")
        for repeat in range(1, args.repeats + 1):
            metrics = measure_transfer(
                engine, buffer, args.target_server_name, remote_base, args.operation,
                args.block_size, args.batch_size, args.duration, args.warmup_batches,
                args.record_batch_latency,
                args.start_file, args.start_timeout,
            )
            metrics.update({
                "cpu_numa_node": args.cpu_numa_node,
                "library": buffer.library_name,
                "repeat": repeat,
            })
            result_line("RESULT_JSON:", metrics)
    finally:
        cleanup(engine, buffer)


def read_sysfs(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return ""


def nonnegative_int(value):
    return int(value) if value.isdigit() else None


def normalize_bdf(value):
    value = value.strip().lower()
    if re.fullmatch(r"[0-9a-f]{2}:[0-9a-f]{2}\.[0-7]", value):
        return "0000:" + value
    if re.fullmatch(r"[0-9a-f]{8}:[0-9a-f]{2}:[0-9a-f]{2}\.[0-7]", value):
        return value[-12:]
    return value


def pci_device_info(path, warnings):
    result = {"pci_bdf": "", "pci_path": "", "numa_node": None, "local_cpulist": ""}
    try:
        device = path.resolve(strict=True)
    except OSError:
        warnings.append("设备 PCI 路径不可见：" + str(path))
        return result
    for part in reversed(device.parts):
        if re.fullmatch(r"(?:[0-9a-fA-F]{4,8}:)?[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-7]", part):
            result["pci_bdf"] = normalize_bdf(part)
            break
    if not result["pci_bdf"]:
        for line in read_sysfs(device / "uevent").splitlines():
            if line.startswith("PCI_SLOT_NAME="):
                result["pci_bdf"] = normalize_bdf(line.partition("=")[2])
    result.update(pci_path=str(device), numa_node=nonnegative_int(read_sysfs(device / "numa_node")),
                  local_cpulist=read_sysfs(device / "local_cpulist"))
    return result


def collect_hardware(found, sys_root=Path("/sys")):
    """Collect report metadata separately from the endpoint matching keys."""
    info = {"hostname": os.uname().nodename,
            "collected_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "numa_nodes": [], "hcas": [], "hip_devices": [], "hip_library": "", "warnings": []}
    warnings = info["warnings"]
    node_ids = sorted(int(item.split(":")[1]) for item in found["locations"] if item.startswith("cpu:"))
    for index in node_ids:
        node = sys_root / "devices/system/node" / ("node" + str(index))
        memory = {}
        for name, value in re.findall(r"(MemTotal|MemFree):\s*([0-9]+)\s*kB", read_sysfs(node / "meminfo")):
            memory[name] = int(value) // 1024
        distances = {str(other): nonnegative_int(value)
                     for other, value in zip(node_ids, read_sysfs(node / "distance").split())}
        info["numa_nodes"].append({"node_id": index, "cpulist": read_sysfs(node / "cpulist"),
                                   "mem_total_mb": memory.get("MemTotal"), "mem_free_mb": memory.get("MemFree"),
                                   "distances": distances})
        if not memory:
            warnings.append("NUMA {} 内存信息不可见".format(index))
    for name in found["hcas"]:
        entry = sys_root / "class/infiniband" / name
        device_path = entry / "device"
        # Some drivers expose the PCI device through the class symlink itself.
        if not device_path.exists() and entry.is_symlink():
            try:
                device_path = entry.resolve(strict=True).parent.parent
            except OSError:
                pass
        hca = dict(pci_device_info(device_path, warnings), name=name, ports=[])
        for port in sorted((entry / "ports").glob("*"), key=lambda path: int(path.name) if path.name.isdigit() else -1):
            if port.is_dir() and port.name.isdigit():
                hca["ports"].append(dict(port=int(port.name), **{
                    field: read_sysfs(port / field) for field in ("state", "phys_state", "rate", "link_layer")}))
        if not hca["ports"]:
            warnings.append(name + " 的 RDMA 端口信息不可见")
        info["hcas"].append(hca)
    hip_locations = sorted((item for item in found["locations"] if item.startswith("hip:")), key=natural_location_key)
    if hip_locations:
        try:
            library, info["hip_library"] = load_hip_library()
            get_bus_id = library.hipDeviceGetPCIBusId
            get_bus_id.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
            get_bus_id.restype = ctypes.c_int
        except (RuntimeError, AttributeError) as exc:
            warnings.append("HIP PCI 信息采集失败：" + str(exc))
            get_bus_id = None
        for location in hip_locations:
            device = {"location": location, "pci_bdf": "", "pci_path": "", "numa_node": None}
            if get_bus_id is not None:
                buffer = ctypes.create_string_buffer(64)
                ret = get_bus_id(buffer, len(buffer), int(location.split(":")[1]))
                bdf = normalize_bdf(buffer.value.decode("ascii", errors="replace"))
                if ret == 0 and re.fullmatch(r"[0-9a-f]{4}:[0-9a-f]{2}:[0-9a-f]{2}\.[0-7]", bdf):
                    device.update(pci_device_info(sys_root / "bus/pci/devices" / bdf, warnings))
                    device["pci_bdf"] = bdf
                else:
                    warnings.append("{} PCI 地址查询失败：返回码 {}，地址 {!r}".format(location, ret, bdf))
            info["hip_devices"].append(device)
    return info


def inventory(scope="all", mc_te_filters=None, sys_root=Path("/sys")):
    hcas = select_filtered_hcas(
        [path.name for path in (sys_root / "class/infiniband").glob("*")], mc_te_filters)
    node_root = sys_root / "devices/system/node"
    online = set()
    online_file = node_root / "online"
    if online_file.exists():
        for part in online_file.read_text().strip().split(","):
            bounds = part.split("-")
            online.update(range(int(bounds[0]), int(bounds[-1]) + 1))
    nodes = sorted(int(path.name[4:]) for path in node_root.glob("node*")
                   if re.fullmatch(r"node[0-9]+", path.name)
                   and (not online or int(path.name[4:]) in online))
    if not nodes or not hcas:
        raise CalibrationError("没有探测到 NUMA 节点或匹配的 RDMA 网卡")
    locations = ["cpu:" + str(index) for index in nodes]
    if scope == "all":
        library, _ = load_hip_library()
        library.hipGetDeviceCount.argtypes = [ctypes.POINTER(ctypes.c_int)]
        library.hipGetDeviceCount.restype = ctypes.c_int
        count = ctypes.c_int()
        ret = library.hipGetDeviceCount(ctypes.byref(count))
        if ret != 0 or count.value <= 0:
            raise CalibrationError("HIP 探测失败：hipGetDeviceCount 返回 {}，可见设备数 {}".format(ret, count.value))
        locations.extend("hip:" + str(index) for index in range(count.value))
    return {"locations": locations, "hcas": hcas}


def validate_settings(settings):
    for name in ("duration", "timeout"):
        value = getattr(settings, name)
        if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise CalibrationError(name + " 必须是有限正数")
    for name in ("block_size", "batch_size", "buffer_size", "slice_size", "qp"):
        if not isinstance(getattr(settings, name), int) or getattr(settings, name) <= 0:
            raise CalibrationError(name + " 必须是正整数")
    if not isinstance(settings.warmup_batches, int) or settings.warmup_batches < 0:
        raise CalibrationError("warmup-batches 必须是非负整数")
    if settings.batch_size * settings.block_size > settings.buffer_size:
        raise CalibrationError("batch-size × block-size 超过 buffer-size")
    if settings.cpu_numa_node is not None and (
            not isinstance(settings.cpu_numa_node, int) or settings.cpu_numa_node < 0):
        raise CalibrationError("cpu-numa-node 必须是非负整数")
    if settings.scope not in ("all", "cpu") or settings.operation not in ("read", "write"):
        raise CalibrationError("不支持的标定范围或传输方向")
    if not isinstance(settings.mc_te_filters, list) or any(
            not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.:-]+", name)
            for name in settings.mc_te_filters):
        raise CalibrationError("MC_TE_FILTERS 应为逗号分隔的网卡名称")


def counter_sample(hcas):
    started = time.monotonic()
    counters = read_hca_counters(hcas)
    return {"counters": counters, "timestamp_s": (started + time.monotonic()) / 2}


CASE_SETTINGS = ("duration", "timeout", "block_size", "batch_size", "buffer_size",
                 "slice_size", "qp", "warmup_batches", "cpu_numa_node",
                 "record_batch_latency", "operation", "scope", "mc_te_filters")


class Worker:
    def __init__(self, kind, local_ip, location, hca, port, settings, directory, target_session=None):
        self.log = Path(directory) / ("target.log" if kind == "target" else "initiator.log")
        topology_path = Path(directory) / "case-topology.json"
        atomic_write_text(topology_path, json.dumps({location: [[hca], []]}))
        if isinstance(port, tuple):
            port_min, port_max = port
        else:
            port_min = port_max = port
        environment = dict(os.environ, MC_CUSTOM_TOPO_JSON=str(topology_path), MC_TE_FILTERS=hca,
                           MOONCAKE_PROTOCOL="rdma", MOONCAKE_DEVICE="auto-discovery",
                           MC_MIN_RPC_PORT=str(port_min), MC_MAX_RPC_PORT=str(port_max),
                           MC_SLICE_SIZE=str(settings.slice_size), MC_NUM_QP_PER_EP=str(settings.qp))
        command = [sys.executable, str(Path(__file__).resolve()), "--_worker", kind,
                   "--local-server-name", local_ip, "--location", location,
                   "--buffer-size", str(settings.buffer_size),
                   "--hard-timeout", str(math.ceil(settings.timeout * 3 + settings.duration + 30))]
        if settings.cpu_numa_node is not None:
            command += ["--cpu-numa-node", str(settings.cpu_numa_node)]
        if kind == "initiator":
            self.gate = Path(directory) / "measurement.start"
            command += ["--target-server-name", target_session, "--operation", settings.operation,
                        "--block-size", str(settings.block_size), "--batch-size", str(settings.batch_size),
                        "--duration", str(settings.duration), "--warmup-batches", str(settings.warmup_batches),
                        "--start-file", str(self.gate), "--start-timeout", str(settings.timeout * 2 + 10)]
            if settings.record_batch_latency:
                command.append("--record-batch-latency")
        self.stream = self.log.open("w", encoding="utf-8")
        try:
            self.process = subprocess.Popen(command, env=environment, stdout=self.stream, stderr=subprocess.STDOUT)
        except BaseException:
            self.stream.close()
            raise
        self.deadline = time.monotonic() + settings.timeout * 3 + settings.duration + 30

    def ready(self, timeout, prefix="READY_JSON:"):
        return wait_for_ready(self.process, self.log, timeout, prefix)

    def text(self):
        with self.log.open("rb") as stream:
            size = self.log.stat().st_size
            stream.seek(max(0, size - 8 * 1024 * 1024))
            return ("[日志仅保留末尾8MiB]\n" if size > 8 * 1024 * 1024 else "") + stream.read().decode("utf-8", "replace")

    def stop(self):
        try:
            if self.process.poll() is None:
                self.process.terminate()
                try:
                    self.process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    self.process.kill()
                    self.process.wait(timeout=5)
        finally:
            self.stream.close()


class TargetState:
    def __init__(self):
        self.lock = threading.RLock()
        self.session = None
        self.case = None
        self.worker = None
        self.temporary = None
        self.expires = 0

    def stop_case(self):
        log = ""
        if self.worker is not None:
            # Retain the handle if stopping fails, so close/reap can retry.
            self.worker.stop()
            try:
                log = self.worker.text()
            except OSError as exc:
                log = "读取目标端日志失败：" + str(exc)
        if self.temporary is not None:
            self.temporary.cleanup()
        self.worker = None
        self.case = None
        self.temporary = None
        return {"log": log}

    def close(self):
        result = self.stop_case()
        self.session = None
        return result

    def dispatch(self, message, local_ip):
        result = self.prepare(message, local_ip)
        if message.get("action") == "start":
            worker, timeout = result
            # Keep startup waits outside the state lock so shutdown and the
            # watchdog can stop a hung native initialization immediately.
            ready = worker.ready(timeout)
            with self.lock:
                if (self.worker is not worker or self.session != message.get("session")
                        or self.case != message.get("case")):
                    raise CalibrationError("测试在初始化期间已结束")
            return ready
        return result

    def prepare(self, message, local_ip):
        with self.lock:
            action = message.get("action")
            if action == "open":
                if self.session is not None:
                    raise CalibrationError("目标端正在服务另一次标定，请等待或重启目标端")
                if message.get("version") != PROTOCOL_VERSION:
                    raise CalibrationError("两端脚本版本不一致")
                session = message.get("session", "")
                if not isinstance(session, str) or not re.fullmatch(r"[0-9a-f]{32}", session):
                    raise CalibrationError("无效会话编号")
                values = message.get("settings", {})
                if set(values) != set(CASE_SETTINGS):
                    raise CalibrationError("两端参数不一致，请使用同一版本脚本")
                settings = argparse.Namespace(**values)
                validate_settings(settings)
                target_filters = parse_mc_te_filters()
                if target_filters and settings.mc_te_filters and set(target_filters) != set(settings.mc_te_filters):
                    raise CalibrationError("两端 MC_TE_FILTERS 不一致，请设置为相同网卡集合")
                settings.mc_te_filters = target_filters or settings.mc_te_filters
                found = inventory(settings.scope, settings.mc_te_filters)
                hardware = collect_hardware(found)
                self.settings, self.found, self.local_ip = settings, found, local_ip
                self.session = session
                self.expires = time.monotonic() + settings.timeout * 4 + settings.duration + 60
                return {"inventory": found, "target_ip": local_ip, "hardware": hardware}
            if self.session is None or message.get("session") != self.session:
                raise CalibrationError("会话已失效，请重新运行源端命令")
            self.expires = time.monotonic() + self.settings.timeout * 4 + self.settings.duration + 60
            if action == "start":
                if self.case is not None:
                    raise CalibrationError("前一项测试尚未停止")
                location, hca, port, case = (message.get(key) for key in ("location", "hca", "port", "case"))
                port_max = message.get("port_max", port)
                if location not in self.found["locations"] or hca not in self.found["hcas"]:
                    raise CalibrationError("待测位置或网卡不在本机设备清单内")
                if not rpc_port_range_is_allowed(port, port_max):
                    raise CalibrationError("无效 Mooncake RPC 端口")
                if not isinstance(case, str) or not re.fullmatch(r"[0-9a-f]{32}", case):
                    raise CalibrationError("无效测试编号")
                self.case = case
                self.temporary = tempfile.TemporaryDirectory(prefix="mooncake-calibration-")
                try:
                    self.worker = Worker("target", self.local_ip, location, hca, (port, port_max),
                                         self.settings, self.temporary.name)
                except BaseException:
                    self.stop_case()
                    raise
                return self.worker, self.settings.timeout
            if action == "snapshot":
                if self.worker is None or self.worker.process.poll() is not None:
                    raise CalibrationError("目标数据面进程已退出")
                return counter_sample(self.found["hcas"])
            if action == "stop":
                if self.case is not None and message.get("case") != self.case:
                    raise CalibrationError("测试编号不匹配")
                return self.stop_case()
            if action == "close":
                return self.close()
            raise CalibrationError("未知控制请求")

    def reap(self):
        with self.lock:
            now = time.monotonic()
            if self.session and (now > self.expires or (self.worker and now > self.worker.deadline)):
                print("[超时] 清理未完成的标定会话", flush=True)
                self.close()


class ControlHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 65536:
                raise CalibrationError("无效请求大小")
            message = json.loads(self.rfile.read(length))
            result = self.server.state.dispatch(message, self.connection.getsockname()[0])
            self.reply(200, {"ok": True, "result": result})
        except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired, TypeError, AttributeError) as exc:
            self.reply(400, {"ok": False, "error": str(exc)})

    def reply(self, status, message):
        data = json.dumps(message).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass


class ControlServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address):
        self.state = TargetState()
        self.stopping = threading.Event()
        super().__init__(address, ControlHandler)
        self.watchdog = threading.Thread(target=self.watch, daemon=True)
        self.watchdog.start()

    def watch(self):
        while not self.stopping.wait(1):
            try:
                self.state.reap()
            except (OSError, subprocess.TimeoutExpired) as exc:
                print("[清理提示] " + str(exc), file=sys.stderr)

    def server_close(self):
        self.stopping.set()
        try:
            with self.state.lock:
                self.state.close()
        finally:
            super().server_close()


class Peer:
    def __init__(self, host, port, timeout):
        self.host, self.port, self.timeout = host, port, timeout
        self.session = uuid.uuid4().hex
        self.local_ip = None

    def call(self, action, **values):
        connection = http.client.HTTPConnection(self.host, self.port, timeout=self.timeout + 10)
        try:
            connection.connect()
            self.local_ip = connection.sock.getsockname()[0]
            body = json.dumps(dict(values, action=action, session=self.session))
            connection.request("POST", "/", body=body, headers={"Content-Type": "application/json"})
            response = connection.getresponse()
            payload = json.loads(response.read())
            if response.status != 200 or not payload.get("ok"):
                raise CalibrationError(payload.get("error", "目标端返回错误"))
            return payload["result"]
        except (OSError, http.client.HTTPException, ValueError) as exc:
            raise CalibrationError("连接 {}:{} 失败：{}".format(self.host, self.port, exc)) from exc
        finally:
            connection.close()


def choose_port_range(requested, total, control_port):
    if total <= 0:
        raise CalibrationError("没有选中任何测试组合")
    if requested is None:
        return 20000, 29999
    if not rpc_port_is_allowed(requested):
        raise CalibrationError("RPC 端口窗口无效或与控制端口冲突")
    segment_max = 32767 if requested <= 32767 else 65535
    port_max = min(segment_max, requested + max(total, 1000) - 1)
    if not rpc_port_range_is_allowed(requested, port_max) or (requested == port_max == control_port):
        raise CalibrationError("RPC 端口窗口无效或与控制端口冲突")
    return requested, port_max


def select_items(raw, available, label):
    requested = list(dict.fromkeys(item.strip() for item in raw.split(",") if item.strip())) if raw else list(available)
    if not requested or set(requested) - set(available):
        raise CalibrationError(label + " 为空或包含本机不存在的设备")
    return requested


def run_case(peer, args, run_id, run_dir, location, hca, repeat, port_range, case_index, all_hcas):
    port_min, port_max = port_range
    # Offset target's start port across cases for backward compatibility with older targets.
    target_port_min = (
        port_min + (case_index % (port_max - port_min - 255))
        if port_max - port_min >= 256 else port_min
    )
    directory = run_dir / "cases" / "{}--{}--r{}".format(location.replace(":", ""), hca, repeat)
    directory.mkdir(parents=True)
    (directory / "initiator.log").touch()
    (directory / "target.log").touch()
    case = uuid.uuid4().hex
    row = new_detail_row(run_id, location, hca, "benchmark", repeat, 1,
                         args.duration, args.operation, "", directory)
    worker = None
    try:
        ready = peer.call("start", location=location, hca=hca,
                          port=target_port_min, port_max=port_max, case=case)
        row["rpc_port"] = ready.get("rpc_port") or ready["session"].rsplit(":", 1)[-1]
        worker = Worker("initiator", args.local_ip, location, hca, (port_min, port_max),
                        args, directory, ready["session"])
        worker.ready(args.timeout, "MEASURE_READY_JSON:")
        source_before = counter_sample(all_hcas)
        target_before = peer.call("snapshot")
        worker.gate.touch()
        worker.process.wait(timeout=args.duration + args.timeout)
        source_after = counter_sample(all_hcas)
        target_after = peer.call("snapshot")
        metrics_list = parse_all_prefixed_json(worker.text(), "RESULT_JSON:")
        if worker.process.returncode != 0 or len(metrics_list) != 1:
            raise CalibrationError("源端数据面失败：\n" + worker.text()[-4000:])
        metrics = metrics_list[0]
        validate_metrics(metrics, args)
        route = evaluate_route(source_before["counters"], source_after["counters"],
                               target_before["counters"], target_after["counters"],
                               args.operation, hca, 0.9, int(metrics["bytes"]), 0.8)
        apply_route(row, route)
        apply_success(row, metrics, route, source_after["timestamp_s"] - source_before["timestamp_s"],
                      target_after["timestamp_s"] - target_before["timestamp_s"])
    except KeyboardInterrupt:
        row["status"] = "interrupted"
        row["error"] = "用户中断"
    except Exception as exc:
        row["error"] = "{}: {}".format(type(exc).__name__, exc)
    finally:
        try:
            if worker:
                worker.stop()
        except Exception as exc:
            if row["status"] != "interrupted":
                row["status"] = "error"
            row["error"] += "; 源端清理失败：" + str(exc)
        try:
            stopped = peer.call("stop", case=case)
            atomic_write_text(directory / "target.log", stopped["log"])
        except Exception as exc:
            atomic_write_text(directory / "target.log", "目标端清理/日志获取失败：" + str(exc))
            if row["status"] != "interrupted":
                row["status"] = "error"
            row["error"] += "; 目标端清理失败：" + str(exc)
    return row


def run_client(args):
    validate_settings(args)
    local = inventory(args.scope, args.mc_te_filters)
    peer = Peer(args.target, args.port, args.timeout)
    opened = False
    try:
        reply = peer.call("open", version=PROTOCOL_VERSION,
                          settings={name: getattr(args, name) for name in CASE_SETTINGS})
        opened = True
        remote = reply["inventory"]
        if local != remote:
            raise CalibrationError("两端设备清单不一致：\n源端 {}\n目标端 {}".format(local, remote))
        args.local_ip = peer.local_ip
        hardware = {"source": collect_hardware(local), "target": reply["hardware"]}
        locations = sorted(select_items(args.locations, local["locations"], "locations"), key=natural_location_key)
        hcas = select_items(args.hcas, local["hcas"], "hcas")
        total = len(locations) * len(hcas) * args.repeats
        port_range = choose_port_range(args.rpc_port_base, total, args.port)
        run_id = dt.datetime.now().strftime("calibration-%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:8]
        run_dir = Path(args.output or (Path("results") / run_id)).expanduser().resolve()
        run_dir.mkdir(parents=True, exist_ok=False)
        detail_path = run_dir / "bandwidth-details.csv"
        write_detail_header(detail_path)
        atomic_write_text(run_dir / "config.json", json.dumps(vars(args), indent=2) + "\n")
        atomic_write_text(run_dir / "inventory.json", json.dumps({
            "source": local, "target": remote, "hardware": hardware,
        }, indent=2, ensure_ascii=False) + "\n")
        print("{} → {}，{} 个位置 × {} 张网卡 × {} 次 = {} 项".format(
            args.local_ip, reply["target_ip"], len(locations), len(hcas), args.repeats, total), flush=True)
        print("结果目录：" + str(run_dir), flush=True)
        base = {location: [list(local["hcas"]), []] for location in local["locations"]}
        rows, exit_code = [], 0
        try:
            for location in locations:
                for hca in hcas:
                    for repeat in range(1, args.repeats + 1):
                        print("[{}/{}] {} → {}，第 {} 次".format(len(rows) + 1, total, location, hca, repeat), flush=True)
                        row = run_case(peer, args, run_id, run_dir, location, hca, repeat,
                                       port_range, len(rows), local["hcas"])
                        rows.append(row)
                        append_detail(detail_path, row)
                        if row["status"] == "interrupted":
                            raise KeyboardInterrupt()
                        print("  {:.2f} Gb/s".format(row["throughput_gbps"]) if row["status"] == "ok"
                              else "  失败：" + row["error"], flush=True)
        except KeyboardInterrupt:
            exit_code = 130
            atomic_write_text(run_dir / "run-error.txt", "用户中断\n")
        except Exception as exc:
            exit_code = 1
            atomic_write_text(run_dir / "run-error.txt", str(exc) + "\n")
        topology = write_outputs(run_dir, base, rows, locations, hcas, args, hardware)
        complete = json.loads((run_dir / "result.json").read_text())["complete"]
        print("配置：" + str(topology), flush=True)
        print("报告：" + str(run_dir / "report.md"), flush=True)
        return exit_code or (0 if complete else 2)
    finally:
        if opened:
            try:
                peer.call("close")
            except Exception as exc:
                print("[清理提示] " + str(exc), file=sys.stderr)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Mooncake 双端拓扑标定：目标端不带IP，源端只传目标IP")
    parser.add_argument("target", nargs="?", help="目标IP；省略则作为目标端等待连接")
    parser.add_argument("-p", "--port", type=int, default=18515, help="控制端口；默认18515，两端一致")
    parser.add_argument("-D", "--duration", type=float, default=5.0, help="每项正式测试秒数，默认5")
    parser.add_argument("--repeats", type=int, default=2, help="每组合独立重复次数，默认2")
    parser.add_argument("--scope", choices=("all", "cpu"), default="all", help="标定范围；默认CPU+HIP，cpu表示CPU")
    parser.set_defaults(mc_te_filters=parse_mc_te_filters())
    parser.add_argument("-o", "--output", help="源端结果目录；默认results/calibration-时间戳")
    parser.add_argument("--self-test", action="store_true", help="本地自检")
    advanced = parser.add_argument_group("可选调优")
    advanced.add_argument("--locations", default="", help="部分位置，例如hip:0,cpu:0")
    advanced.add_argument("--hcas", default="", help="部分网卡，例如mlx5_2,mlx5_3")
    advanced.add_argument("--bind", default="0.0.0.0", help="目标端监听地址")
    advanced.add_argument("--rpc-port-base", type=int)
    advanced.add_argument("--timeout", type=float, default=60)
    advanced.add_argument("--operation", choices=("write", "read"), default="write")
    advanced.add_argument("--block-size", type=byte_size, default=1024 * 1024)
    advanced.add_argument("--batch-size", type=int, default=256)
    advanced.add_argument("--buffer-size", type=byte_size, default=512 * 1024 * 1024)
    advanced.add_argument("--slice-size", type=byte_size, default=1024 * 1024)
    advanced.add_argument("--qp", type=int, default=4)
    advanced.add_argument("--warmup-batches", type=int, default=2)
    advanced.add_argument("--cpu-numa-node", type=int)
    advanced.add_argument("--record-batch-latency", action="store_true")
    return parser.parse_args(argv)


def worker_main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("kind", choices=("target", "initiator"))
    parser.add_argument("--local-server-name", required=True)
    parser.add_argument("--target-server-name")
    parser.add_argument("--metadata-server", default="P2PHANDSHAKE")
    parser.add_argument("--location", required=True)
    parser.add_argument("--buffer-size", type=int, required=True)
    parser.add_argument("--operation", choices=("write", "read"), default="write")
    parser.add_argument("--block-size", type=int, default=1024 * 1024)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--duration", type=float, default=5)
    parser.add_argument("--warmup-batches", type=int, default=2)
    parser.add_argument("--cpu-numa-node", type=int)
    parser.add_argument("--record-batch-latency", action="store_true")
    parser.add_argument("--start-file")
    parser.add_argument("--start-timeout", type=float, default=60)
    parser.add_argument("--hard-timeout", type=int, default=300)
    args = parser.parse_args(argv)
    args.repeats = 1
    # A default OS signal still stops a worker blocked inside native code,
    # including when its controller has disconnected or was killed.
    signal.signal(signal.SIGALRM, signal.SIG_DFL)
    signal.alarm(args.hard_timeout)
    try:
        run_target(args) if args.kind == "target" else run_initiator(args)
    except Exception as exc:
        result_line("ERROR_JSON:", {"error": str(exc), "type": type(exc).__name__})
        raise


def run_self_test():
    args = parse_args(["--scope", "cpu"])
    validate_settings(args)
    assert choose_port_range(None, 16, 18515) == (20000, 29999)
    assert choose_port_range(25000, 16, 18515) == (25000, 25999)
    assert not rpc_port_range_is_allowed(20000, 62000)
    before = {"hca": {"xmit": 0, "rcv": 0}}
    source = {"hca": {"xmit": 1000, "rcv": 0}}
    target = {"hca": {"xmit": 0, "rcv": 1000}}
    assert evaluate_route(before, source, before, target, "write", "hca", 0.9, 4000)["verified"]
    assert not evaluate_route(before, source, before, target, "write", "hca", 0.9, 400000)["verified"]
    with tempfile.TemporaryDirectory() as directory:
        args.local_ip, args.target, args.repeats = "source", "target", 1
        path = write_outputs(Path(directory), {"cpu:0": [["hca"], []]}, [], ["cpu:0"], ["hca"], args)
        assert path.name == "topology-cpu-best.partial.json"
        assert (Path(directory) / "report.md").is_file()
    print("self-test: PASS")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "--_worker":
        worker_main(argv[1:])
        return 0
    args = parse_args(argv)
    if args.self_test:
        run_self_test()
        return 0
    if not 1 <= args.port <= 65535 or args.repeats <= 0:
        raise CalibrationError("端口或重复次数无效")
    if args.target:
        return run_client(args)
    with ControlServer((args.bind, args.port)) as server:
        print("目标端已就绪，监听 {}:{}".format(args.bind, args.port), flush=True)
        print("源端运行：python3 calibrate_mooncake_topology.py <本机数据面IP>" +
              (" -p " + str(args.port) if args.port != 18515 else ""), flush=True)
        print("标定完成后继续等待下一次连接；Ctrl-C退出。", flush=True)
        try:
            server.serve_forever(poll_interval=0.25)
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print("错误：" + str(exc), file=sys.stderr)
        raise SystemExit(1)
