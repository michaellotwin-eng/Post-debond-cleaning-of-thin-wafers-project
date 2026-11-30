# Post-debond cleaning of thin wafers

For a 200 nm laser-release coating on silicon, a 60 s spray and a 120 s stream produced comparable residual particle counts in a published cleaning study. The spray dispensed **0.50 L of AZ920 per wafer**, versus **2.00 L** for the stream. Extending the spray to 120 s raised the dispense to 1.00 L and brought the count below 600 particles larger than 120 nm. These measurements identify candidates for a thin-wafer trial. The wafers in the particle study were coated and baked silicon monitors.

[Executed analysis notebook](reproduce.ipynb) · [Results CSV](results/cleaning-comparison.csv) · [Measurement notes](data/measurement-notes.md) · [Thin-wafer validation design](thin-wafer-validation.md)

## Cleaning time, solvent use and particle counts

| Test | Coating | Immersion | Active dispense | Dispensed solvent per wafer | Particles per scanned wafer |
|---|---|---:|---|---:|---:|
| A | 20 µm bonding film | 45 min | Stream, 90 s | 1.50 L | >130,000 |
| B | 20 µm bonding film | 45 min | Spray, 90 s | 0.75 L | ≈500 |
| C | 20 µm bonding film | None | Spray, 300 s | 2.50 L | ≈3,200 |
| D | 200 nm release coating | None | Stream, 60 s | 1.00 L | ≈8,900 |
| E | 200 nm release coating | None | Stream, 120 s | 2.00 L | ≈1,700 |
| F | 200 nm release coating | None | Spray, 60 s | 0.50 L | ≈2,000 |
| G | 200 nm release coating | None | Spray, 120 s | 1.00 L | <600 |

Bahena et al. used mesitylene on the bonding film and AZ920 on the release coating. Counts refer to a 300 mm wafer scanned with a 3 mm edge exclusion. The detection thresholds were 150 nm for A–C and 120 nm for D–G. Approximate counts come from plotted bar heights. The inequalities come directly from the paper. [Source study, Figures 4–7](https://doi.org/10.4071/001c.94509)

**Release coating.** E and F illustrate the time and solvent tradeoff at comparable counts. D and G compare different delivery methods at the same nominal volume. G had the lowest reported count of the four, with twice the dispense time of D. There are no replicate distributions for testing equivalence or estimating the probability of meeting a particle limit.

**Bonding film.** B produced the lowest count after soaking and spraying. C used over three times B's dispensed volume and left roughly six times as many particles. Both the soak and spray duration changed between B and C. The bath volume and replenishment rate are unknown, so the volume column alone cannot rank their total solvent consumption. In A, optical microscopy appeared clean even though the scanner overloaded.

## What changes on a thinned product wafer?

A TriQuint Richardson study describes a six-inch acoustic-device process that thinned substrates to as little as 100 µm. After debond, the team cleaned wafers on taped frames using repeated dynamic dispenses. Solvent puddles could make the tape sag and cause vacuum errors. This gives a practical criterion for the next comparison alongside particles and residue: can the wafer complete the clean on its support without a handling fault? The TriQuint process used a different adhesive and remover. [Bhatia et al., CS MANTECH 2013, pp. 51–52](https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2531/017.pdf)

## Reproduction

Run `python analyze.py` from the repository root with Python 3. The calculation uses the standard library and works offline. The notebook uses the same analysis function and reports the paired time and volume comparisons. [Reported processing conditions](data/conditions.csv) · [Figure coordinates and count bounds](data/particle_readings.csv)

The [MIT license](LICENSE) covers the original project code and documentation. The source publications retain their own terms.
