# Topic 8 — Array Voltage Windows and String Sizing

String sizing is the art of keeping array voltage inside equipment windows under all conditions: cold bright mornings, hot still afternoons, low irradiance, and maximum system voltage. Four bounds define the window. (1) Cold V_oc: N × V_oc × (1 + |β|(25 − T_min)) must not exceed the lower of inverter maximum DC voltage and module maximum system voltage. (2) Hot V_mp: N × V_mp × (1 − |γ_V|(T_max_cell − 25)) must stay above inverter minimum MPPT voltage, with allowance for low-irradiance voltage sag. (3) Cold V_mp must stay below inverter maximum MPPT voltage for full-power tracking. (4) Hot V_oc is rarely binding but confirms start-up voltage behaviour. Current bounds complete the design: parallel strings per MPPT limited by maximum operating and short-circuit current ratings (Topic 3).

A complete example: module V_oc = 49.7 V, V_mp = 42.5 V, β = −0.29%/K, V_mp coefficient −0.34%/K; inverter MPPT range 200–1000 V, maximum DC 1100 V; module maximum system voltage 1500 V; site cell temperature extremes −10 °C to 70 °C. Cold V_oc per module = 49.7 × (1 + 0.0029 × 35) = 54.7 V. Bound (1): N ≤ 1100/54.7 = 20.1, so N_max = 20. Hot V_mp per module = 42.5 × (1 − 0.0034 × 45) = 36.0 V. Bound (2): N ≥ 200/36.0 = 5.6, so N_min = 6, before low-light margin; designing at N = 6 leaves string V_mp hot = 216 V, sagging below 200 V at low irradiance and losing tracking — practical N_min is higher. Cold V_mp per module = 42.5 × (1 + 0.0034 × 35) = 47.6 V. Bound (3): N ≤ 1000/47.6 = 21.0, not binding against bound (1). Feasible N is 6–20 by hard bounds, with good design typically 14–20 for high voltage, low cable loss and margin from both ends. Higher string voltage reduces current for given power at array level only when parallel count falls accordingly; cable loss per string is I²R regardless, but total copper and combiner count favour long strings.

Temperature extremes must come from site records, not comfort. Minimum cell temperature for V_oc design is near record low ambient, since cells at dawn before heating sit near ambient when first light raises V_oc almost fully — V_oc reaches near-maximum at low irradiance because of its logarithmic dependence, a trap for the unwary: a cold clear dawn produces near-maximum voltage at a fraction of full current. Maximum cell temperature combines record ambient, full irradiance and mounting ventilation; 70 °C is a common design value in hot climates, higher for roof-integrated. Using average temperatures instead of extremes is the classic string-sizing error, discovered by inverter overvoltage faults on the coldest morning of the year.

Low-irradiance behaviour softens the hot bound further. At 200 W/m², V_mp falls roughly with V_oc's logarithmic shift: per module about 72 × 27 mV × ln 5 ≈ 3.1 V for a 72-cell module, before temperature. A string designed exactly at MPPT minimum under hot full-sun conditions drops out of tracking in hot cloudy conditions, losing energy and possibly cycling the inverter. Design margin of 10–20% above minimum MPPT voltage under hot conditions is customary. Similarly, start-up voltage: inverters need string V_oc above a threshold to begin operation; short strings on cold mornings start late.

Battery and off-grid systems have their own windows: array V_mp must exceed battery charging voltage plus controller drops across temperature, while V_oc must stay below controller maximum input. A nominal 48 V battery charging near 58 V needs array V_mp comfortably above that when hot; two 42.5 V V_mp modules in series give 85 V at STC, about 72 V hot, adequate for an MPPT controller with 150 V maximum input, whose cold V_oc bound is 2 × 54.7 = 109 V, within limit. Later sprints develop controller sizing; the window logic is identical.

Array layout finally allocates strings to MPPT inputs by orientation, tilt, shading exposure and length, respecting current ratings per input and total inverter limits, with DC/AC oversizing chosen for clipping economics. Documentation records string lengths, module datasheet revision, temperature assumptions and bound calculations, so future module replacement or inverter change can re-verify the window. Voltage-window design is invisible when correct and destructive when wrong, which is the definition of engineering that must be calculated rather than intuited.

