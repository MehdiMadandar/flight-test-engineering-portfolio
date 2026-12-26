# eVTOL Distributed Propulsion — Dynamic Balancing & Vibration Analysis

Independent fictional desktop case study for an electric vertical take-off and landing aircraft with up to six motor–propeller assemblies (P1–P6). No real aircraft configuration or test results are represented.

## Configuration and measurement record

Record date, configuration revision, assembly identifier, instrument identifier, calibration status, sensor orientation, phase reference and amplitude convention. Use only applicable assembly identifiers.

| Assembly | Motor ID | Propeller ID | Baseline IPS | Verification IPS | Reduction (%) | Review status |
|---|---|---|---|---|---|---|
| P1 | — | — | — | — | — | — |
| P2 | — | — | — | — | — | — |
| P3 | — | — | — | — | — | — |
| P4 | — | — | — | — | — | — |
| P5 | — | — | — | — | — | — |
| P6 | — | — | — | — | — | — |

## Repeatable run record (one per assembly)

| Run ID | Timestamp | Speed point ID | Measured RPM | 1/rev IPS | Phase (deg) | Evidence / notes |
|---|---|---|---|---|---|---|
| Baseline | | A | | | | |
| Baseline | | B | | | | |
| Verification | | A | | | | |
| Verification | | B | | | | |

Speed points A and B are placeholders, not operating instructions. Additional rows may be used to record authorized measurement points. Record any authorized configuration change by reference to its approved documentation, rather than prescribing correction weights or locations here.

## Synthetic amplitude and phase example

| Assembly | Baseline IPS | Baseline phase | Verification IPS | Verification phase | Reduction |
|---|---:|---:|---:|---:|---:|
| P1 | 0.36 | 40° | 0.12 | 65° | 66.7% |
| P2 | 0.30 | 95° | 0.15 | 110° | 50.0% |
| P3 | 0.24 | 150° | 0.12 | 170° | 50.0% |
| P4 | 0.40 | 210° | 0.16 | 230° | 60.0% |
| P5 | 0.28 | 280° | 0.14 | 300° | 50.0% |
| P6 | 0.32 | 330° | 0.08 | 350° | 75.0% |

All values are invented and assume comparable measurement conditions. Reduction = 100 × (baseline − verification) / baseline for nonzero baseline. No pass/fail limits are implied.

## Polar visualization

![Synthetic P1 vibration vectors](synthetic-polar.svg)

Radius represents synchronous velocity amplitude; angle represents measured phase in an illustrative clockwise convention. These are response vectors, not correction-weight locations. Compare only measurements with consistent phase references and operating conditions.

## Distributed propulsion considerations

Independent assembly tracking, synchronized acquisition, overlapping rotational orders, structural coupling, sensor validity and repeatability are important when interpreting multi-propulsor vibration. A reduction at one sensor does not establish aircraft-wide vibration or fatigue compliance.

## Scope

This independently authored example is not an approved test or maintenance procedure. No employer records, hardware geometry, correction locations, proprietary speed schedules or actual data are included. Real testing and balancing require authorized procedures, qualified personnel and program-specific safety controls.

## Relationship to public AAM architectures

The [public AAM baseline](../advanced-air-mobility/) identifies five propellers on BETA A250, six on Joby, and twelve on Archer Midnight and Wisk Gen 6. These are distinct real designs, not the fictional P1–P6 example. Retain the six-position limit in this worksheet: the twelve-propeller designs are discussed as public architecture facts only, without mapping simulated assemblies, measurements or values to OEM positions. For a broader independent framework covering 2–12 generic assemblies, see [multi-propulsion dynamic balancing](multi-propulsion/). For published experimental methodology, see [public propeller performance and order analysis](public-propeller-data/).
