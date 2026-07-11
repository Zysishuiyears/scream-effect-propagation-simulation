<div align="center">

# 尖叫效应传播机制及仿真研究

**基于脉冲驱动影响力与 SEIR 状态转换的有向社交网络信息扩散模型与干预仿真**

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
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Model-Pulse%20%2B%20SEIR-7B2CBF" alt="Pulse plus SEIR model">
</p>

<p>
  <a href="#背景与研究动机">背景</a> ·
  <a href="#模型总览">模型</a> ·
  <a href="#数据与实验设置">实验</a> ·
  <a href="#基准传播过程">结果</a> ·
  <a href="#尖叫效应控制">干预</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#论文与引用">引用</a>
</p>

</div>

## 背景与研究动机

网络信息并不总是以平稳速度扩散。一条吸睛信息可能先被高影响力用户放大，又在推荐、转发和讨论中反复进入公众视野，形成一轮接一轮的注意力冲击。论文将这种具有**突然性与高频率性**的信息放大现象称为“**尖叫效应**”：某类信息在短时间内压过周围信息环境，吸引大量用户共同参与传播，并可能强化信息茧房与同质化信息暴露。

这种过程难以用单一、恒定的传播率刻画，因为它同时取决于四个相互耦合的问题：

1. **谁能够放大信息？** 用户所处的网络位置不同，基础影响力并不相同。
2. **放大在何时发生？** 注意力以短时、重复的脉冲出现，而不是连续平滑地变化。
3. **谁会加入传播？** 用户只有在累积影响超过自身兴趣阈值后才会参与。
4. **如何抑制扩散？** 干预可以作用于用户阈值、脉冲强度或网络结构核心。

本项目将这些因素统一到有向赋权社交网络中，并通过 `S → E → I → R` 状态记录传播过程，再在 Stanford SNAP ego-Facebook 真实网络结构上比较三类尖叫效应控制策略。

## 研究问题与主要贡献

| 研究问题 | 建模方式 | 仿真回答 |
| --- | --- | --- |
| 重复注意力冲击如何形成爆发式传播？ | 用互不重叠的脉冲函数族调制主动影响力 | 每次脉冲都会形成新的传播波峰；可用路径逐渐耗尽后，后续波峰减弱 |
| 网络位置如何决定放大能力？ | LeaderRank 式节点重要性与归一化入边权重 | 高连接度、结构中心性强的用户能够开启更多下游传播路径 |
| 为什么部分用户传播而部分用户保持沉默？ | 异质兴趣阈值与随机潜伏期 | 阈值是否被跨越决定用户能否进入传播过程，并改变爆发延迟与最终范围 |
| 哪类控制策略最有效？ | 提高阈值、削弱脉冲、移除 `k`-core | 三类策略在实验中均能抑制扩散，其中结构核心移除的降幅最明显 |

这一框架把注意力竞争的机制描述、网络传播的动态过程和可解释的干预策略串联在一起，并围绕同一组研究问题组织模型组件、实验脚本与结果图。

## 模型总览

```mermaid
flowchart LR
    A["SNAP ego-Facebook 数据"] --> B["有向赋权网络"]
    B --> C["LeaderRank 节点影响力"]
    C --> D["脉冲驱动的主动影响力"]
    D --> E["沿入边累积被动影响"]
    E --> F{"超过兴趣阈值?"}
    F -- 否 --> S["保持 S"]
    F -- 是 --> X["进入 E"]
    X --> L["随机潜伏期"]
    L --> I["进入 I 并向下游传播"]
    I --> R["完成传播后进入 R"]
    R --> O["状态曲线与干预结果"]
```

### 有向影响与阈值触发

设 `G = (V, E)` 为有向社交网络。对于从上游用户 `v_k` 指向用户 `v_i` 的边，归一化入边偏重因子为

$$
r_{ki} =
\frac{w_{ki}}
{\sum_{v_j\in N^-(v_i)} w_{ji}}.
$$

LeaderRank 决定用户的基础影响力，脉冲函数族决定这种**潜在主动影响力**在何时被突然放大：

$$
w_i^+(t)
= LR(v_i)
\left(1 + \sum_{\ell=1}^{m}\delta_\ell(t-t_0)\right).
$$

