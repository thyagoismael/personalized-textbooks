# Topic 4 — Shunt Resistance

Shunt resistance R_sh represents every leakage path that lets current bypass the junction's useful work: defect-assisted conduction through the depletion region, edge leakage where the junction meets the cell perimeter, localised shunts from cracks, inclusions or metallisation firing through the junction, and in modules, leakage through encapsulant and backsheets under humidity and voltage. In the model it is a resistor in parallel with the diode, bleeding current V_internal/R_sh. Its signature is the mirror of series resistance: slope of the I–V curve near I_sc, fill-factor loss worst at low irradiance, and in severe cases reduced V_oc as well, because at open circuit the photocurrent must supply the shunt leakage, leaving less to forward-bias the diode.

Magnitudes: a good cell's specific shunt resistance exceeds 1000 Ω·cm²; at V_mp = 0.58 V that leaks under 0.58 mA/cm², about 1.4% of J_mp. Module R_sh for a healthy 72-cell module is typically hundreds to thousands of ohms; at internal voltage near 42 V, R_sh = 400 Ω leaks 0.105 A, under 1% of I_mp. R_sh = 40 Ω leaks 1.05 A, about 8%, and fill factor collapses visibly. The threshold of concern is therefore not subtle: order-of-magnitude R_sh loss is required before STC performance suffers badly, but low-light performance suffers much earlier, because photocurrent shrinks while shunt conductance does not. At 100 W/m², I_L is one tenth, shunt leakage at similar voltage is unchanged, and its fraction grows tenfold. Technologies and products are differentiated by low-light efficiency largely through R_sh and ideality factor.

Localised shunts are worse than their average resistance suggests. A single severe shunt in one cell of a module concentrates dissipation: in reverse bias under shading it can become a hot spot (PV-005), and in normal operation it drags that cell's voltage down, distorting the module curve. Lock-in thermography and electroluminescence locate shunts; dark I–V at low voltage measures R_sh cleanly, since below diode turn-on the slope is 1/R_sh. Production screening rejects cells with low R_sh because one shunted cell compromises a module and may worsen. Edge isolation — laser scribing or etching to sever the junction at the perimeter — exists precisely to remove the edge leakage path that early cells suffered.

Potential-induced degradation (PID) is shunt resistance failure at system scale. Under high string voltage to ground in hot humid conditions, sodium ions drift from glass into cells, creating shunting paths; module R_sh can fall from kilo-ohms to tens of ohms, with power losses of 10–30% in affected modules, often patterned by position in the string. Countermeasures include PID-resistant encapsulants and cells, grounding strategies and voltage limits — system topics for later sprints. The cell-level lesson is that R_sh is not a fixed constant of nature but a health indicator that environment and voltage stress can degrade, and monitoring FF at low irradiance or R_sh from curve slopes catches it early.

R_sh also interacts with measurement. Extracting R_sh from slope near I_sc is corrupted by the diode term if the slope is taken too far from short circuit, and by irradiance drift during field sweeps. Fitted R_sh values are notoriously uncertain when R_sh is large, because the curve barely depends on it — a fit returning 800 Ω versus 2000 Ω may describe the same healthy module. Report R_sh with its extraction method and treat large values as "large enough", reserving precision for the low values that indicate faults. In simulation, an assumed R_sh that is too low will underpredict low-light yield; datasheet-based parameter extraction should be checked against low-irradiance efficiency data where available.

Design targets summarise the topic. Specific R_sh above about 1000 Ω·cm² at cell level, module R_sh in the hundreds of ohms or more, low-light efficiency within a few percent (relative) of STC efficiency down to 200 W/m². Below those marks, investigate edges, defects and PID exposure. Above them, R_sh is not the binding loss and attention belongs to R_s and recombination.

Shunt behaviour also appears in reverse bias and in the dark. A module's dark I-V curve at low forward voltage is dominated by R_sh, and reverse-bias leakage reveals weak cells that forward operation hides. Production screening uses reverse current at a stated voltage to reject cells prone to hot spots. In the field, insulation resistance between circuit and frame is a different quantity from junction R_sh and must not be confused with it: one is safety insulation to earth, the other is internal leakage across the junction. Both are called resistance, both are measured in ohms, and mixing them in reports has caused real diagnostic confusion.

