# Topic 6 — Fill Factor and Maximum Power

A cell delivers no power at short circuit (voltage zero) and none at open circuit (current zero). Between those extremes the I–V curve bends through a knee, and the maximum-power point (V_mp, I_mp) is where the product V × I is largest. **Fill factor** FF measures how square that knee is:

$$ FF = (V_{mp} I_{mp})/(V_{oc} I_{sc}) $$

Geometrically it is the ratio of the largest rectangle fitting under the I–V curve to the rectangle defined by V_oc and I_sc. Production silicon cells show FF of 0.80–0.85; record cells approach 0.86–0.87; a degraded or poorly contacted cell may fall to 0.70 or below. Efficiency factorises through these quantities: η = V_oc × J_sc × FF / P_in, with P_in = 100 mW/cm² at standard test conditions. A cell with V_oc = 0.70 V, J_sc = 41 mA/cm², FF = 0.83 gives η = 0.70 × 41 × 0.83/100 = 23.8%. The factorisation is the standard diagnostic: current losses, voltage losses and fill-factor losses have different causes and different cures, and reporting efficiency alone conceals which one moved.

Even an ideal diode has FF below 1, because the exponential I–V curve rounds the knee. The ideal fill factor FF_0 depends only on normalised voltage v_oc = V_oc/(nV_T): approximately FF_0 = (v_oc − ln(v_oc + 0.72))/(v_oc + 1). For V_oc = 0.70 V, n = 1, V_T = 25.85 mV, v_oc = 27.1, and FF_0 = (27.1 − ln 27.8)/28.1 = (27.1 − 3.33)/28.1 = 0.846. A cell measuring FF = 0.82 against this ceiling has lost about 0.026 to resistance and non-ideal recombination; a cell at 0.78 has a serious resistive or shunt problem. Higher V_oc raises the FF ceiling, which is one more dividend of passivation: voltage gains pay twice, once directly and once through fill factor.

The two resistive enemies are series resistance R_s and shunt resistance R_sh, modelled fully in PV-004. Series resistance — emitter sheet resistance, contact resistance, finger and busbar resistance, ribbon and interconnect resistance — drops voltage proportional to current, tilting the I–V curve near V_oc and rounding the knee from the top. Shunt resistance — leakage paths across the junction from defects, edge damage or localised shunts — bleeds current proportional to voltage, tilting the curve near I_sc. Their fingerprints differ: R_s losses grow with irradiance (current squared), so FF degrades in bright conditions; R_sh losses are relatively worse at low irradiance, so FF and efficiency fall in dim conditions. A cell whose efficiency peaks at 0.2 suns and sags at 1 sun has series resistance; one whose efficiency collapses at low light has shunting or high ideality factor.

Maximum-power-point tracking exists because the knee moves. V_mp for a silicon cell is roughly 0.80–0.85 of V_oc, and I_mp roughly 0.93–0.96 of I_sc, with both shifting with irradiance and temperature. Operating at fixed voltage instead of tracking would surrender several percent as conditions change; the tracker in an inverter or charge controller continually seeks the knee (later sprints). The cell-level lesson is that nameplate power P_mp = V_mp × I_mp is a point on a curve, not a property like mass: quote the irradiance and temperature with it, or the number is incomplete.

Fill factor also exposes non-uniformity. A cell with a localised shunt, a cracked region, or uneven illumination shows a kinked I–V curve and depressed FF even if V_oc and I_sc look near normal. In modules, cell-to-cell mismatch similarly erodes FF before it erodes the endpoints. Production binning sorts cells by efficiency and current so that series strings are matched; a single low-current cell in a string limits string current and distorts the module curve (PV-005). Electroluminescence imaging — forward-biasing the cell in the dark and photographing its faint infrared emission — maps exactly these defects, since bright regions are well-connected and high-lifetime, dark regions cracked, shunted or poorly contacted.

Temperature and irradiance move FF in predictable directions. Heating lowers V_oc, which lowers v_oc and the ideal FF, and raises metal resistivity, relative FF temperature coefficients are around −0.1%/K for silicon modules, folded into the overall power coefficient near −0.36%/K. At low irradiance FF first rises slightly as series-resistance loss vanishes, then falls when shunt and ideality effects dominate below about 100–200 W/m². Low-light efficiency behaviour is therefore a genuine differentiator between technologies and a stated datasheet item in better module documentation, relevant where cloudy conditions carry much of the annual energy.

