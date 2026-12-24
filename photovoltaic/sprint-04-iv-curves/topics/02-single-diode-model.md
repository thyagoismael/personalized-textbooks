# Topic 2 — The Single-Diode Model

The single-diode model compresses a cell into five parameters: photocurrent I_L, saturation current I_0, ideality factor n, series resistance R_s and shunt resistance R_sh. A current source I_L (proportional to irradiance) sits in parallel with a diode and a shunt resistor; the combination feeds the terminals through R_s. With generator sign convention (delivered current positive), the terminal relation is implicit:

$$ I = I_L − I_0[exp((V + I R_s)/(n V_T)) − 1] − (V + I R_s)/R_{sh} $$

where V_T = kT/q and, for a module of N_s series cells, V_T is replaced by N_s V_T and resistances scale accordingly. The equation is implicit because I appears inside the exponential through the R_s drop; solving for I at given V requires iteration or the Lambert W function. Five parameters, extracted from measured curves or datasheet points, reproduce a module's behaviour across irradiance and temperature well enough for yield simulation — this model, with temperature and irradiance translation rules, is the engine inside professional PV software.

Each parameter has a physical address. I_L is collected photogeneration, essentially I_sc corrected slightly for shunt loss. I_0 is recombination, doubling roughly every 8–10 K, setting V_oc through V_oc ≈ nV_T ln(I_L/I_0). The ideality factor n, between 1 and 2, encodes recombination mechanism: near 1 for bulk and surface recombination in quasi-neutral regions, toward 2 for depletion-region defect recombination. R_s collects emitter, contact, metallisation and interconnect resistance. R_sh collects leakage across the junction and edges. A model fit that returns n = 2.5 or negative R_sh is not a discovery; it is a failed fit or a damaged device, and parameter plausibility bounds are part of competent modelling.

Parameter extraction uses the curve's landmarks. I_sc, V_oc, V_mp, I_mp from a datasheet, plus slopes near the endpoints, constrain the five parameters; iterative fitting matches all points. Degeneracy exists: combinations of n, I_0 and R_s can fit one curve almost equally well while extrapolating differently to other irradiances and temperatures. Fits across multiple conditions, or Suns–V_oc data fixing n and I_0 independently of R_s, break the degeneracy. The two-diode model adds a second diode with n = 2 to capture depletion-region recombination at low voltage, improving low-irradiance accuracy at the cost of two more parameters and worse degeneracy. For energy yield, single-diode accuracy within about 1% is typical when parameters are well extracted; for low-light or shaded operation, two-diode or empirical corrections earn their keep.

Translation rules move parameters with conditions. I_L scales with irradiance and slightly with temperature through the I_sc coefficient. I_0 scales strongly with temperature, approximately as T³ exp(−E_g/(kT)) in the standard form, or via the measured V_oc temperature coefficient. R_s rises slightly with temperature through metal resistivity; R_sh often falls at low irradiance in real devices, an effect the ideal model misses and a known source of low-light overprediction. V_T scales with absolute temperature. A model translated from standard test conditions to 400 W/m² and 55 °C cell temperature should reproduce the measured curve there within a percent or two; systematic deviation identifies which translation rule the device violates.

A worked evaluation shows the mechanics. Take a cell with I_L = 13.6 A, I_0 = 2 × 10⁻¹⁰ A (module-scaled values differ; this is a single large cell with n = 1.1), R_s = 0.004 Ω, R_sh = 20 Ω, V_T = 25.85 mV. At V = 0.58 V, guess I = 13.0 A: internal voltage V + IR_s = 0.58 + 0.052 = 0.632 V. Exponent = 0.632/(1.1 × 0.02585) = 22.2; exp = 4.4 × 10⁹; diode current = 2×10⁻¹⁰ × 4.4×10⁹ = 0.88 A. Shunt current = 0.632/20 = 0.032 A. Then I = 13.6 − 0.88 − 0.03 = 12.69 A, slightly below the guess; iterate with I = 12.7 A: internal voltage 0.631 V, diode current about 0.85 A, I = 12.72 A. Converged: at 0.58 V the cell delivers about 12.7 A, power 7.37 W. The iteration is the model in miniature: most current delivered, a growing diode share near the knee, small shunt loss.

Model literacy includes knowing what the model omits: no spectral effects beyond I_L scaling, no cell-to-cell mismatch within a module, no bypass-diode steps, no capacitance or transient behaviour, no degradation. String and array simulation wraps the module model with series/parallel combination and bypass diodes (PV-005); inverter models add tracking and conversion losses. The single-diode model is thus a component, not a system — but it is the component through which cell physics enters every yield number.

