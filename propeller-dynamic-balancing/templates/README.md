# Generic balancing evidence templates

These blank, platform-independent records are for engineering documentation only. They do not authorize testing, prescribe correction solutions or supply acceptance limits.

- [Printable dynamic balancing data sheet (PDF)](Dynamic_Balancing_Data_Sheet.pdf): 15 pages with generic blank identification fields, twelve repeated-run records, speed-point observation logs (1,000–2,500 RPM in 100 RPM increments plus a reusable continuation sheet for further 100 RPM increments and an aircraft-specific MAX T/O RPM field, illustrative only) and polar response plots. For documentation and portfolio demonstration only; not a maintenance instruction or operating-speed schedule.
- [Run record](balancing-run-record.csv): one row per recorded observation. Use a unique record ID and record the assembly ID, run ID, speed-point ID, measurement role (baseline, repeat, or verification), and timestamp with timezone. A repeat at the same condition receives a separate record ID. Keep measured RPM, 1/rev vibration velocity in IPS, phase in degrees, the phase reference, and peak/RMS convention together. Use an explicit quality flag for excluded or questionable measurements.
- [Correction record](correction-record.csv): journal references to an authorized correction proposal or completed work record. If appropriate, record the documented cumulative correction mass with its unit separately from the distribution record; distinguish proposed, applied and verified status. This template contains no correction calculations, attachments or assembly-specific locations.

Records may be linked using assembly ID, configuration reference, run ID, correction record ID and evidence references. Treat blanks as missing values, not zero. Do not use the illustrative P01–P12 identifiers to identify physical hardware.

The generic structure draws on common fields in the supplied balancing worksheet; no actual program records, prescribed correction-speed schedule, assembly-specific correction chart or measurements are published.

[Back to overview](../README.md)
