<div align="center">

# 尖叫效应传播机制及仿真研究

**基于有向社交网络、脉冲影响与 SEIR 式状态转换的信息扩散历史研究代码。**

<p>
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md"><b>简体中文</b></a>
</p>

<p>
  <a href="https://github.com/Zysishuiyears/scream-effect-propagation-simulation">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github" alt="GitHub repository">
  </a>
  <a href="https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09">
    <img src="https://img.shields.io/badge/Paper-DOI-2f6f9f" alt="Paper DOI">
  </a>
  <img src="https://img.shields.io/badge/Status-Legacy%20Research%20Snapshot-8a2be2" alt="Legacy research snapshot">
  <img src="https://img.shields.io/badge/Python-3.10%20Historical-3776AB?logo=python&logoColor=white" alt="Historical Python 3.10 environment">
</p>

<p>
  <a href="#项目概览">概览</a> |
  <a href="#问题抽象">问题</a> |
  <a href="#数据说明">数据</a> |
  <a href="#方法概览">方法</a> |
  <a href="#实验脚本">实验</a> |
  <a href="#候选运行方式尚未验证">运行</a> |
  <a href="#引用">引用</a>
</p>

</div>

---

<p align="center">
  <img src="121.png" alt="仓库中保存的社交网络结构示意图" width="720">
</p>

<p align="center"><em>项目中保存的社交网络结构示意图。此处仅作研究背景展示，不代表重新生成并验证的 benchmark 结果。</em></p>

## 项目概览

本仓库保存论文《尖叫效应传播机制及仿真研究》相关的 Python
实验代码、网络数据、中间表格、图像和历史工作材料。

研究将“尖叫效应”抽象为社交网络中突然出现的高强度信息爆发，并将有向赋权图、
LeaderRank 式节点影响力、脉冲函数、兴趣阈值和 SEIR 式状态过程结合起来。
论文比较了三类干预策略：

1. 提高用户兴趣阈值；
2. 降低脉冲传播强度；
3. 通过移除 `k`-core 中的结构关键用户抑制传播。

> [!IMPORTANT]
> 本仓库首先是 **2023 年研究代码的历史归档**，不是已经重新工程化并完成
> 端到端验证的一键复现包。当前文档明确区分论文模型、现有代码实现与历史输出，
> 不声称二者已经逐项对齐。

### 关联论文

| 字段 | 内容 |
| --- | --- |
| 中文题名 | 尖叫效应传播机制及仿真研究 |
| 英文题名 | Research of the Propagation Mechanism of Scream Effect and its Simulation |
| 作者 | 姜政旭、姚嘉祺、孟令钧、王建、曹永昌 |
| 期刊 | 《数学建模及其应用》 |
| 年卷期 | 2023，12(4) |
| 页码 | 64-72+106 |
| DOI | [`10.19943/j.2095-3070.jmmia.2023.04.09`](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09) |

## 问题抽象

给定有向社交网络 `G=(V,E)`，节点表示用户，有向边 `(u,v)` 表示用户 `u`
可能影响用户 `v`。

| 组成部分 | 研究中的作用 |
| --- | --- |
| 有向网络 | 表示非对称的信息影响关系 |
| 边权 | 表示一条入边承载的相对影响 |
| 节点排序 | 近似用户的基础影响力 |
| 脉冲函数 | 描述突然出现且可能重复的注意力爆发 |
| 兴趣阈值 | 判断累积影响是否足以触发参与 |
| SEIR 式状态 | 跟踪易感、潜伏、传播和退出节点 |
| 干预操作 | 改变阈值、脉冲强度或网络结构 |
| 输出 | 节点状态数量或传播总量的时间序列 |

四类状态的含义为：

- `S` — **易感**：尚未进入传播过程；
- `E` — **潜伏**：已经受到影响，但仍处于潜伏期；
- `I` — **传播**：正在向下游传递信息；
- `R` — **退出**：已完成传播或不再参与。

## 项目特点

- 保存已发表论文对应的代码与实验档案，并提供 DOI 和机器可读引用信息。
- 包含 10 组匿名 Facebook ego-network 数据，以及代码使用的 324 节点、
  5,028 条有向边的预处理网络。
- 实现脉冲驱动的影响力、随机阈值、几何分布潜伏时间和
  `S \rightarrow E \rightarrow I \rightarrow R` 状态转换。
- 包含基准、阈值、脉冲强度和 `k`-core 移除实验脚本。
- 通过原始导入标签和复现说明保留来源，并公开记录论文与代码之间的差异。

## 数据说明

### 预处理仿真网络

| 文件 | 当前内容 | 字段含义 |
| --- | ---: | --- |
| `nodes.csv` | 324 个节点 | `ID`、`Label` |
| `edges.csv` | 5,028 条有向边 | `Source`、`Target` |

现有代码在运行时随机生成边权，而不是从 `edges.csv` 读取权重。脚本没有固定全局
随机种子，因此不同运行的边权、阈值和潜伏时间可能不同。

