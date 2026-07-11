<div align="center">

# Scream Effect Propagation Mechanism and Simulation

**Pulse-driven information diffusion and intervention simulation on directed social networks with SEIR-style state transitions**

<p>
  <a href="README.md"><b>English</b></a> |
  <a href="README.zh-CN.md">简体中文</a>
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
  <a href="#background-and-motivation">Background</a> ·
  <a href="#model-overview">Model</a> ·
  <a href="#data-and-experiment-setup">Experiment</a> ·
  <a href="#baseline-propagation">Results</a> ·
  <a href="#controlling-the-scream-effect">Interventions</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#publication-and-citation">Citation</a>
</p>

</div>

## Background and motivation

Online information does not always diffuse at a steady rate. A striking post can be amplified by influential users, repeatedly resurfaced by recommendation and discussion, and pushed through the network in a succession of attention bursts. The paper calls this sudden, high-frequency amplification the **scream effect**: an information item temporarily dominates the surrounding information environment, attracts large-scale participation, and may reinforce information cocoons and homogeneous exposure.

This behavior is difficult to describe with a single static transmission rate. Its evolution depends on four coupled questions:

1. **Who can amplify the message?** Users occupy heterogeneous structural positions and have different levels of influence.
2. **When does amplification occur?** Attention arrives in short, repeated pulses rather than as a smooth signal.
3. **Who decides to participate?** Each user responds only after accumulated influence crosses an individual interest threshold.
4. **How can diffusion be controlled?** Interventions can act on users' thresholds, the burst intensity, or the network's structural core.

The project combines these ingredients in a directed, weighted social network and tracks the resulting process with `S → E → I → R` states. It then compares three intervention strategies on a real network topology derived from Stanford SNAP ego-Facebook data.

## Research questions and contributions

| Research question | Modeling choice | What the simulation reveals |
| --- | --- | --- |
| How do repeated attention shocks create bursty diffusion? | A family of non-overlapping pulse functions modulates proactive influence | Each pulse produces a new propagation peak, while later peaks weaken as reachable paths are exhausted |
| How does network position shape amplification? | LeaderRank-style node importance and normalized incoming-edge weights | Highly connected and structurally central users can open many downstream paths |
| Why do some users propagate while others remain silent? | Heterogeneous interest thresholds and stochastic latent periods | Threshold crossing controls entry into the diffusion process and changes both delay and final reach |
| Which interventions are most effective? | Threshold increase, pulse attenuation, and `k`-core removal | All three suppress diffusion in the tested setting; structural core removal produces the strongest reduction |

The resulting framework links a mechanism-level description of attention competition to interpretable network interventions, and organizes the model components, experiment scripts, and result figures around the same research questions.

## Model overview

```mermaid
flowchart LR
    A["SNAP ego-Facebook data"] --> B["Directed weighted network"]
    B --> C["LeaderRank node influence"]
    C --> D["Pulse-driven proactive influence"]
    D --> E["Weighted passive influence"]
    E --> F{"Above interest threshold?"}
    F -- No --> S["Remain S"]
    F -- Yes --> X["Enter E"]
    X --> L["Stochastic latent period"]
    L --> I["Enter I and propagate"]
    I --> R["Enter R after propagation"]
    R --> O["State curves and intervention comparisons"]
```

### Directed influence and threshold activation

Let `G = (V, E)` be a directed social network. For an edge from upstream user `v_k` to user `v_i`, the normalized incoming-edge bias is

$$
r_{ki} =
\frac{w_{ki}}
{\sum_{v_j\in N^-(v_i)} w_{ji}}.
$$

LeaderRank determines the baseline ability of a user to affect others, while a pulse family determines when that **potential proactive influence** is amplified:

$$
w_i^+(t)
= LR(v_i)
\left(1 + \sum_{\ell=1}^{m}\delta_\ell(t-t_0)\right).
$$

The outbreak source `v_{i_0}` can immediately express this influence. A non-source user must first cross its threshold, after which the propagation factor `μ_i(t)` scales the influence by the accumulated response:

