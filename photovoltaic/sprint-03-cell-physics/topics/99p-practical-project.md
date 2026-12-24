# Practical Project — PV-003 The Photovoltaic Cell

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Characterise a small solar cell or mini-module: measure V_oc and I_sc under varying light and shading, test the logarithmic voltage law and linear current law, and estimate efficiency and fill factor from a simple load sweep.

## Physics used

I_sc proportional to irradiance; V_oc = V_T ln(J_sc/J_0) so each halving of light costs about 18 mV per cell at room temperature; P_mp = FF × V_oc × I_sc; efficiency = P_mp/(G × A).

## Materials

Small silicon cell or mini-module (about 1–10 W, a few volts to about 12 V open circuit); multimeter; set of resistors or a potentiometer able to dissipate the cell's power (check wattage; a 5 W cell needs resistors rated several watts or brief measurements); ruler; opaque card for partial shading; notebook. Estimated cost: R$30–90 for a mini-module and resistors if not already owned. Time: 1–2 hours in steady Sun.

## Estimated cost and time

R$30–90; 1–2 hours.

## Safety limits

Low-voltage only: a single small cell or mini-module, open-circuit voltage under about 24 V, no connection to mains, batteries or household wiring, no roof work. Short-circuit current of a small module is harmless to the module but can heat thin wires and small resistors: use resistors with adequate power rating, connect briefly, and stop if anything becomes hot to the touch. Never look directly at the Sun; do not use mirrors or lenses to concentrate sunlight on the cell. Work at ground level.

## Procedure

1. Measure the active cell area (length × width of the cell region, excluding frame). Record module ratings if printed.
2. In steady Sun, orient the cell facing the Sun as squarely as shadows allow. Measure V_oc, then I_sc by connecting the multimeter in current mode directly across the cell briefly.
3. Load sweep: connect resistors of decreasing value (for a cell near 0.6 V and 1 A, try roughly 10, 5, 2, 1, 0.7, 0.5, 0.3 Ω equivalents, respecting resistor power ratings; for a 12 V mini-module scale resistances up by about (12/0.6)² in power terms — choose values spanning V_oc/I_sc). At each resistor record V and I, compute P = V × I, and find P_mp, V_mp, I_mp.
4. Compute FF = P_mp/(V_oc I_sc). Estimate irradiance from I_sc relative to rating if known, or state efficiency only if irradiance is independently estimated; otherwise report FF and the V_mp/V_oc and I_mp/I_sc ratios.
5. Shade exactly half the cell area with the card (uniformly, e.g. cover half the width) and remeasure V_oc and I_sc. Then shade three quarters. Compare current scaling (expect near-proportional for a single cell) and voltage drops (expect about 18 mV per halving per cell; multiply by series cell count for a mini-module).
6. Repeat V_oc/I_sc with the cell tilted 30° and 60° from facing the Sun; compare I_sc with cos 30° = 0.87 and cos 60° = 0.50.

## What to observe and record

Area, ratings, V_oc, I_sc, the full load-sweep table with computed powers, FF, shading fractions with corresponding V_oc/I_sc, tilt angles with I_sc, sky conditions and any heating of resistors.

## Expected results

FF roughly 0.70–0.85 for a decent small cell (lower for cheap mini-modules); V_mp/V_oc about 0.78–0.85; I_mp/I_sc about 0.90–0.96. Halving illuminated area roughly halves I_sc and drops V_oc by about 18 mV per series cell. Tilt response follows cosine within measurement error until large angles, where reflection losses add.

## Troubleshooting

P_mp point missed: use finer resistance steps near the knee. Readings drifting: clouds or cell heating; work faster and re-measure V_oc between points. I_sc reading low: meter burden voltage or thin leads; use short thick leads and the highest current range. Resistor too hot: stop, use higher wattage or briefer connections. Shading results not proportional: the card may shade one series cell of a mini-module entirely — that is mismatch, recorded as such and revisited in PV-005.

## Harder variation

Measure V_oc at several shading fractions (1, 1/2, 1/4, 1/8 of area), plot V_oc against ln(I_sc), and extract the slope; compare with V_T = 25.85 mV per cell times series cell count, and discuss ideality factor if the slope is steeper.
