# Public AAM Flight Test Data — Telemetry & Acoustics

**Independent engineering reference | 2026-12-26**

## Real data sources (not synthetic)

| Reference | Publicly documented content | Intended portfolio analysis |
|---|---|---|
| [NASA/TM-20260003333, Moog S-250 hover test](https://ntrs.nasa.gov/citations/20260003333) | Supplemental archive listed on NTRS: acoustic histories/spectra, rotor speed and vehicle attitude telemetry, microphone locations, calibration and atmosphere | Time/condition correlation, rotor order and noise directivity; verify actual metadata before analysis |
| [NASA NTRS 20220006729, Joby acoustic campaign](https://ntrs.nasa.gov/citations/20220006729) | Published experimental campaign on preproduction prototype; 58 microphone channels, 31 different conditions and over 100 points | Review measurement coverage and repeatability; distinguish operating phase and geometry |
| [NASA NTRS 20240004303, individual Joby propeller acoustics](https://ntrs.nasa.gov/citations/20240004303) | Order-based separation of individual propulsor sound and comparison to CFD/experimental observations | Discuss rotor-specific speed reference and overlapping frequencies |
| [NASA HVAB rotor performance](https://rotorcraft.arc.nasa.gov/HVAB/performanceData.html) | Actual performance and uncertainty spreadsheets, with atmospheric and blade-motion variables | Study uncertainty and configuration-dependent comparisons |

The Moog S-250 study is **not Joby, Archer, Wisk or BETA aircraft telemetry**. It is a research vehicle with four counter-rotating rotor pairs (eight rotors); the six-position synthetic balancing example is a different independent model. The NASA catalog lists `Moog_S250_Distribution.7z` and the report; this portfolio links the official archive rather than redistributing it. The archives/spreadsheets have not been downloaded or processed in this revision.

## Data acquisition evidence model

The names below are illustrative portfolio fields, not proprietary channel names or actual NASA schema.

| Evidence field | Example canonical unit | Review |
|---|---|---|
| time, run identifier, configuration | s / identifiers | Clock epoch/offset, monotonicity, rate and continuity |
| propulsor position and measured rotation rate | identifier / rpm | Individual reference and validity; no assumption of identical speed |
| aircraft attitude and mode/state | degree / categorical | Coordinate conventions and event/clock correlation |
| acoustic pressure or published spectrum | Pa or dB with reference explicitly identified | Calibration, frequency weighting, window, reference geometry and corrections |
| battery / electrical or thermal values, when available | V, A, kW, °C | Sensor calibration, actual channel availability; do not invent missing variables |
| signal quality and source | categorical | Validity, dropouts, units, sensor record and provenance |

## Independent post-processing plan

1. Retrieve the official report and archive from the NTRS page; review redistribution notices. Record download date, origin, published revision and SHA-256 of the local original.
2. Inspect actual file names, units, clocks and measurement/processing metadata. Preserve raw data as read-only.
3. Select the report's identified stable condition intervals; verify record validity. Document gaps and alignment uncertainty; do not assume full aircraft-state data are available.
4. For each observed propulsor use its own speed reference: rotational order 1 is RPM/60 Hz. Blade-passing frequency is blade count × RPM/60 if blade count is independently established for that rotor. Avoid combining unlike rotor orders and account for spectral resolution.
5. Compare only compatible microphone geometry, acoustic metric, processing/reference convention and flight condition; separate measured, corrected and modeled quantities. Report uncertainty and preserve reproducible transformations.
6. Record observations and limitations; no airworthiness conclusion or OEM operational thresholds can be inferred.

**Analysis status:** reference acquisition identified, archive processing not performed. See the [public evidence register](../advanced-air-mobility/data/published_evidence.csv) for reported numerical facts. Existing [telemetry configuration examples](README.md#configuration-examples) and [demo.csv](synthetic-data/demo.csv) remain explicitly synthetic. The [small propeller wind-tunnel study](../propeller-dynamic-balancing/public-propeller-data/README.md) contains a separate calculation using a limited published numerical extract.