Fill factor is also the parameter most sensitive to measurement technique. Fast flash sweeps can inflate or deflate apparent FF through capacitive currents, especially in high-efficiency cells with large capacitance; sweep direction matters, and standards specify stabilisation and sweep conditions for certified measurement. Contact resistance in the test fixture adds false series resistance. A reported FF above about 0.87 for silicon should prompt questions about measurement before celebration, just as an unexpectedly low FF should prompt contact checks before process blame. The ideal-diode ceiling gives the plausibility bound; measurement discipline decides whether a value near it is believed.

Maximum-power tracking quality is judged against the fill-factor curve: a tracker holding voltage within one percent of V_mp captures nearly all available power, while hunting or oscillation around the knee surrenders a fraction that matters at scale. Inverter datasheets specify tracking efficiency, typically above 99 percent under steady conditions and lower under fast transients. The cell provides the knee; power electronics must find and hold it as irradiance and temperature move it minute by minute. Fill factor thus connects cell physics to converter control, a junction later sprints develop in full.

> **Misconception:** Fill factor is a manufacturing fudge factor. It has an ideal-diode ceiling set by V_oc, and the shortfall from that ceiling quantitatively separates series-resistance, shunt and recombination losses by their irradiance dependence.

## Worked examples

1. **Efficiency from parameters.** V_oc = 0.685 V, J_sc = 40.8 mA/cm², FF = 0.815: η = 0.685 × 40.8 × 0.815/100 = 22.8%.
2. **Maximum-power point.** I_sc = 13.6 A, V_oc (cell) = 0.69 V, FF = 0.83. P_mp = 0.83 × 0.69 × 13.6 = 7.79 W per cell. If V_mp = 0.58 V, I_mp = 7.79/0.58 = 13.4 A.
3. **Ideal FF ceiling.** V_oc = 0.64 V, n = 1: v_oc = 0.64/0.02585 = 24.8. FF_0 = (24.8 − ln 25.5)/25.8 = (24.8 − 3.24)/25.8 = 0.836.

## Exercises

1. V_oc = 0.71 V, J_sc = 41.5 mA/cm², FF = 0.84. Find efficiency.
2. A cell: V_oc = 0.68 V, I_sc = 13.2 A, V_mp = 0.57 V, I_mp = 12.6 A. Find FF and P_mp.
3. FF measured 0.79 with V_oc = 0.70 V (FF_0 = 0.846 from the text). State the shortfall and two candidate causes with a test to separate them.
4. Efficiency 23.0% at V_oc = 0.70 V, FF = 0.83. Solve for J_sc.
5. Module: V_oc = 49.7 V, I_sc = 13.9 A, P_mp = 570 W. Find FF. If V_mp = 42.5 V, find I_mp.
6. At 200 W/m² a cell's FF falls from 0.83 to 0.76 while at 1000 W/m² it is normal. Which resistance is implicated, and why?

## Solutions

1. η = 0.71 × 41.5 × 0.84/100 = 24.7%.
2. FF = (0.57 × 12.6)/(0.68 × 13.2) = 7.18/8.98 = 0.80. P_mp = 7.18 W.
3. Shortfall = 0.846 − 0.79 = 0.056, large. Candidates: high series resistance or low shunt resistance (or high ideality). Test FF versus irradiance: worsening at high irradiance implicates R_s; worsening at low irradiance implicates R_sh. Suns–V_oc pseudo-FF separates recombination from resistance.
4. J_sc = η × 100/(V_oc × FF) = 23.0/(0.70 × 0.83) = 39.6 mA/cm².
5. FF = 570/(49.7 × 13.9) = 570/691 = 0.825. I_mp = 570/42.5 = 13.4 A.
6. Shunt resistance (or ideality): shunt leakage is a fixed conductance, so at low photocurrent it diverts a larger fraction; series loss scales with I² and would hurt at high irradiance instead.

## Essay prompts

1. Explain fill factor geometrically and through the ideal-diode ceiling, then assign series resistance, shunt resistance and ideality factor their signatures in FF versus irradiance.
2. Efficiency factorises into V_oc, J_sc and FF. Show how this factorisation turns one number into a diagnostic system, with an example of two cells at equal efficiency needing opposite process fixes.
