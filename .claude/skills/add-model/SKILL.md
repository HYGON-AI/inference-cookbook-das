---
name: add-model
description: Guide for adding a new model deployment doc to inference-cookbook-das. Use this when asked to add a new model or create a new model deployment page.
---

## Docker 镜像与硬件规则

本节规则优先于后文示例。生成或更新 `## 模型列表` 表格时，必须检查 `docs/model-deployment/docker_images.md`。

- 检查对象：用户输入的框架名称、框架版本、硬件型号和网卡型号。
- 匹配方式：只有 `docker_images.md` 中存在框架、版本、适用硬件和网卡类型均匹配的行，`框架版本` 列才生成指向该文件的 Markdown 链接。
- **镜像链接确认**：匹配到镜像后，必须先向用户展示对应框架版本、硬件型号、网卡型号及完整镜像 tag，并发起确认是否添加镜像链接。仅在用户明确确认后生成链接，尚未确认或用户拒绝时保持纯文本版本号。
- 链接目标：从 `docs/model-deployment/vllm/*.md` 或 `docs/model-deployment/sglang/*.md` 指向镜像表时，使用 `../docker_images.md`。
- 链接格式：`[<版本号>](../docker_images.md)`。
- 版本号匹配原则：
  - 必须同时匹配框架名称、版本号、适用硬件和网卡类型；`适用硬件`、`网卡类型` 单元格用 `/` 分隔时，逐项匹配。
  - vLLM `0.15` 只匹配 vLLM `0.15`
  - vLLM `0.18` 只匹配 vLLM `0.18`，不匹配 `0.18-hotfix`
  - vLLM `0.18-hotfix` 只匹配 vLLM `0.18-hotfix`
  - vLLM `0.21` 只匹配 vLLM `0.21`
  - vLLM `0.28.1` 只匹配 vLLM `0.28.1`
  - SGLang `0.5.10` 只匹配 SGLang `0.5.10`
  - SGLang `0.5.12` 只匹配 SGLang `0.5.12`
  - SGLang `0.5.18` 只匹配 SGLang `0.5.18`
  - 硬件名称以平台简称匹配：`BW1000 64GB` 对应 `BW1000`，`BW1100 144GB`、`BW1100 96GB` 均对应 `BW1100`；显存容量仍须分别记录。
  - 不得把 `015`、`018`、`021`、`0281`、`0510`、`0512`、`0518` 等简写当作等价版本号匹配。
- 如果没有匹配到对应框架、版本、适用硬件和网卡类型，则保持原来的纯文本版本号，不要生成链接。

- 网卡型号严格区分 `mlx`、`shca` 和 `shca(sf_b075)`；vLLM `0.28.1` 的 BW1000 `shca(sf_b075)` 使用镜像表中专用的 `-sf_b075` tag，其他网卡按对应行使用。
- SGLang `0.5.12` 按硬件和网卡使用镜像，完整 tag 不得互换或缩写：
  - `scaleX40-3G`：`docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.12-ubuntu22.04-dtk26041-py3.10-scalex40-sf_b020`
  - `K100_AI` / `BW1000` / `BW1100`：`docker pull harbor.sourcefind.cn:5443/hcu/admin/base/sglang:0.5.12-ubuntu22.04-dtk2604-py3.10`

示例：

```markdown
| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/xxx](https://www.modelscope.cn/models/hygon/xxx) | INT8 W8A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 8 | TP8 | shca(sf_b075) | [**`>_`**](#xxx-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8-shcasf_b075) |
```

超节点示例：

```markdown
| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8](https://www.modelscope.cn/models/hygon/Qwen3.5-397B-A17B-Channel-FP8-w8a8) | FP8 W8A8 | [0.5.12](../docker_images.md) | scaleX40-3G | 144G | 24 | PP4TP2+DP16EP16 | shca | [**`>_`**](#qwen35-397b-a17b-channel-fp8-w8a8-fp8-w8a8-sglang-0512-scalex40-3g-144g-24x-pp4tp2dp16ep16-shca) |
```

# 新增模型部署文档规范

## 信息收集

在生成任何文档前，**必须先依次向用户询问以下信息**，每次只问一个问题，等待回答后再问下一个：

1. **模型卡**：模型在 ModelScope 或 HuggingFace 上的完整路径或 URL。
   例如：`hygon/GLM-5-Channel-INT4-w4a8`、`LLM-Research/Meta-Llama-3.1-70B-Instruct`
   **后续所有文档严格使用此处用户指定的模型 ID，不得推断或替换为其他模型 ID。**

2. **框架**：`vLLM` 还是 `SGLang`（二选一）