信息爆发原点 `v_{i_0}` 可以立即发挥该影响力；非爆发原点必须先跨越兴趣阈值，再由传播因子 `μ_i(t)` 按累积反应程度调节实际主动影响力：

$$
\widehat{w_i^+}(t)=
\begin{cases}
w_i^+(t), & i=i_0,\\[4pt]
\chi_i(t)\mu_i(t)w_i^+(t), & i\ne i_0,
\end{cases}
\qquad
\mu_i(t)=\frac{w_i^-(t)}{\theta_i}.
$$

用户从上游邻居累积被动影响，同时保留上一时刻影响的衰减部分：

$$
w_i^-(t)
= \sum_{v_k\in N^-(v_i)}
\widehat{w_k^+}(t-1)r_{ki}
\quad + e^{-\lambda}w_i^-(t-1).
$$

只有当被动影响超过兴趣阈值 `θ_i` 时，用户才会加入传播：

$$
\chi_i(t)=\mathbf{1}\left[w_i^-(t)>\theta_i\right].
$$

概括而言，**节点重要性决定“谁更有影响力”，脉冲函数族决定“何时突然放大”，边权与兴趣阈值决定“影响能否触发新的传播者”**。

### SEIR 式状态演化

| 状态 | 在信息传播中的含义 | 状态转换 |
| --- | --- | --- |
| `S` — 易感 | 尚未加入传播过程 | 被动影响未超过阈值时保持 `S` |
| `E` — 潜伏 | 已被激活，但尚未向外传播 | 经过潜伏期 `T ~ Geo(p)` 后进入 `I` |
| `I` — 传播 | 正在将信息传递给下游用户 | 完成传播路径后进入 `R` |
| `R` — 退出 | 已完成传播，不再参与当前信息扩散 | 当前信息传播中的终止状态 |

<p align="center">
  <img src="figures/paper/figure-02-information-propagation-flow.png" alt="脉冲驱动 SEIR 模型的信息传播流程" width="940">
</p>

<p align="center"><em>图 2：信息爆发原点进入 I 状态；下游用户在影响未越过阈值时保持 S，越过阈值后依次进入 E、I，并在完成传播后进入 R。</em></p>

## 数据与实验设置

