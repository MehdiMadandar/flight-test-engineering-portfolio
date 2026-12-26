"""Post-process selected published UIUC APC 10x4.7 run 4014 observations.

Educational calculation; not aircraft design, operating, or acceptance data.
Source and data boundaries: README.md and uiuc_4014_selected.csv.
"""
from csv import DictReader
from pathlib import Path

DATA = Path(__file__).with_name("uiuc_4014_selected.csv")
NOMINAL_RPM = 4014

def main():
    with DATA.open(newline="", encoding="utf-8") as file:
        rows = list(DictReader(file))
    print(f"Nominal rotational order 1: {NOMINAL_RPM / 60:.1f} Hz")
    print(" J     computed ratio   published ratio    interpretation")
    positive = []
    for row in rows:
        j, ct, cp, reported = (
            float(row[field]) for field in (
                "advance_ratio", "thrust_coefficient",
                "power_coefficient", "reported_efficiency"
            )
        )
        if cp == 0:
            raise ValueError("Zero power coefficient; ratio undefined")
        ratio = j * ct / cp
        if ct > 0 and cp > 0:
            positive.append((reported, j))
            label = "positive-thrust observation"
        else:
            label = "signed ratio; not positive-thrust efficiency"
        print(f"{j:5.3f}  {ratio:14.3f}  {reported:15.3f}    {label}")
    if not positive:
        raise ValueError("No positive-thrust rows")
    peak_eff, peak_j = max(positive)
    print(f"Highest reported efficiency in selected positive-thrust rows: "
          f"{peak_eff:.3f} at J={peak_j:.3f}")

if __name__ == "__main__":
    main()