3. **框架版本**：
   - 选择 vLLM 时只接受：`0.15`、`0.18`、`0.18-hotfix`、`0.21` 或 `0.28.1`（其他版本需要用户重新输入）
   - 选择 SGLang 时只接受：`0.5.10`、`0.5.12` 或 `0.5.18`（其他版本需要用户重新输入）

4. **硬件平台**：从 `K100_AI`、`BW100`、`BW1000`、`BW1100`、`scaleX40-3G` 中选择，可多选（其他值需要用户重新输入）。同时确认每种硬件的显存容量和网卡型号：K100_AI/BW100/BW1000 为 `64G`，BW1100 有 `96G`、`144G` 两种（必须明确），scaleX40-3G 为 `144G`；网卡按镜像表选择 `mlx`、`shca` 或 `shca(sf_b075)`，存在多个可能型号时请用户明确。

5. **启动命令**：
   - 必须向用户展示以下固定询问话术，不能只作为内部规则；展示时必须原样输出 fenced `text` 代码块（即灰底、左上角显示 `text`、右上角带复制按钮的样式），不要使用 HTML `<div>`、普通段落或引用块。固定话术如下：

     ```text
     请提供启动命令，格式可选：
     - <完整 vllm serve 或 sglang serve 启动命令>、
     - 没有，参考 <模型名>
     - 没有,替我生成

     可选：
     硬件：如果你选择了多个硬件平台，请按硬件分别提供或标注命令；未标注的命令只可在 K100_AI、BW100、BW1000、BW1100 之间复用。同一硬件的多个显存规格或不同网卡型号需标注命令或明确可复用，scaleX40-3G 必须单独提供并标注命令
     部署方式：未指定时根据命令判断 IFB 或 PD，并提取实际 PP/TP/CP/DP/EP 等并行配置；如需同时新增 IFB 和 PD，请分别指定
     ```
   - 若用户提供了完整命令，按照上述话术和“启动命令规范化要求（提供命令时）”处理。
   - 若用户选择多个硬件，只提供一份未标注硬件的完整命令，该命令可在所选的 K100_AI、BW100、BW1000、BW1100 上复用；同一硬件的多个显存规格或不同网卡型号，按用户标注或明确的复用范围处理；scaleX40-3G 需单独提供命令。
   - 若用户未提供命令，根据模型信息、硬件平台和参考模型名（如有）查找参考或生成模板命令；具体规则见“启动命令模板生成规则（未提供命令时）”。

收集完以上全部信息后，再按照下方规范生成文档。

## 模型列表表格格式

模型部署文档的 `## 模型列表` 章节必须包含以下列，且顺序固定，vLLM 和 SGLang 共用以下格式：

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |

### 各列说明

- **框架版本**：使用信息收集阶段用户指定的框架版本（如 `0.28.1`、`0.5.12`、`0.5.18`），按本文件开头规则生成镜像链接。

- **模型**：严格使用信息收集步骤 1 中用户指定的模型 ID，带 ModelScope 链接。不得推断、替换或猜测为其他模型 ID。
  - `[<MODEL-ID>](https://www.modelscope.cn/models/<MODEL-ID>)`
    例如：`[hygon/GLM-5-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5-Channel-INT4-w4a8)`
  - 同一模型的多个行，后续行的模型列必须留空（用空格对齐），不得重复写模型链接。
  - 若本次新增行插在已有同一模型记录之后，即使框架版本、硬件平台、卡数或部署方式不同，也属于后续行，模型列仍必须留空。

- **量化方式**：使用标准格式，例如：`INT4 W4A16`、`INT4 W4A8`、`INT8 W8A8`、`FP8 W8A8`、`BF16`。

- **硬件型号**：使用 `K100_AI`、`BW100`、`BW1000`、`BW1100` 或 `scaleX40-3G`。
- **显存容量**：按信息收集阶段确认的单卡容量填写 `64G`、`96G` 或 `144G`。
- **网卡型号**：按实际使用的网卡填写 `mlx`、`shca` 或 `shca(sf_b075)`。

  **表格行排序**：同一模型的多条行先按框架版本从新到旧排序，同一版本内按 **scaleX40-3G → BW1100 → BW1000 → BW100 → K100_AI** 排列；同一硬件内显存从大到小，普通 IFB 记录在 PD 分离记录前，相同配置的 `mlx` 在 `shca` 系列前。

- **卡数**：整数，表示所需 HCU 总数量。

- **部署方式**：根据实际启动命令写明并行配置，多个并行维度严格按 PP → TP → CP → DP → EP 的顺序连续书写，例如 `TP2`、`TP8EP8`、`DP4EP4`、`PP2TP8`。PD 分离以 `+` 连接 P/D 两侧实际并行配置，两侧均遵循上述顺序，例如 `CP8EP8+DP16EP16`。IFB、PD 仅用于判断命令章节与 API 的结构；表格和标题中使用实际并行配置，无法由命令确定时向用户确认。

