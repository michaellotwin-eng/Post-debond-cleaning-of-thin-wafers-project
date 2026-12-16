# Post-debond cleaning of thin wafers

For a 200 nm laser-release coating on silicon, a 60 s spray and a 120 s stream produced comparable residual particle counts in a published cleaning study. The spray dispensed **0.50 L of AZ920 per wafer**, versus **2.00 L** for the stream. Extending the spray to 120 s raised the dispense to 1.00 L and brought the count below 600 particles larger than 120 nm. These measurements identify candidates for a thin-wafer trial. The wafers in the particle study were coated and baked silicon monitors.

On **50 µm silicon wafers cleaned after release on dicing frames**, a separate experiment found no visible adhesive in all five tested laminate examples after one minute with a nitrogen–solvent spray. A one-minute liquid spray left local residue in four examples. The difference identifies delivery mode as a variable worth testing on the actual wafer stack. [Thin-wafer data, Table 1](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20170802/patents/EP3038148NWB1/document.pdf#page=18)

[White paper (PDF)](Post-Debond-Cleaning-White-Paper.pdf) · [Editable paper (Word)](Post-Debond-Cleaning-White-Paper.docx) · [Executed notebook](reproduce.ipynb) · [Measurement notes](data/measurement-notes.md)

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

For B to use less fresh mesitylene than C, its allocated bath consumption must be **below 1.75 L per wafer**, assuming equal other solvent losses. This break-even value is the difference between their active dispense volumes (2.50 − 0.75 L). A fab could test it from measured makeup, changeouts and wafer throughput.

The [notebook](reproduce.ipynb) includes a bath calculator. Enter the fresh charge, subsequent makeup and wafers processed over the same bath lifetime. For example, a hypothetical 35 L total charge split across 20 wafers gives a tie at 2.50 L per wafer. Reusing that charge across 25 wafers reduces B to 2.15 L per wafer. The original experiment gives no bath-replacement history.

The [particle comparison](results/cleaning-comparison.csv) also moves each plotted bar edge by one pixel. The rounded E and F ranges meet at 1,900 particles. This sensitivity illustrates why ranking these two by their digitized counts alone is unreliable. A and G retain the published inequalities. The source gives conflicting rinse labels for D–G. [Measurement details](data/measurement-notes.md)

## Residue on released thin wafers

| Cleaning mode on a taped frame | Examples with no visible resin | Examples with local resin |
|---|---:|---:|
| Liquid spray, 60 s | 1 of 5 | 4 of 5 |
| Nitrogen–liquid spray, 60 s | 5 of 5 | 0 of 5 |
| Liquid spray, 300 s | 5 of 5 | 0 of 5 |

All three modes used p-menthane followed by an IPA rinse. The two-fluid method matched the five-minute liquid spray on visual inspection with four fewer minutes of active cleaning. Flow rates were unavailable, so solvent savings cannot be calculated for this series. The denominator counts adhesive-stack examples. Two additional stacks lacked cleanup results. [Example-level data](data/released-wafer-residue.csv) · [Calculated totals](results/residue-by-mode.csv)

Matching within each stack shows which examples changed. Examples 2–5 improved with either the longer liquid spray or the two-fluid clean. Example 1 was already visually clean. Both comparative stacks are retained as unpaired in the [example-level contrasts](results/paired-residue.csv).

![Solvent use and particle counts on coated monitors, alongside cleaning grades for released wafers](figures/cleaning-outcomes.png)

## Handling constraints for thinned product wafers

A TriQuint Richardson study describes a six-inch acoustic-device process that thinned substrates to as little as 100 µm. After debond, the team cleaned wafers on taped frames using repeated dynamic dispenses. Solvent puddles could make the tape sag and cause vacuum errors. The next comparison should record handling faults during cleaning alongside particle counts and residue measurements. The TriQuint process used a different adhesive and remover. [Bhatia et al., CS MANTECH 2013, pp. 51–52](https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2531/017.pdf)

Xu et al. observed release-layer fragments lodged between solder bumps near a wafer edge after laser debond and cleaning. That finding motivates targeted edge and bump inspection alongside the whole-wafer count. A process engineer can then distinguish a chemistry or topography problem from a frame-handling problem before increasing spray time. [Xu et al., Figures 9–11](https://microsi.com/wp-content/uploads/2020/09/A_Novel_Design_of_Temporary_Bond_Debond_Adhesive_Technology_for_Wafer-Level_Assembly.pdf) · [Proposed qualification study](thin-wafer-validation.md)

## Reproduction

Run `python analyze.py` from the repository root with Python 3. The calculation uses the standard library and works offline. The notebook uses the same analysis function and reports the paired time and volume comparisons. [Reported processing conditions](data/conditions.csv) · [Figure coordinates and count bounds](data/particle_readings.csv)

To regenerate the figure, install the packages in `requirements-figures.txt` and run `python plot_results.py`. [Monitor results CSV](results/cleaning-comparison.csv) · [Released-wafer results CSV](results/residue-by-mode.csv)

The [MIT license](LICENSE) covers the original project code and documentation. The source publications retain their own terms.

<!-- Summary of post-debond residue, solvent use and cleaning time. -->
