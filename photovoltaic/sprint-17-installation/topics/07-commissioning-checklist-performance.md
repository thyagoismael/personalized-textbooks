# Topic 7 — Commissioning Checklist and Performance Verification

Commissioning is the controlled transition from installed equipment to operating system: energisation in sequence, configuration of settings, functional and protection tests, and verification that performance matches the design basis for the conditions of the day. It is performed by qualified persons, often with utility requirements for grid connection. This topic explains the checklist logic and the performance arithmetic an informed owner should expect to see recorded.

**Configuration** comes first or alongside energisation: inverter grid settings for the local network (voltage/frequency windows, anti-islanding, export limit where approval requires), battery parameters (capacity, charge limits, depth-of-discharge floor, backup reserve), monitoring and communications, time and date, firmware as required. Wrong grid settings can breach connection approval or cause nuisance tripping; wrong battery settings can overcharge, deep-discharge or reserve nothing for backup. Settings are recorded in the commissioning document, not left as defaults nobody chose. Default settings are a manufacturer's guess for another network; configuration is the installer's professional act.

**Functional tests** verify behaviour: system starts and produces; isolators disconnect what their labels claim; backup changeover operates essential loads when grid is removed in a controlled test by qualified persons; battery charges and discharges within limits; monitoring reports plausible values; protection devices are present, rated and, where testable, operate. Anti-islanding — the inverter ceasing to energise a dead grid — is a certified function verified by type testing and correct settings, and by functional checks the utility specifies. Each test has an expected result recorded before it is performed.

**Performance verification** compares measured output with prediction for measured conditions. At commissioning, irradiance in the plane of array and module temperature are noted; expected DC power ≈ array kWp × (irradiance/1,000) × temperature factor × other derating. Example: 4.4 kWp array, irradiance 820 W/m², cells at 52 °C (factor 1 − 27 × 0.0038 = 0.897), soiling/mismatch/wiring factor 0.95. Expected DC = 4.4 × 0.82 × 0.897 × 0.95 = 3.07 kW. Inverter at 97% gives expected AC ≈ 2.98 kW. Measured AC 2.90 kW agrees within about 3% — commissioning passes. Measured 2.0 kW would demand investigation: shading at that hour, a string not connected, export limit active, or configuration error. Without irradiance measurement, "it produced 2 kW at noon" verifies nothing, because noon irradiance varies from 300 to 1,050 W/m² with weather.

Daily-energy verification follows over the first weeks: measured kWh/day against design basis (PV-015) adjusted for season and weather, performance ratio computed where irradiance data exist. Monitoring platforms graph production; the owner learns the normal shape — smooth bell on clear days, jagged on cloudy days, morning/evening asymmetry revealing orientation — and recognises anomalies: a step down (string failure), a flat top (clipping or export limit), zero production (trip or outage). Commissioning includes teaching the owner this literacy and setting alerts where available.

**Thermal and visual inspection under load** completes commissioning: connectors, terminations and protection devices checked for abnormal heating (thermal camera where available), cables supported, labels fitted, roof penetrations sealed, no debris or damage. A joint dissipating 5 W (Topic 4) is invisible electrically at system level and obvious thermally.

**Sign-off criteria** are stated in advance: all pre-energisation tests recorded and passing, configuration recorded, functional tests passing, performance within an agreed tolerance of prediction for conditions, documentation complete. Defects are listed with rectification responsibility and dates; minor defects may be carried as a punch list, safety defects may not. The system is handed over when criteria are met, not when the crew's next job starts.

Commissioning also verifies the system against its approvals. Export limit, grid settings, metering arrangement and protection functions must match utility approval conditions; battery operating mode and backup reserve must match the design intent; monitoring must report to the owner and, where required, the installer. A system producing beautifully while exporting beyond its approved limit is non-compliant, and a backup system whose reserve setting leaves the battery empty before an outage fails its purpose while passing every electrical test. Functional commissioning therefore tests purposes, not only circuits: offset energy, carry essential loads, respect export limits, alarm correctly, and record data. Each purpose from the design basis becomes a test with an expected result.

Defect management at commissioning separates safety defects, performance defects and cosmetic defects. Safety defects — failed insulation, missing earth bond, wrong protection, unlabelled isolators — prevent handover until rectified and retested. Performance defects — unexplained underproduction, wrong settings, monitoring failure — require rectification plan and dates, with payment milestones reflecting completion. Cosmetic defects are listed and scheduled. The punch list records defect, responsibility, rectification and retest evidence, and is closed item by item. Owners should resist final payment before safety and documentation items close, because leverage evaporates once the crew leaves and the system appears to work.

