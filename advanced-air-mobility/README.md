# Advanced Air Mobility & Electric Flight Test Engineering

**Mehdi Madandar | Independent technical portfolio**  
**Public reference baseline:** AAM-PUB-001, Rev 1.0 | 2026-12-26

This section connects public aircraft configurations and published testing milestones to independent flight-test engineering methods. It covers electric vertical takeoff and landing (eVTOL) and conventional electric aircraft (eCTOL). It does not imply employment with, access to private information from, or participation in tests by the manufacturers below.

## Project at a glance

**Focus:** Publicly documented electric and powered-lift architectures, verification coverage and evidence classification.

**Evidence:** Source-linked platform comparison, public milestones and data registers; independent engineering interpretation, not personal OEM test activity.

**Explore:** [Source register](Sources.md) · [Platform dataset](data/platforms.csv) · [Published evidence](data/published_evidence.csv)

## Public platform comparison

| Aircraft | Published propulsion configuration | Intended accommodation | Engineering focus (independent interpretation) |
|---|---|---|---|
| BETA ALIA VTOL (A250) | 4 dedicated lift propellers + 1 cruise propeller; 5 total [B1, B2] | Pilot + up to 5 passengers | Lift/cruise handover, lift-propeller stow state, electric power and thermal behavior |
| BETA ALIA CTOL (CX300) | 1 cruise propeller; 1 total [B1] | Pilot + up to 5 passengers | Conventional ground/flight test, electric propulsion integration, energy management |
| Joby JAS4-1 (S4) | 6 tilting propellers [J1, J2, J3] | Pilot + 4 passengers | Vectored thrust, tilt position, individual rotor orders and structural interaction |
| Archer Midnight (M001) | 6 tilting forward + 6 vertical-lift propellers; 12 total [A1, A2] | Pilot + 4 passengers | Split propulsion modes, transition evidence, coupled vibration and electrical integration |
| Wisk Gen 6 | 6 forward tilting + 6 aft fixed-lift propellers; 12 total [W1, W2] | 4 passengers; intended autonomous operation with human oversight | Autonomous system behavior, ground-supervision interfaces, time correlation and availability of evidence |

These are disclosed design characteristics, not an as-built configuration record for any aircraft. Count refers to propellers/propulsion positions, not independent electrical windings, motor redundancy or inverter counts. The six-position synthetic balancing worksheet is deliberately limited in scope. A separate generic [multi-propulsion framework](../propeller-dynamic-balancing/multi-propulsion/) supports 2–12 assemblies, without modeling any OEM configuration.

## Design-reference metrics (not operating limits)

| Platform | Public metric | Interpretation |
|---|---|---|
| BETA A250 / CX300 | 50 ft wingspan; 153 kt published max speed for both [B1] | Manufacturer specification, not a flight-test clearance |
| BETA A250 | 4 two-blade lift propellers and one five-blade fixed-pitch cruise propeller [B1] | Blade counts provide an architectural reference, not measured RPM |
| BETA CX300 | 336 nmi maximum demonstrated range as published by BETA [B1] | CTOL result; must not be transferred to A250 |
| Joby | Maximum advertised speed up to 200 mph and range up to 100 miles [J6] | Reported product capability, not measured maximum or FAA limitation |
| Archer Midnight | Designed around short trips of roughly 20 miles [A6] | Intended mission length, not maximum range |
| Wisk Gen 6 | Announced design range of 90 miles with reserves [W1] | Design announcement, not a demonstrated flight range |

Range, speed and mission goals above have different definitions and test conditions and are therefore not a performance ranking.

## Selected publicly documented test evidence

| Platform | Dated evidence | Classification |
|---|---|---|
| BETA A250 | On 2026-10-20 the first flight under its market-survey authorization covered 34 nautical miles in 20 minutes, per manufacturer and quarterly filing. [B3, B4] | Company-reported flight milestone; special airworthiness authorization, not type certification |
| Joby | NASA's 2022 paper documents an acoustic campaign on a preproduction prototype: 58 microphone channels, more than 100 test points, 31 distinct conditions. [N1] | Published experimental campaign, not a fleet acceptance criterion |
| Joby | 2026-11-04 shareholder update describes completed component/recording-system certification-credit testing and work toward TIA flight testing. [J4] | Company-reported certification work; not a completed type certificate |
| Archer Midnight | On 2024-06-08, transition flight at above 100 mph (manufacturer announcement 2024-06-12). [A2] | Company-reported demonstrated event; not a certified maximum speed |
| Archer Midnight | 2026-11-30 announcement: initial piloted Los Angeles flight in its market-survey campaign. [A3, A4] | Company-reported developmental/market-survey activity |
| Wisk Gen 6 | Initial flight announced 2025-12-16; first flight of a second Gen 6 aircraft announced 2026-05-04. [W3, W4] | Company-reported developmental milestones; not proof of commercial autonomous approval |

Dates are milestones or publication dates as stated, not a claim that these are the latest achievements of every program. Model names and configurations must be rechecked for later revisions. Do not infer internal test limits, test cards, failure responses, exact propulsion commands or proprietary measurements from this comparison.

## Engineering reading path

- [Platform data (CSV)](data/platforms.csv) — public design facts, with source IDs.
- [Public evidence register (CSV)](data/published_evidence.csv) — documented quantitative facts and their context.
- [Source register](Sources.md) — manufacturers, filings, FAA, NASA and university research; includes evidence classifications and limitations.
- [Powered-lift flight-test evidence baseline](../flight-test-principles-and-safety/Powered_Lift_Test_Evidence_Baseline.md) — example coverage/traceability framework.
- [Public telemetry and acoustic data references](../flight-test-telemetry/Public_AAM_Data_References.md) — real published data access and analysis planning.
- [Distributed propulsion vibration and balancing](../propeller-dynamic-balancing/eVTOL_Distributed_Propulsion_Balancing.md) — the independent six-position synthetic example.
- [Multi-propulsion dynamic balancing (2–12 units)](../propeller-dynamic-balancing/multi-propulsion/) — generic evidence-register framework, not a model of a particular OEM aircraft.
- [Public wind-tunnel propeller analysis](../propeller-dynamic-balancing/public-propeller-data/README.md) — a small aerospace laboratory dataset excerpt and reproducible calculation.

## Baseline governance

Public evidence is maintained separately from synthetic examples. On a revision, record the date, source, platform/generation, claim meaning and any changed value. Preserve the source identifier and avoid silently replacing design targets with demonstrated values. Actual test results remain with their original researchers or OEMs; no results are attributed to the portfolio owner.
