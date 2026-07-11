<div align="center">

# Scream Effect Propagation Mechanism and Simulation

**A published-paper companion and legacy Python research snapshot for pulse-driven information diffusion on directed social networks.**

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
  <img src="https://img.shields.io/badge/Status-Legacy%20Research%20Snapshot-8a2be2" alt="Legacy research snapshot">
  <img src="https://img.shields.io/badge/Python-3.10%20Historical-3776AB?logo=python&logoColor=white" alt="Historical Python 3.10 environment">
</p>

<p>
  <a href="#overview">Overview</a> |
  <a href="#problem-abstraction">Problem</a> |
  <a href="#data">Data</a> |
  <a href="#method-overview">Method</a> |
  <a href="#experiment-mapping">Experiments</a> |
  <a href="#candidate-usage-unverified">Usage</a> |
  <a href="#citation">Citation</a>
</p>

</div>

---

<p align="center">
  <img src="121.png" alt="Archived social-network structure visualization" width="720">
</p>

<p align="center"><em>An archived social-network structure visualization included in the project. It is shown as context, not as a regenerated benchmark.</em></p>

## Overview

This repository accompanies the paper **“Research of the Propagation Mechanism
of Scream Effect and its Simulation”** and preserves the Python code, network
data, intermediate tables, figures, and working artifacts from the original
study.

The study represents a “scream effect” as a sudden, high-intensity burst of
information in a social network. It combines a directed weighted graph,
LeaderRank-style influence scores, pulse functions, interest thresholds, and an
SEIR-inspired state process. The paper compares three intervention families:

1. increasing users’ interest thresholds;
2. reducing pulse intensity; and
3. blocking structurally central users through `k`-core removal.

This is a **legacy research-code snapshot** rather than a maintained software
package. The repository documents the relationship between the published model
and the implementation currently preserved in the archive; it does not claim a
clean, deterministic, one-command reproduction.

### Associated publication

| Field | Value |
| --- | --- |
| Chinese title | 尖叫效应传播机制及仿真研究 |
| English title | Research of the Propagation Mechanism of Scream Effect and its Simulation |
| Authors | Zhengxu Jiang, Jiaqi Yao, Lingjun Meng, Jian Wang, Yongchang Cao |
| Journal | *Mathematical Modeling and Its Applications* |
| Year, volume, issue | 2023, 12(4) |
| Pages | 64-72 and 106 |
| DOI | [`10.19943/j.2095-3070.jmmia.2023.04.09`](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09) |

## Problem Abstraction

Let `G=(V,E)` be a directed social network. A node represents a user, and an
edge `(u,v)` represents a potential path by which user `u` can influence user
`v`.

| Component | Role |
| --- | --- |
| Directed network | Represents asymmetric information-flow relationships |
| Edge weight | Represents the relative influence carried by an incoming link |
| Node ranking | Approximates each user’s baseline influence |
| Pulse function | Models sudden and repeated bursts of attention |
| Interest threshold | Determines whether accumulated influence triggers participation |
| SEIR-like states | Track susceptible, exposed, propagating, and finished users |
| Intervention | Changes thresholds, pulse intensity, or network structure |
| Output | Time series of node-state counts or spread totals |

The state interpretation is:

- `S` — **susceptible**: the user has not joined the propagation process;
- `E` — **exposed**: the user has become interested and is in a latent period;
- `I` — **propagating**: the user is currently transmitting the information;
- `R` — **finished**: the user has completed propagation or no longer
  participates.

## Highlights

- Companion archive for a peer-reviewed 2023 article, with DOI and citation
  metadata.
- Ten anonymized Facebook ego-network groups plus the processed 324-node,
  5,028-edge case used by the simulation scripts.
- Pulse-driven influence, stochastic thresholds, geometric latent times, and
  `S \rightarrow E \rightarrow I \rightarrow R` transitions.
- Baseline, threshold, pulse-intensity, and `k`-core-removal experiment scripts.
- An immutable original-import tag and explicit notes about paper-code gaps,
  archived-output caveats, and future reproducibility work.

## Data

### Processed simulation network

| File | Checked-in contents | Meaning |
| --- | ---: | --- |
| `nodes.csv` | 324 nodes | Fields `ID` and `Label` |
| `edges.csv` | 5,028 directed edges | Fields `Source` and `Target` |

The implementation synthesizes edge weights at runtime rather than reading them
from `edges.csv`. No global random seed is fixed, so repeated executions can
assign different weights, thresholds, and latent times.

### Stanford SNAP ego-Facebook archive

