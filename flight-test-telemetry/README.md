# Flight Test Telemetry & Real-Time Data Monitoring

Independent educational demonstration of telemetry visualization for aircraft ground and flight testing. The example dashboards, signal names and local demo dataset are fictional. The separate public AAM reference page identifies external research datasets and published experimental facts; no proprietary aircraft configuration, private network information or OEM raw flight records are included.

![Synthetic motor speed preview](dashboard-previews/motor-speed.svg)

## Project at a glance

**Focus:** Synchronized telemetry, measurement validity and engineering post-test analysis.

**Evidence:** A synthetic integrated replay with 61 samples, an event register, static dashboard preview, configuration examples and a Python quality check.

**Explore:** [Integrated replay](Integrated_Aircraft_Systems_Telemetry_Replay.md) · [Replay dataset](synthetic-data/integrated-systems-replay.csv) · [Analysis code](synthetic-data/analyze_replay.py)

## Configuration examples

- [Electric propulsion](dashboard-configurations/motor-monitoring.example.json)
- [Battery charging](dashboard-configurations/battery-charging.example.json)
- [Power generation](dashboard-configurations/generator-monitoring.example.json)

[Sample synthetic CSV](synthetic-data/demo.csv)

## Integrated aircraft systems telemetry replay

[Explore the extended synthetic replay](Integrated_Aircraft_Systems_Telemetry_Replay.md) — 61 synchronized samples, event log, generic dashboard configuration, four-panel preview, data dictionary and Python quality check. Demonstrates propulsion speed and torque, battery/charger trends, generator/engine parameters, thermal behavior and missing-sample handling.

## Engineering workflow

Define test objectives and measurement requirements; select channels and units; verify acquisition, time synchronization and data quality; monitor commanded versus measured response, thermal trends and electrical performance; document anomalies and correlate with test events during post-test review.

The JSON examples illustrate display configuration, not a complete telemetry acquisition system. The SVG is a static preview. The examples are not validated for any particular telemetry platform or approved for operational use.

## Additional engineering references

- [Telemetry methodology and Crew Resource Management (CRM)](Telemetry_and_CRM.md)
- [Aircraft systems telemetry demonstration](Aircraft_Systems_Telemetry_Demonstration.md)
- [Public AAM telemetry and acoustic data references](Public_AAM_Data_References.md) — actual NASA research archives and independent analysis plan.
- [AAM platform and published evidence baseline](../advanced-air-mobility/)
