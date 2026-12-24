# Topic 8 — Measuring a Curve Safely (Awareness Level)

I–V curve measurement divides into laboratory characterisation, factory flash testing, and field tracing. The physics is one; the safety regimes differ sharply. This topic is awareness-level: it explains what measurements mean and where qualified professionals and formal procedures are mandatory. It is not instruction for work on installed systems. In Brazil, electrical work on photovoltaic installations falls under NR-10 requirements for qualified, authorised personnel with appropriate training, protective equipment and procedures; DC strings in daylight are energised whenever light falls on them and cannot be switched off at the source. Anyone without that qualification should limit hands-on measurement to small isolated cells and mini-modules of the kind used in the practical project, at low voltage, disconnected from any installation.

Laboratory measurement uses a solar simulator: a pulsed or steady light source filtered to AM1.5G spectrum, calibrated with a reference cell, illuminating the device while a source-measure unit sweeps voltage and records current, with the device held at 25 °C. Spectral mismatch correction, area definition and stabilisation state are controlled and reported; certified laboratories achieve power uncertainty near ±1%. Factory flash testers compress this into milliseconds per module on a production line, sorting by power and current bins. The sweep is fast to avoid heating; capacitive current in large-area cells can distort fast sweeps, and tester design compensates by sweep direction and rate choices.

Field curve tracing connects a tracer to a string or module, sweeps from open circuit toward short circuit (or reverse) in a fraction of a second to a few seconds, and records the curve together with plane-of-array irradiance from a reference sensor and module temperature from a backsheet probe. Software translates the curve to STC using the corrections of Topics 5 and 6 and compares endpoints and shape against expected values. Valid field measurement needs stable irradiance above roughly 400–600 W/m² during the sweep, no partial shading unless shading is the object of study, correct sensor placement in the array plane, and temperature measurement representative of the string. A curve traced under drifting cloud is data about clouds, not about the module.

Hazards in field work are specific to photovoltaics. DC arcs sustain more readily than AC because current does not cross zero; disconnecting a connector under load can draw an arc capable of burns and fire. String voltages of 600–1500 V DC are lethal and present whenever modules are illuminated, including during supposed shutdown. Capacitors in inverters retain charge after isolation. Roof work adds fall hazards. These are the reasons installation, commissioning and fault work on real systems belong to qualified professionals under NR-10 and applicable installation standards, with lockout/tagout where applicable, insulated tools, arc-rated protective equipment and documented procedures. Awareness of the hazard list is the deliverable here; competence to work around them is a formal qualification.

Interpretation is where measurement becomes engineering. Translated endpoints within about ±3% of expected values, with normal curve shape, indicate health given field uncertainties. Current loss with normal voltage suggests soiling, shading, degradation of optics or sensor error — clean and remeasure before condemning. Voltage loss in steps of one module or substring suggests bypass-diode conduction, disconnected modules or failed substrings. Fill-factor loss suggests series resistance growth or shunting, separated by irradiance dependence (Topics 3 and 4). Steps in the curve indicate mismatch or shading. Each signature has a confirming test: visual inspection, thermography, electroluminescence, insulation testing by qualified personnel, or module-level measurement after safe isolation by those qualified to perform it.

Records close the loop. A commissioning I–V trace for every string, with irradiance, temperature, instrument identity and translation method, becomes the baseline against which degradation and faults are judged years later. Without a baseline, later measurements argue with datasheets; with one, they argue with the system's own history, which is far more sensitive. Data quality practices from PV-001 Topic 8 apply unchanged: provenance, conditions, uncertainty, and suspicion of single numbers.

Measurement uncertainty budgeting applies to field tracing exactly as to laboratory work. Irradiance sensor calibration and placement, temperature sensor contact, sweep stability, translation model and instrument accuracy combine to several percent in translated power. Acceptance criteria must exceed that uncertainty or they manufacture disputes: a string translated to 97 percent of expected with plus or minus 3 percent uncertainty is consistent with health, while the same number with a claimed plus or minus 0.5 percent uncertainty would trigger investigation. Stating uncertainty with every translated result is what separates measurement from numerology, and contracts should specify method and tolerance together.

