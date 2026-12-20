# Topic 3 — The Clausius–Clapeyron Equation: How Boundaries Slope

A pressure cooker works because raising pressure raises water's boiling point. A mountain hut's kettle boils cooler because lowering pressure lowers it. Ice under a heavy load melts slightly below 0 °C. These are not three facts; they are one fact with different signs. Every phase boundary in Topic 1 has a slope dp/dT, and thermodynamics fixes that slope exactly from quantities you already know: the latent heat and the volume change. This topic derives that result, the **Clapeyron equation**, and its practical gas-phase form, the **Clausius–Clapeyron equation**, then uses it the way engineers do — to predict vapour pressures and boiling points where no table is handy.

The derivation is short and worth owning. At coexistence, the two phases are in equilibrium, which Topic 5 will express as equality of Gibbs free energy per mole, g₁ = g₂ (the molar Gibbs energy is the chemical potential of Topic 6). Move a little along the boundary curve, changing T by dT and p by dp, and the phases remain in equilibrium, so dg₁ = dg₂. The differential of molar Gibbs energy is dg = −s dT + v dp, where s and v are molar entropy and molar volume (derived properly in Topic 5; accept it here as the definition-chasing result it is). Setting the two equal: −s₁ dT + v₁ dp = −s₂ dT + v₂ dp. Rearranging gives the Clapeyron equation:

dp/dT = (s₂ − s₁)/(v₂ − v₁) = Δs/Δv = L/(T Δv),

where the last step uses Δs = L/T from Topic 2, with L the molar latent heat for converting phase 1 to phase 2. Read it physically: the boundary slopes upward if the higher-entropy phase also has larger volume. Vaporisation: Δs positive, Δv huge and positive, slope positive but modest. Melting most solids: Δs positive, Δv small and positive, slope steep and positive — melting point rises slowly with pressure. Melting ice: Δs positive but Δv negative (liquid denser), slope steep and negative. The sign puzzle of Topic 1 is now arithmetic.

Check the magnitudes for water boiling at 100 °C. Molar L = 40.7 kJ/mol. Molar volume of vapour at 373 K and 1 atm, ideal gas: v = RT/p = 8.314 × 373/101,325 = 0.0306 m³/mol. Liquid volume is 18 × 10⁻⁶ m³/mol, negligible in Δv. Then dp/dT = 40,700/(373 × 0.0306) = 3570 Pa/K, about 0.035 atm/K. Invert: boiling point rises about 28 K per atmosphere added — matching the pressure cooker, where 2 atm gives roughly 121 °C, not 128 °C, because the slope itself grows with temperature. For melting ice: L = 6.01 kJ/mol, Δv = 18.0 − 19.65 = −1.65 cm³/mol = −1.65 × 10⁻⁶ m³/mol. dp/dT = 6010/(273 × (−1.65 × 10⁻⁶)) = −1.33 × 10⁷ Pa/K, about −133 atm/K. Invert: −0.0075 K/atm, exactly the small number quoted in Topic 1. The steepness comes from Δv being tiny for condensed-phase transitions: pressure must change enormously to shift the balance.

For liquid–vapour (or solid–vapour) boundaries, two approximations turn Clapeyron into a working tool. Neglect the liquid volume beside the vapour volume, and treat vapour as ideal gas, v = RT/p. Then dp/dT = Lp/(RT²), or d ln p/dT = L/(RT²). If L is treated as constant over a modest temperature range, integration gives the Clausius–Clapeyron equation:

ln(p₂/p₁) = −(L/R)(1/T₂ − 1/T₁).

This is the equation behind vapour-pressure estimation, boiling-point correction for altitude or vacuum distillation, and the exponential feel of evaporation: vapour pressure roughly doubles for every 10 K rise near room temperature for water, because L/R ≈ 4900 K is large compared with T. It also explains why humidity capacity of air climbs so steeply with temperature, and why a small warming wrings disproportionately more moisture into the atmosphere.

Use it once. Predict water's vapour pressure at 90 °C from 1 atm at 100 °C, L = 40.7 kJ/mol. ln(p₂/1) = −(40,700/8.314)(1/363 − 1/373) = −4895 × (7.39 × 10⁻⁵) = −0.362. So p₂ = e^(−0.362) = 0.696 atm. The steam tables say 0.692 atm. Two approximations and one constant-L assumption bought 0.6% accuracy over 10 K. Over 50 K the error grows because L itself changes; that is the honest limit of the tool. For engineering accuracy you use steam tables or Antoine-equation fits; for understanding and estimation, Clausius–Clapeyron is the right instrument, and it tells you why the tables curve the way they do.

