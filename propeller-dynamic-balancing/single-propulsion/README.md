# Option 1 — Single-Propulsion Dynamic Balancing

**Mehdi Madandar | Flight Test & Aircraft Systems Engineering**

An independent documentation example for a single engine–propeller or motor–propeller assembly. It reflects the author's reported professional experience with dynamic balancing on single-engine aircraft; it is not a flight or maintenance procedure and contains no aircraft-specific data.

## Reference photograph — actual Hartzell installation

![Van's RV-4 single-engine aircraft equipped with a two-blade Hartzell propeller](hartzell-rv4-reference.jpg)

*Van's RV-4 (D-ERVX), photographed on 31 May 2009. Source identifies the installed propeller as Hartzell; the exact propeller model designation is not established from the photograph. Photograph by Oxfordian Kissuth, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sportflugzeug_RV-4.jpg), released into the public domain. Reference photograph only; not a photograph of the author's testing or a claim of employer endorsement.*

## Engineering focus

- Review the rotating assembly configuration, vibration instrumentation and phase reference.
- Characterize synchronous (1/rev) response at documented measurement conditions.
- Compare repeat runs and baseline/post-correction evidence; distinguish unbalance from other excitation mechanisms.
- Maintain traceability of any authorized correction and the verification record.

## Documentation structure

| Record | Information to retain |
| --- | --- |
| Assembly | Generic ID P01, configuration reference, engine/motor and propeller identifiers where authorized |
| Measurement | Instrument and calibration reference, sensor location/orientation, tachometer/phase reference, amplitude convention (peak or RMS), units |
| Run history | Run ID, date/time, speed-point ID, measured RPM, synchronous velocity amplitude (IPS), phase (deg), measurement quality and notes |
| Correction record | Reference to authorized work record, cumulative correction configuration and distribution record (if applicable) |
| Verification | Matched-condition baseline and verification measurements, repeatability, discrepancy disposition and engineering review |

Use [assembly register](assembly-register.csv) and [generic run-record template](../templates/balancing-run-record.csv), and [correction record](../templates/correction-record.csv). Each run may contain multiple speed points, and each point may have repeated measurements. Speed points are identifiers only: actual allowed conditions and correction methods are determined by the applicable authorized documentation.

## Reading vibration data

For measured rotational speed N (RPM), 1/rev frequency = N/60 Hz. Compare amplitudes only when the sensor, amplitude convention, speed/operating condition, instrumentation and processing are comparable. Phase describes the measured vibration relative to its rotational reference; it is not automatically the angular location of an imbalance or correction mass.

For a nonzero baseline amplitude, a descriptive improvement metric is:

`Reduction (%) = 100 × (baseline IPS − verification IPS) / baseline IPS`

Example: the fictional 0.40 IPS baseline and 0.12 IPS verification in the [section overview](../README.md#illustrative-analysis--synthetic-data) represent a 70% reduction under assumed comparable conditions. These values are not measured aircraft data or acceptance criteria.

The [illustrative polar chart](../synthetic-polar.svg) shows the concept of amplitude and phase. It represents response vectors, not weight positions.

## Engineering review and limitations

A smaller synchronous component at one sensor is not proof of overall structural integrity, fatigue compliance, or airworthiness. Blade tracking, resonance, drivetrain effects and measurement artifacts can also affect vibration. If measurement conditions, phase reference or validity differ, document the limitation instead of treating the difference as a verified result.

Actual balancing must use the applicable current aircraft, engine, propeller and balancing equipment instructions, qualified personnel, documented authorization and ground-run safety controls. No prescribed RPM schedule, mass, fastener, torque, correction location or approval limit is included. For general context, see the [public Hartzell manual example, Dynamic Balance section](https://hartzellprop.com/wp-content/uploads/350-0000-R00-WA.pdf#page=143); do not use that historical example as current instructions for a different installation.

[Back to propeller dynamic balancing](../README.md) | [Option 2 — Multi-propulsion](../multi-propulsion/)
