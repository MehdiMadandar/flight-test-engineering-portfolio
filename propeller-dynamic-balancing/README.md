# Aircraft Propeller Dynamic Balancing & Vibration Analysis

Independent educational portfolio material covering general aviation and experimental aircraft propulsion systems. Not an approved maintenance or test procedure.

## Engineering objectives

- Characterize synchronous rotational vibration and distinguish imbalance from other vibration sources.
- Understand amplitude, phase, rotational speed and measurement repeatability.
- Evaluate the effectiveness of authorized balance corrections using engineering evidence.

## Static versus dynamic balancing

Static balance concerns the location of the center of mass relative to the rotation axis. Dynamic balancing evaluates the rotating system response under operating conditions. A statically balanced rotor may still exhibit dynamic vibration, including couple imbalance or installation-related effects.

## Instrumentation and analysis

- Accelerometer: measures structural acceleration.
- Tachometer or optical phase reference: provides rotational speed and angular reference.
- Vibration analyzer (commercial examples include DynaVibe): evaluates synchronous vibration amplitude and phase.
- Order analysis: distinguishes rotational orders, including 1/rev and blade-passing components.

For rotational speed N in RPM, rotational frequency is N/60 Hz. For B blades, blade-passing frequency is B*N/60 Hz. Velocity amplitude may be expressed in inches per second (IPS); peak and RMS conventions must not be mixed.

## Conceptual engineering workflow

```mermaid
flowchart TD
 A[Define engineering objectives] --> B[Review approved configuration and safety requirements]
 B --> C[Evaluate baseline vibration evidence]
 C --> D[Assess amplitude phase and repeatability]
 D --> E[Review authorized corrective action]
 E --> F[Compare verification evidence]
 F --> G[Document findings and limitations]
```

## Illustrative analysis — synthetic data

| Measurement | Synchronous velocity amplitude (IPS) |
| --- | ---: |
| Baseline | 0.40 |
| Verification | 0.12 |

The hypothetical amplitude reduction is 70%. These invented values demonstrate comparative analysis only; they are not acceptance criteria, measured aircraft results, or instructions to operate or modify a propeller.

## Engineering considerations

Vibration may also originate from aerodynamic asymmetry, blade tracking, drivetrain excitation, structural resonance or sensor artifacts. Balancing does not establish fatigue compliance or airworthiness. Measurement uncertainty, configuration control and repeatability are essential to interpretation.

## Safety and scope

Actual propeller balancing requires qualified personnel, approved aircraft and propeller documentation, authorized correction locations and limits, and appropriate ground-run safety controls. No employer procedures, photographs, proprietary configurations, internal limits or actual test data are reproduced here.

## Related case study

- [eVTOL Distributed Propulsion — Dynamic Balancing & Vibration Analysis](eVTOL_Distributed_Propulsion_Balancing.md)

## Public research data

- [Public propeller performance & order analysis](public-propeller-data/) — selected real UIUC wind-tunnel measurements and independent reproducible calculations.
- [AAM public aircraft configurations](../advanced-air-mobility/) — sourced propulsor counts (not an as-built layout or authorization).
