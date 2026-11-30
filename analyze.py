"""Rebuild the cleaning comparison from reported recipes and figure readings."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def particle_reading(row):
    if row["bound"]:
        return row["bound"] + row["bound_count"], "reported bound"
    zero = int(row["axis_zero_y_px"])
    span = zero - int(row["axis_top_y_px"])
    height = zero - int(row["bar_top_y_px"])
    estimate = height * int(row["axis_top_count"]) / span
    return str(round(estimate / 100) * 100), "approximate figure reading"


def compare():
    readings = {row["test"]: row for row in read_rows(ROOT / "data/particle_readings.csv")}
    comparisons = []
    for row in read_rows(ROOT / "data/conditions.csv"):
        seconds = int(row["dispense_s"])
        flow = int(row["flow_ml_min"])
        count, evidence = particle_reading(readings[row["test"]])
        comparisons.append({
            "test": row["test"],
            "material": row["material"],
            "delivery": row["delivery"],
            "soak_min": row["soak_min"],
            "dispense_s": seconds,
            "dispensed_L": f"{flow * seconds / 60000:.2f}",
            "particle_cutoff_nm": row["particle_cutoff_nm"],
            "particles_per_scanned_wafer": count,
            "count_basis": evidence,
        })
    return comparisons


def residue_summary():
    """Count tested laminate examples by visual grade for each cleanup mode."""
    examples = read_rows(ROOT / "data/released-wafer-residue.csv")
    summary = []
    for mode in ("spray_60s", "two_fluid_60s", "spray_300s"):
        counts = dict.fromkeys(("none_visible", "local", "widespread", "untested"), 0)
        for example in examples:
            counts[example[mode]] += 1
        summary.append({"mode": mode, "tested": len(examples) - counts["untested"], **counts})
    return summary


def write_results(filename, rows):
    destination = ROOT / "results" / filename
    destination.parent.mkdir(exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    write_results("cleaning-comparison.csv", compare())
    write_results("residue-by-mode.csv", residue_summary())


if __name__ == "__main__":
    main()
