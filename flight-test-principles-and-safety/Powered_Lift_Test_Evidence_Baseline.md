# Powered-Lift Flight Test Evidence Baseline

**Independent portfolio methodology | AAM-EVID-001 | Rev 1.0 | 2026-12-26**

This is a desktop planning and evidence-review example. It uses the [disclosed AAM aircraft configurations](../advanced-air-mobility/README.md) to identify engineering questions, not to prescribe flight maneuvers or aircraft-specific test procedures. It is not a completed compliance matrix, hazard analysis, test plan or authorized flight-test campaign.

## Engineering coverage and traceability

| ID | Verification topic | Candidate evidence (general) | Baseline condition / disposition |
|---|---|---|---|
| E-01 | Configuration & conformity | Aircraft/propulsor build identifiers, software/hardware revisions, authorized conformity references | No actual build data; open |
| E-02 | Thrust-borne, transitional and wing-borne states | Synchronized command/response, flight state, measured control and propulsion variables | Public architectures known; operational criteria not available |
| E-03 | Power and energy | Battery state, current, voltage, temperature, power demand and instrumentation uncertainty | Generic evidence schema only; open |
| E-04 | Vibration, dynamic loads and fatigue | Accelerometers, rotor reference, strain, mode and configuration correlation; frequency and load evidence | Public references + separate synthetic example; open |
| E-05 | Data quality | Clock alignment, valid samples, calibration and engineering units, acquisition uncertainty | Desktop audit method defined; no OEM evidence |
| E-06 | Systems safety / autonomy | Approved requirements, system safety assessment, authorized verification evidence, operator/crew interface review | No internal assurance or autonomy evidence; open |
| E-07 | Readiness & discrepancy management | TRR, THA, approved authorization/limits, ownership and independent disposition | No live readiness or residual risk acceptance claimed |
| E-08 | Noise | Test condition and geometry, calibrated acoustic records, corresponding flight state and repeatability | NASA publications available; no applicable acceptance threshold established |

## Architecture-specific review questions

- Lift-plus-cruise (BETA A250): how would lift versus cruise propulsor evidence and mode/state tags be traced to a common time reference?
- Six tilting propeller positions (Joby): how would the analyst correlate the appropriate rotational reference, tilt state and airframe response without assuming all propulsors have the same RPM?
- Twelve propeller positions (Archer / Wisk): how would the evidence register distinguish forward and lift-only groups, independent configuration and timestamp references? The existing six-position demo covers an abstract subset only.
- Autonomous concept (Wisk): what evidence is necessary to distinguish aircraft behavior from supervision, communication or display behavior? The portfolio makes no assumption about implementation, failure logic or authorization.
- CTOL electric comparator (BETA CX300): which electrical and propulsion evidence categories transfer conceptually, and which VTOL-specific topics do not apply?

## Regulatory reference (U.S.)

The FAA published final model-specific special-class airworthiness criteria under 14 CFR 21.17(b) for [Joby JAS4-1, 2024-03-08](https://www.govinfo.gov/content/pkg/FR-2024-03-08/html/2024-04690.htm) and [Archer M001, 2024-05-24](https://www.govinfo.gov/content/pkg/FR-2024-05-24/html/2024-11192.htm). For example, Joby's JS4.2160 addresses vibration/buffeting and high-speed characteristics; JS4.2215 includes flight load conditions and structural vibration considerations. These examples illustrate why structural response, configuration-dependent propulsion effects and evidence traceability matter. They do not establish applicability to BETA, Wisk, or another model.

The project-specific certification basis, applicable revision, approved methods and acceptance criteria must be established by authorized parties. An airworthiness-criteria publication, special airworthiness certificate, market survey authorization and type certificate are different things. The [FAA risk-management reference study](FAA-4040.26C-risk-management.md) remains a separate study of risk-management principles.

## Review controls

For each evidence item record source, configuration, requirement reference and revision, measurement validity, method, uncertainty, limitations and reviewer. The author cannot close an aircraft-specific requirement from a public brochure, a third-party result, or synthetic values. Record gaps explicitly rather than imputing limits. Review stored/thermal energy, propulsion/structure coupling, sensor availability and human/automation interfaces under applicable approved safety processes. No test execution or flight release is implied.

**Execution / compliance status:** NOT EVALUATED. Publicly reported third-party campaigns are not tests performed by this portfolio author.
