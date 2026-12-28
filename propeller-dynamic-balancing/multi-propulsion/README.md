# Option 2 — Multi-Propulsion Dynamic Balancing (2–12 Units)

**Mehdi Madandar | Flight Test & Aircraft Systems Engineering**

An independent engineering documentation framework for aircraft with multiple propulsion assemblies, scalable to twelve units. The author's reported professional experience includes propeller dynamic balancing on Pathfinder 1. LTA Research publicly identifies Pathfinder 1 as a hybrid-electric rigid airship with twelve propulsion motors ([official FAQ](https://www.ltaresearch.com/faq); [technology overview](https://www.ltaresearch.com/technology)). The airship is not an eVTOL. The generic identifiers below are not mapped to Pathfinder 1 or any other manufacturer's hardware positions.

## Assembly-level evidence register

Use applicable generic identifiers only, from P01 up to P12. A six-unit configuration, for example, uses six records; a twelve-unit configuration uses twelve. The register is not a physical aircraft layout, motor numbering scheme or test sequence.

| Unit | Baseline evidence | Verification evidence | Review status |
| --- | --- | --- | --- |
| P01 | — | — | Not recorded |
| P02 | — | — | Not recorded |
| P03 | — | — | Not recorded |
| P04 | — | — | Not recorded |
| P05 | — | — | Not recorded |
| P06 | — | — | Not recorded |
| P07 | — | — | Not recorded |
| P08 | — | — | Not recorded |
| P09 | — | — | Not recorded |
| P10 | — | — | Not recorded |
| P11 | — | — | Not recorded |
| P12 | — | — | Not recorded |

[Assembly register (CSV)](assembly-register.csv) provides separate rows and fields for unit identity, configuration, baseline and verification evidence references, and review status. There are no measured values or invented program results.

## Repeated-run and speed-point records

The [generic run-record template](../templates/balancing-run-record.csv) captures one measurement row per assembly, run and speed point rather than assuming that run number equals motor number. The same run ID may refer to a common acquisition event, provided the individual assembly and associated phase reference are identified.

| Evidence group | Contents |
| --- | --- |
| Identity and traceability | Aircraft/assembly configuration reference, unique unit ID, record ID, timestamp |
| Measurement metadata | Sensor and instrumentation references, calibration, phase reference and amplitude convention |
| Synchronous vibration | Speed-point ID, measured RPM, 1/rev velocity (IPS), measured phase (degrees), repeat/quality flag |
| Correction documentation | Authorized work-record reference, cumulative correction configuration, distribution of corrections when applicable |
| Verification and reporting | Baseline comparison under matched conditions, discrepancies, repeatability and engineering review |

Use generic point labels for different speed conditions. An RPM sweep is represented by additional measurement rows, not prescribed here. A polar chart can display measured response vectors at a consistent speed/reference; do not combine phases from different units or references as though they share a common angular origin.

The [correction record](../templates/correction-record.csv) preserves the distinction between an engineering solution proposal, authorized applied changes, and the associated verification evidence. Actual correction values and distributions remain in the controlled work record.

## Distributed propulsion engineering considerations

- **Independent identification:** Associate every record, sensor and phase reference with the correct assembly and configuration.
- **Time correlation:** Preserve common time references where available; document asynchronous acquisition or inconsistent timing.
- **Order attribution:** Nearby speeds may produce overlapping rotational frequencies; identify candidate source orders before attributing a response to one propulsor.
- **Structural interaction:** Vibration transmitted through shared structure may make a local measurement dependent on other propulsors or operating states. A single-unit response change does not establish a system-wide improvement.
- **Repeatability:** Compare matched conditions and document uncertainty, sensor validity and unexplained changes. Do not average unrelated phases or treat aggregate amplitude as an airworthiness criterion.
- **Review:** Retain unit-level results and exceptions; aircraft-level vibration and fatigue assessments require separate applicable engineering evidence.

The [six-unit eVTOL case](../eVTOL_Distributed_Propulsion_Balancing.md) includes synthetic magnitude and phase values as an illustration. It is a separate desktop example, not extrapolated Pathfinder 1 data. Public comparison of other aircraft architectures is available in the [AAM baseline](../../advanced-air-mobility/).

## Scope and confidentiality

The framework adapts general record-keeping concepts from a supplied balancing worksheet: repeated runs, speed-point measurements, amplitude and phase records, correction tracking and polar plots. The anonymized printable worksheet retains the document layout and an illustrative RPM grid; it does not prescribe authorized operating speeds or correction points. Manufacturer-specific correction markings, internal identifiers, correction details and actual program results are not published.

Real testing requires applicable approved documentation, qualified personnel, configuration and safety authorization, and program-specific review. This portfolio is not an executable test card, a maintenance instruction, a basis for flight release, or evidence of certification compliance.

[Back to propeller dynamic balancing](../README.md) | [Option 1 — Single propulsion](../single-propulsion/)
