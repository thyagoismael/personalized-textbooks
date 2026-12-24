# Practical Project — PV-008 Charge Controllers and MPPT

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Compare direct/PWM-style operation with MPPT operation on a small low-voltage system, or simulate the comparison in a spreadsheet if hardware is unavailable, measuring harvested power at several battery voltages and irradiance levels.

## Physics used

Module power P = V × I with a maximum at V_{mp}; PWM/direct operation clamps the module near battery voltage; MPPT conversion trades voltage for current at roughly constant power, I_{out} ≈ η V_{in} I_{in}/V_{out}.

## Materials

Hardware version: one small module (50–160 W, nominal 12 V class), one small MPPT controller rated for the module, one 12 V battery (7–20 Ah) with 10 A fuse, multimeter (two if available), resistive DC load or lamps, insulated leads, notebook. Simulation version: spreadsheet only, using a module current–voltage table constructed from datasheet V_{oc}, I_{sc}, V_{mp}, I_{mp}.

## Estimated cost and time

Hardware about R$ 400–900 if module, controller, and battery must be bought; near zero marginal cost if already available. Simulation version free. Time: 2–3 hours including repeated measurements, or 1–2 hours for the spreadsheet.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY: single small module and 12 V battery, fused at the battery terminal, no mains, no inverter, no household wiring. Never short the module leads or battery; cover the module or work in shade while wiring. Observe controller connection order (battery first, then module, unless the manual states otherwise). Stop if anything heats, smells, or swells. Recharge the battery after the session. Larger arrays and installation work belong with qualified professionals under NR-10.

## Procedure

1. Record module datasheet values and battery rested voltage. Note sky conditions and time for every measurement set.
2. MPPT run: connect battery (fused), then module, per manual. Record array voltage and current, battery voltage and charging current, every 5 minutes for 30 minutes. Compute input power, output power, and conversion efficiency.
3. PWM/direct comparison: only if the controller has a PWM mode, or by calculation from the module curve at battery voltage. Do not improvise an unfused direct connection. Record or compute delivered power at the same battery voltage and similar irradiance, alternating quickly with MPPT runs to reduce irradiance drift.
4. Repeat at a different battery state of charge (after running a DC load for a while, staying above 12.0 V under load) to see mismatch change with battery voltage.
5. Simulation alternative: build the module curve from datasheet points, compute direct-connection power at battery voltages 12.0–14.4 V, MPPT power at 97 percent efficiency, and tabulate gain against battery voltage and against a cold-day V_{mp} raised 10 percent.

## What to observe and record

Array and battery voltage/current pairs, computed powers and efficiency, battery voltage, time, cloud conditions, controller stage indication, any tracking sweeps or oscillation, heating of controller or cables.

## Expected results

MPPT array voltage sits near V_{mp} (roughly 17–19 V for a nominal 12 V module in sun), charging current exceeds array current, and conversion efficiency measures about 93–98 percent at moderate power. Direct/PWM power is lower by roughly 10–30 percent, with the gap widening at low battery voltage and in cold bright conditions.

## Troubleshooting

No charging: check connection order, fuse, polarity, and whether battery voltage exceeds module voltage in weak light. Implausible efficiency above 100 percent: measurements not simultaneous under changing cloud; repeat faster or average longer. Controller hot: check mounting clearance and that ratings are not exceeded; stop if too hot to touch.

## Harder variation

Partially shade a strip of the module with cardboard and observe tracker behaviour and power steps as shading increases, then remove shading and time recovery. Keep total shading brief and monitor module heating; never shade in a way that creates a hot spot for more than a few minutes.