- **启动命令**：加粗的 `` >_ `` 图标作为锚点链接，跳转到文档内对应的启动命令章节。格式：
  `[**\`>_\`**](#<anchor>)`
  例如：`[**\`>_\`**](#glm-5-channel-int4-w4a8-int4-w4a8-sglang-0510-bw1000-64g-8x-tp8-mlx)`

  **锚点生成规则**（GitHub Markdown）：章节标题全部小写，空格转 `-`，保留字母、数字、`-` 和 `_`，删除 `.`、`/`、`+`、`(`、`)` 等标点。例如 `shca(sf_b075)` → `shcasf_b075`，`K100_AI` → `k100_ai`。

## 启动命令规范化要求（提供命令时）

若用户提供了完整的 `vllm serve` 或 `sglang serve` 命令，先按项目贡献要求中的文档规范检查是否需要改写。内部可保留原始命令用于判断，但默认不要向用户展示完整的原始命令对比。

只允许做以下最小必要规范化：

- 中文与编码：读取或编辑中文 Markdown 时必须使用 UTF-8；不得把终端显示出的乱码文本复制写回文档。
- 启动入口：`python -m sglang.launch_server` 或 `python3 -m sglang.launch_server` 改为 `sglang serve`，保留原命令关键参数，并在最终回复中说明。
- 注释清理：删除说明性注释、分隔线、被注释掉的命令（如 `# xxx`、`# export ...`、`# vllm serve ...`、`#===============...`），以及命令行或环境变量行末尾的行内注释；只保留有效命令内容，例如 `export VLLM_REJECT_SAMPLE_OPT=0 # ...` 应规范为 `export VLLM_REJECT_SAMPLE_OPT=0`。
- 变量处理：不要定义额外的 shell 变量（除了必要的 vllm / sglang 环境变量）,若只用于日志、目录、时间戳、端口包装或输出重定向，则删除；若是核心启动参数的别名且已明确赋值，则直接内联为实际值；若用于核心启动参数但未明确赋值，必须停止生成并请用户提供明确赋值，不得保留变量引用、推断或补写默认值。
- 模型与端口：若用户命令中的模型路径或模型名称与信息收集阶段用户指定的模型 ID 不一致，必须提示用户将本地路径或非规范模型名称替换为信息收集阶段用户指定的官方模型 ID，并在获得用户确认后才能继续生成文档；端口按部署方式处理：IFB 恢复框架默认端口（vLLM `8000`、SGLang `30000`），PD 分离按对应章节结构处理 P/D 节点服务端口与 Router/proxy 端口，除非用户明确要求保留自定义端口。相关替换说明只写在最终回复中，不得写入部署 md 文档正文。
- 格式整理：调整换行、缩进和参数排列，使命令块符合文档格式。

以下内容属于最佳实践启动配置，必须保留并写入对应 bash 代码块：

- `export` 环境变量本体，尤其是通信、采样、缓存、融合算子、attention、MoE、量化、spec decode、lightop、profiling、debug、诊断等框架/运行时相关开关；保留变量行，不保留变量行上的解释性注释。
- `vllm serve` / `sglang serve` 的量化参数、并行参数、显存参数、上下文长度、prefix cache、KV cache、speculative decoding、compilation config 等核心参数。

除以上允许改写范围外，不得擅自删除、重排或改写用户提供的 shell 命令、环境变量、量化参数、并行参数、核心启动参数或运维步骤；不得为用户未提供的参数、未赋值变量或缺失配置补默认值。若不确定某一行是日志包装还是最佳实践配置，默认保留其有效命令内容；如需标注判断，只能写在给用户的最终回复中，不得写入部署 md 文档正文。

## 启动命令模板生成规则（未提供命令时）

当用户回复“没有”或未提供现成启动命令时，仅表示用户没有提供现成命令；

处理顺序：

1. 若用户额外提供参考模型名，先在已有部署文档中查找该参考模型的命令；没有找到该参考模型，或没有对应硬件/显存/网卡/部署方式的参考命令时，告诉用户没有对应参考，停止生成，并询问是否先跳过。
2. 若用户没有提供参考模型名，在已有部署文档中查找同框架、同版本、架构/量化方式相近的启动命令。
3. 找到参考命令后，可直接作为模板来源生成启动命令；最终回复中说明参考了哪个已有模型/文件，以及做了哪些必要替换或估算。
4. 仍无合适参考时，生成基础模板命令，只使用用户指定模型 ID、按规则估算的 TP/卡数、框架通用必要参数和量化必要参数，并在最终回复说明未套用其他模型的优化参数。

