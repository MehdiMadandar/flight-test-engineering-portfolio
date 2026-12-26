# Integrated aircraft systems telemetry replay

An independent, fictional example of engineering telemetry for hybrid/electric aircraft and other powered platforms. It demonstrates how an engineer can organize synchronized propulsion, battery, charging, and generation channels for a desktop replay, including data quality and event correlation. It does not reproduce any employer interface, system architecture, raw record, timestamps, fault labels, or operating limits.

![Four-panel synthetic telemetry replay](dashboard-previews/integrated-systems-replay.svg)

## Example assets

- [CSV: integrated telemetry dataset](synthetic-data/integrated-systems-replay.csv) — 61 time-aligned samples, every 2 seconds over 120 elapsed seconds.
- [CSV: event log](synthetic-data/integrated-systems-events.csv) — independent synthetic timeline for correlation.
- [JSON: dashboard configuration](dashboard-configurations/integrated-systems-replay.example.json) — abstract layout with generic channel names.
- [Python: replay quality check and descriptive summary](synthetic-data/analyze_replay.py) — standard library only.

Run from this folder (Python 3):

```sh
python synthetic-data/analyze_replay.py
```

## Channel dictionary

| Channel(s) | Unit | Engineering interpretation |
|---|---|---|
| elapsed_s | s | Relative simulation time; no recorded wall-clock timestamps |
| motor_cmd_rpm, motor_actual_rpm | rpm | Command and response; compare their residual |
| motor_torque_nm | N·m | Illustrative shaft torque trend |
| motor_temp_c, controller_temp_c | °C | Thermal trends; not measured hardware temperatures |
| cell_min_v, cell_max_v | V | Illustrative minimum and maximum cell readings |
| battery_soc_pct | % | Fictional energy-state trend |
| battery_current_a | A | Positive indicates discharge; negative indicates charge in this dataset only |
| charger_voltage_v, charger_current_a | V, A | Separate illustrative charger output trends |
| generator_speed_rpm | rpm | Illustrative generator/prime-mover speed |
| generator_power_kw | kW | Illustrative electrical output |
| generator_bus_v | V | Illustrative bus voltage |
| oil_temp_c, oil_pressure_kpa | °C, kPa | Illustrative engine condition trends |
| fuel_flow_lph | L/h | Illustrative fuel-rate trend |
| motor_data_valid | 0/1 | Measured motor fields are blank when 0; command remains present |

## Post-test review

1. Review the chronological sample intervals and data-valid flags before interpreting any trends.
2. Compare commanded and measured motor speed only where measurement validity is 1; report signed residual (command minus measured), mean absolute residual, and maximum absolute residual.
3. Calculate cell-voltage spread as maximum minus minimum cell voltage; report its range and review against the event log, not against invented aircraft limits.
4. Examine generator output, engine-condition trends, and thermal behavior in context; avoid causal conclusions without independently verified channels and synchronized evidence.
5. Record gaps and uncertainties explicitly. The deliberate missing samples at 66, 68 and 70 seconds must not be replaced with zeros; visual trend lines break across the gap.

## Scope and limitations

All numerical values, event patterns, time steps and channel names are invented solely for education. They are not calibrated to a real aircraft and are not a physically coupled propulsion or energy model. The chart is a static preview; the JSON is a conceptual display schema, not an executable or validated acquisition configuration. No flight-safety decisions, operating limits, fault codes, compliance claims, or certification conclusions can be derived from this example. In authorized flight tests, validated instrumentation, program-approved limits, procedures and escalation criteria govern decisions.
