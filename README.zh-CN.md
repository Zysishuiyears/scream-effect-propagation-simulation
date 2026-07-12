<div align="center">

# 尖叫效应传播机制及仿真研究

**基于脉冲驱动影响力与 SEIR 状态转换的有向社交网络信息扩散模型与干预仿真**

<p>
  姜政旭<sup>1</sup> · 姚嘉祺<sup>1</sup> · 孟令钧<sup>2</sup> · 王建<sup>2</sup> · 曹永昌<sup>2</sup>
</p>

<p>
  <sup>1</sup> 中国海洋大学海德学院<br>
  <sup>2</sup> 中国海洋大学数学科学学院
</p>

<p><em>《数学建模及其应用》，2023，12(4)</em></p>

<p>
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md"><b>简体中文</b></a>
</p>

<p>
  <a href="https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09">
    <img src="https://img.shields.io/badge/Paper-DOI-2f6f9f" alt="论文 DOI">
  </a>
  <a href="https://snap.stanford.edu/data/ego-Facebook.html">
    <img src="https://img.shields.io/badge/Data-SNAP%20ego--Facebook-0A7E8C" alt="SNAP ego-Facebook 数据集">
  </a>
  <a href="#论文与引用">
    <img src="https://img.shields.io/badge/Citation-BibTeX-7B2CBF" alt="引用信息">
  </a>
  <a href="requirements.txt">
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  </a>
</p>

<p>
  <a href="#背景与主要贡献">背景</a> ·
  <a href="#技术路线图">路线图</a> ·
  <a href="#模型总览">模型</a> ·
  <a href="#数据与实验设置">实验</a> ·
  <a href="#基准传播过程">结果</a> ·
  <a href="#尖叫效应控制">干预</a> ·
  <a href="#安装与快速开始">快速开始</a> ·
  <a href="#论文与引用">引用</a>
</p>

</div>

**尖叫效应传播仿真**研究重复注意力脉冲如何与网络影响力、异质兴趣阈值和 SEIR 式状态共同作用，进而触发爆发式信息扩散。论文在一个由 SNAP 数据构建的 324 节点、5,028 条有向边网络上比较了阈值、脉冲强度与网络结构三类干预，其中移除网络核心在所报告实验中表现出最明显的抑制作用。

<p align="center">
  <img src="figures/readme/visual-summary.png" alt="重复传播波峰与 k-core 结构干预的视觉摘要" width="900">
</p>

<p align="center"><em>从形成到控制：重复注意力脉冲形成连续传播波峰，面向网络核心的结构干预则显著压低传播范围。</em></p>

<table>
  <tr>
    <td width="25%" align="center"><b>324</b><br>节点</td>
    <td width="25%" align="center"><b>5,028</b><br>有向边</td>
    <td width="25%" align="center"><b>7</b><br>注意力脉冲</td>
    <td width="25%" align="center"><b>3</b><br>干预策略</td>
  </tr>
</table>

<p align="center"><sub>论文实验概览</sub></p>

## 背景与主要贡献

网络信息并不总是以平稳速度扩散。一条吸睛信息可能先被高影响力用户放大，又在推荐、转发和讨论中反复进入公众视野，形成一轮接一轮的注意力冲击。论文将这种具有**突然性与高频率性**的信息放大现象称为“**尖叫效应**”：某类信息在短时间内压过周围信息环境，吸引大量用户共同参与传播，并可能强化信息茧房与同质化信息暴露。

单一、恒定的传播率无法解释完整过程。模型需要同时刻画谁能够放大信息、影响在何时激增、哪些用户会加入传播，以及传播路径如何被阻断。本项目通过三项相互衔接的工作回答这些问题：

1. **脉冲驱动的时间机制。** 使用注意力脉冲函数族描述重复爆发，而不是将用户影响力视为连续、恒定的信号。
2. **影响—阈值状态演化。** 通过 LeaderRank、归一化入边权重、异质兴趣阈值和随机潜伏期驱动 `S → E → I → R` 传播过程。
3. **可解释的干预设计。** 提高阈值、降低脉冲强度和移除特定 `k`-core，分别作用于个体反应、时间放大与网络结构。