生成模板命令时必须遵守以下规则；`scaleX40-3G` 不适用下文的普通服务器 TP 估算规则，依据同平台实际参考配置或用户提供的命令确定。

- 参考已有 md 命令时，必须把来源命令中的模型 ID 替换为信息收集第 1 步用户指定的模型 ID；不得把参考模型名或已有 md 命令中的其他模型 ID 写入本次文档。
- 不得跨框架、跨版本、跨硬件型号、跨显存容量或跨网卡型号套用启动参数、环境变量或运行时开关；必须查找同版本、同硬件、同显存、同网卡的参考命令。
- `tensor-parallel-size` / `--tp-size` / `-tp` 必须按下方显存规则重新估算，不能直接沿用参考命令里的卡数：
  - 必须按下方固定表格读取所选硬件的单卡显存。

   | 硬件平台  | 单卡显存 |
   | --------- | -------- |
   | `K100_AI` | 64 GB    |
   | `BW100`   | 64 GB    |
   | `BW1000`  | 64 GB    |
   | `BW1100`  | 96 GB 或 144 GB（使用已确认容量） |

  - 根据模型权重和单卡显存计算所需 TP：`required_tp = model_weight_GB / gpu_mem_GB`，并预留 20%~30% 显存余量。
  - TP 取值必须满足硬件拓扑约束：当估算结果 `<= 8` 时，向上取最近的 2 的幂（`1`、`2`、`4`、`8`）；当估算结果 `> 8` 时，只能取 `8 * 2^n`（`16`、`32`、`64`、`128` ...），不得取 `12`、`24`、`40` 等非 `8 * 2^n` 值。
  - 当参考命令的卡数 `<= 8`、重新估算后的总卡数 `> 8`，且框架为 vLLM `0.18` 或 `0.21` 时，不要把总卡数直接写成单节点 `-tp <总卡数>` / `--tensor-parallel-size <总卡数>`；应按 `节点数 = 总卡数 / 8` 生成多节点命令，且此时每个节点的 TP 固定为 `8`。只新增多节点参数，不改写参考命令已有的其它并行参数。
    例如：参考命令单节点 8 卡，本次估算总卡数为 16，则生成 2 个节点；两个节点都保留参考命令原有的每节点卡数参数（`-tp 8` 或 `--tensor-parallel-size 8`），并分别增加 `--nnodes 2`、`--node-rank 0/1`、`--master-addr <node0_ip>`，最后一个节点追加 `--headless`。
  - 若用户提供的现成启动命令中 TP 不满足上述取值约束，必须先提示用户确认是否按规则调整 TP；获得确认后再修改命令和表格卡数，不得静默改写。

模型权重可按以下方式估算：

- BF16 ≈ 参数量 * 2 GB
- FP8 / INT8 W8A8 ≈ 参数量 * 1 GB
- FP4 / INT4 W4A16 / INT4 W4A8 / AWQ ≈ 参数量 * 0.5 GB
- MoE 模型使用总权重大小（all experts）估算，而不是 active params。

写入或展示模板命令时，必须说明参考来源；若未找到合适参考，则说明生成的是基础模板。

## 启动命令章节格式

**每一个表格行对应一个 `###` 章节**，章节标题格式固定为：

```
### <MODEL> <QUANT> <FRAMEWORK> <VERSION> <HW> <VRAM> <Nx> <MODE> <NIC>
```

- `<MODEL>`：模型权重名（去掉组织名前缀）。
- `<QUANT>`：与表格量化方式完全一致，如 `INT8 W8A8`。
- `<FRAMEWORK>`：`vLLM` 或 `SGLang`。
- `<VERSION>`、`<HW>`、`<VRAM>`、`<MODE>`、`<NIC>`：与表格对应列完全一致。
- `<Nx>`：总卡数加 `x`（如 `8x`、`32x`、`24x`）。

例如：
- `### GLM-5-Channel-INT4-w4a8 INT4 W4A8 SGLang 0.5.10 BW1000 64G 8x TP8 mlx` → anchor `#glm-5-channel-int4-w4a8-int4-w4a8-sglang-0510-bw1000-64g-8x-tp8-mlx`
- `### GLM-5-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.28.1 BW1000 64G 16x TP16EP16 shca(sf_b075)` → anchor `#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075`

### SGLang IFB 章节结构

SGLang 单节点 IFB 章节为一个 bash 代码块；多节点时按实际节点使用 `#### Node 0` 等子标题：

