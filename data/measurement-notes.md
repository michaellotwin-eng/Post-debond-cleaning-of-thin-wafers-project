# Measurement and extraction notes

Bahena et al. screened solvents on coupons, checked rinse compatibility on particle-monitor wafers, then compared seven cleaning conditions on coated 300 mm silicon wafers. Coating thickness describes bonding material or release material. The authors do not give a thinned device-wafer thickness for these particle tests. [Paper and original figures](https://doi.org/10.4071/001c.94509)

| Input | Source location | Interpretation |
|---|---|---|
| Material and nominal coating thickness | Section II, Table 1 | 20 µm bonding film (230) and 200 nm laser-release coating (701) |
| Soak, delivery and solvent flow | Section III.B, Table 2 and Section III.C | Time and flow apply to active dispense. The 1,500 psi setting is stated for tests B and C. |
| Particle threshold and scanned area | Section II | Surfscan SP2-XP, 3 mm edge exclusion. Thresholds were 100 nm for rinse monitors, 150 nm for 230 and 120 nm for 701. |
| Thick-film residuals | Figures 4–6, discussion of tests A–C | Test A overloaded the scan. The authors report more than 130,000 particles. The arrow at the plotted scale limit is not a count. |
| Release-layer residuals | Figure 7 and accompanying text | The authors describe E and F as comparable and G as below 600. No wafer-to-wafer error bars are given. |

## Reading the figures

The CSV contains vertical pixel positions from a single rendering of PDF page 5 at the publisher's page-width setting. Each bar uses the zero tick and the 10,000 tick from its own plot. The linear estimate is 10,000 × (zero − bar top) / (zero − upper tick), rounded to the nearest 100 particles. One vertical pixel corresponds to about 51 particles in Figure 5 and 185 in Figure 7. Edge placement introduces reading uncertainty in addition to the rounding. Differences of a few hundred particles in Figure 7 cannot establish a reproducible process difference. Original wafer-scan files and independent replicate distributions were unavailable for this comparison. Tests A and G use the published bounds directly. [Figure readings](particle_readings.csv)

The one-pixel sensitivity moves only the top of the bar by one pixel in each direction, then applies the same rounding as the central estimate. The tick locations stay fixed. The resulting range describes the choice of a pixel row and excludes scanner repeatability, calibration uncertainty and wafer variation. The columns are blank for a reported inequality.

## Rinsing and residue identification

The rinse-screen discussion assigns Rinse B to material 701, while the Figure 7 discussion names Rinse A. The 701 comparison follows the authors' grouping, with rinse identity unresolved. Material 230 used sequence C. The rinse-monitor wafer counts are excluded from both coated-wafer comparisons.

The scanner detects optical scattering. Haze, contact angle and optical microscopy add evidence about remaining film, but do not chemically identify a defect. In test A the wafer looked clean under the microscope even though the particle scan overloaded. For dispensing, calculated liters exclude immersion bath inventory, replenishment, rinsing, purging and recovery.

## Released wafer visual grades

European patent EP 3 038 148 B1, paragraphs 0092–0105 and Table 1 (continued on p. 18), provides the second dataset. Copper-post silicon wafers, 200 mm in diameter, were ground to 50 µm, processed with a back-side dielectric, and mounted to tape frames for release. After peeling, the authors compared p-menthane cleaning modes followed by an IPA rinse. Table 1 records a circle for no visible resin, a triangle for localized resin and a cross for widespread resin. The two comparative stacks have dashes in the cleanup rows because testing stopped earlier. The CSV retains these as untested. Each entry represents a reported laminate-example grade. Wafer counts per example, solvent flows and particle scans are unavailable. Example 5 required solvent immersion for successful release. [Patent methods and Table 1](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20170802/patents/EP3038148NWB1/document.pdf#page=16) · [Transcribed grades](released-wafer-residue.csv)