$$
\widehat{w_i^+}(t)=
\begin{cases}
w_i^+(t), & i=i_0,\\[4pt]
\chi_i(t)\mu_i(t)w_i^+(t), & i\ne i_0,
\end{cases}
\qquad
\mu_i(t)=\frac{w_i^-(t)}{\theta_i}.
$$

Each user accumulates passive influence from upstream neighbors, with a decayed contribution from the previous time step:

$$
w_i^-(t)
= \sum_{v_k\in N^-(v_i)}
\widehat{w_k^+}(t-1)r_{ki}
\quad + e^{-\lambda}w_i^-(t-1).
$$

The user joins the propagation process only after this accumulated influence crosses their interest threshold `θ_i`:

$$
\chi_i(t)=\mathbf{1}\left[w_i^-(t)>\theta_i\right].
$$

In short, **node importance determines who can amplify, the pulse family determines when amplification occurs, and edge weights plus interest thresholds determine whether that influence triggers a new propagator**.

### SEIR-style state dynamics

| State | Interpretation in information diffusion | Transition |
| --- | --- | --- |
| `S` — Susceptible | Has not joined the diffusion process | Remains `S` until passive influence exceeds the threshold |
| `E` — Exposed | Has been activated but is not yet propagating | Enters `I` after a latent time `T ~ Geo(p)` |
| `I` — Propagating | Actively passes the information to downstream users | Enters `R` after its propagation paths are completed |
| `R` — Removed | Has completed propagation and no longer participates | Terminal state for the current information item |

<p align="center">
  <img src="figures/paper/figure-02-information-propagation-flow.png" alt="Information propagation flow in the pulse-driven SEIR model" width="940">
</p>

<p align="center"><em>Figure 2. The outbreak source enters I. Downstream users remain in S while influence stays below threshold; after crossing it, they enter E, I, and finally R.</em></p>

## Data and experiment setup

