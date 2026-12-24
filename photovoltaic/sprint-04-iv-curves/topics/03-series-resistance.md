# Topic 3 — Series Resistance

Series resistance is every ohmic obstacle between the junction where carriers are separated and the terminals where current is delivered: emitter sheet resistance as current flows laterally to fingers, contact resistance at the metal–semiconductor interface, finger and busbar metal resistance, ribbon and interconnect resistance, junction-box and cable resistance. Its signature is a voltage drop I×R_s that grows with current, tilting the I–V curve near V_oc, rounding the knee, and cutting fill factor and P_mp while leaving V_oc itself untouched (at open circuit no current flows, so no drop) and barely moving I_sc. Power loss is I²R_s, quadratic in current, which is why series resistance is a bright-light problem and why high-current cell formats fight it with half-cut cells, multi-busbar designs and finer metallisation.

Magnitudes orient the discussion. A good large-area cell has R_s of order 1 mΩ; expressed as specific resistance, about 0.2–0.5 Ω·cm². At J_mp = 40 mA/cm², specific resistance 0.4 Ω·cm² drops 0.016 V and dissipates J²r = 0.00064 W/cm² = 0.64 mW/cm², about 2.7% of a 23.5 mW/cm² output. A modern half-cut module's equivalent R_s is typically around 0.05–0.12 Ω; at I_mp = 13.4 A and R_s = 0.09 Ω, drop is 1.2 V and loss about 16 W against 570 W, roughly 3%. Values well above this range indicate degradation or a fitting artefact. Careful accounting matters: part of the slope near V_oc is diode dynamic resistance, not R_s, so naive slope reading overestimates R_s. Proper extraction compares measured FF with pseudo-FF from Suns–V_oc, or fits the full model.

The emitter contribution illustrates design trade-offs. Current generated between fingers flows laterally through the thin emitter layer; sheet resistance of a typical emitter is 80–120 Ω per square. Finger spacing of 1.5 mm keeps lateral drops to millivolts. A heavier emitter (lower sheet resistance) reduces R_s but increases recombination and blue loss (PV-003); selective emitters dope heavily only under fingers. Finger metal itself: silver paste lines about 30 μm wide and 15 μm tall carry current to busbars or wires; multi-busbar designs with 9–16 round wires shorten finger current paths, cut silver use, and tolerate finger interruptions. Back-contact cells move all metallisation to the rear, removing shading and allowing thicker conductors, at patterning cost. Every metallisation advance is R_s, shading and cost negotiated together.

Temperature and irradiance modulate R_s losses. Metal resistivity rises about 0.4%/K for copper and silver, so a hot module's R_s is several percent higher than at 25 °C — a minor term beside the V_oc temperature effect. Irradiance is the major modulator: at 200 W/m² current is one fifth, I²R_s loss one twenty-fifth, and FF recovers toward its pseudo-FF. A module whose efficiency is notably better at low irradiance than at one sun is advertising series resistance; conversely, concentrator cells need radically lower R_s because currents scale with concentration. Field degradation often appears as rising R_s: corroded ribbons, cracked cells forcing current through narrow bridges, failed solder joints. Thermography shows the resulting local heating; I–V tracing quantifies the FF loss.

Measurement of R_s uses several methods. The two-curve method compares I–V curves at two irradiances: the voltage shift between curves at equal current, corrected for the irradiance ratio, yields R_s. Suns–V_oc constructs the resistance-free pseudo-curve; the voltage difference between pseudo-curve and measured curve at I_mp, divided by I_mp, gives R_s directly. Dark I–V measurement forward-biases the module with a power supply and fits the high-current region, where R_s dominates. Each method has artefacts — temperature drift, non-uniformity, capacitive sweep effects — and agreement between methods within 20% is good practice before acting on a value.

At system level, cable resistance joins module R_s. A string cable loop of 40 m of 4 mm² copper has resistance ρL/A = 1.7×10⁻⁸ × 40/(4×10⁻⁶) = 0.17 Ω; at 13 A that drops 2.2 V and dissipates 29 W. Cable sizing (later sprint) balances copper cost against this loss, typically targeting under 1–2% voltage drop. The physics is identical from finger to feeder: I²R, paid in energy, minimised where current is largest.

