"""Summarize the fictional example; not an operational telemetry monitor."""
import csv
from pathlib import Path
from statistics import mean

path = Path(__file__).with_name("integrated-systems-replay.csv")
with path.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

times = [int(r["elapsed_s"]) for r in rows]
assert len(rows) == 61
assert times == list(range(0, 121, 2))
motor_fields = ["motor_actual_rpm", "motor_torque_nm",
                "motor_temp_c", "controller_temp_c"]
residuals, spreads, missing = [], [], []
for r in rows:
    valid = r["motor_data_valid"]
    assert valid in ("0", "1")
    if valid == "1":
        assert all(r[k] != "" for k in motor_fields)
        residuals.append(float(r["motor_cmd_rpm"]) - float(r["motor_actual_rpm"]))
    else:
        assert all(r[k] == "" for k in motor_fields)
        missing.append(int(r["elapsed_s"]))
    spread = float(r["cell_max_v"]) - float(r["cell_min_v"])
    assert spread >= 0
    assert 0 <= float(r["battery_soc_pct"]) <= 100
    spreads.append(spread)
assert missing == [66, 68, 70]
print("Synthetic replay only; no operating limit or pass/fail criteria.")
print(f"Samples: {len(rows)}, valid motor: {len(residuals)}")
print(f"Missing motor samples (elapsed seconds): {missing}")
print(f"Mean signed speed residual: {mean(residuals):.1f} rpm")
print(f"Mean absolute speed residual: {mean(map(abs, residuals)):.1f} rpm")
print(f"Maximum absolute speed residual: {max(map(abs, residuals)):.1f} rpm")
print(f"Cell-voltage spread: {min(spreads):.3f} to {max(spreads):.3f} V")