The `facebook/` directory contains the ten anonymized ego-network groups
distributed on the official
[Stanford SNAP ego-Facebook page](https://snap.stanford.edu/data/ego-Facebook.html):

| Suffix | Meaning |
| --- | --- |
| `.edges` | Edges within an ego network |
| `.feat` | Anonymized node-feature values |
| `.featnames` | Anonymized feature definitions |
| `.egofeat` | Features of the ego node |
| `.circles` | Social-circle groupings |

The SNAP page cites J. McAuley and J. Leskovec, “Learning to Discover Social
Circles in Ego Networks,” NIPS 2012. This repository does not grant a new
license for the third-party data; users should review the source page and
applicable terms before redistribution.

### Archived output tables

Each `df*.csv` file contains 31 time rows (`0` through `30`).

| File | Archived role | Caveat |
| --- | --- | --- |
| `df1.csv` | S/E/I/R time series | Current values are inflated by an additional factor of 324 |
| `df2.csv` | Interest-threshold scenarios | Display labels do not fully record the internal arguments |
| `df3.csv` | Pulse-intensity scenarios | Checked-in shape differs from the current default export path |
| `df4.csv` | `k`-core-removal scenarios | GBK-encoded and records spread totals rather than only `R` |

These are provenance artifacts, not independently regenerated benchmarks.

## Method Overview

### Published-paper abstraction

For an incoming edge from `u` to `v`, normalized incoming influence is

$$
\beta_{uv} =
\frac{w_{uv}}{\sum_{x\in N^-(v)} w_{xv}}.
$$

The proactive influence of node `v` separates node importance from the temporal
pulse:

$$
P_v(t)=LR(v)\,g(t).
$$

Passive influence accumulates contributions from upstream users and retains a
decayed part of its previous value:

$$
Q_v(t)=\sum_{u\in N^-(v)} P_u(t)\,\beta_{uv}
      + e^{-\lambda}Q_v(t-1).
$$

Participation is triggered by an interest threshold `\theta_v`:

$$
\chi_v(t)=\mathbf{1}\!\left[Q_v(t)>\theta_v\right].
$$

For an exposed node, the paper uses a geometric latent duration:

$$
\Pr(T=t)=(1-p)^{t-1}p,
\qquad
\mathbb{E}[T]=\frac{1}{p}.
$$

These equations summarize the paper model. They do not imply that every term is
implemented literally in the archived scripts.

### Current code path

1. `random_function.py` generates and normalizes stochastic edge weights.
2. `leadrank.py` computes a damped predecessor-based ranking and maps the
   ordering to scores.
3. `Pulse_function.py` constructs a baseline plus overlapping seven-step
   pulses.
4. `parameter_calculate.py` computes incoming-weight bias, proactive/passive
   influence, thresholds, and binary indicators.
5. `spread.py` applies the `S \rightarrow E \rightarrow I \rightarrow R`
   transitions.

After the first time step, the implemented passive-influence recurrence is

$$
Q_v(t)=\sum_{u\in N^-(v)} P_u(t)\,\beta_{uv}
      + \frac{1}{3}Q_v(t-1),
$$

so the fixed one-third carry-over is an implementation-specific specialization
of the paper’s general decay term.

## Experiment Mapping

| Study component | Script | Current behavior |
| --- | --- | --- |
| Baseline state evolution | `main.py` | Simulates S/E/I/R series and writes `df1.csv` |
| Higher interest thresholds | `main2.py` | Compares threshold multipliers and writes `df2.csv` |
| Lower pulse intensity | `main3.py` | Changes the pulse parameter and writes `df3.csv` |
| Blocking central users | `main4.py` | Removes selected NetworkX `k`-cores and writes `df4.csv` |
| Per-node state history | `main5.py` | Unfinished; currently contains a syntax error at line 80 |
| Input conversion | `read_data.py` | Rebuilds the root CSV inputs from `facebook/0.edges` |
| Influence calculations | `parameter_calculate.py` | Computes ranking, influence, thresholds, and indicators |
| State transitions | `spread.py` | Implements the SEIR-like updates |
| Schematic graph | `Schematic_diagram.py` | Uses a Graphviz layout for a random directed graph |

The paper reports that all three intervention families delay or reduce diffusion
in the tested setting, with `k`-core-based blocking producing the strongest
reduction among the reported experiments. This is a result of the published
simulation setting, not a general guarantee for real platforms.

## Installation

Historical project metadata points to Python 3.10, and archived bytecode also
shows some Python 3.11 use. No clean compatibility matrix has yet been
established.

```powershell
git clone https://github.com/Zysishuiyears/scream-effect-propagation-simulation.git
cd scream-effect-propagation-simulation

python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`Schematic_diagram.py` additionally requires the optional Python package
`pygraphviz` and a system Graphviz installation.

## Candidate Usage (Unverified)

> [!CAUTION]
> These commands are inferred from the current layout. They have not been
> verified as deterministic reproductions. The scripts use relative paths, open
> interactive plots, and overwrite checked-in CSV files.

```powershell
# Baseline propagation
python main.py

# Interest-threshold comparison
python main2.py

# Pulse-intensity comparison
python main3.py

# k-core removal comparison
python main4.py
```

Do not run `read_data.py` without preserving `nodes.csv` and `edges.csv`; it
overwrites both files. See
[`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md) before running the
experiments.