Monitoring configuration is part of commissioning, not an optional extra. Owner account access, alert thresholds, data retention and installer visibility where agreed are set up and tested before handover, with a demonstration that production, consumption, battery state and alarms display plausibly. A monitoring system configured months later loses the commissioning baseline and the first-season comparison. Owners should leave commissioning able to log in, read daily energy, recognise normal patterns and know which alerts trigger a call. That literacy is a deliverable, recorded in handover instruction.

Commissioning records should be intelligible without the commissioning engineer present. Expected values, measured values, conditions, instruments, settings and verdicts are stated per test, with defects and rectification tracked to closure. That record is the baseline for warranty, maintenance and future modification, and it is reviewed by the owner before final payment. A commissioning process that produces only a switched-on system and an invoice has skipped its evidentiary purpose, however well the system happens to run on the day.

> **Misconception:** "Commissioning is switching it on and seeing power flow." Switching on is one moment in a checklist of configuration, functional tests, protection verification, performance comparison against measured conditions, thermal inspection and recorded sign-off. Power flow alone verifies almost none of it.

## Worked examples

**Example 1 — Performance check.** Array 6.6 kWp, irradiance 940 W/m², cells 58 °C (factor 1 − 33 × 0.0038 = 0.875), other derating 0.95, inverter 0.97. Expected AC = 6.6 × 0.94 × 0.875 × 0.95 × 0.97 = 5.00 kW. Measured 4.92 kW: within 2%, pass. Measured 3.9 kW: 22% low, investigate before sign-off.

**Example 2 — Clipping recognition.** DC/AC ratio 1.32, inverter 5 kW. Clear-day production graph flat-tops at 5.0 kW from 11:30 to 13:30. This is designed clipping (PV-015, Topic 3), estimated under 1% annual loss — distinguished from a fault by the flat top exactly at inverter rating and normal production either side.

**Example 3 — Backup changeover test.** Essential load 600 W running, refrigerator surge included. Controlled grid disconnection by qualified persons: essential panel remains supplied, voltage/frequency stable, battery discharge current = 600/(48 × 0.93) = 13.4 A, state of charge falling at 600 W / 4.8 kWh nominal ≈ 12.5%/hour. All recorded against expectations.

## Exercises

1. Array 3.3 kWp, irradiance 700 W/m², cells 50 °C (coefficient −0.38%/°C), other derating 0.95, inverter 0.96. Expected AC power? Measured 1.55 kW: verdict?
2. Production graph shows a step down of 33% at 10:00 on a clear day, persisting. Likely causes and first checks (owner-level observation, professional repair)?
3. Battery settings: capacity entered 10 kWh, actual bank 4.8 kWh. Consequences for state-of-charge estimation and backup reserve?
4. Export limit set to 0 kW by default; approval allows 5 kW export. Symptom in production data and correction path?
5. Inverter AC output 4.0 kW, DC input measured 4.25 kW. Efficiency? Plausible?
6. Write five commissioning sign-off criteria with evidence for each.

## Solutions

1. Temperature factor = 1 − 25 × 0.0038 = 0.905. Expected AC = 3.3 × 0.70 × 0.905 × 0.95 × 0.96 = 1.91 kW. Measured 1.55 kW is 19% low: investigate (shading, string connection, export limit, irradiance measurement) before sign-off.
2. A string or tracker input lost (one of three strings), protection operated, or new shading. Owner records time and graph, checks monitoring alerts and visible shading from ground, calls installer; does not open enclosures or climb to inspect wiring.
3. State of charge will be misestimated roughly twofold; reserve and discharge limits computed on wrong capacity can deep-discharge the real bank or strand backup energy. Correct configuration and record settings.
4. Production curtails whenever household load is low, flat-topping below expected output on clear days, wasting energy. Qualified installer corrects export setting to approved value and records configuration.
5. Efficiency = 4.0/4.25 = 94.1%. Low for a modern inverter at substantial load (expect about 96–98%); check measurement points, load fraction and configuration, investigate if confirmed.
6. Examples: pre-energisation tests recorded/passing (test sheet); configuration recorded (settings list/screenshots); functional tests passing (checklist with expected/actual); performance within tolerance for measured conditions (irradiance, temperature, expected vs measured); documentation and labelling complete (handover pack received).

## Essay prompts

1. Commissioning as verification against a design basis: configuration, functional tests, performance arithmetic with measured conditions, thermal inspection and sign-off criteria.
2. Teach the owner to read production graphs: clear-day bell, clipping flat-top, string-loss step, export-limit curtailment, earth-fault shutdown. What should trigger a professional call?
