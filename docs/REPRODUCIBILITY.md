# Reproducibility Notes

This note records the current evidence boundary of the repository. It separates
the model described in the published paper from the implementation preserved in
the 2023 code snapshot.

## Current status

- The repository is a historical research-code snapshot, not a packaged or
  independently reproduced software release.
- The paper, code, data choices, and archived outputs predate the GitHub
  documentation pass.
- The original Git-tracked import is preserved at tag
  `original-import-2026-07-11` and commit `ea8febe`.
- No Python source file was changed when the initial README and repository
  scaffold were added.

## Evidence used

The documentation was checked against:

- the published article
  [`10.19943/j.2095-3070.jmmia.2023.04.09`](https://doi.org/10.19943/j.2095-3070.jmmia.2023.04.09);
- all 13 Python files in the repository root;
- the archived `nodes.csv`, `edges.csv`, and `df1.csv`-`df4.csv` files;
- the Stanford SNAP
  [ego-Facebook dataset page](https://snap.stanford.edu/data/ego-Facebook.html).

Static inspection is not the same as a clean end-to-end reproduction.

## Paper-to-code comparison

| Component | Published-paper description | Current repository implementation |
| --- | --- | --- |
| Network | Directed weighted social network | `nodes.csv` and `edges.csv` are loaded into a directed NetworkX graph |
| Processed case | 324 nodes and 5,028 directed edges | The checked-in CSV files contain exactly these counts |
| Edge weights | Drawn uniformly from `[0,1]` | `random_function.py` draws `u ~ U(0,0.8)`, transforms it by a power law, then normalizes by the sample maximum |
| Source node | Randomly selected from the top 10% by degree | Main scripts use fixed source-node identifiers |
| Pulse family | Seven non-overlapping pulses in the reported setup | `Pulse_function.py` adds overlapping seven-step pulses across most time positions |
| Memory/decay | General carry-over term `e^{-lambda}` | `parameter_calculate.py` fixes carry-over at one third of the previous passive influence |
| Threshold distribution | Interest threshold centered around the reported scenario setting | The code passes a calculated variance to `random.gauss`, whose second parameter is a standard deviation |
| Latent time | Geometric distribution with parameter `p` | `spread.py` uses `numpy.random.geometric(prob)` |
| Interventions | Raise thresholds, reduce pulse strength, remove selected k-cores | `main2.py`, `main3.py`, and `main4.py` implement related scenario families |

These differences do not by themselves invalidate the published model, but they
prevent the current code snapshot from being described as a literal,
one-command reproduction.

## Static code checks

On 2026-07-11, all 13 Python files were tokenized and parsed in memory.

- Twelve files passed Python AST parsing.
- `main5.py:80` does not parse:

  `G.add_node(node, name['sit'+str(i)] = G.nodes[node]['types'])`

  The same block iterates with `t` but refers to `i`, so it also needs a
  variable review after the syntax is repaired.
- `spread.py` should be reviewed before reuse: its `I_to_R` branch assigns the
  `R` state through the downstream-loop variable instead of unambiguously
  updating the active node.
- The scripts set no global random seed and contain no automated tests.

## Archived output tables

Each checked-in output table contains 31 time rows (`0` through `30`).

| File | Archived meaning | Important caveat |
| --- | --- | --- |
| `df1.csv` | S/E/I/R time series | Every row sums to 104,976 rather than 324 because the export path applies an additional factor of 324 |
| `df2.csv` | Threshold-scenario comparison | Hard-coded column labels are not a complete record of the internal arguments |
| `df3.csv` | Pulse-scenario comparison | Current script output conventions do not fully match the checked-in CSV shape |
| `df4.csv` | k-core-removal comparison | Stored in GBK and records `E+I+R`-style spread totals rather than only `R` |

The files are useful provenance, but they should not be treated as regenerated
benchmarks until the pipeline is repaired and rerun.

## Data provenance

The `facebook/` directory contains the ten anonymized ego-network groups
distributed by Stanford SNAP. The official dataset page describes the
`.edges`, `.feat`, `.featnames`, `.egofeat`, and `.circles` files and cites:

> J. McAuley and J. Leskovec. Learning to Discover Social Circles in Ego
> Networks. NIPS, 2012.

The repository does not grant a new license for this third-party dataset.
Downstream users should review the source page and applicable terms.

## Candidate execution path

The imports imply the following core environment:

```text
numpy
pandas
matplotlib
networkx
```

`Schematic_diagram.py` additionally needs the optional Python package
`pygraphviz` and a system Graphviz installation.

The main scripts can be invoked from the repository root, but the commands are
not yet validated reproductions:

```powershell
python main.py
python main2.py
python main3.py
python main4.py
```

Run them only after preserving the archived CSV files: the scripts open
interactive plots and overwrite `df*.csv`. Running `read_data.py` overwrites
`nodes.csv` and `edges.csv`.

## Recommended path to a reproducible release

1. Preserve the original tag and develop repairs on a separate branch.
2. Fix `main5.py` and review the `I_to_R` transition.
3. Move scenario values into a documented configuration file.
4. Set and record random seeds for Python and NumPy.
5. Clarify whether threshold dispersion is a variance or standard deviation.
6. Align the pulse generator and source-node rule with the intended model.
7. Write outputs to a new directory instead of overwriting archived tables.
8. Add small deterministic tests for influence calculations and state
   transitions.
9. Add a clean-environment smoke test and record package versions.
10. Reproduce each published figure with logged parameters and uncertainty
    summaries.