Newer diagnostics complement curve tracing rather than replace it. Drone thermography finds hot cells and diodes across megawatts quickly; electroluminescence finds cracks; ultraviolet fluorescence finds encapsulant degradation; inverter string-current monitoring finds missing strings continuously. Each answers a different question, and curve tracing remains the quantitative electrical reference that converts suspicion into measured loss. A mature operations programme layers them: continuous monitoring for detection, imaging for localisation, curve tracing by qualified personnel for quantification, and records that connect all three to the commissioning baseline.

Safety culture is the final measurement topic. The same string that yields a beautiful curve at noon can injure an unqualified person who treats it as ordinary wiring. Qualified professionals, documented procedures, rated instruments and protective equipment are not bureaucracy around the measurement; they are what makes the measurement permissible. Awareness-level knowledge, as in this sprint, exists to recognise that boundary clearly and to interpret results obtained by those qualified to obtain them.

> **Misconception:** A PV string can be made safe by switching off the inverter, so curve tracing is ordinary low-risk measurement. Modules generate whenever illuminated; string DC voltage remains present and lethal, connectors must not be parted under load, and installed-system work requires NR-10-qualified professionals.

## Worked examples

1. **Translation check.** Field trace at 820 W/m², T_cell = 52 °C: I_sc measured 11.2 A, rated 13.9 A. Translated: 11.2/(0.82 × (1 + 0.0004 × 27)) = 11.2/(0.82 × 1.011) = 13.5 A, about 3% below rating — investigate soiling/sensor before fault verdict.
2. **Voltage step.** String of 20 modules, expected V_oc(STC) = 20 × 49.7 = 994 V; translated measurement 945 V. Deficit 49 V ≈ one module: suspect one bypassed/disconnected module or three substrings.
3. **Sweep energy.** Tracer sweeps a 10 kW string in 0.5 s; energy handled is about 5 kJ dissipated in the tracer load — instrument thermal design, not a toy resistor, is required at string scale.

## Exercises

1. Field I_sc = 9.8 A at 700 W/m², T_cell = 48 °C, rated I_sc = 13.9 A. Translate to STC and assess.
2. Translated string V_oc is 16.5 V below expected for 72-cell modules (substring = 24 cells, cell V_oc 0.69 V). Interpret.
3. State three conditions for a valid field trace and the artefact each prevents.
4. Why must connectors not be disconnected under load in a DC string? Answer in two sentences.
5. A curve shows normal V_oc, I_sc 12% low after translation, normal FF. List three candidate causes in order of checking.
6. Who may perform I–V tracing on an installed 1000 V string in Brazil, and under what framework? What may an unqualified person measure instead?

## Solutions

1. Factor: 0.70 × (1 + 0.0004 × 23) = 0.70 × 1.009 = 0.706. I_sc(STC) = 9.8/0.706 = 13.9 A. Exactly rating; healthy.
2. Substring V_oc = 24 × 0.69 = 16.6 V. One bypassed substring (shaded, failed diode path or disconnected substring) explains the deficit.
3. Stable irradiance above ~400–600 W/m² (prevents sweep distortion); reference sensor in array plane, unshaded (prevents irradiance error); representative module temperature (prevents translation error). Also: no unintended shading.
4. DC current has no zero crossing, so parting contacts under load draws a sustained arc. The arc can burn the operator and ignite materials; connectors are not load-break switches.
5. Soiling (clean, remeasure); irradiance sensor misplacement or soiling of sensor; partial shading or optical degradation. Sensor and soiling checks precede module condemnation.
6. Qualified, authorised electrical professionals under NR-10 and applicable standards, with procedures and protective equipment. An unqualified person may measure only small isolated low-voltage cells/mini-modules disconnected from installations, as in the practical project.

## Essay prompts

1. Compare laboratory, factory and field I–V measurement: light source, sweep, calibration, uncertainty and purpose.
2. Curve signatures as diagnosis: map endpoint and shape deviations to causes and confirming tests, including when to suspect the measurement itself.