**缩进规范**：`sglang serve \` 单独占第一行，后续每个参数独占一行，统一缩进 **2 个空格**。

````markdown
### GLM-5-Channel-INT4-w4a8 INT4 W4A8 SGLang 0.5.10 BW1000 64G 8x TP8 mlx

```bash
sglang serve \
  --model-path hygon/GLM-5-Channel-INT4-w4a8 \
  --trust-remote-code \
  --tp-size 8 \
  ...
```
````

### SGLang PD 分离章节结构

SGLang PD 分离章节开头加一行 IB 网卡配置说明，然后用 `####` 划分各节点。**缩进规范同 IFB**：`sglang serve \` 首行，后续参数缩进 2 个空格。P/D 节点服务端口使用 `30000`，Router 使用 `30001`，除非用户明确要求保留具体自定义端口。

````markdown
### GLM-5-Channel-INT4-w4a8 INT4 W4A8 SGLang 0.5.18 BW1000 64G 32x PP2TP8CP8+DP16EP16 mlx

网卡配置参考：[IB 网卡](../../troubleshooting/common-issues.md#ib网卡)。

#### P node 0

```bash
export ...

sglang serve \
  --model-path hygon/GLM-5-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<P_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<P_node0_ip>:5000" \
  --nnodes <P节点数> \
  --node-rank 0 \
  --tp-size <tp> \
  --disaggregation-mode prefill \
  ...
```

#### P node 1

```bash
export ...

sglang serve \
  --model-path hygon/GLM-5-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<P_node1_ip>" \
  --port 30000 \
  --dist-init-addr "<P_node0_ip>:5000" \
  --nnodes <P节点数> \
  --node-rank 1 \
  --tp-size <tp> \
  --disaggregation-mode prefill \
  ...
```

#### D node 0

```bash
export ...

sglang serve \
  --model-path hygon/GLM-5-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<D_node0_ip>" \
  --port 30000 \
  --dist-init-addr "<D_node0_ip>:5000" \
  --nnodes <D节点数> \
  --node-rank 0 \
  --tp-size <tp> \
  --disaggregation-mode decode \
  ...
```

#### D node 1

```bash
export ...

sglang serve \
  --model-path hygon/GLM-5-Channel-INT4-w4a8 \
  --trust-remote-code \
  --host "<D_node1_ip>" \
  --port 30000 \
  --dist-init-addr "<D_node0_ip>:5000" \
  --nnodes <D节点数> \
  --node-rank 1 \
  --tp-size <tp> \
  --disaggregation-mode decode \
  ...
```

#### Router

```bash
python3 -m sglang_router.launch_router \
  --pd-disaggregation \
  --prefill http://<P_node0_ip>:30000 \
  --decode http://<D_node0_ip>:30000 \
  --policy cache_aware \
  --port 30001
```
````

### vLLM IFB 章节结构

vLLM 单节点 IFB 章节为一个 bash 代码块；多节点时按实际节点使用 `#### rank 0` 等子标题：

**缩进规范**：`vllm serve <model-id> \` 单独占第一行，后续每个参数独占一行，统一缩进 **2 个空格**。

````markdown
### GLM-5-Channel-INT4-w4a8 INT4 W4A8 vLLM 0.18 BW1100 144G 8x TP8 mlx

```bash
export VLLM_USE_MODELSCOPE=1
export ...

vllm serve hygon/GLM-5-Channel-INT4-w4a8 \
  -q <quantization> \
  --trust-remote-code \
  --dtype bfloat16 \
  -tp 8 \
  ...
```
````

### vLLM PD 分离章节结构

以下为 vLLM 0.18 的 DuSwiftConnectorDp 示例，其他版本应根据用户命令或同版本参考确定连接器与路由方式。此示例的代理（proxy）内置于 P 节点进程中，通过 `--kv-transfer-config` 的 `proxy_port` 对外暴露，无需独立 Router 进程。**缩进规范同 IFB**：`vllm serve <model-id> \` 首行，后续参数缩进 2 个空格。章节开头加一行说明 P 节点和 D node 0 的示例 IP，然后用 `####` 划分各节点：

````markdown
### GLM-5-Channel-INT8-w8a8 INT8 W8A8 vLLM 0.18 BW1100 144G 24x TP8+DP16EP16 mlx

#### P node

```bash
export VLLM_USE_MODELSCOPE=1
export ...
export VLLM_USE_DP_CONNECTOR=1

vllm serve hygon/GLM-5-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  ...
  --enable-lightly-cp --enable-lightly-cplb \
  --enforce-eager \
  --kv-transfer-config '{"kv_connector":"DuSwiftConnectorDp","kv_role":"kv_producer","kv_buffer_size":"1e4","kv_port":"21002","kv_connector_extra_config":{"proxy_ip":"<P_node_ip>","proxy_port":"30001","http_port":"8000","send_type":"PUT_ASYNC","instance_ip":"<P_node_ip>"}}'
```

#### D node 0

```bash
export VLLM_USE_MODELSCOPE=1
export ...
export VLLM_USE_DP_CONNECTOR=1

vllm serve hygon/GLM-5-Channel-INT8-w8a8 \
  -q slimquant_marlin \
  --trust-remote-code \
  ...
  --kv-transfer-config '{"kv_connector":"DuSwiftConnectorDp","kv_role":"kv_consumer","kv_buffer_size":"1e9","kv_port":"21003","kv_connector_extra_config":{"proxy_ip":"<P_node_ip>","proxy_port":"30001","http_port":"8000","send_type":"PUT_ASYNC","instance_ip":"<D_node0_ip>"}}' \
  --data-parallel-size-local 8 \
  --data-parallel-address <D_node0_ip> \
  --data-parallel-rpc-port 1127 \
  --data-parallel-start-rank 0 \
  --disable-custom-all-reduce
```

#### D node 1

```bash
...（同 D node 0，--data-parallel-start-rank 改为上一个 D node 的起始 rank + data-parallel-size-local；最后一个 D node 加 --headless）
```
````

## 模型相关说明

### SGLang

- **模型 ID**：使用 ModelScope 上的完整路径，例如 `hygon/GLM-5-Channel-INT4-w4a8`
- **启动命令**：使用 `sglang serve`（不用 `python -m sglang.launch_server`）
- **必须加**：`--trust-remote-code`
- **`--host`**：PD 分离模式必须指定，填写当前节点对外可达的 IP；IFB 不需要。多节点部署按示例使用各节点 IP 占位符，实际部署时替换为真实地址
- **`--dist-init-addr`**：多节点必须指定。格式 `<IP>:5000`。node 0 用自身 IP，其余节点填 node 0 的 IP
- **`--served-model-name`**：PD 分离时所有 P/D 节点必须设置相同的值；API 调用的 `model` 字段须与此一致
- **端口**：SGLang 默认 `30000`。Router 与 P node 0 同机时需换端口（推荐 `30001`）；不在文档中显式指定端口除非有特殊原因

### vLLM

- **模型 ID**：使用 ModelScope 上的完整路径，例如 `hygon/GLM-5-Channel-INT8-w8a8`
- **启动命令**：使用 `vllm serve`
- **`--served-model-name`**：PD 分离时所有 P/D 节点必须设置相同的值；API 调用的 `model` 字段须与此一致
- **端口**：vLLM 默认 `8000`（HTTP）；不在文档中显式指定 `--port` 除非有特殊原因
- **`--kv-transfer-config`**：上述 DuSwiftConnectorDp PD 示例中，P 节点为 `kv_producer`，D 节点为 `kv_consumer`
  - `proxy_port`：P 节点对外暴露的代理端口，客户端通过此端口发送请求（推荐 `30001`）
  - `http_port`：节点自身的 HTTP 端口，须与 `--port` 一致（默认 `8000`）
  - `kv_port`：KV 张量传输端口，P 节点与 D 节点须不同（如 P 用 `21002`，D 用 `21003`）
  - `instance_ip`：当前节点实际 IP
  - `proxy_ip`：P 节点 IP（P/D 节点均填 P 节点 IP）
- **D 节点多机**：通过 `--data-parallel-*` 参数配置；最后一个 D 节点加 `--headless`
- **上述 vLLM 0.18 PD 示例的 P 节点参数**：`--enable-lightly-cp --enable-lightly-cplb --enforce-eager`，其他版本按对应命令处理

## API 调用章节格式

`## API 调用` 章节分两个子节：`### IFB` 和 `### PD 分离`。已有子节保持不动；本次新增 IFB 且缺少 `### IFB` 时才补 `### IFB`，本次新增 PD 分离且缺少 `### PD 分离` 时才补 `### PD 分离`，两者都新增且都缺少时才同时补两个子节。新增的 API 调用示例必须包含可直接验证服务的完整 curl 命令、有效 JSON 和本次模型 ID（或命令中的实际 `--served-model-name`），将下方示例中的省略号替换为完整请求内容。

### SGLang

````markdown
## API 调用

### IFB

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:30000/v1", api_key="not-needed")
response = client.chat.completions.create(
    model="hygon/GLM-5-Channel-INT4-w4a8",  # 替换为实际使用的模型名
    messages=[...],
    max_tokens=2048,
)
```

```bash
curl http://localhost:30000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/GLM-5-Channel-INT4-w4a8", "messages": [...], "max_tokens": 128}'
```

### PD 分离

PD 分离模式下，客户端请求发送到 SGLang Router，而非直接发送到 P/D 节点。示例中 Router 端口为 `30001`。

```python
client = OpenAI(base_url="http://<router_ip>:30001/v1", api_key="not-needed")
```

```bash
curl http://<router_ip>:30001/v1/chat/completions ...
```
````

### vLLM

````markdown
## API 调用

### IFB

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="hygon/GLM-5-Channel-INT4-w4a8",  # 替换为实际使用的模型名
    messages=[...],
    max_tokens=2048,
)
```

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "hygon/GLM-5-Channel-INT4-w4a8", "messages": [...], "max_tokens": 128}'
```

### PD 分离

vLLM DuSwiftConnectorDp PD 示例中，客户端请求发送到 P 节点的代理端口（`proxy_port`，示例中为 `<P_node_ip>:30001`）；其他连接器按实际 proxy/Router 配置填写。

```python
client = OpenAI(base_url="http://<P_node_ip>:30001/v1", api_key="not-needed")
```

```bash
curl http://<P_node_ip>:30001/v1/chat/completions ...
```
````

## 示例（SGLang GLM-5）

````markdown
## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/GLM-5-Channel-INT8-w8a8](https://www.modelscope.cn/models/hygon/GLM-5-Channel-INT8-w8a8) | INT8 W8A8 | [0.5.10](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-5-channel-int8-w8a8-int8-w8a8-sglang-0510-bw1100-144g-8x-tp8-mlx) |
|  | INT8 W8A8 | [0.5.10](../docker_images.md) | BW1100 | 144G | 24 | TP8CP8+DP16EP16 | mlx | [**`>_`**](#glm-5-channel-int8-w8a8-int8-w8a8-sglang-0510-bw1100-144g-24x-tp8cp8dp16ep16-mlx) |
| [hygon/GLM-5-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5-Channel-INT4-w4a8) | INT4 W4A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-sglang-0518-bw1000-64g-8x-tp8-mlx) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | BW1000 | 64G | 32 | PP2TP8CP8+DP16EP16 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-sglang-0518-bw1000-64g-32x-pp2tp8cp8dp16ep16-mlx) |
|  | INT4 W4A8 | [0.5.18](../docker_images.md) | BW100 | 64G | 8 | TP8 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-sglang-0518-bw100-64g-8x-tp8-mlx) |
````

## 示例（vLLM GLM-5）

````markdown
## 模型列表

| 模型 | 量化方式 | 框架版本 | 硬件型号 | 显存容量 | 卡数 | 部署方式 | 网卡型号 | 启动命令 |
| ---- | -------- | -------- | -------- | -------- | ---- | -------- | -------- | -------- |
| [hygon/GLM-5-Channel-INT4-w4a8](https://www.modelscope.cn/models/hygon/GLM-5-Channel-INT4-w4a8) | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 144G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-144g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1100 | 96G | 8 | TP8EP8 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-mlx) |
|  | INT4 W4A8 | [0.28.1](../docker_images.md) | BW1000 | 64G | 16 | TP16EP16 | shca(sf_b075) | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075) |
|  | INT4 W4A8 | [0.21](../docker_images.md) | BW1100 | 144G | 8 | TP8 | mlx | [**`>_`**](#glm-5-channel-int4-w4a8-int4-w4a8-vllm-021-bw1100-144g-8x-tp8-mlx) |
````

## 文件命名规范

**不要为每个具体模型变体单独创建文件。** 使用**模型系列**文件，将同系列的不同版本/规格合并在一个文件中：

- ✅ 正确：在 `qwen3.md` 中增加 Qwen3-235B-A22B 的章节
- ❌ 错误：新建 `qwen3-235b-a22b.md`

**判断规则**：
- 文件归属：优先使用 `docs/model-deployment/{vllm|sglang}/` 下已有的同系列文件（如 `qwen3.md`、`kimi-k2.md`），不存在时才新建以系列命名的文件（如 `deepseek-v3.md`、`glm-5.md`）。带显式版本号的模型优先归入相同大/小版本文件；若仓库已按版本拆分（如已有 `deepseek-v3.md` 与 `deepseek-v3.2.md`），新增 `DeepSeek-V3.1` 应使用或新建 `deepseek-v3.1.md`，不要合并到 `deepseek-v3.md`。显式大/小版本后的后缀（如 `DeepSeek-V3.1-Terminus`、`Qwen3.5-Instruct`）不单独建文件，仍归入对应大/小版本系列文件（如 `deepseek-v3.1.md`、`qwen3.5.md`）。
- 原有内容保护与记录修正：补充新模型时，已有记录和已有启动命令的内容必须保持原样；只有用户再次提供相同模型、框架、版本、硬件、显存、网卡、卡数和部署方式时，才视为修正对应已有记录；如用户明确指明修改某条已有记录，可同步修改该记录的配置。不同配置必须保留旧记录并新增对应记录；用户只选择部分硬件时，只匹配或新增这些硬件，不得自动扩展到其他硬件平台。除此之外，不得改写、补齐、规范化、合并或拆分已有表格行、`###` 标题、命令参数、环境变量和说明文字。为插入本次新增内容，可以最小范围移动已有行/章节，但必须保持表格行与对应启动命令章节成对同步。默认排序和章节同步规则只用于判断本次新增内容的位置和相对顺序。
- 默认排序：插入位置先按模型规模从小到大排列（如 4B、9B、27B、35B、122B、397B）；同一规模下按基础模型名称主体的自然字典序排列，并将同一基础模型及其量化/后缀变体归为同一组（如 `Qwen3.5-27B`、`Qwen3.5-27B-W8A8`连续排列）。同一基础模型组内，基础模型优先，其后按 `BF16`  → `INT8/W8A8`→ `FP8` → `INT4/W4A8` → `AWQ` 排列量化变体，再按自然字典序排列指令/聊天/推理等后缀变体（如 `Chat` → `Instruct` → `Reasoning` → `Thinking`）；同一后缀变体的量化版本仍按上述量化优先级排序，未列出的变体按模型 ID 自然字典序排列。
- 同一模型记录同步检查:新增或修正模型记录时，同一条记录的模型列表链接、标题及代码块使用同一用户指定模型 ID；表格中的量化方式、框架版本、硬件型号、显存容量、卡数、部署方式、网卡型号须与 `###` 标题和启动命令锚点同步。修改后必须搜索旧模型名/旧锚点，确认本次记录范围内无残留。
- 章节同步：先确定本次新增记录在 `## 模型列表` 表格中的位置，再把对应 `###` 启动命令章节放到 `## 启动命令` 中相同的相对位置；模型列表行与启动命令章节必须一一对应、位置一致。不得为了减少 diff 或避免打断已有块而把新增命令追加到末尾。只有无法判断新增章节的合理位置时，才追加到章节末尾并在最终说明中提示原因。

