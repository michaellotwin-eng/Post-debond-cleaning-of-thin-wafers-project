"""Rebuild the cleaning comparison from reported recipes and figure readings."""

import csv
from math import isfinite
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def particle_reading(row, shift_px=0):
    if row["bound"]:
        return row["bound"] + row["bound_count"], "reported bound"
    zero = int(row["axis_zero_y_px"])
    span = zero - int(row["axis_top_y_px"])
    height = zero - (int(row["bar_top_y_px"]) + shift_px)
    if span <= 0 or not 0 <= height <= span:
        raise ValueError(f"Invalid figure calibration for test {row['test']}")
    estimate = height * int(row["axis_top_count"]) / span
    return str(round(estimate / 100) * 100), "approximate figure reading"


def compare():
    source = read_rows(ROOT / "data/particle_readings.csv")
    readings = {row["test"]: row for row in source}
    conditions = read_rows(ROOT / "data/conditions.csv")
    if (len(readings) != len(source) or len(conditions) != len(readings)
            or {row["test"] for row in conditions} != readings.keys()):
        raise ValueError("Expected one matched condition and reading per test")
    comparisons = []
    for row in conditions:
        seconds = int(row["dispense_s"])
        flow = int(row["flow_ml_min"])
        reading = readings[row["test"]]
        count, evidence = particle_reading(reading)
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
            "one_pixel_low": "" if reading["bound"] else particle_reading(reading, 1)[0],
            "one_pixel_high": "" if reading["bound"] else particle_reading(reading, -1)[0],
        })
    return comparisons


def bath_balance(rows, bath_liters, wafers, makeup_liters=0):
    """Compare B and C with fresh bath charges allocated over processed wafers."""
    if not isinstance(wafers, int) or isinstance(wafers, bool) or wafers < 1:
        raise ValueError("Wafers must be a positive integer")
    if any(not isfinite(v) or v < 0 for v in (bath_liters, makeup_liters)):
        raise ValueError("Bath and makeup volumes must be nonnegative and finite")
    volumes = {row["test"]: float(row["dispensed_L"]) for row in rows}
    allocated = (bath_liters + makeup_liters) / wafers
    return {"bath_L_per_wafer": allocated, "B_L_per_wafer": volumes["B"] + allocated,
            "C_L_per_wafer": volumes["C"],
            "B_minus_C_L_per_wafer": volumes["B"] + allocated - volumes["C"]}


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


def paired_residue():
    """Compare modes within each laminate, preserving untested combinations."""
    grades = {"none_visible": 0, "local": 1, "widespread": 2}
    examples = read_rows(ROOT / "data/released-wafer-residue.csv")
    if len({r["example"] for r in examples}) != len(examples):
        raise ValueError("Expected one row for each laminate example")
    results = []
    for baseline, candidate in [("spray_60s", "two_fluid_60s"),
                                ("spray_60s", "spray_300s"),
                                ("spray_300s", "two_fluid_60s")]:
        for row in examples:
            before, after = row[baseline], row[candidate]
            if "untested" in (before, after):
                outcome = "unpaired"
            elif grades[after] < grades[before]:
                outcome = "improved"
            elif grades[after] > grades[before]:
                outcome = "worse"
            else:
                outcome = "unchanged"
            results.append(dict(example=row["example"], baseline=baseline, candidate=candidate,
                                baseline_grade=before, candidate_grade=after, outcome=outcome))
    return results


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
    write_results("paired-residue.csv", paired_residue())


if __name__ == "__main__":
    main()
