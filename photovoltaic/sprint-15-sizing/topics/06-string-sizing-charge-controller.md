# Topic 6 — String Sizing and Charge-Controller Limits

Modules are connected in series strings to raise voltage and in parallel to raise current. String length is bounded above by cold-morning open-circuit voltage and below by hot-afternoon operating voltage; parallel count is bounded by current limits. Getting this arithmetic right is a design task done on paper. Physical connection of strings, which can present lethal DC voltage whenever light falls on the modules, is work for qualified professionals (PV-017, PV-018); this topic teaches the sizing logic, not wiring instructions.

A typical modern module might be rated: Pmax 550 Wp, open-circuit voltage Voc = 49.5 V, voltage at maximum power Vmp = 41.5 V, short-circuit current Isc = 13.9 A, current at maximum power Imp = 13.25 A, Voc temperature coefficient −0.27%/°C, Vmp coefficient about −0.34%/°C (power coefficient). Series strings add voltages at the same current: 8 modules give Voc = 396 V, Vmp = 332 V at standard conditions. Parallel strings add currents at the same voltage: two such strings give Imp = 26.5 A, Isc = 27.8 A.

The upper bound is cold Voc. Voltage rises as temperature falls. On a clear cold morning at 5 °C cell temperature (20 °C below rating), Voc rises by 20 × 0.27% = 5.4%: per module 49.5 × 1.054 = 52.2 V. An inverter or controller with 600 V maximum input then allows at most floor(600 / 52.2) = 11 modules in series (11 × 52.2 = 574 V; 12 would give 626 V, over the limit). In colder climates the design temperature is lower and strings shorter; the calculation must use the site's plausible minimum cell temperature, not the annual average. Exceeding maximum input voltage can destroy equipment on the first cold bright morning, possibly before any load is served.

The lower bound is hot Vmp. At 65 °C cell temperature (40 °C above rating), Vmp falls by about 40 × 0.34% = 13.6%: per module 41.5 × 0.864 = 35.9 V. The string's hot Vmp must stay inside the inverter's MPPT tracking window and, for battery charging, high enough to charge the bank. If the MPPT window starts at 90 V, even 3 modules (108 V hot) satisfy it; but a 48 V battery being charged at up to about 58 V through an MPPT controller needs array Vmp comfortably above that — 2 modules hot give 71.7 V, workable but with little headroom for cable drop and low light. Short strings also mean higher current for the same power, hence larger cable losses. Long strings reduce current and cable cost but approach voltage limits; the design balances the two.

Current limits bind parallel strings. Each MPPT input has a maximum operating current and usually a maximum short-circuit current. If an input allows 30 A operating / 40 A Isc, two strings of the example module (Imp 26.5 A, Isc 27.8 A) fit; three strings (39.8 A, 41.7 A) exceed both. The remedy is a second MPPT input, a larger inverter, or re-stringing — not hoping the limit is soft. Note also that Isc rises with irradiance: brief cloud-edge enhancement can push irradiance above 1,000 W/m², which is one reason design currents include safety factors in the applicable standards, applied by the qualified designer.

For battery systems, the charge controller is sized by charge current: approximately array power divided by battery voltage. A 1.65 kWp array charging a 48 V bank delivers at most about 1,650 / 48 = 34 A (less after losses and derating); a 40 A MPPT controller fits, a 30 A unit would clip charging current at midday. At 24 V the same array needs about 69 A — another reason larger systems move to 48 V. Oversizing the array relative to the controller (so the controller clips at noon) can be economic, like inverter undersizing in Topic 3, provided voltage and Isc limits are respected and the manufacturer permits it. Undersizing the array relative to a large controller wastes money, not energy.

Cable sizing interacts with string design through voltage drop. Drop = current × resistance of the round trip. A 26.5 A string pair on a 20 m round trip of 6 mm² copper (resistance about 0.0031 ohm/m per conductor at operating temperature, so 20 m × 0.0031 = 0.062 ohm) drops 26.5 × 0.062 = 1.64 V, about 0.5% of 332 V — acceptable. The same power at low voltage would drop a far larger fraction, which is the quantitative case for high-voltage strings within equipment limits. Final cable and protection sizing follows current standards and is verified by qualified professionals; the designer's arithmetic here is for feasibility and loss budgeting (Topic 2).

Mismatch within strings deserves a final note: series modules share one current, so a shaded or degraded module limits its string (bypass diodes mitigate by sacrificing a substring). Strings paralleled on one MPPT input should have the same module count and similar orientation and shading; mixing a 7-module east string with a 9-module west string on one tracker forces a compromise voltage and wastes energy. Separate trackers exist precisely for separate orientations.