Voltage windows also constrain future changes. Inverter replacement with a different MPPT range, module replacement with different coefficients, or restringing during repowering can silently violate bounds calculated for the original equipment. Design documentation recording bound calculations and temperature assumptions allows re-verification in minutes. Plants that cannot reconstruct their string-sizing basis must measure and assume worst cases, costing time and sometimes capacity. The window calculation is a durable asset, filed with datasheets and commissioning traces.

Extreme-temperature assumptions deserve periodic review as records update and climates shift. A design minimum based on historical records may be exceeded; margins absorb single events, but repeated overvoltage trips indicate bounds need recalculation. Similarly, hotter summers push hot V_mp toward MPPT minima in short-string designs. Monitoring inverter voltage distributions against design windows is cheap operational intelligence, revealing whether the array still lives inside its intended envelope.

Window calculations should be repeated whenever any input changes: module model, inverter, string length, site temperature record, or mounting that changes cell temperature. Change control in operating plants — documenting substitutions and re-verifying bounds — prevents the slow drift from designed system to accidental system. Voltage windows are where that discipline has its sharpest consequences, because violations announce themselves as equipment damage or lost tracking.

> **Misconception:** String length is chosen so nominal voltage matches the inverter's nominal voltage. It is bounded by cold V_oc above and hot, low-light V_mp below; nominal matching without temperature extremes fails on the coldest dawn or hottest afternoon.

## Worked examples

1. **Full window.** Computed in text: N between 6 and 20 by hard bounds, practical design 14–20.
2. **1500 V utility.** Same module, inverter max 1500 V, MPPT 800–1400 V. Cold bound N ≤ 1500/54.7 = 27. Cold V_mp bound N ≤ 1400/47.6 = 29. Hot bound N ≥ 800/36.0 = 23 (22.2, round up). Feasible 23–27; choose 26–27 for voltage, checking current and layout.
3. **Battery window.** 24 V battery, charging 29 V, MPPT controller max input 100 V, module V_mp = 34.2 V, V_oc = 41.4 V, hot V_mp factor 0.85, cold V_oc factor 1.10. One module: hot V_mp = 29.1 V, marginal. Two in series: hot V_mp = 58.2 V, cold V_oc = 91.1 V, within 100 V. Choose two.

## Exercises

1. Module V_oc = 41.4 V, β = −0.30%/K, T_min = −20 °C, inverter max 1000 V. Find cold V_oc and N_max.
2. Module V_mp = 34.2 V, coefficient −0.35%/K, T_cell_max = 75 °C, MPPT minimum 180 V. Find hot V_mp and N_min; add 15% margin and restate practical N_min.
3. Module V_mp = 42.5 V, coefficient −0.34%/K, T_min = −10 °C, MPPT maximum 950 V. Bound N by cold V_mp.
4. String N = 18, module V_oc = 49.7 V, β = −0.29%/K. String V_oc at −15 °C; check against 1100 V.
5. At 200 W/m², estimate V_mp sag per 72-cell module from logarithmic shift (n = 1.05) and apply to a hot string V_mp of 216 V with 6 modules.
6. Inverter MPPT current limit 30 A operating, 40 A short-circuit. Strings I_mp = 13.4 A, I_sc = 13.9 A. Max strings per MPPT by each rating.

## Solutions

1. Cold V_oc = 41.4 × (1 + 0.0030 × 45) = 47.0 V. N_max = floor(1000/47.0) = 21.
2. Hot V_mp = 34.2 × (1 − 0.0035 × 50) = 28.2 V. N_min = ceil(180/28.2) = 7. With 15% margin target 207 V: ceil(207/28.2) = 8.
3. Cold V_mp = 42.5 × (1 + 0.0034 × 35) = 47.6 V. N ≤ floor(950/47.6) = 19.
4. Per module cold V_oc = 49.7 × (1 + 0.0029 × 40) = 55.5 V. String = 18 × 55.5 = 999 V, within 1100 V.
5. Sag per module ≈ 72 × 1.05 × 25.85 mV × ln 5 = 1.954 × 1.609 = 3.14 V. Six modules sag about 18.9 V: 216 − 19 = 197 V, below a 200 V MPPT minimum — margin needed.
6. Operating: floor(30/13.4) = 2 strings. Short-circuit: floor(40/13.9) = 2 strings. Maximum 2 per MPPT.

## Essay prompts

1. Derive the four voltage bounds for string length, with temperature and irradiance extremes, margins, and failure mode outside each bound.
2. Allocate strings to MPPT inputs for a roof with two orientations and partial shading: state grouping rules, current checks and documentation required.
