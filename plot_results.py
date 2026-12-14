"""Render the figure from the two independent experimental datasets."""

from io import BytesIO

import pypdfium2 as pdfium
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

from analyze import ROOT, compare, read_rows


def make_figure():
    stream = BytesIO()
    plot = Canvas(stream, pagesize=(760, 289), invariant=True)
    ink, muted, teal, orange, grid = "#172D38", "#435C69", "#086554", "#AB4C21", "#D6E0E3"

    def label(x, y, value, size=10, color=ink, bold=False, align="left"):
        plot.setFillColor(HexColor(color))
        plot.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        writer = {"left": plot.drawString, "center": plot.drawCentredString, "right": plot.drawRightString}
        writer[align](x, y, str(value))

    plot.setFillColor(HexColor("#FFFFFF"))
    plot.rect(0, 0, 760, 289, fill=1, stroke=0)
    label(14, 265, "A   Coated silicon monitors", 15, bold=True)
    label(14, 245, "Particles >120 nm per scanned wafer", 11, muted)
    label(14, 228, "D and E   Stream", 9, muted, True)
    label(110, 228, "F and G   Spray", 9, teal, True)
    origin_x, origin_y = 53, 65
    for count in range(0, 10001, 2500):
        y = origin_y + count * .015
        plot.setStrokeColor(HexColor(grid))
        plot.line(origin_x, y, 347, y)
        label(46, y - 3, f"{count:,}", 9, muted, align="right")
    for liters in (.5, 1, 1.5, 2):
        x = origin_x + 132 * liters
        label(x, 51, f"{liters:.1f}", 10, align="center")
    label(200, 31, "AZ920 dispensed (L per wafer)", 11, align="center")
    for row in compare():
        if row["material"] != "BrewerBOND 701":
            continue
        value = row["particles_per_scanned_wafer"]
        x = origin_x + 132 * float(row["dispensed_L"])
        y = origin_y + .015 * int(value.lstrip("<"))
        color = teal if row["delivery"] == "spray" else muted
        plot.setFillColor(HexColor(color))
        plot.setStrokeColor(HexColor(color))
        if value.startswith("<"):
            marker = plot.beginPath()
            marker.moveTo(x - 4, y)
            marker.lineTo(x + 4, y)
            marker.lineTo(x, y - 5)
            marker.close()
            plot.drawPath(marker, fill=1)
        else:
            plot.circle(x, y, 3.7, fill=1)
        label(x + 7, y + 5, f"{row['test']}  {row['dispense_s']} s", 10, color, True)
    label(14, 9, "Circles: figure estimates. Downward triangle: upper bound.", 9, muted)

    label(391, 265, "B   Released 50 µm wafers on frames", 15, bold=True)
    label(391, 245, "Visible resin after cleaning and IPA rinse", 11, muted)
    modes = [("spray_60s", "Liquid spray, 60 s"), ("two_fluid_60s", "Two-fluid, 60 s"),
             ("spray_300s", "Liquid spray, 300 s")]
    examples = [row for row in read_rows(ROOT / "data/released-wafer-residue.csv")
                if any(row[mode] != "untested" for mode, _ in modes)]
    label(648, 218, "Laminate example", 10, muted, align="center")
    for i, row in enumerate(examples):
        x = 576 + i * 36
        label(x, 198, row["example"], 10, align="center")
        for j, (mode, _) in enumerate(modes):
            y = 167 - j * 39
            if row[mode] == "none_visible":
                plot.setStrokeColor(HexColor(teal))
                plot.setLineWidth(1.9)
                plot.circle(x, y, 6)
            elif row[mode] == "local":
                plot.setFillColor(HexColor(orange))
                plot.rect(x - 5.5, y - 5.5, 11, 11, fill=1, stroke=0)
            else:
                grade = {"untested": "N/A", "widespread": "Full"}[row[mode]]
                label(x, y - 3, grade, 9, align="center")
    for j, (_, name) in enumerate(modes):
        label(391, 164 - j * 39, name, 11)
    label(391, 48, "Open circle   No visible resin", 10, teal, True)
    label(391, 31, "Solid square   Local resin", 10, orange, True)
    label(391, 9, "Five tested stack examples. Each mark is a visual grade.", 9, muted)
    plot.save()
    folder = ROOT / "figures"
    folder.mkdir(exist_ok=True)
    with pdfium.PdfDocument(stream.getvalue()) as doc:
        doc[0].render(scale=2).to_pil().convert("RGB").save(folder / "cleaning-outcomes.png")


if __name__ == "__main__":
    make_figure()