## 技术路线图

<p align="center">
  <img src="figures/readme/watermarked_img_7519755930234941317.jpg" alt="尖叫效应传播模型与控制策略技术路线图" width="1100">
</p>

<p align="center"><em>该技术路线图由作者在 Gemini 对话界面使用 Gemini 3.5 Flash 辅助制作。导出的 JPEG 未记录底层图像生成模型，因此无法确认是否调用了 Nano Banana Pro。图片用于呈现研究思路概览，准确的符号、公式与模型定义以下文为准。</em></p>

## 模型总览

### 方法一览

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

### 传播流程与状态演化

<p align="center">
  <img src="figures/paper/figure-02-information-propagation-flow.png" alt="脉冲驱动 SEIR 模型的信息传播流程" width="940">
</p>

<p align="center"><em>图 2：信息爆发原点进入 I 状态；下游用户在影响未越过阈值时保持 S，越过阈值后依次进入 E、I，并在完成传播后进入 R。</em></p>

| 状态 | 在信息传播中的含义 | 状态转换 |
| --- | --- | --- |
| `S` — 易感 | 尚未加入传播过程 | 被动影响未超过阈值时保持 `S` |
| `E` — 潜伏 | 已被激活，但尚未向外传播 | 经过潜伏期 $T\sim\operatorname{Geo}(p)$ 后进入 `I` |
| `I` — 传播 | 正在将信息传递给下游用户 | 完成传播路径后进入 `R` |
| `R` — 退出 | 已完成传播，不再参与当前信息扩散 | 当前信息传播中的终止状态 |

### 影响力与阈值公式

设 $G=(V,E)$ 为有向社交网络。对于从上游用户 $v_k$ 指向用户 $v_i$ 的边，归一化入边偏重因子为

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

信息爆发原点 $v_{i_0}$ 可以立即发挥该影响力；非爆发原点必须先跨越兴趣阈值，再由传播因子 $\mu_i(t)$ 按累积反应程度调节实际主动影响力：

$$
\widehat{w_i^+}(t)=
\begin{cases}
w_i^+(t), & i=i_0,\cr
\chi_i(t)\mu_i(t)w_i^+(t), & i\ne i_0.
\end{cases}
$$

$$
\mu_i(t)=\frac{w_i^-(t)}{\theta_i}.
$$

用户从上游邻居累积被动影响，同时保留上一时刻影响的衰减部分：

$$
w_i^-(t)
= \sum_{v_k\in N^-(v_i)}
\widehat{w_k^+}(t-1)r_{ki}
\quad + e^{-\lambda}w_i^-(t-1).
$$

只有当被动影响超过兴趣阈值 $\theta_i$ 时，用户才会加入传播：

$$
\chi_i(t)=\mathbf{1}\left[w_i^-(t)>\theta_i\right].
$$

概括而言，**节点重要性决定“谁更有影响力”，脉冲函数族决定“何时突然放大”，边权与兴趣阈值决定“影响能否触发新的传播者”**。

## 数据与实验设置

