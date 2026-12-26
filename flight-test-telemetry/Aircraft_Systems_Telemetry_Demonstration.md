# Aircraft Systems Telemetry — Independent Demonstration

This fictional desktop example demonstrates general flight-test monitoring methods using invented, normalized signals. It contains no employer records, aircraft configuration, operational limits, channel mappings or actual flight data. It has not been executed or validated for flight use.

| Monitoring area | Illustrative engineering focus |
|---|---|
| Propulsion | Command versus measured speed, tracking residual, thermal trends |
| Generation | Electrical output, engine condition, temperature and pressure trends |
| Battery management | State of charge, cell-voltage spread, current and temperature |
| Charging | Input/output trends and generic operating status |
| Flight controls | Command/response correlation and event annotation |
| Gas and pressure systems | Generic pressure and temperature trend interpretation |
| Data quality | Timestamp alignment, missing samples, validity flags and units |

## Monitoring workflow

Define measurement objectives and units; verify acquisition quality; display synchronized trends and discrete events separately; compare command and response; annotate anomalies; preserve the synthetic dataset and document uncertainty. Any actual acceptance criteria must come from an authorized test plan.

## Synthetic JSON example

```json
{
  "dataset": "fictional_desktop_demo",
  "units": "normalized_fraction",
  "samples": [
    {
      "elapsed_s": 0,
      "speed_command": 0.2,
      "speed_response": 0.19,
      "energy_state": 0.8,
      "thermal_index": 0.3,
      "valid": true
    },
    {
      "elapsed_s": 5,
      "speed_command": 0.6,
      "speed_response": 0.48,
      "energy_state": 0.79,
      "thermal_index": 0.32,
      "valid": true
    },
    {
      "elapsed_s": 10,
      "speed_command": 0.6,
      "speed_response": 0.59,
      "energy_state": 0.78,
      "thermal_index": 0.34,
      "valid": true
    }
  ]
}
```

## Dashboard and post-test analysis

Use a command/response line chart, separate thermal and energy trend panels, a data-quality indicator and an event log. Calculate tracking residual as command minus response; distinguish missing data from zero; review time alignment before interpreting apparent lag. These values are invented for illustration and do not represent operating limits or measured performance.

## Extended example

[Integrated aircraft systems telemetry replay](Integrated_Aircraft_Systems_Telemetry_Replay.md) provides a larger fictional time-series dataset with an event log, trend preview, abstract dashboard configuration and reproducible descriptive quality checks.
