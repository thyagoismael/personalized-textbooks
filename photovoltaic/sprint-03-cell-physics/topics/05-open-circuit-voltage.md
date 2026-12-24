# Topic 5 — Open-Circuit Voltage

Open-circuit voltage V_oc is the voltage a cell develops when no current is drawn: generation and recombination balance exactly, excess carrier density is maximal, and the splitting between electron and hole quasi-Fermi levels equals qV_oc. Where I_sc reports optics and collection, V_oc reports recombination discipline. A production silicon cell shows V_oc around 0.68–0.70 V; advanced passivated-contact and heterojunction cells reach 0.72–0.75 V; the radiative-limit value for silicon under one sun is about 0.88 V, and the band gap itself, 1.12 eV, caps V_oc below 1.12 V in principle and well below it in practice. The gap between achieved V_oc and E_g/q is sometimes called the voltage deficit, and comparing deficits across technologies — silicon about 0.37–0.44 V, CdTe about 0.55 V, perovskites about 0.35–0.45 V — is fairer than comparing raw voltages.

The diode equation governs V_oc. A solar cell's current density, in the ideal single-diode picture developed fully in PV-004, is J = J_0[exp(qV/(kT)) − 1] − J_L, where J_L is the light-generated current density (≈ J_sc) and J_0 is the saturation current density, a measure of recombination in the dark. Setting J = 0 gives:

$$ V_{oc} = (kT/q) ln(J_L/J_0 + 1) ≈ V_T ln(J_{sc}/J_0) $$

with thermal voltage V_T = kT/q = 25.85 mV at 300 K. Every factor of ten in J_0 costs V_T ln 10 = 59.5 mV of V_oc at room temperature; every factor of two costs 17.9 mV. A cell with J_sc = 40 mA/cm² and J_0 = 10⁻¹² A/cm² has V_oc = 0.02585 × ln(0.040/10⁻¹²) = 0.02585 × ln(4 × 10¹⁰) = 0.02585 × 24.4 = 0.631 V. Reducing J_0 to 10⁻¹³ A/cm² raises V_oc to 0.02585 × 26.7 = 0.690 V. The entire history of cell improvement can be read as J_0 reduction: passivation, selective emitters and passivated contacts each shave factors from J_0, and the logarithm converts them into tens of millivolts, each worth roughly 0.6 efficiency points per 20 mV at typical current and fill factor.

J_0 itself sums contributions from base, emitter, surfaces and contacts; the largest term dominates, so V_oc is set by the worst-recombining region, not the average. This is why a cell with an excellent bulk lifetime but unpassivated rear surface has mediocre voltage, and why contact passivation — insulating most of the rear and contacting through small openings, or using carrier-selective layers — raised production voltages. It also explains why V_oc is a sensitive production monitor: contamination or a passivation failure appears immediately as lost millivolts, before current moves.

Light intensity moves V_oc logarithmically. Halving irradiance halves J_L and reduces V_oc by V_T ln 2 = 17.9 mV; at 200 W/m² (one fifth of a sun) V_oc is lower by V_T ln 5 = 41.6 mV than at 1000 W/m², assuming J_0 and temperature fixed. A module's V_oc measured on a cloudy morning is therefore not comparable to its datasheet value without irradiance and temperature correction — a recurring source of false fault reports in the field. Conversely, concentrating sunlight raises V_oc: at 100 suns, gain is V_T ln 100 = 119 mV, one reason concentrator cells reach high efficiencies, alongside their small area permitting expensive materials.

Temperature moves V_oc strongly in the opposite direction. J_0 grows roughly exponentially with temperature through the intrinsic carrier density, approximately doubling every 8–10 K for silicon, while V_T grows only linearly. Net effect: V_oc falls by about 2.0–2.3 mV per kelvin for a silicon cell, a relative coefficient near −0.30%/K. A cell at 60 °C loses about 35 × 2.2 = 77 mV from its 25 °C value — from 0.690 V to about 0.613 V — which, with the small current gain, nets the familiar power temperature coefficient near −0.36%/K. Cold bright conditions do the reverse: a module at −10 °C cell temperature in full Sun can exceed its rated V_oc by about 8%, a fact that string-voltage design must respect (PV-005), since inverter maximum input voltage is a hard limit and cold mornings are when it is breached.

