# Topic 5 — Polarity and Continuity Checks

Before energisation, qualified installers verify that conductors go where the design says, with the polarity the design says, and that protective earthing is continuous. These checks are measurements with expected values computed in advance, recorded against the string map, and investigated when they disagree. This topic teaches what is measured, what values are expected, and how discrepancies are interpreted. Performing measurements on PV strings, which are live in daylight, is qualified work with rated instruments.

**String open-circuit voltage (Voc)** is measured per string and compared with prediction: number of modules × module Voc, corrected for cell temperature. Ten modules at Voc 49.5 V, cells at 45 °C (20 °C above rating, coefficient −0.27%/°C): factor = 1 − 20 × 0.0027 = 0.946; expected string Voc = 10 × 49.5 × 0.946 = 468 V. A measurement near 468 V confirms module count, series connection and polarity sign. A measurement near 375 V — about 93 V low, roughly two module voltages at that temperature — indicates a reversed or missing module contribution (Topic 4). A measurement near zero indicates an open circuit or measurement at the wrong terminals. Voltage checks are powerful because they test the whole string topology in one number, provided temperature correction is applied; comparing a hot-afternoon measurement with the 25 °C datasheet value manufactures a false fault of 5–10%.

**String short-circuit current (Isc)**, where the test plan specifies it and instruments and procedures are rated for it, is compared with irradiance: Isc scales approximately linearly with irradiance. Module Isc 13.9 A at 1,000 W/m²; at measured irradiance 750 W/m², expected Isc ≈ 13.9 × 0.75 = 10.4 A, with small temperature correction. A string delivering half the expected current suggests shading, a failed substring path or wrong module count in parallel. Because short-circuiting a string is itself an operation on a live DC source, it is done only by qualified persons with DC-rated switching and instruments, or inferred from inverter operating data at commissioning instead. The concept matters more than the ritual: current checks verify the parallel/series topology and module health that voltage alone cannot.

**Continuity of protective conductors** verifies that module frames, rails, inverter chassis and other exposed metalwork connect to the earth terminal with low resistance. Expected values are fractions of an ohm to a few ohms depending on conductor length: 20 m of 6 mm² copper has resistance 20 × 0.0031 = 0.062 ohm; measured loop values including connections might be 0.1–0.5 ohm. An open circuit or tens of ohms indicates a missed bonding connection, anodised coating not penetrated, or a broken conductor. The test current and instrument are specified by standards; the reasoning is that fault current must flow readily to operate protection and limit touch voltage. Continuity is verified for each bonded part, not assumed from one measurement at the inverter.

**Conductor identification and polarity** are checked at every termination against the design: positive to positive, string numbers matching the map, AC phase/neutral/earth correct at the switchboard. Instrument polarity indication on DC voltage measurement confirms sign, not just magnitude. A string measuring −468 V where +468 V is expected has reversed leads — a trivial correction before connection, equipment damage after.

**Insulation resistance** is treated separately in Topic 6. Together, the pre-energisation suite answers four questions: Is the topology right (Voc/Isc)? Is polarity right (sign)? Is earthing continuous (low resistance)? Is insulation sound (high resistance)? Energisation before these answers are recorded is gambling with equipment and safety.

**Records.** Each string's measured Voc, irradiance and temperature conditions, expected value, continuity results and instrument identification are recorded in the commissioning documentation (Topic 8). Future fault-finding compares against this baseline: a string that measured 468 V at commissioning and 370 V years later has changed in a way that localises the fault. Without baseline records, every future measurement is interpreted from scratch.

Measurement quality determines whether checks mean anything. Instruments must be rated for the voltage and measurement category, leads inspected, batteries sound, calibration current. Irradiance and temperature references must be measured in the plane of array with suitable sensors, not estimated from a weather app. Test leads and contact resistance are accounted for in low-resistance continuity work. A measurement recorded without instrument, conditions or expected value is an anecdote. Professional test sheets therefore carry columns for expected, measured, conditions, instrument and verdict per string, signed by the tester. Owners receiving such sheets can see verification happened; owners receiving only assurance cannot.