### Stanford SNAP ego-Facebook 数据

`facebook/` 保存
[Stanford SNAP ego-Facebook 官方页面](https://snap.stanford.edu/data/ego-Facebook.html)
发布的 10 组匿名 ego-network 文件：

| 后缀 | 含义 |
| --- | --- |
| `.edges` | ego-network 内的边 |
| `.feat` | 匿名节点特征值 |
| `.featnames` | 匿名特征定义 |
| `.egofeat` | ego 节点特征 |
| `.circles` | 社交圈分组 |

SNAP 页面给出的数据引用为 J. McAuley 和 J. Leskovec，*Learning to
Discover Social Circles in Ego Networks*，NIPS 2012。本仓库不会重新授予
第三方数据许可；再分发或复用前应核对原始页面及其适用条款。

### 历史输出表

`df1.csv` 至 `df4.csv` 均包含 `0` 到 `30` 的 31 个时间点。

| 文件 | 历史用途 | 重要说明 |
| --- | --- | --- |
| `df1.csv` | S/E/I/R 时间序列 | 当前值被额外乘以 324，总量并非 324 |
| `df2.csv` | 兴趣阈值方案比较 | 展示列名没有完整记录内部参数 |
| `df3.csv` | 脉冲强度方案比较 | 文件形状与现有默认导出路径不完全一致 |
| `df4.csv` | `k`-core 移除方案比较 | 使用 GBK 编码，记录的是传播总量而非仅 `R` |

这些文件是研究来源档案，不是当前环境重新生成并独立核验的 benchmark。

## 方法概览

### 论文模型抽象

对于从 `u` 指向 `v` 的入边，归一化影响因子为

$$
\beta_{uv} =
\frac{w_{uv}}{\sum_{x\in N^-(v)} w_{xv}}.
$$

节点主动影响由节点重要性和时间脉冲共同决定：

$$
P_v(t)=LR(v)\,g(t).
$$

被动影响聚合上游用户贡献，并保留上一时刻的衰减项：

$$
Q_v(t)=\sum_{u\in N^-(v)} P_u(t)\,\beta_{uv}
      + e^{-\lambda}Q_v(t-1).
$$

当被动影响超过兴趣阈值 `\theta_v` 时，节点被触发：

$$
\chi_v(t)=\mathbf{1}\!\left[Q_v(t)>\theta_v\right].
$$

潜伏节点的持续时间服从参数为 `p` 的几何分布：

$$
\Pr(T=t)=(1-p)^{t-1}p,
\qquad
\mathbb{E}[T]=\frac{1}{p}.
$$

以上公式概括论文模型，并不表示现有脚本逐项原样实现了每一个公式。

### 当前代码路径

1. `random_function.py` 随机生成并归一化边权。
2. `leadrank.py` 计算基于前驱的阻尼排序，并将名次映射为节点分数。
3. `Pulse_function.py` 生成基线和相互重叠的七步脉冲。
4. `parameter_calculate.py` 计算入边权重偏重、主动/被动影响、阈值和指示变量。
5. `spread.py` 执行 `S \rightarrow E \rightarrow I \rightarrow R` 转换。

当前代码在第一个时间步之后使用

$$
Q_v(t)=\sum_{u\in N^-(v)} P_u(t)\,\beta_{uv}
      + \frac{1}{3}Q_v(t-1),
$$

因此固定的 `1/3` 保留比例是对论文一般衰减项的实现层特化。

## 实验脚本

| 研究内容 | 脚本 | 当前行为 |
| --- | --- | --- |
| 基准状态演化 | `main.py` | 模拟 S/E/I/R 序列并写入 `df1.csv` |
| 提高兴趣阈值 | `main2.py` | 比较阈值倍数并写入 `df2.csv` |
| 降低脉冲强度 | `main3.py` | 改变脉冲参数并写入 `df3.csv` |
| 屏蔽关键用户 | `main4.py` | 移除指定 NetworkX `k`-core 并写入 `df4.csv` |
| 节点逐时刻状态 | `main5.py` | 未完成；当前第 80 行存在语法错误 |
| 输入转换 | `read_data.py` | 从 `facebook/0.edges` 重建根目录 CSV |
| 影响力计算 | `parameter_calculate.py` | 计算排序、影响、阈值和指示变量 |
| 状态转换 | `spread.py` | 实现 SEIR 式状态更新 |
| 网络示意图 | `Schematic_diagram.py` | 使用 Graphviz 布局绘制随机有向图 |

论文中的仿真结果显示，三类干预均可在所测试网络和参数下延迟或降低扩散，其中
针对 `k`-core 关键用户的屏蔽效果更明显。该结论只对应论文中的仿真场景，
不是对真实平台的一般保证。

## 环境安装

历史项目元数据指向 Python 3.10，归档字节码也显示部分模块曾在 Python 3.11
下导入；目前尚无经过验证的完整兼容矩阵。

```powershell
git clone https://github.com/Zysishuiyears/scream-effect-propagation-simulation.git
cd scream-effect-propagation-simulation

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`Schematic_diagram.py` 还需要可选 Python 包 `pygraphviz` 和系统级 Graphviz。

## 候选运行方式（尚未验证）

> [!CAUTION]
> 下列命令根据现有目录结构推断，尚未被验证为确定性复现流程。脚本使用相对路径、
> 弹出交互式图窗，并会覆盖仓库中已有的 CSV 文件。

```powershell
# 基准传播
python main.py

# 兴趣阈值比较
python main2.py

# 脉冲强度比较
python main3.py

# k-core 移除比较
python main4.py
```

运行 `read_data.py` 会覆盖 `nodes.csv` 和 `edges.csv`，执行前必须先保存原文件。
建议先阅读
[`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md)。