仿真网络来自 [Stanford SNAP ego-Facebook 数据集](https://snap.stanford.edu/data/ego-Facebook.html)。经过结构预处理后，有向图包含 **324 个用户节点**和 **5,028 条有向边**。网络中的密集核心、局部社群与跨社群连边构成了异质传播拓扑，使少数中心用户具备显著的信息放大能力。

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-01-social-network.png" alt="论文图1中的社交网络结构" width="100%"><br>
      <b>论文图 1 · 社交网络结构</b><br>
      <sub>展示小世界、集群分布与结构异质性，为后续有向网络模型提供直观背景。</sub>
    </td>
    <td width="50%" align="center">
      <img src="figures/source/network-exports/121.png" alt="项目中的 Gephi 网络可视化" width="100%"><br>
      <b>项目网络可视化</b><br>
      <sub>用于观察社群、密集区域与结构中心用户的 Gephi 视图。</sub>
    </td>
  </tr>
</table>

| 实验项目 | 论文设置 |
| --- | --- |
| 网络规模 | 324 个节点，5,028 条有向边 |
| 脉冲函数族 | `m = 7` 次注意力脉冲 |
| 最大脉冲强度 | `3` |
| 时间区间半径 | `ε = 3` |
| 初始兴趣阈值均值 | `0.6` |
| 信息爆发原点 | 从度排名前 10% 的节点中随机选择 |
| 边影响权重 | 独立采样自 `U[0,1]` |
| 干预评价指标 | 各迭代时刻的 `R` 状态节点比例；终态 `R` 比例用于概括已完成传播的覆盖范围 |

## 基准传播过程

基准实验检验重复注意力冲击能否同时产生尖叫效应的两个典型特征：大规模用户在短时间内进入传播，以及传播人群比例连续出现多个短时波峰。

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-05-state-populations.png" alt="论文图5中的 S E I R 状态演化" width="100%"><br>
      <b>图 5 · 各类人群状态演化</b><br>
      <sub>S 快速下降，E 与 I 先后上升，最终 R 占据主导。</sub>
    </td>
    <td width="50%" align="center">
      <img src="figures/paper/figure-06-propagating-population.png" alt="各时间参与传播的人群比例" width="100%"><br>
      <b>图 6 · 脉冲对应的传播波峰</b><br>
      <sub>每次新脉冲都会在 E + I 人群中形成可见波峰。</sub>
    </td>
  </tr>
</table>

**观察。** 易感节点迅速减少，潜伏节点与传播节点先后增长并达到峰值；主要爆发阶段约有一半用户同时处于对外传播状态。`E + I` 曲线还出现了与多次信息脉冲相对应的连续局部波峰。

**机制。** 早期脉冲首先激活密集区域内的高影响力用户，同时开启大量下游路径；随着越来越多用户完成传播并进入 `R`，尚未经过的路径逐渐减少，因此后续脉冲形成的波峰不断减弱。

**结论。** 模型同时再现了尖叫效应的突然性与高频、重复爆发特征。

## 尖叫效应控制

三组干预实验采用最终参与传播的人群比例作为共同指标，每次只改变一种传播机制。

### 1. 提高兴趣阈值

提高阈值意味着用户必须积累更强的被动影响，才会从 `S` 进入 `E`。下面的前后对比展示了更多用户保持在 `S` 后，原本可能被激活的传播路径如何被截断。

<p align="center">
  <img src="figures/paper/figure-03-threshold-intervention.png" alt="提高兴趣阈值前后的网络状态" width="820">
</p>

<p align="center"><em>图 3：基准传播最终状态（左）与提高兴趣阈值均值后的最终状态（右）。</em></p>

<p align="center">
  <img src="figures/source/result-plots/threshold-sensitivity.png" alt="不同兴趣阈值均值下的传播结果" width="720">
</p>

<p align="center"><em>对应论文图 7 实验的阈值敏感性结果，图例采用实验脚本中的阈值标签。</em></p>

**观察。** 兴趣阈值均值由 `0.6` 提升至 `1.1` 时，信息爆发开始得更晚，最终参与传播的节点比例也显著下降。

**机制。** 更多用户始终无法积累足够的被动影响，因而保持 `S` 状态，不再向下游创建新的传播路径。

**结论。** 提升用户对低质量或误导性信息的抵抗能力，能够延缓爆发并降低最终传播范围。

### 2. 降低脉冲强度

脉冲强度控制主动影响力的短时放大量。降低峰值会同时削弱信息爆发原点和后续传播节点的传播能力。

<p align="center">
  <img src="figures/paper/figure-04-pulse-intervention.png" alt="降低脉冲强度前后的网络状态" width="820">
</p>

<p align="center"><em>图 4：基准传播最终状态（左）与降低脉冲函数强度后的最终状态（右）。</em></p>

<p align="center">
  <img src="figures/paper/figure-08-pulse-intensity-sensitivity.png" alt="不同脉冲强度下的传播结果" width="720">
</p>

<p align="center"><em>图 8：逐步削弱脉冲峰值后的传播结果。</em></p>

**观察。** 脉冲峰值越弱，传播增长越迟缓，最终参与扩散的用户比例也越低。

**机制。** 下游用户的兴趣积累速度放慢，部分用户在注意力脉冲消失前始终无法跨越阈值。

**结论。** 削弱重复放大能够同时降低扩散速度和最终覆盖范围。

### 3. 屏蔽结构核心用户

`k`-core 描述相互联系紧密的一组中心用户。移除特定核心会同时切断核心内部传播，以及核心与周围社群之间的传播路径。

<p align="center">
  <img src="figures/paper/figure-09-kcore-removal.png" alt="移除不同 k 核后的传播结果" width="720">
</p>

<p align="center"><em>图 9：移除不同网络 `k`-core 后的传播结果。</em></p>

**观察。** 移除实验中的 `k`-core 后，传播降幅明显大于前两类参数干预。较低的 `k` 值覆盖更广的核心节点集合，因此抑制作用更强；图中最强干预下，最终参与比例保持在 `0.2` 以下。

**机制。** 中心用户不仅拥有较高的连接度，还组成相互强化的结构，并承担跨社群传播的桥梁作用；屏蔽这些结构可以一次性消除大量传播路径。

**结论。** 针对结构中心用户群的干预是三类实验策略中效果最强的一种，也可以与阈值或脉冲控制组合使用。

## 主要结论

| 结论 | 实验证据 | 启示 |
| --- | --- | --- |
| 重复脉冲形成重复传播波峰 | 基准 `E + I` 曲线 | 爆发式注意力需要用时变过程描述 |
| 网络异质性集中放大能力 | 密集社群与高影响力节点 | 个体反应之外，还必须考虑结构位置 |
| 提高兴趣阈值降低传播速度与范围 | 阈值敏感性实验 | 用户信息甄别能够截断传播路径 |
| 降低脉冲强度减少最终覆盖 | 脉冲强度实验 | 限制重复放大可以延缓扩散 |
| 移除 `k`-core 的抑制最明显 | 结构干预实验 | 面向网络核心的干预可同时阻断大量路径 |

综合来看，尖叫效应由**时间冲击、异质影响力、个体激活阈值与网络拓扑**共同产生。控制策略可以分别作用于其中任一层，也可以通过多种手段组合，形成更强的传播干预。

## 快速开始

```powershell
git clone https://github.com/Zysishuiyears/scream-effect-propagation-simulation.git
cd scream-effect-propagation-simulation

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

按照研究问题运行对应实验：

```powershell
python main.py   # 基准 S/E/I/R 演化与传播波峰
python main2.py  # 兴趣阈值对比
python main3.py  # 脉冲强度对比
python main4.py  # k-core 移除对比
```

脚本读取 `nodes.csv` 与 `edges.csv`，显示 Matplotlib 图像，并分别写出 `df1.csv` 至 `df4.csv` 结果表。

## 代码与实验映射

| 研究环节 | 文件 | 作用 |
| --- | --- | --- |
| SNAP 数据转换 | `read_data.py` | 从 `facebook/0.edges` 构建有向 CSV 网络 |
| 随机边权 | `random_function.py` | 生成归一化的边影响权重 |
| 节点影响力 | `leadrank.py` | 对用户排序并赋予基础影响力 |
| 注意力脉冲 | `Pulse_function.py` | 构造随时间变化的脉冲序列 |
| 影响与阈值 | `parameter_calculate.py` | 计算入边偏重、主动/被动影响与阈值触发 |
| 状态转换 | `spread.py` | 更新 `S`、`E`、`I`、`R` 人群 |
| 基准实验 | `main.py` | 输出状态演化与传播波峰 |
| 阈值干预 | `main2.py` | 比较不同兴趣阈值均值 |
| 脉冲干预 | `main3.py` | 比较不同脉冲强度 |
| 结构干预 | `main4.py` | 比较移除不同 `k`-core 的结果 |

## 仓库结构

```text
.
├── figures/
│   ├── paper/                    # 已发表论文图 1–9
│   └── source/
│       ├── result-plots/         # README 使用的完整尺寸结果图
│       ├── state-comparisons/    # 节点状态对比素材
│       └── network-exports/      # 网络可视化导出文件
├── gephi/                        # Gephi 工程文件
├── facebook/                     # Stanford SNAP ego-Facebook 数据
├── 示例/                          # 小规模示意网络输入
├── main.py ... main4.py          # 基准与三类干预实验
├── parameter_calculate.py        # 影响力与阈值计算
├── spread.py                     # SEIR 式状态转换
├── Pulse_function.py             # 脉冲函数族构造
├── leadrank.py                   # 节点影响力排序
├── nodes.csv / edges.csv         # 324 节点预处理有向网络
├── df1.csv ... df4.csv           # 实验结果表
├── requirements.txt              # Python 依赖
└── CITATION.cff                  # 机器可读引用信息
```

完整图片清单见 [`figures/README.md`](figures/README.md)。

## 论文与引用

**姜政旭，姚嘉祺，孟令钧，王建，曹永昌．** 尖叫效应传播机制及仿真研究[J]．《数学建模及其应用》，2023，12(4)：64–72+106．[https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09)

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

当前仓库尚未声明开源许可证。如需复制、修改或再分发代码与图表，请先联系作者；SNAP 数据仍遵循其原始来源条款。
