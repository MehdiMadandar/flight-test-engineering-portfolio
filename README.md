# Mehdi Madandar | Flight Test Engineering Portfolio

**Senior Flight Test Engineer · Aircraft Systems Engineering · Propulsion & Vibration Testing**

Aerospace engineering professional with over 10 years of experience spanning experimental, developmental, production and certification flight test environments. Focused on flight and ground test planning, aircraft systems integration, instrumentation, telemetry, propulsion dynamics, vibration and fatigue evaluation, safety of flight and engineering analysis.

[GitHub profile](https://github.com/MehdiMadandar) · [Featured projects](#featured-engineering-projects) · [Technical capabilities](#technical-capabilities) · [Reproduce the analyses](#reproduce-the-analyses)

## Featured engineering projects

| Project | Engineering contribution demonstrated | Portfolio evidence |
|---|---|---|
| **[Propeller Dynamics & Vibration Testing](propeller-dynamic-balancing/)** | Synchronous vibration, phase, speed-point tracking, balance evidence and propulsion integration | Professional experience; independent [single](propeller-dynamic-balancing/single-propulsion/) and [multi-propulsion (2–12 units)](propeller-dynamic-balancing/multi-propulsion/) examples, [printable data sheet](propeller-dynamic-balancing/templates/Dynamic_Balancing_Data_Sheet.pdf), synthetic and public-data analysis |
| **[Flight Test Instrumentation & Telemetry](flight-test-telemetry/)** | Channel selection, synchronized data review, data validity, event correlation and crew coordination | [Integrated systems replay](flight-test-telemetry/Integrated_Aircraft_Systems_Telemetry_Replay.md), dashboards, synthetic CSVs and reproducible Python |
| **[Fixed-Wing Flight & Ground Testing](flight-test-principles-and-safety/Fixed_Wing_Production_Flight_Test_Plan.md)** | Production test planning, configuration control, systems verification and discrepancy management | Independent illustrative test plan and four test cards; not executed |
| **[Experimental Airship Flight Testing](flight-test-principles-and-safety/Airship_Test_Plan_Portfolio.md)** | Flight-mode transition verification, requirements traceability, acceptance criteria, test safety and reporting | Independent fictional desktop test plan; not executed |
| **[Experimental & Homebuilt Aircraft — ICP Savannah XL](experimental-homebuilt-aircraft/savannah-xl/)** | Airframe assembly, structural interfaces, aircraft integration and practical engineering documentation | Personal project experience, 19 original photographs, source-linked technical overview and build evidence register |

| Personal aircraft construction | Synthetic flight-test telemetry |
| :---: | :---: |
| [<img src="experimental-homebuilt-aircraft/savannah-xl/photos/01-wing-ribs-skin-fitup.webp" alt="Personal Savannah XL wing assembly photograph" width="420">](experimental-homebuilt-aircraft/savannah-xl/) | [<img src="flight-test-telemetry/dashboard-previews/integrated-systems-replay.svg" alt="Four-panel synthetic telemetry replay preview" width="420">](flight-test-telemetry/Integrated_Aircraft_Systems_Telemetry_Replay.md) |
| ICP Savannah XL — actual personal build photograph | Integrated propulsion, electrical and thermal replay — illustrative data |

## Aircraft program experience

Selected professional and personal experience, separate from the independent examples published in this repository.

| Aircraft / program | Experience area |
|---|---|
| Airbus A220 (100/300), ACJ220 | Aircraft systems, production ground and flight test support |
| Bombardier Challenger 3500 / 650 | Aircraft systems engineering, configuration and flight-test readiness |
| CRJ700 / 900 and Dash 8 | Regional aircraft engineering and test experience |
| Boeing 737 / A321 | Aircraft modifications and systems integration |
| Pathfinder 1 experimental airship | Flight test engineering, distributed electric propulsion and dynamic balancing |
| General aviation aircraft | Propeller vibration, dynamic balancing, engine–propeller compatibility and test instrumentation |
| ICP Savannah XL | Personal experimental/homebuilt aircraft engineering and assembly experience |

## Technical capabilities

| Discipline | Focus |
|---|---|
| Flight & ground test | Test plans, test cards, requirements traceability, readiness and discrepancy management |
| Flight test safety | Test readiness reviews, safety of flight, hazard assessment, risk mitigation and crew coordination |
| Aircraft systems | Electrical, mechanical, hydraulic, flight controls, avionics and systems integration |
| Propulsion & structures | Propeller vibration, rotational orders, dynamic stress, strain gauges and fatigue evaluation |
| Instrumentation & data | Sensor selection, data acquisition, telemetry, time correlation, data quality and post-test analysis |
| Engineering documentation | Technical reports, evidence registers, configuration management and source traceability |

Engineering tools and methods: Python, MATLAB, Excel, DAQ/telemetry, strain-gauge and vibration instrumentation, SAP, Teamcenter and engineering configuration management.

## Additional technical work

- [Flight Test Principles & Safety](flight-test-principles-and-safety/) — flight-test methodology, risk management, readiness and public certification references.
- [Aircraft Servicing and Ground Test Readiness](flight-test-principles-and-safety/Aircraft_Servicing_and_Ground_Test_Readiness.md) — illustrative servicing evidence, GSE and configuration control.
- [Flight Test Experience & Video Portfolio](flight-test-principles-and-safety/flight-test-video-portfolio/) — selected personal-channel links and separate official Airbus educational references.
- [Advanced Air Mobility & Electric Flight Test Engineering](advanced-air-mobility/) — public BETA, Joby, Archer and Wisk platform descriptions, published test evidence and source registers.
- [Public Propeller Performance & Order Analysis](propeller-dynamic-balancing/public-propeller-data/) — analysis of a selected published UIUC wind-tunnel dataset; not full-scale aircraft test data.

## Reproduce the analyses

From a local checkout, use Python 3; both examples use only the standard library.

```sh
python flight-test-telemetry/synthetic-data/analyze_replay.py
python propeller-dynamic-balancing/public-propeller-data/analyze.py
python -m unittest discover -s tests -v
```

The replay checks chronology, missing-data flags and descriptive metrics. The propeller example calculates coefficient ratios and rotational frequency from selected public observations. The [validation tests](tests/test_portfolio_examples.py) check reproducibility and data handling; they do not validate an aircraft or operational procedure.

## Evidence and professional integrity

This independent portfolio distinguishes personal experience and photographs, synthetic or illustrative engineering examples, and explicitly attributed public research and third-party references. Example test plans have not been executed; synthetic values and public-source observations are not personal aircraft test results or approved limits. No confidential employer records or endorsement are represented. The materials are not approved flight, maintenance or assembly procedures and cannot replace authorized engineering and safety reviews.

For new case studies, see the [engineering case study format](docs/engineering-case-study-format.md).