Ideality factor refines the picture. Real cells show V_oc versus ln(irradiance) slopes corresponding to an ideality factor n between 1 and 2: n near 1 indicates bulk/radiative-style recombination, n approaching 2 indicates defect-assisted recombination in the depletion region or at surfaces. The Suns–V_oc measurement exploits this: varying illumination, recording V_oc and J_sc pairs, constructs a pseudo I–V curve free of series-resistance effects, separating recombination quality from resistive losses (PV-004). For this sprint, the working rules suffice: V_oc is logarithmic in light, linear-ish in temperature with negative slope, set by the worst recombination path through J_0, and worth about 60 mV per decade of J_0.

Voltage also determines how many cells a module needs and how strings are sized. Higher cell V_oc means fewer cells for a target module voltage, or higher string voltage for equal count, reducing current and cable loss at equal power. Heterojunction and back-contact cells at 0.74 V against conventional 0.69 V gain about 7 percent voltage, which propagates into module and string ratings. Conversely, low-voltage technologies need more series cells and suffer more interconnect loss. V_oc is thus both a recombination report card and an architectural parameter, and improvements in passivation pay at cell, module and system levels simultaneously.

Open-circuit voltage measurement carries its own traps. A high-impedance voltmeter reads true V_oc; a low-impedance meter or a partially connected load pulls the operating point down the knee and under-reads. Partial shading of one substring reduces module V_oc by that substring only if its diode conducts, which at open circuit it may not, so V_oc can look healthy on a shaded module whose power is badly reduced. Temperature and irradiance correction are mandatory before comparison with rating. Used with those cautions, V_oc remains the fastest recombination and cell-count check available, in factory, field and laboratory alike.

> **Misconception:** V_oc equals the band gap divided by charge, so silicon cells should give 1.12 V. Recombination through J_0 and the entropy of the radiation field hold real V_oc near 0.68–0.75 V and even the radiative limit near 0.88 V; the deficit is physics, not merely imperfect manufacture.

## Worked examples

1. **V_oc from J_0.** J_sc = 41 mA/cm², J_0 = 5 × 10⁻¹⁴ A/cm², V_T = 25.85 mV. Ratio = 0.041/(5×10⁻¹⁴) = 8.2 × 10¹¹; ln = 27.4; V_oc = 0.02585 × 27.4 = 0.709 V.
2. **Low light.** V_oc = 0.690 V at 1000 W/m². At 250 W/m²: ΔV = −V_T ln 4 = −35.8 mV, so V_oc ≈ 0.654 V at same temperature.
3. **Hot cell.** V_oc(25 °C) = 0.695 V, coefficient −2.2 mV/K, cell at 62 °C: V_oc = 0.695 − 37 × 0.0022 = 0.695 − 0.081 = 0.614 V.

## Exercises

1. J_sc = 40 mA/cm², J_0 = 2 × 10⁻¹³ A/cm², V_T = 25.85 mV. Find V_oc. (ln(2×10¹¹) ≈ 26.0.)
2. J_0 falls by a factor of 5 at fixed J_sc. Find ΔV_oc at 300 K. (ln 5 = 1.61.)
3. V_oc = 0.70 V at 1000 W/m². Estimate V_oc at 100 W/m², same temperature.
4. A 72-cell module has cell V_oc = 0.69 V at 25 °C. Find module V_oc at 25 °C and at −5 °C cell temperature (−2.2 mV/K per cell).
5. Voltage deficit: E_g = 1.55 eV perovskite cell, V_oc = 1.15 V; silicon E_g = 1.12 eV, V_oc = 0.72 V. Compare deficits.
6. At 50 suns concentration, J_sc scales ×50. Find ΔV_oc relative to one sun, temperature fixed.

## Solutions

1. Ratio = 0.040/(2×10⁻¹³) = 2 × 10¹¹; V_oc = 0.02585 × 26.0 = 0.672 V.
2. ΔV = V_T ln 5 = 25.85 × 1.61 = 41.6 mV increase.
3. ΔV = −V_T ln 10 = −59.5 mV; V_oc ≈ 0.641 V.
4. Module V_oc = 72 × 0.69 = 49.7 V. At −5 °C, ΔT = −30 K, per cell +66 mV, module +4.75 V, total ≈ 54.4 V.
5. Perovskite deficit = 1.55 − 1.15 = 0.40 V. Silicon deficit = 1.12 − 0.72 = 0.40 V. Equal deficits despite different voltages.
6. ΔV = V_T ln 50 = 25.85 × 3.91 = 101 mV.

## Essay prompts

1. Derive V_oc from the diode equation and explain, through J_0, why the worst-recombining region sets the voltage and why passivation history is voltage history.
2. A field technician measures module V_oc 8% below datasheet on a warm cloudy morning and condemns the module. Quantify the expected irradiance and temperature corrections and state a correct test procedure.
