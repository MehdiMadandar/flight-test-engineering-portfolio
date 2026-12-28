"""Regression checks for public and synthetic educational portfolio examples."""
import csv
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TELEMETRY = ROOT / "flight-test-telemetry" / "synthetic-data"
PROPELLER = ROOT / "propeller-dynamic-balancing" / "public-propeller-data"


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def run_script(path):
    return subprocess.run(
        [sys.executable, str(path)], cwd=ROOT, capture_output=True,
        text=True, check=True
    ).stdout


class PortfolioExamples(unittest.TestCase):
    def test_telemetry_chronology_and_missing_samples(self):
        rows = read_rows(TELEMETRY / "integrated-systems-replay.csv")
        self.assertEqual([int(row["elapsed_s"]) for row in rows],
                         list(range(0, 121, 2)))
        invalid = [row for row in rows if row["motor_data_valid"] == "0"]
        self.assertEqual([int(row["elapsed_s"]) for row in invalid],
                         [66, 68, 70])
        for row in invalid:
            for field in ("motor_actual_rpm", "motor_torque_nm",
                          "motor_temp_c", "controller_temp_c"):
                self.assertEqual(row[field], "")
        output = run_script(TELEMETRY / "analyze_replay.py")
        self.assertIn("Samples: 61, valid motor: 58", output)

    def test_propeller_coefficient_analysis(self):
        rows = read_rows(PROPELLER / "uiuc_4014_selected.csv")
        self.assertEqual(len(rows), 5)
        for row in rows:
            j = float(row["advance_ratio"])
            ct = float(row["thrust_coefficient"])
            cp = float(row["power_coefficient"])
            self.assertNotEqual(cp, 0)
            self.assertAlmostEqual(j * ct / cp,
                                   float(row["reported_efficiency"]),
                                   delta=0.005)
        self.assertTrue(any(float(row["thrust_coefficient"]) < 0 for row in rows))
        output = run_script(PROPELLER / "analyze.py")
        self.assertIn("66.9 Hz", output)
        self.assertIn("0.624 at J=0.438", output)
        self.assertIn("not positive-thrust efficiency", output)


if __name__ == "__main__":
    unittest.main()