## 论文与代码的差异

当前审计识别出的主要复现边界包括：

- 论文称边权在 `[0,1]` 上均匀生成；代码对 `U(0,0.8)` 样本进行幂变换并按
  样本最大值归一化；
- 论文报告 7 个互不重叠的脉冲；代码在大部分时间位置叠加相互重叠的七步脉冲；
- 论文从度排序前 10% 的节点中随机选择源点；现有脚本使用固定节点编号；
- 论文使用一般指数衰减项；代码将保留比例固定为 `1/3`；
- 阈值代码把计算所得方差传给 `random.gauss`，但该函数第二个参数应为标准差；
- `spread.py` 的 `I_to_R` 状态赋值使用下游循环变量，需要进一步审计；
- `main5.py` 当前无法通过语法解析；
- 仓库没有固定随机种子、自动化测试或端到端复现驱动脚本。

完整审计见
[`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md)。

## 仓库结构

```text
.
├── facebook/                  # 10 组 SNAP ego-network 历史数据
├── 示例/                      # 小规模示意网络和图像
├── docs/REPRODUCIBILITY.md   # 论文-代码差异与复现说明
├── main.py                    # 基准传播实验
├── main2.py                   # 兴趣阈值方案
├── main3.py                   # 脉冲强度方案
├── main4.py                   # k-core 移除方案
├── main5.py                   # 未完成的节点状态记录实验
├── parameter_calculate.py     # 影响力与阈值计算
├── spread.py                  # SEIR 式状态转换
├── Pulse_function.py         # 离散脉冲构造
├── leadrank.py               # 节点排序
├── random_function.py        # 随机边权生成
├── read_data.py              # 历史数据转换脚本
├── nodes.csv / edges.csv     # 预处理仿真网络
├── df1.csv ... df4.csv       # 历史实验表
├── requirements.txt          # 直接 Python 依赖
└── CITATION.cff              # 机器可读引用信息
```

## 原始快照与来源

在制作 README 和清理仓库级元数据之前的原始 Git 导入已保存为：

- 标签
  [`original-import-2026-07-11`](https://github.com/Zysishuiyears/scream-effect-propagation-simulation/tree/original-import-2026-07-11)；
- 提交
  [`ea8febe`](https://github.com/Zysishuiyears/scream-effect-propagation-simulation/commit/ea8febe7e3b77a5ea3e78f6f7c77f4ba95d18672)。

本次文档和仓库模板提交不会修改历史 Python 源代码。

## 局限性

- 代码没有锁定依赖环境、自动化测试、命令行接口或确定性随机种子。
- 历史输出尚未在干净环境中独立重现。
- 实验只覆盖一个经过预处理的网络场景，没有真实传播事件的时序外部验证。
- 控制策略属于仿真实验结论，不能直接解释为生产级内容治理方案。
- public 原始导入历史包含归档二进制文件和历史文档元数据。
- 第三方数据继续受其原始来源条款约束。

## AI 辅助说明

中英文 README、引用元数据和初始 GitHub 仓库模板由 Codex 在作者指导和审阅下
协助整理。论文数学模型、原始代码、实验设计和历史输出均早于本次文档工作；
AI 辅助不构成对科学结果的独立验证。

## 引用

如果本仓库对你的研究有帮助，请引用关联论文：

> 姜政旭，姚嘉祺，孟令钧，王建，曹永昌．尖叫效应传播机制及仿真研究[J]．
> 数学建模及其应用，2023，12(4)：64-72+106．
> [https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09)

```bibtex
@article{jiang2023scream,
  author  = {姜政旭 and 姚嘉祺 and 孟令钧 and 王建 and 曹永昌},
  title   = {尖叫效应传播机制及仿真研究},
  journal = {数学建模及其应用},
  year    = {2023},
  volume  = {12},
  number  = {4},
  pages   = {64--72+106},
  doi     = {10.19943/j.2095-3070.jmmia.2023.04.09}
}
```

机器可读引用信息见 [`CITATION.cff`](CITATION.cff)。

## 许可状态

当前仓库没有声明开源许可证。GitHub 上公开可见并不自动授予复制、修改或再分发
代码、图表、论文材料或数据的权利；第三方文件还可能受原始提供方的单独条款约束。
