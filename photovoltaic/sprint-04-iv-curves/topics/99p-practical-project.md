# Practical Project — PV-004 I-V Curves and the Cell Model

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Trace the full I–V and P–V curves of a small cell or mini-module with a resistor load sweep, extract V_oc, I_sc, V_mp, I_mp, P_mp and FF, estimate R_s and R_sh from end slopes, and repeat at reduced irradiance to test the scaling laws.

## Physics used

Single-diode model; I_sc proportional to irradiance; V_oc logarithmic in irradiance (about 18 mV per halving per cell); end slopes approximate R_sh (near I_sc) and R_s plus diode resistance (near V_oc); FF = P_mp/(V_oc I_sc).

## Materials

Small silicon cell or mini-module (under about 24 V open circuit, ideally 1–10 W); multimeter (two if available, one for V, one for I); resistor set or power potentiometer spanning roughly V_oc/I_sc down to near short circuit, with power ratings above V×I at each point (for a 5 W module, 5–10 W resistors or brief connections); notebook or spreadsheet; translucent sheet or shade cloth for reduced irradiance; thermometer optional. Estimated cost: R$40–120 if parts must be bought. Time: about 2 hours including analysis.

## Estimated cost and time

R$40–120; about 2 hours.

## Safety limits

Low-voltage only: one small isolated cell or mini-module, open-circuit voltage under about 24 V, disconnected from any installation, battery or mains. No roof work, no string measurement, no connector parting under load on any installed system — that work requires NR-10-qualified professionals. Resistors dissipate the module's full power near the knee: check wattage, connect briefly, keep away from flammable material, stop if hot. Never concentrate sunlight with mirrors or lenses. Do not look directly at the Sun.

## Procedure

1. In steady Sun, orient the module facing the Sun. Measure V_oc and I_sc (brief short through the meter's current range).
2. Choose 10–14 load resistances from about 3×(V_oc/I_sc) down to 0.1×(V_oc/I_sc), denser near the expected knee (V near 0.83 V_oc). For each, connect, record V and I quickly, disconnect. Re-measure V_oc midway to detect irradiance drift.
3. Compute P = V×I for each point; plot I–V and P–V; identify V_mp, I_mp, P_mp and FF.
4. Estimate R_sh from slope between the two lowest-voltage points; estimate slope resistance near V_oc from the two highest-voltage points, noting it overestimates R_s.
5. Repeat the sweep under shade cloth or at a fixed tilt reducing irradiance to roughly half (judge by I_sc ratio). Compare I_sc scaling, V_oc shift against 18 mV per halving per series cell, and FF change; interpret FF change through R_s/R_sh balance.
6. Optional: fit the single-diode model roughly by choosing I_L = I_sc, n = 1.1, I_0 from V_oc, and the slope resistances; compare predicted and measured knee.

## What to observe and record

Module ratings and area, sky conditions, every (R, V, I, P) point for both sweeps, V_oc checks for drift, extracted parameters, slope estimates, and resistor heating observations.

## Expected results

FF about 0.70–0.85; knee ratios near 0.80–0.86 and 0.92–0.97; half irradiance roughly halves I_sc and P_mp while V_oc falls by about 18 mV per series cell; R_sh slope large (curve flat near I_sc) for a healthy module; FF slightly higher at half sun if R_s dominated, lower if R_sh dominated.

## Troubleshooting

Points scatter: irradiance drift — sweep faster, check V_oc between points, discard drifted runs. Knee poorly resolved: add resistance values near V_mp. I_sc unstable: meter range or lead resistance; use short thick leads. Resistor values drift when hot: brief connections, higher wattage. V_oc shift far from prediction: count series cells correctly (mini-modules may have many small cells in series) and confirm temperature did not change between sweeps.

## Harder variation

Sweep at four irradiance levels (full, 3/4, 1/2, 1/4 by I_sc), plot V_oc against ln(I_sc), extract slope per series cell, and compare with nV_T to estimate ideality factor; then construct a pseudo-curve from the (I_sc, V_oc) pairs in the spirit of Suns–V_oc and compare its FF with the measured FF to estimate R_s loss.