The simulation network is constructed from the [Stanford SNAP ego-Facebook dataset](https://snap.stanford.edu/data/ego-Facebook.html). After structural preprocessing, the directed graph contains **324 user nodes** and **5,028 directed edges**. Dense cores, local communities, and cross-community links provide a heterogeneous topology in which a small number of central users can strongly amplify diffusion.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-01-social-network.png" alt="Social-network topology shown as Figure 1 in the paper" width="100%"><br>
      <b>Paper Figure 1 · Social-network structure</b><br>
      <sub>An overview of the small-world, clustered, and heterogeneous structure motivating the directed-network model.</sub>
    </td>
    <td width="50%" align="center">
      <img src="figures/source/network-exports/121.png" alt="Project network visualization exported from Gephi" width="100%"><br>
      <b>Project network visualization</b><br>
      <sub>A Gephi view used to inspect communities, dense regions, and structurally central users.</sub>
    </td>
  </tr>
</table>

| Setting | Value used in the paper |
| --- | --- |
| Network | 324 nodes, 5,028 directed edges |
| Pulse family | `m = 7` attention pulses |
| Maximum pulse intensity | `3` |
| Pulse interval radius | `ε = 3` |
| Initial mean interest threshold | `0.6` |
| Outbreak source | Randomly selected from the top 10% of nodes by degree |
| Edge influence weight | Independently sampled from `U[0,1]` |
| Intervention outcome | `R`-state proportion at each iteration; the final `R` proportion summarizes completed diffusion reach |

## Baseline propagation

The baseline experiment asks whether repeated attention shocks can reproduce the two defining signatures of the scream effect: a rapid, large-scale transition into propagation and a sequence of short-lived participation peaks.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figures/paper/figure-05-state-populations.png" alt="Baseline S E I R population dynamics in Figure 5" width="100%"><br>
      <b>Figure 5 · State evolution</b><br>
      <sub>S falls rapidly; E and I rise in sequence; R eventually dominates.</sub>
    </td>
    <td width="50%" align="center">
      <img src="figures/paper/figure-06-propagating-population.png" alt="Proportion of users participating in propagation over time" width="100%"><br>
      <b>Figure 6 · Pulse-aligned participation</b><br>
      <sub>Each new pulse creates a visible peak in the E + I population.</sub>
    </td>
  </tr>
</table>

**Observation.** The susceptible population contracts quickly, while exposed and propagating users rise and reach successive peaks. Near the main outbreak peak, roughly half of the users are simultaneously in the propagating state. The `E + I` curve also exhibits a sequence of local peaks aligned with repeated information pulses.

**Mechanism.** Early pulses activate densely connected and influential users, opening many downstream paths at once. As more users complete propagation and enter `R`, fewer unvisited paths remain, so later pulses generate progressively weaker peaks.

**Takeaway.** The model reproduces both the suddenness and the repeated high-frequency bursts that define the scream effect.

## Controlling the scream effect

The intervention experiments use the final participating population as a common outcome and modify one mechanism at a time.

### 1. Raising interest thresholds

Raising the threshold means that a user must accumulate stronger passive influence before entering `E`. The comparison below shows how this keeps more users in `S` and interrupts paths that would otherwise become active.

<p align="center">
  <img src="figures/paper/figure-03-threshold-intervention.png" alt="Network state before and after raising interest thresholds" width="820">
</p>

<p align="center"><em>Figure 3. Baseline final state (left) and final state after raising the mean interest threshold (right).</em></p>

<p align="center">
  <img src="figures/source/result-plots/threshold-sensitivity.png" alt="Diffusion outcomes under different mean interest thresholds" width="720">
</p>

<p align="center"><em>Threshold-sensitivity result corresponding to the experiment in Figure 7, shown with the threshold labels used by the experiment script.</em></p>

**Observation.** As the mean threshold increases from `0.6` to `1.1`, diffusion begins later and the final participating proportion declines substantially.

**Mechanism.** More users fail to accumulate enough influence to cross their thresholds, so they remain in `S` and do not create new downstream propagation paths.

**Takeaway.** Increasing users' resistance to low-quality or misleading information can delay a burst and reduce its final reach.

### 2. Reducing pulse intensity

Pulse intensity controls the temporary amplification of proactive influence. Lowering the peak weakens both the outbreak source and subsequent propagators.

<p align="center">
  <img src="figures/paper/figure-04-pulse-intervention.png" alt="Network state before and after reducing pulse intensity" width="820">
</p>

<p align="center"><em>Figure 4. Baseline final state (left) and final state after reducing the pulse intensity (right).</em></p>

<p align="center">
  <img src="figures/paper/figure-08-pulse-intensity-sensitivity.png" alt="Diffusion outcomes under different pulse intensities" width="720">
</p>

<p align="center"><em>Figure 8. Propagation outcomes under progressively weaker pulse peaks.</em></p>

**Observation.** Weaker pulse peaks delay growth and reduce the fraction of users that ever participate in diffusion.

**Mechanism.** Downstream users accumulate interest more slowly; some never cross their thresholds before the attention burst disappears.

**Takeaway.** Attenuating repeated amplification reduces both diffusion speed and final coverage.

### 3. Blocking structurally central users

A `k`-core captures a densely interconnected group of central users. Removing a selected core blocks both within-core diffusion and paths that connect the core to surrounding communities.

<p align="center">
  <img src="figures/paper/figure-09-kcore-removal.png" alt="Diffusion after removing different k cores" width="720">
</p>

<p align="center"><em>Figure 9. Propagation outcomes after removing different network `k`-cores.</em></p>

**Observation.** Removing the tested `k`-cores produces a much larger reduction than the two parameter-only interventions. Lower `k` values remove a broader core set and produce stronger suppression; in the most aggressive setting shown, the final participating proportion remains below `0.2`.

**Mechanism.** Central users are not merely high-degree individuals: they form mutually reinforcing structures and bridge propagation between communities. Blocking these structures eliminates many paths simultaneously.

**Takeaway.** Targeting structurally central user groups is the strongest of the three tested strategies, and it can be combined with threshold or pulse-based controls.

## Key findings

| Finding | Evidence | Implication |
| --- | --- | --- |
| Repeated pulses create repeated participation peaks | Baseline `E + I` curve | Bursty attention must be modeled as a time-varying process |
| Network heterogeneity concentrates amplification | Dense communities and high-influence nodes | Structural position matters alongside individual response |
| Higher interest thresholds increase delay and reduce reach | Threshold sensitivity experiment | User-side discernment can interrupt propagation paths |
| Lower pulse intensity weakens final coverage | Pulse sensitivity experiment | Limiting repeated amplification can slow diffusion |
| `k`-core removal gives the strongest suppression | Structural intervention experiment | Core-aware intervention can block many paths at once |

Together, the experiments show that the scream effect emerges from the interaction of **temporal shocks, heterogeneous influence, individual activation thresholds, and network topology**. Effective control can target any one of these layers, while combined strategies offer a natural direction for stronger intervention.

## Quick start

```powershell
git clone https://github.com/Zysishuiyears/scream-effect-propagation-simulation.git
cd scream-effect-propagation-simulation

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the experiment that matches the research question:

```powershell
python main.py   # Baseline S/E/I/R evolution and propagation peaks
python main2.py  # Interest-threshold comparison
python main3.py  # Pulse-intensity comparison
python main4.py  # k-core removal comparison
```

The scripts read `nodes.csv` and `edges.csv`, display Matplotlib figures, and write the corresponding `df1.csv`–`df4.csv` result tables.

## Code-to-experiment map

| Research component | File | Role |
| --- | --- | --- |
| SNAP data conversion | `read_data.py` | Builds the directed CSV network from `facebook/0.edges` |
| Random edge weights | `random_function.py` | Generates normalized edge influence weights |
| Node influence | `leadrank.py` | Ranks users and assigns baseline influence |
| Attention pulses | `Pulse_function.py` | Constructs the time-dependent pulse sequence |
| Influence and thresholds | `parameter_calculate.py` | Computes incoming-edge bias, proactive/passive influence, and activation |
| State transitions | `spread.py` | Updates `S`, `E`, `I`, and `R` populations |
| Baseline experiment | `main.py` | Produces the baseline state curves and participation peaks |
| Threshold intervention | `main2.py` | Compares different mean interest thresholds |
| Pulse intervention | `main3.py` | Compares different pulse intensities |
| Structural intervention | `main4.py` | Compares removal of different `k`-cores |

## Repository structure

```text
.
├── figures/
│   ├── paper/                    # Figures 1–9 from the published article
│   └── source/
│       ├── result-plots/         # Full-size result plots used in the README
│       ├── state-comparisons/    # Node-state comparison assets
│       └── network-exports/      # Network visualization exports
├── gephi/                        # Gephi project files
├── facebook/                     # Stanford SNAP ego-Facebook data
├── 示例/                          # Small illustrative network inputs
├── main.py ... main4.py          # Baseline and intervention experiments
├── parameter_calculate.py        # Influence and threshold calculations
├── spread.py                     # SEIR-style state transitions
├── Pulse_function.py             # Pulse-family construction
├── leadrank.py                   # Node influence ranking
├── nodes.csv / edges.csv         # Processed 324-node directed network
├── df1.csv ... df4.csv           # Experiment result tables
├── requirements.txt              # Python dependencies
└── CITATION.cff                  # Machine-readable citation metadata
```

The complete visual inventory is documented in [`figures/README.md`](figures/README.md).

## Publication and citation

**Jiang Zhengxu, Yao Jiaqi, Meng Lingjun, Wang Jian, and Cao Yongchang.** “Research of the Propagation Mechanism of Scream Effect and its Simulation.” *Mathematical Modeling and Its Applications*, 12(4), 2023, pp. 64–72+106. [https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09)

```bibtex
@article{jiang2023scream,
  author  = {Jiang, Zhengxu and Yao, Jiaqi and Meng, Lingjun and Wang, Jian and Cao, Yongchang},
  title   = {Research of the Propagation Mechanism of Scream Effect and its Simulation},
  journal = {Mathematical Modeling and Its Applications},
  year    = {2023},
  volume  = {12},
  number  = {4},
  pages   = {64--72+106},
  doi     = {10.19943/j.2095-3070.jmmia.2023.04.09}
}
```

Machine-readable metadata is available in [`CITATION.cff`](CITATION.cff).

## License

No open-source license is currently declared. Please contact the authors before copying, modifying, or redistributing the code or figures; the SNAP data remains subject to its original terms.
