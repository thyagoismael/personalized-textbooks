# Evaluation — PV-004 I-V Curves and the Cell Model

Sprint UUID: 36352d6b-928a-488f-9310-83a296ee7df9

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the sprint UUID exactly. There are no solutions in this document. Allow roughly ninety minutes, without notes first.

## Calculation questions

1. Module: V_oc = 49.7 V, I_sc = 13.9 A, V_mp = 42.5 V, I_mp = 13.4 A. Find P_mp, FF and the two knee ratios.
2. Slope near I_sc: current falls from 13.9 A at 0 V to 13.55 A at 28 V. Estimate R_sh and judge it for a module.
3. Cell model: I_L = 13.6 A, I_0 = 2 × 10⁻¹⁰ A, n = 1.1, V_T = 25.85 mV, R_sh very large. Estimate V_oc. (ln(6.8 × 10¹⁰) ≈ 24.9.)
4. Module R_s = 0.09 Ω, I_mp = 13.4 A, P_mp = 570 W. Find voltage drop, I²R loss and loss percentage. Repeat loss at 250 W/m² assuming current scales proportionally.
5. Module R_sh = 150 Ω, internal voltage 42 V, I_mp = 13.4 A. Find leakage current and percentage at full sun, and percentage at 200 W/m² (I_mp ≈ 2.7 A, internal voltage ≈ 40 V).
6. A 72-cell module (n = 1.05) has V_oc = 49.7 V and I_sc = 13.9 A at STC. Estimate both at 400 W/m², same temperature.
7. γ = −0.37%/K, β = −0.29%/K. Module P_mp = 570 W, V_oc = 49.7 V at 25 °C. Find both at T_cell = 68 °C, 1000 W/m².
8. NMOT = 44 °C, T_amb = 33 °C, G = 900 W/m². Estimate T_cell, then power factor for γ = −0.36%/K.
9. Datasheet: dimensions 2.28 m × 1.13 m, P_mp = 575 W, V_mp = 42.8 V, I_mp = 13.43 A, V_oc = 50.1 V, I_sc = 14.05 A. Verify P_mp, efficiency and FF.
10. Cold design: module V_oc = 49.7 V, β = −0.29%/K, minimum cell temperature −12 °C, maximum system voltage 1500 V. Find cold V_oc and maximum modules per string.
11. Field trace: I_sc = 10.6 A at 780 W/m², T_cell = 55 °C, α = +0.04%/K, rated I_sc = 13.9 A. Translate to STC and assess.
12. Pseudo-FF = 0.850, measured FF = 0.820, V_oc = 49.7 V, I_sc = 13.9 A, I_mp = 13.4 A. Estimate power lost to series resistance and R_s.

## Essay questions

1. Read an I–V curve as a diagnostic instrument: endpoints, knee ratios, end slopes and steps, each mapped to mechanism and confirming test.
2. The single-diode model: derive it, assign parameters physical origins, and discuss extraction degeneracy, translation rules and omissions.
3. Series versus shunt resistance: origins, signatures, irradiance and temperature dependence, measurement methods and magnitude thresholds.
4. From datasheet to field: STC and NMOT ratings, tolerances, translation of field traces, uncertainty, and the safety/qualification boundary for work on installed strings (NR-10 awareness).

## Self-report

1. Which topic was hardest, and what specifically remains unclear?
2. Rate confidence from 0 to 10 for each area: I–V/P–V curves; single-diode model; series resistance; shunt resistance; irradiance dependence; temperature coefficients; datasheet parameters; measuring safely.
3. What should be revisited before the next sprint, and by what test would improvement be recognised?