## Paper-Code Gaps

Important differences include:

- the paper reports uniformly generated weights in `[0,1]`, while the code
  applies a transformed `U(0,0.8)` sample and maximum normalization;
- the paper reports seven non-overlapping pulses, while the code adds
  overlapping seven-step pulses across most time positions;
- the paper selects a source from the top 10% by degree, while the scripts use
  fixed source identifiers;
- the paper uses a general exponential carry-over, while the code fixes it to
  `1/3`;
- the threshold sampler passes a calculated variance to `random.gauss`, whose
  second argument is a standard deviation;
- `spread.py` should be reviewed because the `I_to_R` assignment uses the
  downstream-loop variable;
- `main5.py` does not currently parse;
- no deterministic seed, test suite, or end-to-end reproduction driver is
  included.

The complete audit is in
[`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).

## Repository Structure

```text
.
├── facebook/                  # Ten archived SNAP ego-network groups
├── 示例/                      # Small illustrative graph and artifacts
├── docs/REPRODUCIBILITY.md   # Paper-code comparison and reproduction notes
├── main.py                    # Baseline propagation experiment
├── main2.py                   # Interest-threshold scenarios
├── main3.py                   # Pulse-intensity scenarios
├── main4.py                   # k-core-removal scenarios
├── main5.py                   # Unfinished state-history experiment
├── parameter_calculate.py     # Influence and threshold calculations
├── spread.py                  # SEIR-like state transitions
├── Pulse_function.py         # Discrete pulse construction
├── leadrank.py               # Node-ranking routine
├── random_function.py        # Stochastic edge-weight generation
├── read_data.py              # Archived data-conversion script
├── nodes.csv / edges.csv     # Processed simulation network
├── df1.csv ... df4.csv       # Archived experiment tables
├── requirements.txt          # Direct Python dependencies
└── CITATION.cff              # Machine-readable citation metadata
```

## Provenance and Original Snapshot

The initial Git-tracked import, before README construction and repository
cleanup, is preserved as:

- tag
  [`original-import-2026-07-11`](https://github.com/Zysishuiyears/scream-effect-propagation-simulation/tree/original-import-2026-07-11);
- commit
  [`ea8febe`](https://github.com/Zysishuiyears/scream-effect-propagation-simulation/commit/ea8febe7e3b77a5ea3e78f6f7c77f4ba95d18672).

The documentation/scaffold commit does not alter the legacy Python source.

## Limitations

- The code has no pinned environment, automated tests, command-line interface,
  or deterministic random seed.
- Checked-in outputs have not been independently reproduced in a clean
  environment.
- The simulation covers one processed network setting and is not an external
  validation on real propagation-event timelines.
- Reported control strategies are simulation results, not deployment-ready
  moderation policies.
- The public original-import history contains archival binary files and
  historical document metadata.
- Third-party data remains subject to its original terms.

## AI-Assisted Documentation Disclosure

The English and Chinese documentation and initial GitHub repository scaffold
were prepared with AI assistance under human direction and review. The
published mathematical model, original code, experimental design, and archived
outputs predate this documentation work. AI assistance does not constitute
independent scientific validation.

## Citation

If this repository supports your work, please cite the associated article:

> Jiang, Z. X., Yao, J. Q., Meng, L. J., Wang, J., and Cao, Y. C. “Research of
> the Propagation Mechanism of Scream Effect and its Simulation.”
> *Mathematical Modeling and Its Applications*, 12(4), 64-72 and 106, 2023.
> [https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09)

```bibtex
@article{jiang2023scream,
  author  = {Jiang, Zhengxu and Yao, Jiaqi and Meng, Lingjun and Wang, Jian and Cao, Yongchang},
  title   = {Research of the Propagation Mechanism of Scream Effect and its Simulation},
  journal = {Mathematical Modeling and Its Applications},
  year    = {2023},
  volume  = {12},
  number  = {4},
  pages   = {64--72, 106},
  doi     = {10.19943/j.2095-3070.jmmia.2023.04.09}
}
```

Machine-readable metadata is available in [`CITATION.cff`](CITATION.cff).

## License Status

No open-source license has been declared. Public availability on GitHub does
not by itself grant permission to copy, modify, or redistribute the code,
figures, paper materials, or data. Third-party files may be governed by
separate terms from their original providers.