The same equation governs sublimation with L_sub = L_fusion + L_vaporisation (Hess's law for enthalpy). Dry ice at 1 atm sublimates at 195 K with L_sub ≈ 25 kJ/mol, giving dp/dT = L/(T v) with v = RT/p = 0.0160 m³/mol: dp/dT ≈ 25,000/(195 × 0.0160) ≈ 8000 Pa/K. Frost, freeze-drying, and comet tails all live on this curve.

One more consequence deserves emphasis. Because dp/dT for vaporisation is positive and grows with p, the vapour-pressure curve is convex upward, steepening until it terminates at the critical point. There L → 0 and Δv → 0 together, and the slope approaches a finite limit. The boundary does not fade vaguely; both numerator and denominator vanish in proportion.

> **Misconception:** "Pressure raises melting points, period." Pressure favours the denser phase. Usually that is the liquid, so melting point rises; for water, bismuth, gallium, and a few others the solid is less dense, so pressure lowers the melting point. The Clapeyron sign is decided by Δv, not by a universal rule. Memorise the equation, not the slogan.

> **Misconception:** "Vapour pressure depends on how much liquid is present or the size of the container." At fixed temperature, equilibrium vapour pressure is fixed by the boundary curve alone, as long as some liquid remains (Topic 1, Check 1). More liquid or a bigger vessel changes how much vapour exists, not its pressure. Clausius–Clapeyron contains T and L only — no volume, no amount. That absence is the point.

## Worked checks

**Check 1 — boiling at altitude.** At 3000 m, pressure is about 0.70 atm. Solve ln(0.70) = −4895(1/T₂ − 1/373.15). ln 0.70 = −0.357, so 1/T₂ = 1/373.15 + 0.357/4895 = 0.002680 + 0.0000729 = 0.002753, giving T₂ = 363 K = 90 °C. Check direction and size: 0.3 atm less, about 28 K/atm slope near 100 °C but softening at lower T, so a 10 K drop is right. Tea brewed there is genuinely cooler; extraction chemistry notices.

**Check 2 — pressure cooker.** At 2.0 atm: ln 2 = 0.693 = −4895(1/T₂ − 1/373.15), so 1/T₂ = 0.002680 − 0.0001416 = 0.002538, T₂ = 394 K = 121 °C. Matches the known value. Note the asymmetry: halving pressure dropped boiling by 10 K, doubling raised it by 21 K. The logarithm and 1/T structure guarantee asymmetry; linear extrapolation would mislead.

**Check 3 — melting slope for a normal solid.** Lead: L_fusion = 4.8 kJ/mol, melting at 600 K, liquid about 3.7% less dense than solid. Molar volume of solid lead: 0.207 kg/mol ÷ 11,340 kg/m³ = 1.83 × 10⁻⁵ m³/mol, so Δv ≈ +0.037 × 1.83 × 10⁻⁵ ≈ 6.8 × 10⁻⁷ m³/mol. dp/dT = 4800/(600 × 6.8 × 10⁻⁷) = 1.18 × 10⁷ Pa/K ≈ 116 atm/K. Melting point rises about 0.0086 K/atm — small, positive, typical of condensed-phase boundaries. Geological pressures of thousands of atmospheres shift rock melting points by tens of degrees, which matters inside the Earth.

**Check 4 — vapour pressure doubling.** For water near 25 °C, L ≈ 44.0 kJ/mol (larger at lower temperature, Topic 2). d ln p/dT = L/(RT²) = 44,000/(8.314 × 298²) = 0.0596 per K. Doubling needs ln 2/0.0596 ≈ 11.6 K. So saturated vapour pressure roughly doubles every 12 K near room temperature — a rule meteorologists use daily. Units check: L/R has units of kelvin, divided by T² gives 1/K, correct for a logarithmic derivative.

## Calculation exercises

1. Using ln(p₂/p₁) = −(L/R)(1/T₂ − 1/T₁) with L = 40.7 kJ/mol, estimate water's vapour pressure at 80 °C given 1 atm at 100 °C. Compare with the table value 0.474 atm and comment on the error.
2. A vacuum distillation runs at 0.10 atm. Estimate the boiling temperature of water there, using L = 40.7 kJ/mol and the 100 °C reference. Why distil under vacuum at all?
3. Compute dp/dT for boiling water at 100 °C from L/(T Δv), then estimate the boiling point at 1.10 atm by linear approximation. Then compute it from the integrated equation and compare.
4. Ice melting: L = 6.01 kJ/mol, Δv = −1.65 × 10⁻⁶ m³/mol, T = 273 K. Compute dp/dT in atm/K and dT/dp in K/atm. What pressure melts ice at −2 °C?
5. Ethanol boils at 78 °C (351 K) at 1 atm with L = 38.6 kJ/mol. Estimate its vapour pressure at 25 °C. (Table value about 7.9 kPa.) Comment on the constant-L approximation over this range.
6. A substance has L_vaporisation = 30 kJ/mol and boils at 350 K at 1 atm. Estimate its boiling point at 0.5 atm and at 2 atm. Note the asymmetry.
7. For sublimation of ice at 0 °C: L_sub ≈ 51 kJ/mol (6.01 + 45, roughly). Using d ln p/dT = L/(RT²), estimate the fractional change in ice vapour pressure per kelvin at 273 K, and the temperature drop that halves it.
8. Diamond and graphite: converting graphite to diamond has Δs negative (diamond more ordered) and Δv negative (diamond denser). What sign is dp/dT for their boundary, and what does that imply about synthesis conditions as temperature rises?

## Essay prompts

1. Derive the Clapeyron equation in words and symbols, stating where equilibrium enters. Then explain physically why the fusion curve is so much steeper than the vaporisation curve.
2. "Clausius–Clapeyron is exact." Attack or defend, listing each approximation and when it fails: near the critical point, over wide temperature ranges, for associated vapours.
3. Explain to a cook why a pressure cooker and a mountain cabin change cooking in opposite directions, and why doubling pressure does not mirror halving it.

## Solutions

1. ln p₂ = −4895(1/353 − 1/373) = −4895 × 1.52 × 10⁻⁴ = −0.744, p₂ = 0.475 atm. Essentially exact here; constant L is still good over 20 K. (Using L at 100 °C throughout slightly compensates other errors.)
2. ln 0.10 = −2.303 = −4895(1/T₂ − 1/373.15), so 1/T₂ = 0.002680 + 0.000470 = 0.003150, T₂ = 317 K = 44 °C. (True value about 46 °C; L grows at lower T.) Vacuum distillation boils heat-sensitive substances at safe temperatures.
3. dp/dT = 3570 Pa/K (from the text). Δp = 0.10 atm = 10,130 Pa, so ΔT ≈ 2.84 K, boiling near 102.8 °C. Integrated: ln 1.10 = 0.0953, 1/T₂ = 0.002680 − 0.0953/4895 = 0.002660, T₂ = 375.9 K = 102.7 °C. Linear and integrated agree over small ranges, as they must.
4. dp/dT = 6010/(273 × (−1.65 × 10⁻⁶)) = −1.33 × 10⁷ Pa/K = −132 atm/K. dT/dp = −0.0076 K/atm. Melting at −2 °C needs Δp = 2/0.0076 ≈ 263 atm.
5. ln(p₂/1) = −(38,600/8.314)(1/298 − 1/351) = −4643 × 5.07 × 10⁻⁴ = −2.35, p₂ = 0.095 atm = 9.6 kPa. About 20% high: over 53 K, L is not constant (it is larger at lower T, which would lower p₂ further), and vapour non-ideality contributes. Good estimate, not a table replacement.
6. L/R = 3608 K. At 0.5 atm: ln 0.5 = −0.693, 1/T₂ = 1/350 + 0.693/3608 = 0.002857 + 0.000192 = 0.003049, T₂ = 328 K (drop of 22 K). At 2 atm: 1/T₂ = 0.002857 − 0.000192 = 0.002665, T₂ = 375 K (rise of 25 K). Equal pressure ratios give unequal temperature shifts.
7. d ln p/dT = 51,000/(8.314 × 273²) = 0.0823 per K, about 8.2% per kelvin. Halving needs ln 2/0.0823 ≈ 8.4 K drop. Cold air over ice holds dramatically less moisture — polar air is dry air.
8. dp/dT = Δs/Δv = (negative)/(negative) = positive. Higher temperature requires higher pressure to keep diamond stable, which is why industrial diamond synthesis uses both high pressure (gigapascals) and high temperature (for kinetics), and why diamond at the surface is metastable, not stable.

## Summary

The Clapeyron equation dp/dT = L/(T Δv) fixes every phase-boundary slope from latent heat and volume change; its sign explains water's backward fusion curve and its size explains steep condensed-phase boundaries. With ideal-gas vapour and negligible liquid volume it integrates to Clausius–Clapeyron, ln(p₂/p₁) = −(L/R)(1/T₂ − 1/T₁), the working tool for vapour pressures, altitude boiling, vacuum distillation, and pressure cookers. You can now predict boiling points and vapour pressures from one reference point and one latent heat, and state the approximations honestly. Forward: Topics 4–5 build the free energies whose equality along a boundary produced this result (node thermo-phase-transitions); chemical engineering uses these curves for distillation design.
