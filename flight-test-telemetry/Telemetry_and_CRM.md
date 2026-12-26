# Flight Test Telemetry & Crew Resource Management (CRM)

An independent educational portfolio overview of telemetry-supported flight testing across fixed-wing aircraft, rotorcraft and lighter-than-air platforms. This is a conceptual illustration, not an approved operating procedure or a record of any particular aircraft program.

## Engineering objectives

Telemetry helps a multidisciplinary team assess aircraft behavior, recognize abnormal trends, evaluate measurement quality and support informed test decisions while maintaining shared situational awareness.

## Conceptual information flow

```mermaid
flowchart LR
 A[Aircraft instrumentation] --> B[Data acquisition]
 B --> C[Telemetry link]
 C --> D[Ground monitoring]
 D --> E[Engineering assessment]
 E --> F[Test coordination]
 F --> G[Flight crew]
 D --> H[Post-test analysis]
```

## Team interfaces

| Function | Illustrative responsibility |
| --- | --- |
| Pilot in command | Aircraft safety and final operational authority |
| Test director | Coordinates test objectives, team readiness and progression |
| Flight test engineer | Assesses test conditions, evidence and test-point completion |
| Discipline engineer | Interprets system-specific measurements and anomalies |
| Instrumentation specialist | Supports measurement integrity and data availability |

## Monitoring and decision support

- Establish measurement objectives and acceptance criteria before testing.
- Consider sensor validity, time alignment, data continuity and uncertainty.
- Compare observed behavior with approved test-specific criteria.
- Communicate anomalies clearly and distinguish confirmed observations from hypotheses.
- Document test-point disposition and unresolved issues.

## Crew resource management

Effective CRM combines shared situational awareness, workload management, cross-checking, clear communication and a culture in which safety concerns can be raised without hesitation. Responsibilities and decision authority should be agreed before testing. Communication loss and abnormal conditions must be addressed using the applicable approved procedures.

## Illustrative test lifecycle

1. Define objectives, evidence needs and responsibilities.
2. Review readiness, configuration and applicable safety constraints.
3. Collect and assess data during authorized test activities.
4. Reconcile observations and measurement quality during debrief.
5. Document results, discrepancies and follow-up actions.

## Portfolio scope

Relevant engineering competencies include flight test coordination, telemetry interpretation, systems integration, data quality assessment, technical communication and safety-oriented teamwork.

This newly written overview contains no employer training slides, actual flight data, facility layouts, program-specific limits or internal procedures. It does not claim authorship of third-party training material, employer endorsement, or approval for operational use. Actual flight testing requires qualified personnel and program-approved documentation.

## AAM research context

The [public telemetry and acoustic references](Public_AAM_Data_References.md) document NASA research and describe evidence quality checks. Wisk's published autonomous-with-human-oversight aircraft concept motivates separate review of aircraft, supervision and communication observations; the generic flight-crew role table above does not describe Wisk's implementation or approved operating model.
