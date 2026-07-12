# Figure inventory

All visual assets are grouped under `figures/`; Gephi project files are kept separately in `gephi/`.

## Published figures

`paper/` contains the nine figures appearing in the published article, in paper order:

| File | Paper figure | Content |
| --- | --- | --- |
| `figure-01-social-network.png` | Figure 1 | Social-network topology |
| `figure-02-information-propagation-flow.png` | Figure 2 | Information-propagation flow |
| `figure-03-threshold-intervention.png` | Figure 3 | State comparison after raising the interest threshold |
| `figure-04-pulse-intervention.png` | Figure 4 | State comparison after reducing pulse intensity |
| `figure-05-state-populations.png` | Figure 5 | Baseline S/E/I/R population dynamics |
| `figure-06-propagating-population.png` | Figure 6 | Population participating in propagation over time |
| `figure-07-threshold-sensitivity-published.png` | Figure 7 | Published threshold-sensitivity panel |
| `figure-08-pulse-intensity-sensitivity.png` | Figure 8 | Pulse-intensity sensitivity |
| `figure-09-kcore-removal.png` | Figure 9 | Diffusion after `k`-core removal |

## Source visuals

- `readme/visual-summary.png` is the README-specific visual abstract. It combines Paper Figure 6 (repeated propagation peaks) and Paper Figure 9 (`k`-core intervention) without altering either chart.
- `readme/watermarked_img_7519755930234941317.jpg` is an AI-assisted technical roadmap created by the authors in the Gemini interface using Gemini 3.5 Flash. Its exported metadata does not identify whether Nano Banana Pro was the underlying image-generation model. The roadmap is conceptual; the README equations remain the authoritative technical description.
- `source/result-plots/` contains full-size simulation outputs for the baseline state process, threshold comparison, pulse-intensity comparison, and `k`-core intervention. The threshold plot used in the README carries the experiment labels `0.6`, `0.7`, `0.9`, `1.0`, and `1.1`.
- `source/state-comparisons/` contains the individual node-state panels used to assemble the intervention comparisons.
- `source/network-exports/` contains raster, vector, and PDF exports of the social-network layout.

The corresponding editable Gephi projects are in [`../gephi/`](../gephi/).
