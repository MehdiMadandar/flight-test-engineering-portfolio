# Public Propeller Performance & Order Analysis

**Independent analysis of published experimental observations | 2026-12-26**

## Real source and scope

Source: University of Illinois Urbana-Champaign (UIUC) [Propeller Database, Volume 1 v3](https://m-selig.web.engr.illinois.edu/props/volume-1/propDB-volume-1.html), by Brandt, Deters, Ananda, Dantsker and Selig. The [APC Slow Flyer 10 × 4.7, nominal 4014 RPM run](https://m-selig.web.engr.illinois.edu/props/volume-1/data/apcsf_10x4.7_kt0836_4014.txt) provides advance ratio, thrust coefficient, power coefficient and reported efficiency. It is a **small model/UAV propeller**, not a full-scale electric aircraft or propeller from any manufacturer in the AAM comparison.

A selected five-point numerical extract is in [uiuc_4014_selected.csv](uiuc_4014_selected.csv); refer to the original for all test points and correction/methodology details. Use the full run for any conclusions beyond this example.

| Advance ratio J | Measured-derived C_T | Measured-derived C_P | Reported efficiency |
|---:|---:|---:|---:|
| 0.142 | 0.0994 | 0.0451 | 0.312 |
| 0.361 | 0.0652 | 0.0392 | 0.600 |
| 0.438 | 0.0502 | 0.0352 | 0.624 |
| 0.612 | 0.0083 | 0.0228 | 0.222 |
| 0.719 | -0.0218 | 0.0130 | -1.204 |

## Engineering calculations (post-processing only)

Define rotational speed n = RPM/60, diameter D, density ρ, axial flow speed V, thrust T, shaft power P:

- Advance ratio J = V/(nD).
- Thrust coefficient C_T = T/(ρ n² D⁴).
- Power coefficient C_P = P/(ρ n³ D⁵).
- In positive-thrust propulsive operation, efficiency η = J C_T/C_P.
- Rotational frequency for the nominal 4014 RPM run is **66.9 Hz**. This is arithmetic, not a measured vibration frequency.
- At J = 0.438, η calculated from rounded coefficients is approximately **0.625** versus published 0.624. The small difference is consistent with the precision of published values. The highest published positive-thrust efficiency among the five selected rows is 0.624; it is not a guarantee for another speed or installation.
- At J = 0.719, C_T is negative: the signed coefficient ratio is not a positive-thrust propulsive efficiency and is not used in the peak comparison.

The [Python analysis](analyze.py) reproduces the calculation with the checked-in numerical extract. Run from this folder with Python 3: `python analyze.py`. No network or external dependencies are needed.

## Transfer to flight-test engineering

The example establishes how to preserve coefficient definitions, distinguish measured quantities and derived metrics, and retain sign information when reviewing aerodynamic data. The published NASA [subscale oblique-flow study](https://ntrs.nasa.gov/citations/20210014010) also shows why axial performance alone does not characterize the complete propulsor environment during transition.

For vibration studies, propulsor phase/speed references and synchronized calibrated sensors are required to separate 1/rev and blade-passing orders. The NASA [individual propeller acoustics study](https://ntrs.nasa.gov/citations/20240004303) is a public research reference for order separation. Neither aerodynamic coefficients nor acoustic levels establish a balancing correction, structural fatigue margin, or aircraft acceptance limit. See the separate [six-position synthetic balancing case](../eVTOL_Distributed_Propulsion_Balancing.md), and [NASA HVAB performance data](https://rotorcraft.arc.nasa.gov/HVAB/performanceData.html) for a separate research dataset with uncertainty information.

Original test data and methodology are credited to their publishers. The calculations and discussion are independent, and no test execution or affiliation is claimed.