## 最终步骤：更新 README 支持矩阵

生成部署文档后，**必须同步更新 `README.md` 的 `📋 模型列表` 支持矩阵**。

### 矩阵结构

矩阵为 HTML 表格，列顺序固定：**厂商 → 模型 → 框架 → K100_AI → BW100 → BW1000 → BW1100**。scaleX40-3G 仍可写部署文档，README 无独立硬件列；仅新增该平台时不据此标记其他硬件。

仅列出已有部署文档的框架；同时有 vLLM 和 SGLang 文档时，模型名称列使用 `rowspan="2"`。仅有一个框架时只写一行，模型列不设 rowspan；若后面还有同厂商模型，按 README 现有样式补 `<tr></tr>` 空行。双框架示例：

```html
<tr>
  <td rowspan="2">ModelName</td>
  <td>vLLM</td>
  <td align="center">-</td>
  <td align="center">-</td>
  <td align="center"><a href="docs/model-deployment/vllm/filename.md">✅</a></td>
  <td align="center">-</td>
  <td align="center">-</td>
</tr>
<tr>
  <td>SGLang</td>
  <td align="center">-</td>
  <td align="center">-</td>
  <td align="center">-</td>
  <td align="center">-</td>
</tr>
```

单元格取值：
- **有文档且支持该硬件**：`<td align="center"><a href="docs/model-deployment/{vllm|sglang}/{filename}.md">✅</a></td>`
- **暂未验证**：`<td align="center">-</td>`
- **开发中**：`<td align="center">🚧</td>`

### 操作步骤

1. **在矩阵中查找该模型**：
   - **找到了**：只修改对应框架行中已验证的硬件单元格；未覆盖平台的原值（包括已有链接）保持不动。若新增第二个框架，合并模型单元格并使用 `rowspan="2"`，替换原有空行（如有）。
   - **找不到**：在对应厂商的 `<tbody>` 中按发布时间从新到旧插入已有部署文档的框架行，参照上方结构；当实际 `<tr>` 数量变化时，同步调整厂商单元格的 rowspan（含空行）。

2. **文档路径**格式为：`docs/model-deployment/{vllm|sglang}/{filename}.md`，`{filename}` 与部署文档文件名一致；需要区分具体模型变体或硬件配方时，附加对应启动命令锚点。

3. **只改动必要行**，不调整其他模型的内容，保持 diff 最小。若需要创建 Git 提交，按 CONTRIBUTING.md 使用小写框架前缀 `vllm/<model>: <summary>` 或 `sglang/<model>: <summary>`。
