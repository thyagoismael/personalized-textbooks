# Evaluation — PV-003 The Photovoltaic Cell

Sprint UUID: fb32bfc6-5a90-44ab-90bb-a9240250d09a

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the sprint UUID exactly. There are no solutions in this document. Allow roughly ninety minutes, without notes first; state constants used (hc ≈ 1240 eV·nm, V_T = 25.85 mV at 300 K unless otherwise stated).

## Calculation questions

1. A semiconductor has E_g = 1.42 eV. Find its absorption cutoff wavelength. A 500 nm photon is absorbed in it; find the photon energy and minimum thermalisation fraction.
2. At some wavelength α = 2000 cm⁻¹. Find the absorption depth, and the fraction absorbed in a 3 μm film. (exp(−0.6) ≈ 0.55.)
3. EQE = 0.92 at 750 nm with reflectance 0.05. Find IQE and spectral responsivity in A/W.
4. Minority holes have D = 12 cm²/s and lifetime 30 μs. Find diffusion length, and compare it with a 170 μm wafer thickness.
5. A cell has J_sc = 41.2 mA/cm² and area 331 cm². Find I_sc, and estimate I_sc at 700 W/m² and 50 °C cell temperature (I_sc coefficient +0.04%/K, reference 25 °C, 1000 W/m²).
6. J_sc = 40 mA/cm² and J_0 = 4 × 10⁻¹³ A/cm². Find V_oc at 300 K. (ln(10¹¹) ≈ 25.3.)
7. A cell has V_oc = 0.700 V at 1000 W/m² and 25 °C. Estimate V_oc at 200 W/m² and 55 °C cell temperature (voltage coefficient −2.2 mV/K).
8. V_oc = 0.695 V, J_sc = 41.0 mA/cm², FF = 0.825. Find efficiency at 100 mW/cm², and P_mp for a 331 cm² cell.
9. Estimate the ideal fill-factor ceiling for V_oc = 0.72 V, ideality factor 1, using FF_0 = (v_oc − ln(v_oc + 0.72))/(v_oc + 1) with v_oc = V_oc/V_T. (ln 28.6 ≈ 3.35.)
10. A cell's electroluminescence external quantum efficiency is 1%. How far below its radiative V_oc limit does it sit? What emission efficiency would halve that penalty?
11. Module A: 23.2% efficiency, power coefficient −0.38%/K. Module B: 22.4%, −0.26%/K. Compare effective efficiency at 65 °C cell temperature.
12. Per 100 units of incident AM1.5G power on silicon, about 19 units are sub-band-gap and 33 units thermalisation. A module delivers 22.5 units. What fraction of the post-spectral-loss remainder does it convert, and name two mechanisms accounting for the rest.

## Essay questions

1. From photon to terminal: trace absorption, generation, diffusion, recombination and collection, stating where EQE, J_sc and V_oc each report on the chain and what their defects look like.
2. V_oc is set by the worst-recombining region through J_0. Develop this claim, including the 59.5 mV-per-decade rule, passivation history, and the voltage deficit as a cross-technology comparator.
3. Construct the loss budget from sunlight to a production module, classify losses as fundamental, device or system, and argue where the next efficiency point is cheapest.
4. Explain the Shockley–Queisser limit, silicon's practical limit, and how tandems exceed the single-junction cap. Compare silicon, CdTe and perovskite technologies beyond headline efficiency.

## Self-report

1. Which topic was hardest, and what specifically remains unclear?
2. Rate confidence from 0 to 10 for each area: absorption and band gap; quantum efficiency; generation/recombination/collection; short-circuit current; open-circuit voltage; fill factor; loss mechanisms; efficiency limits and technologies.
3. What should be revisited before the next sprint, and by what test would improvement be recognised?
