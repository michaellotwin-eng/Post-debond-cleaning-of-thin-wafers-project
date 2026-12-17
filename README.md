# Solvent use and residue after thin-wafer debonding

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

Thin wafers often need temporary support during grinding and processing. After separation, adhesive or release material can remain on the surface. Longer rinses consume solvent and can complicate handling on a flexible frame. Choosing a cleaning route requires separate evidence about particle removal, residual film and the volume delivered to each wafer.

## Methodology

Published bar heights from Bahena et al. [1] were paired with flow and active time to calculate dispensed liters. The 300 mm monitors had a 3 mm edge exclusion. The 200 nm release coating used AZ920 with a 120 nm particle threshold. A separate 20 µm bonding film used mesitylene and a 150 nm threshold. Counts were compared within each coating. Published inequalities were retained.

A second source [2] reported visual grades after peeling 50 µm silicon wafers on frames. Five laminate examples had paired observations for three p-menthane cleaning modes with an isopropanol rinse. Two untested stacks were excluded. Grades were counted by example. The absence of flow data precluded solvent estimates for this series.

## Results

The 60 s spray saved 1.50 L per monitor relative to the 120 s stream. Moving each plotted edge by one pixel made the two rounded count ranges meet at 1,900. At equal volume of 1 L the 120 s spray gave fewer than 600 particles versus about 8,900 for the 60 s stream. Delivery mode and duration both changed. The published rinse labels are inconsistent.

*Release coating on monitors, with approximate counts from the source plot*

| Delivery | Time | AZ920 per wafer | Particles |
|---|---|---|---|
| Stream | 60 s | 1.00 L | 8,900 |
| Stream | 120 s | 2.00 L | 1,700 |
| Spray | 60 s | 0.50 L | 2,000 |
| Spray | 120 s | 1.00 L | <600 |

## Discussion

For the thicker bonding film, soaking followed by a 90 s spray used 0.75 L in active dispense versus 2.50 L for a 300 s spray alone. The soak route saves fresh solvent only if its allocated bath consumption stays below 1.75 L per wafer with equal other losses. On frames, examples 2–5 improved with either nitrogen assistance or longer liquid exposure. Visual inspection alone cannot resolve submicron particles.

## Conclusion

The short spray merits a low-volume monitor trial, while the longer spray produced the lowest release-coating count. A product trial should measure particle counts, local residue, frame handling faults and total fresh solvent together before transferring a process to released wafers.

## References

1. Bahena et al. IMAPS, Figs. 4–7. doi:10.4071/001c.94509.
2. European patent EP 3 038 148 B1, paragraphs 0092–0105 and Table 1, pp. 17–18.

## Supporting analysis

[Companion report (PDF)](Post-Debond-Cleaning-White-Paper.pdf) · [Editable companion report (Word)](Post-Debond-Cleaning-White-Paper.docx) · [Executed notebook](reproduce.ipynb) · [Measurement notes](data/measurement-notes.md)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

### Cleaning time, solvent use and particle counts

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

For B to use less fresh mesitylene than C, its allocated bath consumption must be **below 1.75 L per wafer**, assuming equal other solvent losses. This break-even value is the difference between their active dispense volumes (2.50 − 0.75 L). A fab could test it from measured makeup, changeouts and wafer throughput.

The [notebook](reproduce.ipynb) includes a bath calculator. Enter the fresh charge, subsequent makeup and wafers processed over the same bath lifetime. For example, a hypothetical 35 L total charge split across 20 wafers gives a tie at 2.50 L per wafer. Reusing that charge across 25 wafers reduces B to 2.15 L per wafer. The original experiment gives no bath-replacement history.

The [particle comparison](results/cleaning-comparison.csv) also moves each plotted bar edge by one pixel. The rounded E and F ranges meet at 1,900 particles. This sensitivity illustrates why ranking these two by their digitized counts alone is unreliable. A and G retain the published inequalities. The source gives conflicting rinse labels for D–G. [Measurement details](data/measurement-notes.md)

### Residue on released thin wafers

| Cleaning mode on a taped frame | Examples with no visible resin | Examples with local resin |
|---|---:|---:|
| Liquid spray, 60 s | 1 of 5 | 4 of 5 |
| Nitrogen–liquid spray, 60 s | 5 of 5 | 0 of 5 |
| Liquid spray, 300 s | 5 of 5 | 0 of 5 |

All three modes used p-menthane followed by an IPA rinse. The two-fluid method matched the five-minute liquid spray on visual inspection with four fewer minutes of active cleaning. Flow rates were unavailable, so solvent savings cannot be calculated for this series. The denominator counts adhesive-stack examples. Two additional stacks lacked cleanup results. [Example-level data](data/released-wafer-residue.csv) · [Calculated totals](results/residue-by-mode.csv)

Matching within each stack shows which examples changed. Examples 2–5 improved with either the longer liquid spray or the two-fluid clean. Example 1 was already visually clean. Both comparative stacks are retained as unpaired in the [example-level contrasts](results/paired-residue.csv).

![Solvent use and particle counts on coated monitors, alongside cleaning grades for released wafers](figures/cleaning-outcomes.png)

### Handling constraints for thinned product wafers

A TriQuint Richardson study describes a six-inch acoustic-device process that thinned substrates to as little as 100 µm. After debond, the team cleaned wafers on taped frames using repeated dynamic dispenses. Solvent puddles could make the tape sag and cause vacuum errors. The next comparison should record handling faults during cleaning alongside particle counts and residue measurements. The TriQuint process used a different adhesive and remover. [Bhatia et al., CS MANTECH 2013, pp. 51–52](https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2531/017.pdf)

Xu et al. observed release-layer fragments lodged between solder bumps near a wafer edge after laser debond and cleaning. That finding motivates targeted edge and bump inspection alongside the whole-wafer count. A process engineer can then distinguish a chemistry or topography problem from a frame-handling problem before increasing spray time. [Xu et al., Figures 9–11](https://microsi.com/wp-content/uploads/2020/09/A_Novel_Design_of_Temporary_Bond_Debond_Adhesive_Technology_for_Wafer-Level_Assembly.pdf) · [Proposed qualification study](thin-wafer-validation.md)

</details>

## Reproduction

Run `python analyze.py` from the repository root with Python 3. The calculation uses the standard library and works offline. The notebook uses the same analysis function and reports the paired time and volume comparisons. [Reported processing conditions](data/conditions.csv) · [Figure coordinates and count bounds](data/particle_readings.csv)

To regenerate the figure, install the packages in `requirements-figures.txt` and run `python plot_results.py`. [Monitor results CSV](results/cleaning-comparison.csv) · [Released-wafer results CSV](results/residue-by-mode.csv)

The [MIT license](LICENSE) covers the original project code and documentation. The source publications retain their own terms.