Bifacial modules and high-irradiance events add margin questions to current sizing. Bifacial gain from ground-reflected light can raise operating current by roughly 5–15% depending on albedo and mounting height, and cloud-edge enhancement can briefly push irradiance well above 1,000 W/m2. String current, connector ratings, cable ampacity and controller or inverter input limits must accommodate the design current with the safety factors the applicable standards specify, not merely the datasheet current at standard conditions. Voltage has its own transient behaviour: cold, bright conditions after a cold front combine low cell temperature with high irradiance, producing the highest voltages of the year. Design values therefore use site minimum temperature and stated coefficients, then add margin rather than designing exactly to an equipment limit. A string calculated to 598 V against a 600 V maximum is a design that relies on the weather never being colder than assumed and coefficients never varying between module batches. Professional design keeps a stated margin below every limit and records it.

> **Misconception:** "String length is chosen to match the inverter's nominal voltage, roughly." Nominal matching ignores temperature. The binding constraints are cold Voc against maximum input voltage and hot Vmp against the MPPT window and battery charge voltage. A string that looks perfect at 25 °C can exceed the voltage limit on a cold morning or fall out of tracking on a hot afternoon. Both extremes must be computed with the module's temperature coefficients and the site's temperature range.

## Worked examples

**Example 1 — Maximum string length.** Module Voc 49.8 V, coefficient −0.26%/°C, design minimum cell temperature 0 °C, inverter maximum 1,000 V. Cold factor = 1 + 25 × 0.0026 = 1.065. Cold Voc per module = 53.0 V. Maximum modules = floor(1,000 / 53.0) = 18 (954 V); 19 would give 1,007 V, over the limit.

**Example 2 — Minimum string for battery charging.** Module Vmp 41.5 V, hot factor at 65 °C = 0.864, hot Vmp = 35.9 V. A 48 V LFP bank charges up to about 58 V; allowing controller headroom and cable drop, target array hot Vmp at least about 65 V. Minimum modules = ceil(65 / 35.9) = 2 (71.7 V). Three modules (108 V) give better low-light behaviour and lower current; the choice is then checked against controller maximum voltage using cold Voc.

**Example 3 — Controller current.** Array 3.3 kWp, battery 48 V, controller efficiency 0.97, noon derating 0.87. Maximum charge current ≈ 3,300 × 0.87 × 0.97 / 48 = 58 A. A 60 A controller fits with little margin; if the array is later expanded, current clipping or a second controller must be planned. Nameplate arithmetic without derating (3,300/48 = 69 A) would oversize the controller.

## Exercises

1. Module Voc 45.0 V, coefficient −0.28%/°C, minimum cell temperature 10 °C, controller maximum 450 V. Find maximum series modules.
2. Module Vmp 38.0 V, power coefficient −0.36%/°C, maximum cell temperature 70 °C. Find hot Vmp. An MPPT window is 120–450 V; find minimum series modules to stay in window when hot.
3. Three parallel strings, each Isc 13.5 A, Imp 12.8 A, on one input limited to 32 A operating and 40 A Isc. Is it acceptable? What changes make it acceptable?
4. Array 2.2 kWp charges a 24 V bank; derating 0.88, controller efficiency 0.96. Estimate maximum charge current and choose between 60 A and 80 A controllers.
5. A string runs at 13.25 A, Vmp 332 V. Round-trip cable resistance 0.09 ohm. Find voltage drop, power loss, and loss as a percentage. Repeat the percentage if the same power were carried at 83 V and 53 A through the same resistance.
6. East string 8 modules, west string 8 modules, one MPPT input. At 09:00 east Vmp is 330 V, west (dim) Vmp is 300 V. Explain the compromise and estimate the issue qualitatively; what design change avoids it?

## Solutions

1. Cold factor = 1 + 15 × 0.0028 = 1.042. Cold Voc = 46.9 V. Max modules = floor(450 / 46.9) = 9 (422 V); 10 gives 469 V, over.
2. Hot factor = 1 − 45 × 0.0036 = 0.838. Hot Vmp = 31.8 V. Minimum modules = ceil(120 / 31.8) = 4 (127 V hot).
3. Total Imp = 38.4 A > 32 A; total Isc = 40.5 A > 40 A. Not acceptable. Use two MPPT inputs, a higher-current inverter, or fewer/longer strings within voltage limits.
4. Charge current ≈ 2,200 × 0.88 × 0.96 / 24 = 77 A. The 60 A controller would clip substantially; choose 80 A (or accept stated clipping if economics favour it and limits allow).
5. Drop = 13.25 × 0.09 = 1.19 V; loss = 13.25 × 1.19 = 15.8 W; string power = 332 × 13.25 = 4,399 W; loss 0.36%. At 83 V, 53 A: drop = 4.77 V, loss = 253 W, 5.7% — sixteen times worse, the case for high-voltage strings.
6. One tracker holds one voltage; it settles between 300 and 330 V, so at least one string operates off its maximum-power point, losing energy each morning and afternoon. Separate MPPT inputs (or module-level electronics) let each orientation track independently.

## Essay prompts

1. Derive the feasible string-length window for a stated module, inverter and climate, explaining cold-Voc and hot-Vmp bounds and what failure each bound prevents.
2. High-voltage strings reduce cable loss but raise hazard and equipment stress. Discuss the trade-off quantitatively, including why installation and protection belong to qualified professionals.