Series resistance also shapes low-light and concentrator design in opposite directions. At low irradiance R_s loss vanishes quadratically, so modules for cloudy climates are judged more by shunt and ideality behaviour. Under concentration, current density multiplies and R_s must fall proportionally, driving dense metallisation, small cells and active cooling in concentrator receivers. The same parameter thus relaxes in one application and dominates another. Reporting R_s as specific resistance in ohm square centimetres allows comparison across cell sizes; reporting module R_s in ohms allows string loss calculation. Confusing the two normalisations produces errors of the cell-area factor, hundreds-fold, and is a known spreadsheet failure.

Degradation monitoring uses R_s as an early-warning variable. Interconnect corrosion, solder fatigue from thermal cycling and cell cracking all raise R_s before they reduce I_sc or V_oc, so fill-factor trending at known conditions detects them while power loss is still small. Thermography localises the resistive heating that accompanies them. A fleet whose median FF falls steadily year over year is telling a metallisation story, distinct from optical soiling or recombination degradation, and maintenance budgets should respond to the specific mechanism rather than generic cleaning or replacement.

Contact resistance deserves separate attention within the R_s inventory because it can dominate in advanced cells. As bulk and emitter losses fall, the metal-semiconductor interface and transparent-conductor sheet resistance become the binding terms, driving contact resistivity targets below one milliohm square centimetre. Passivated contacts trade a little contact resistance for large recombination gains; the optimum is where marginal millivolt gains balance. Series resistance is thus an active design frontier, not a solved parasitic.

> **Misconception:** Series resistance reduces V_oc. At open circuit current is zero and I×R_s vanishes; R_s attacks fill factor and P_mp, increasingly at high irradiance, while V_oc reports recombination.

## Worked examples

1. **Specific resistance loss.** r_s = 0.35 Ω·cm², J_mp = 40 mA/cm². Drop = 0.040 × 0.35 = 0.014 V. Loss density = J²r = 0.0016 × 0.35 = 0.56 mW/cm².
2. **Module R_s budget.** Allow 1.5% of 570 W = 8.6 W at I_mp = 13.4 A. R_s ≤ 8.6/13.4² = 0.048 Ω, stricter than typical total module R_s, showing that a few percent R_s loss is normal and a 1.5% budget is ambitious. At R_s = 0.09 Ω loss = 16 W (2.8%).
3. **Cable loss.** 30 m loop, 6 mm² copper: R = 1.7×10⁻⁸ × 30/(6×10⁻⁶) = 0.085 Ω. At 13 A: drop 1.1 V, loss 14 W.

## Exercises

1. r_s = 0.5 Ω·cm², J_mp = 41 mA/cm². Find voltage drop and loss density; express loss as % of 23 mW/cm².
2. Module R_s = 0.18 Ω, I_mp = 13.4 A, P_mp = 570 W. Find drop, loss, loss %.
3. At 250 W/m², current scales to one quarter. By what factor does I²R_s loss fall, and what happens to its percentage of output?
4. Copper cable loop 50 m, 4 mm², current 13 A. Find R, drop and loss. (ρ = 1.7 × 10⁻⁸ Ω·m.)
5. Pseudo-FF = 0.845, measured FF = 0.815, V_oc = 49.7 V, I_sc = 13.9 A. Estimate power lost to R_s and R_s from ΔP ≈ I_mp²R_s with I_mp = 13.4 A.
6. Finger spacing doubles at fixed emitter sheet resistance. Qualitatively, what happens to emitter R_s contribution and to shading?

## Solutions

1. Drop = 0.041 × 0.5 = 0.0205 V. Loss = 0.041² × 0.5 = 0.84 mW/cm² = 3.7% of 23 mW/cm².
2. Drop = 2.41 V. Loss = 13.4² × 0.18 = 32.3 W = 5.7% — high; indicates a poor module or overestimated R_s (slope method includes diode resistance).
3. Loss falls by 16×. Output falls by 4×, so loss percentage falls by 4×.
4. R = 1.7×10⁻⁸ × 50/(4×10⁻⁶) = 0.213 Ω. Drop = 2.76 V. Loss = 13² × 0.213 = 36 W.
5. ΔP = (0.845 − 0.815) × 49.7 × 13.9 = 0.030 × 691 = 20.7 W. R_s ≈ 20.7/13.4² = 0.115 Ω.
6. Emitter lateral resistance contribution rises roughly with spacing squared (longer path, more current collected along it), while shading falls. Optimum spacing balances the two.

## Essay prompts

1. Inventory the physical contributors to R_s from emitter to cable, with magnitudes, and explain the metallisation trade-offs among resistance, shading and cost.
2. Compare methods for measuring R_s — slope, two-curve, Suns–V_oc, dark I–V — including artefacts and why naive slope reading overestimates.