Discrepancy handling is procedural: stop, do not energise the affected circuit, investigate by sectional measurement under qualified procedure, rectify, retest the whole affected string, and record both the fault and the correction. Retesting only the repaired point misses collateral damage; energising to see if it works converts a measurement problem into an equipment or safety problem. Patterns matter: one string low by two module voltages is a wiring error; all strings low by 8% on a hot afternoon is temperature correction forgotten; insulation low on one string after rain is water ingress. Interpretation skill is pattern recognition against expected values, which is why expected values are computed before instruments are connected.

Baseline records gain value with age. At year one they confirm commissioning; at year six they localise degradation; at year fifteen they support warranty or replacement decisions. Records should therefore be stored with the handover pack in durable form, with units, conditions and instrument identification, and transferred on sale. A test sheet that cannot be interpreted by a stranger — missing string identification, conditions or expected values — fails its future purpose even if the original tester understood it. Clarity is part of measurement quality.

> **Misconception:** "If the inverter starts and produces power, the wiring must be correct." An inverter can operate with a reversed module dragging a string, a missing earth bond, or insulation damaged to the point of near-failure — producing power while unsafe or degraded. Pre-energisation checks exist because operation is not verification.

## Worked examples

**Example 1 — Expected Voc with temperature.** Twelve modules, Voc 49.8 V, coefficient −0.26%/°C, cell temperature 55 °C. Factor = 1 − 30 × 0.0026 = 0.922. Expected Voc = 12 × 49.8 × 0.922 = 551 V. Measured 548 V: agreement within 0.5%, topology confirmed. Measured 460 V would be about 91 V low, roughly two hot module voltages (2 × 45.9), indicating a reversed/missing contribution.

**Example 2 — Expected Isc.** Module Isc 13.9 A at 1,000 W/m². Irradiance measured 620 W/m² in the plane of array. Expected string Isc ≈ 13.9 × 0.62 = 8.6 A. Two parallel strings combined: about 17.2 A. A combined measurement of 8.7 A suggests one string open-circuit.

**Example 3 — Earth continuity.** Bonding conductor run 25 m of 6 mm² copper: resistance 25 × 0.0031 = 0.078 ohm. Measured frame-to-earth-terminal 0.35 ohm including connections and test leads: plausible. Measured 40 ohm: a connection is poor or coating not penetrated; investigate before energisation.

## Exercises

1. Nine modules, Voc 49.5 V, coefficient −0.27%/°C, cells at 40 °C. Expected string Voc?
2. String expected 468 V, measured 374 V. Module hot Voc about 46.8 V. Interpretation?
3. Irradiance 850 W/m², module Isc 13.9 A. Expected Isc per string? Three parallel strings?
4. Bonding run 30 m of 4 mm² copper at 0.0046 ohm/m. Conductor resistance. Measured total 0.9 ohm: comment.
5. A string measures −512 V where +512 V expected. Meaning and required action before connection?
6. Why record irradiance and temperature with Voc/Isc measurements? What false conclusions arise without them?

## Solutions

1. Factor = 1 − 15 × 0.0027 = 0.9595. Expected = 9 × 49.5 × 0.9595 = 427 V.
2. Shortfall = 94 V ≈ 2 × 46.8 V: consistent with one reversed module (subtracts twice its voltage) or two modules not contributing. Professional investigation; do not connect.
3. Per string: 13.9 × 0.85 = 11.8 A. Three strings: 35.4 A combined, checked against input current limits as well as topology.
4. Conductor = 30 × 0.0046 = 0.138 ohm. Measured 0.9 ohm includes connections/leads but is high enough to investigate connection quality against the applicable standard's criteria before energisation.
5. Polarity reversed at the measurement point: leads or string connections swapped relative to design. Correct and re-verify before connecting to equipment; connecting reversed can damage the inverter/controller.
6. Voc depends on temperature and Isc on irradiance; without conditions, a healthy hot string looks faulty against datasheet values, and a faulty string can hide inside uncorrected comparisons. Baseline records need conditions to be comparable years later.

## Essay prompts

1. Pre-energisation checks as topology verification: Voc, Isc, polarity sign and earth continuity. Show expected-value calculations and fault signatures.
2. "It produces power, so it is correct." Refute with faults that coexist with production, and explain baseline records.