仿真网络来自 [Stanford SNAP ego-Facebook 数据集](https://snap.stanford.edu/data/ego-Facebook.html)。经过结构预处理后，有向图包含 **324 个用户节点**和 **5,028 条有向边**。网络中的密集核心、局部社群与跨社群连边构成了异质传播拓扑，使少数中心用户具备显著的信息放大能力。

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-01-social-network.png" alt="论文图1中的社交网络结构" width="100%"><br>
      <b>论文图 1 · 社交网络结构</b><br>
      <em>展示小世界、集群分布与结构异质性，为有向网络模型提供直观背景。</em>
    </td>
    <td width="50%" align="center">
      <img src="figures/source/network-exports/121.png" alt="项目中的 Gephi 网络可视化" width="100%"><br>
      <b>项目网络可视化</b><br>
      <em>用于观察社群、密集区域与结构中心用户的 Gephi 视图。</em>
    </td>
  </tr>
</table>

### 论文报告的仿真设置

| 实验项目 | 论文报告的取值 |
| --- | --- |
| 网络规模 | 324 个节点，5,028 条有向边 |
| 脉冲函数族 | $m=7$ 次注意力脉冲 |
| 最大脉冲强度 | $3$ |
| 时间区间半径 | $\varepsilon=3$ |
| 初始兴趣阈值均值 | $0.6$ |
| 信息爆发原点 | 从度排名前 10% 的节点中随机选择 |
| 边影响权重 | 独立采样自 $U[0,1]$ |
| 干预评价指标 | `R` 状态节点比例；终态值用于概括已完成传播的覆盖范围 |

## 基准传播过程

基准实验检验重复注意力冲击能否同时产生尖叫效应的两个典型特征：大规模用户在短时间内进入传播，以及传播人群比例连续出现多个短时波峰。

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-05-state-populations.png" alt="论文图5中的 S E I R 状态演化" width="100%"><br>
      <b>图 5 · 各类人群状态演化</b><br>
      <em>S 快速下降，E 与 I 先后上升，最终 R 占据主导。</em>
    </td>
    <td width="50%" align="center">
      <img src="figures/paper/figure-06-propagating-population.png" alt="各时间参与传播的人群比例" width="100%"><br>
      <b>图 6 · 脉冲对应的传播波峰</b><br>
      <em>每次新脉冲都会在逐轮参与传播的人群曲线中形成可见波峰。</em>
    </td>
  </tr>
</table>

**观察。** 易感节点迅速减少，潜伏节点与传播节点先后增长并达到峰值；主要爆发阶段同时处于 `I` 状态的用户比例超过 40%。逐轮传播人群曲线还出现了与多次信息脉冲相对应的连续局部波峰。

**机制。** 早期脉冲首先激活密集区域内的高影响力用户，同时开启大量下游路径；随着越来越多用户完成传播并进入 `R`，尚未经过的路径逐渐减少，因此后续脉冲形成的波峰不断减弱。

**结论。** 模型同时再现了尖叫效应的突然性与高频、重复爆发特征。

## 尖叫效应控制

三组干预实验每次只改变一种传播机制，并比较相应的传播覆盖范围。

### 1. 提高兴趣阈值

提高阈值意味着用户必须积累更强的被动影响，才会从 `S` 进入 `E`。下面的前后对比展示了更多用户保持在 `S` 后，原本可能被激活的传播路径如何被截断。

<p align="center">
  <img src="figures/paper/figure-03-threshold-intervention.png" alt="提高兴趣阈值前后的网络状态" width="820">
</p>

<p align="center"><em>图 3：基准传播最终状态（左）与提高兴趣阈值均值后的最终状态（右）。</em></p>

<p align="center">
  <img src="figures/source/result-plots/threshold-sensitivity.png" alt="不同兴趣阈值均值下的传播结果" width="720">
</p>

<p align="center"><em>图 7 对应实验按阈值设置 0.6、0.7、0.9、1.0 和 1.1 重新绘制的结果。</em></p>

**观察。** 兴趣阈值均值由 $0.6$ 提升至 $1.1$ 时，信息爆发开始得更晚，最终参与传播的节点比例也显著下降。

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

**观察。** 移除实验中的 `k`-core 后，传播降幅明显大于前两类参数干预。较低的 $k$ 值覆盖更广的核心节点集合，因此抑制作用更强；图中最强干预下，最终参与比例保持在 $0.2$ 以下。

**机制。** 中心用户不仅拥有较高的连接度，还组成相互强化的结构，并承担跨社群传播的桥梁作用；屏蔽这些结构可以一次性消除大量传播路径。

**结论。** 针对结构中心用户群的干预是三类实验策略中效果最强的一种，也可以与阈值或脉冲控制组合使用。

## 结果一览

| 结论 | 实验证据 | 启示 |
| --- | --- | --- |
| 重复脉冲形成重复传播波峰 | 逐轮传播人群曲线 | 爆发式注意力需要用时变过程描述 |
| 网络异质性集中放大能力 | 密集社群与高影响力节点 | 个体反应之外，还必须考虑结构位置 |
| 提高兴趣阈值增加延迟并降低传播范围 | 阈值敏感性实验 | 用户信息甄别能够截断传播路径 |
| 降低脉冲强度减少最终覆盖 | 脉冲强度实验 | 限制重复放大可以延缓扩散 |
| 移除 `k`-core 的抑制最明显 | 结构干预实验 | 面向网络核心的干预可同时阻断大量路径 |

综合来看，尖叫效应由**时间冲击、异质影响力、个体激活阈值与网络拓扑**共同产生。

## 安装与快速开始

### 安装

```powershell
git clone https://github.com/Zysishuiyears/scream-effect-propagation-simulation.git
cd scream-effect-propagation-simulation

python -m venv .venv
.\.venv\Scripts\Activate.ps1
# macOS/Linux：source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 运行基准实验

```powershell
python main.py
```

### 实验入口

| 脚本 | 控制实验 | 显示结果 | 更新的 CSV |
| --- | --- | --- | --- |
| `main.py` | 基准传播 | `S/E/I/R` 轨迹与逐次传播曲线 | `df1.csv` |
| `main2.py` | 兴趣阈值 | 累计参与比例 $E+I+R=1-S$ | `df2.csv` |
| `main3.py` | 脉冲强度 | 累计参与比例 $E+I+R=1-S$ | `df3.csv` |
| `main4.py` | 移除 `k`-core | 以原始 324 节点网络归一化的 $E+I+R$ | `df4.csv` |

仓库已提供输入文件 `nodes.csv` 与 `edges.csv`。每个脚本都会打开交互式 Matplotlib 图窗并更新对应 CSV 表格。在结构干预实验中，被移除的核心节点不再属于四类动态状态，但分母仍保持为原始网络规模。

## 代码与仓库映射

| 研究层次 | 主要文件 | 作用 |
| --- | --- | --- |
| 网络构建 | `read_data.py`、`random_function.py`、`leadrank.py` | 构建有向网络、生成边影响权重并计算用户排序 |
| 动态传播 | `Pulse_function.py`、`parameter_calculate.py`、`spread.py` | 生成脉冲、累积影响、应用阈值并更新状态 |
| 仿真实验 | `main.py`–`main4.py` | 运行基准过程与三类干预实验 |

<details>
<summary><b>仓库结构</b></summary>

```text
.
├── figures/
│   ├── paper/                    # 已发表论文图 1–9
│   ├── readme/                   # README 专用视觉摘要
│   └── source/                   # 完整尺寸仿真图与可视化导出文件
├── gephi/                        # Gephi 工程文件
├── facebook/                     # Stanford SNAP ego-Facebook 数据
├── 示例/                          # 小规模示意网络输入
├── main.py ... main4.py          # 基准与三类干预实验
├── parameter_calculate.py        # 影响力与阈值计算
├── spread.py                     # SEIR 式状态转换
├── Pulse_function.py             # 脉冲函数族构造
├── nodes.csv / edges.csv         # 324 节点预处理有向网络
├── df1.csv ... df4.csv           # 实验结果表
├── requirements.txt              # Python 依赖
└── CITATION.cff                  # 机器可读引用信息
```

</details>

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

## 数据引用与致谢

网络数据来自 [Stanford SNAP ego-Facebook 数据集](https://snap.stanford.edu/data/ego-Facebook.html)，由 J. McAuley 与 J. Leskovec 在 *Learning to Discover Social Circles in Ego Networks*（NeurIPS 2012）中介绍。感谢 SNAP 项目公开匿名 ego-network 数据。

## 许可状态

当前仓库尚未声明开源许可证。如需复制、修改或再分发代码与图表，请先联系作者；SNAP 数据仍遵循其原始来源条款。