Parameter temperature and irradiance translation is where models earn or lose trust. The standard approach scales I_L with irradiance, adjusts I_0 so that modelled V_oc follows the measured temperature coefficient, scales V_T with absolute temperature, and holds resistances constant or mildly temperature-dependent. Each choice is testable against measured curves at several conditions, and residuals identify the weak rule. A model validated only at standard test conditions is a curve fit; a model validated across 200 to 1000 W/m² and 25 to 65 degrees Celsius is an engineering tool. Procurement of simulation should ask for that validation, because annual yield integrates mostly non-standard conditions.

Numerical solution is routine but not trivial at array scale. Implicit equations for thousands of modules across 8760 hours require efficient iteration, and shaded substrings with bypass diodes introduce piecewise behaviour that naive solvers miss. Professional tools handle this with careful initial guesses and diode-state logic. The user-level lesson is simpler: model output is only as good as parameter extraction and condition translation, and surprising simulation results should be traced to parameters before physics is doubted. Sensitivity analysis — varying R_s, R_sh, coefficients within uncertainty — shows which parameters the answer actually depends on.

Empirical models complement the diode model where parameters are unavailable: regression models predicting power from irradiance and temperature, fitted to measured data, serve operational forecasting. They interpolate well and extrapolate poorly, the reverse of a physical model with sound parameters. Knowing which tool is in hand — physical model, empirical fit, or manufacturer black box — and its validated domain is part of simulation literacy. Yield disputes often reduce to undisclosed model domains rather than arithmetic errors.

> **Misconception:** Five fitted parameters are five measured physical constants. They are effective parameters with degeneracy; different sets can fit one curve and diverge elsewhere, so extraction needs multiple conditions and plausibility bounds.

## Worked examples

1. **V_oc from parameters.** I_L = 13.6 A, I_0 = 2 × 10⁻¹⁰ A, n = 1.1, R_sh large. V_oc ≈ nV_T ln(I_L/I_0) = 1.1 × 0.02585 × ln(6.8 × 10¹⁰) = 0.0284 × 24.9 = 0.708 V.
2. **Shunt loss at MPP.** Internal voltage 0.63 V, R_sh = 5 Ω (poor cell): shunt current = 0.126 A, about 1% of 13 A. At R_sh = 1 Ω: 0.63 A, about 5% — fill factor visibly damaged.
3. **Series drop.** I_mp = 13.2 A, R_s = 0.006 Ω: drop = 0.079 V, power loss I²R_s = 1.05 W against cell P_mp near 7.8 W — 13%, an unacceptable cell; production R_s is nearer 0.001–0.002 Ω per large cell.

## Exercises

1. I_L = 13.9 A, I_0 = 1 × 10⁻⁹ A, n = 1.15, V_T = 25.85 mV. Estimate V_oc ignoring R_sh. (ln(1.39×10¹⁰) ≈ 23.4.)
2. Module: N_s = 72, cell nV_T = 28 mV. State module thermal voltage scale nN_sV_T and the voltage change per decade of diode current.
3. At internal voltage 42 V, module R_sh = 300 Ω. Find shunt current and fraction of I_mp = 13.4 A.
4. Module R_s = 0.25 Ω, I_mp = 13.4 A. Find voltage drop and I²R loss; compare with P_mp = 570 W.
5. A fit returns n = 2.6, R_sh negative. State the correct interpretation and next step.
6. I_L halves at fixed temperature. Using n = 1.1, find ΔV_oc.

## Solutions

1. V_oc ≈ 1.15 × 0.02585 × 23.4 = 0.696 V.
2. nN_sV_T = 72 × 28 mV = 2.02 V. Per decade: ln 10 × 2.02 = 4.64 V.
3. Shunt current = 42/300 = 0.14 A; fraction = 0.14/13.4 = 1.0%.
4. Drop = 13.4 × 0.25 = 3.35 V. Loss = 13.4² × 0.25 = 44.9 W, about 7.9% of 570 W — high; good modules are lower.
5. Non-physical fit: device damage, bad data, or fitting degeneracy. Constrain parameters to plausible ranges, refit across multiple conditions, inspect the measured curve for steps or shading.
6. ΔV_oc = −nV_T ln 2 = −1.1 × 25.85 × 0.693 = −19.7 mV per cell.

## Essay prompts

1. Derive the single-diode equation from the equivalent circuit, assign each parameter a physical origin, and explain extraction degeneracy and its remedies.
2. What does the single-diode model omit? For yield simulation, low-light operation and shaded strings, state which omissions matter and what extensions address them.