Technology differences in R_sh are instructive. Thin-film modules with monolithic interconnection have different shunt paths, including scribe defects; perovskite devices show hysteresis that makes R_sh extraction sweep-dependent; silicon heterojunctions achieve high R_sh through excellent passivation but can show edge leakage if isolation is poor. Comparing low-light efficiency across technologies without R_sh and ideality data invites wrong conclusions about climate suitability. The parameter is small in the model and large in consequences, particularly where annual energy contains many low-irradiance hours.

Shunt paths also affect safety and imaging. A severely shunted cell dissipates under reverse bias and appears in thermography; a shunted substring distorts string curves and can trigger bypass action under mild shading. Screening thresholds in production balance yield against field risk: rejecting every marginal cell wastes product, accepting weak cells exports hot-spot risk. The threshold is an economic and safety decision informed by the magnitudes in this topic, not a purely electrical one.

> **Misconception:** Shunt resistance is a minor parasitic that can be ignored if STC efficiency looks fine. Its losses grow in relative terms as irradiance falls, localised shunts seed hot spots, and PID can collapse R_sh in service — STC appearance is the weakest test of shunt health.

## Worked examples

1. **Leakage fraction.** Module internal voltage 42 V, R_sh = 250 Ω: leakage = 0.168 A. Against I_mp = 13.4 A, 1.25%. At 150 W/m², I_mp ≈ 2.0 A and V_mp slightly lower, say 39 V: leakage = 0.156 A, now 7.8%.
2. **Specific shunt.** r_sh = 500 Ω·cm², V_mp = 0.58 V: leakage density = 0.58/500 = 1.16 mA/cm², about 2.9% of J_mp = 40 mA/cm².
3. **V_oc effect.** Severe shunt R_sh = 2 Ω on a cell with I_L = 13.6 A: at open circuit, diode plus shunt must absorb I_L. If V_oc fell to 0.50 V, shunt takes 0.25 A, still small; only R_sh near 0.05 Ω (leakage 10 A at 0.5 V) crushes V_oc. Shunt damage appears in FF long before V_oc.

## Exercises

1. Module R_sh = 120 Ω, internal voltage 42 V, I_mp = 13.4 A. Find leakage and percentage. Repeat percentage at 200 W/m² (I_mp ≈ 2.7 A, voltage ≈ 40 V).
2. Cell r_sh = 2000 Ω·cm², V_mp = 0.59 V, J_mp = 40.5 mA/cm². Find leakage density and percentage.
3. Slope near I_sc: current falls 0.15 A as voltage rises 0 to 25 V. Estimate module R_sh.
4. A module's efficiency is 22.5% at 1000 W/m² and 19.8% at 150 W/m² (relative fall 12%). Name two candidate mechanisms and a discriminating measurement.
5. Dark I–V: at 5 V forward (module, below strong diode conduction) current is 20 mA; at 10 V, 41 mA. Estimate R_sh from slope.
6. Why does one severely shunted cell harm a module more than the same total leakage spread evenly? Give two reasons.

## Solutions

1. Leakage = 42/120 = 0.35 A = 2.6% of I_mp. At 200 W/m²: 40/120 = 0.33 A = 12% of 2.7 A. Low-light damage confirmed.
2. Leakage = 0.59/2000 = 0.295 mA/cm² = 0.73% of J_mp. Healthy.
3. R_sh ≈ 25/0.15 = 167 Ω. Lowish; investigate.
4. Low R_sh or high ideality factor (depletion-region recombination). Discriminate with dark I–V slope at low voltage (R_sh) and Suns–V_oc ideality, or EQE/FF versus irradiance shape.
5. Slope = (41 − 20) mA/5 V = 4.2 mA/V. R_sh = 1/0.0042 = 238 Ω.
6. Concentrated dissipation creates hot-spot risk under reverse bias; the shunted cell's voltage collapses, distorting string operating point and possibly triggering bypass-diode conduction, losing a whole substring rather than a leakage fraction.

## Essay prompts

1. Contrast series and shunt resistance: physical origins, curve signatures, irradiance dependence, and the measurements that separate them.
2. R_sh as a health indicator: discuss localised shunts, PID, low-light efficiency and production screening, with magnitude thresholds.
