# Topic 4 — Electrons in Metals and the Heat Capacity Puzzle

Heat a kilogram of copper by one degree and you supply about 385 joules. Classical physics, counting both the vibrating atoms and the free electrons as ideal-gas-like contributors, predicted far more than that — the electrons alone should have added about half again the lattice contribution. They do not. For decades this was a standing embarrassment: the same electrons that carry current, unmistakably present, refused to show up in the heat capacity. Fermi-Dirac statistics resolves it in one line of reasoning, and the resolution is the cleanest evidence that the counting in Topics 1–3 is how nature actually works.

Recall the classical expectations. A solid's lattice vibrations give, by equipartition (PHYS-032, PHYS-039), heat capacity 3R per mole of atoms at high temperature, the Dulong-Petit value: 3 × 8.314 = 24.9 J/(mol·K). A classical ideal gas of electrons, one per atom, would add (3/2)R = 12.5 J/(mol·K) at constant volume. Total predicted: about 37 J/(mol·K). Measured for copper at 300 K: about 24.4 J/(mol·K), essentially the lattice term alone. The electrons contribute almost nothing. Either the electrons are not there — but conductivity says they are — or equipartition does not apply to them. It does not, because they are degenerate fermions.

## Only the surface shell can absorb heat

Heat capacity measures how much internal energy rises with temperature: C = dU/dT. Adding thermal energy to the electron sea means promoting electrons to higher states. But an electron deep below E_F, say 3 eV below, cannot accept 0.026 eV of thermal energy: the state 0.026 eV above it is already occupied, and Pauli exclusion forbids the move. Only electrons within about k_B T of E_F have empty states within thermal reach. The fraction of such electrons is of order k_B T/E_F = T/T_F, about 0.0037 for copper at 300 K (Topic 3). Each of those gains energy of order k_B T. So the thermal energy stored in electrons is of order N × (k_B T/E_F) × k_B T, and differentiating gives an electronic heat capacity of order N k_B × (k_B T/E_F): suppressed by the factor T/T_F relative to the classical N k_B scale. That suppression, roughly 1/270 for copper at room temperature, is the whole resolution. The electrons are present and energetic — mean energy 4.2 eV — but their energy barely *changes* with temperature, and heat capacity only sees the change.

The exact low-temperature result, from integrating g(ε)f(ε) with the Fermi-Dirac function, is linear in T:

$$ C_el = (π²/2) N k_B (k_B T/E_F) = γ T $$

per mole with N = N_A, γ = (π²/2)(R/T_F). For copper, T_F = 81,000 K: γ = 4.93 × 8.314/81,000 = 5.1 × 10⁻⁴ J/(mol·K²) = 0.51 mJ/(mol·K²). Measured γ for copper is 0.695 mJ/(mol·K²). The free-electron estimate is within about 30% — good for a model with no adjustable parameters, and the discrepancy is band-structure detail (effective mass), not a failure of the statistics. At 300 K, C_el = γT = 0.000695 × 300 = 0.21 J/(mol·K), against the lattice 24.9 and the classical electronic prediction 12.5. The electrons contribute under 1% at room temperature. Puzzle resolved quantitatively, not just qualitatively.

## Low temperature: where electrons win

The lattice heat capacity falls as T³ at low temperature (Debye law, later sprint), while C_el falls only as T. Below a few kelvin, the electronic term dominates. Experimenters plot C/T against T²; the intercept gives γ and the slope gives the Debye coefficient. This is a standard measurement, and γ values are tabulated for every metal: sodium 1.38, silver 0.646, aluminium 1.35, lead 2.98 mJ/(mol·K²), roughly. Where γ is much larger than the free-electron value, the electrons behave as if heavier — effective mass enhanced by interactions — and in "heavy fermion" compounds γ reaches hundreds of mJ/(mol·K²), a hundredfold enhancement signalling strong correlations. Established fact: the linear-in-T term exists with these magnitudes. Interpretation: effective mass is the model's way of summarising band structure and interactions; it is a fitted parameter, not a change in the electron's true mass.

The same surface-shell logic governs other properties. Electrical conductivity: only electrons near E_F scatter and carry current response. Thermal conductivity of metals is electronic and large because Fermi-surface electrons move at v_F ≈ 10⁶ m/s carrying energy. Thermopower (Seebeck effect) is small in metals, microvolts per kelvin, because it measures the asymmetry of conduction around E_F over a k_B T window. Magnetic susceptibility of the electron gas (Pauli paramagnetism) is small and nearly temperature-independent, again because only the shell responds. One idea — degeneracy confines thermal and response physics to a shell of fractional thickness T/T_F — organises a whole chapter of materials properties. When you meet a metal property that is anomalously small or temperature-independent, ask first whether the T/T_F suppression explains it.

There is a second, quieter lesson. Equipartition is not a law of nature; it is the classical limit of quantum statistics, valid when k_B T is large compared with the relevant level spacing or, here, when T is large compared with T_F. For electrons in metals that limit is never reached before the metal vaporises. For lattice vibrations it is reached at room temperature for many solids, hence Dulong-Petit. Knowing which degrees of freedom are classical and which are frozen or degenerate at your working temperature is a core engineering judgement: it decides heat capacities, and therefore thermal design numbers, before any detailed simulation.

> **Misconception:** "Electrons contribute little to heat capacity because there are few of them or they are light." There is roughly one conduction electron per atom, as many as atoms, and mass does not enter the classical (3/2)R at all. The suppression is statistical: exclusion blocks energy uptake for all but the T/T_F fraction near E_F. A classical gas of equally light, equally numerous particles would contribute the full 12.5 J/(mol·K).

> **Misconception:** "C_el = γT means electrons matter more at high temperature, so at 3000 K they would dominate." The formula is a low-temperature expansion, valid for T well below T_F, and γT at 3000 K would be 2.1 J/(mol·K) for copper — still small beside the lattice, and copper melts at 1358 K anyway. The electronic term never catches up in any real metal; degeneracy outlasts the solid.

## Worked checks

**Check 1 — suppression factor.** Classical electronic C = 12.5 J/(mol·K). Fermi-Dirac estimate at 300 K for copper: 0.21 J/(mol·K). Ratio 12.5/0.21 ≈ 60. Order-of-magnitude prediction: suppression of order E_F/(k_B T) = 270, softened by the π² factors in the exact formula. Agreement within a factor of a few at the estimate level, exact formula within 30% of measurement: that is what a correct theory looks like.

**Check 2 — γ from T_F for sodium.** T_F = 37,600 K. γ = (π²/2)R/T_F = 4.93 × 8.314/37,600 = 1.09 × 10⁻³ J/(mol·K²) = 1.09 mJ/(mol·K²). Measured: 1.38. Ratio 1.27, similar effective-mass correction to copper. Lower T_F means larger γ: softer sea, thicker active shell, more heat capacity. The trend across metals is predicted correctly.

**Check 3 — crossover temperature.** Lattice C ≈ βT³ with β for copper about 0.048 mJ/(mol·K⁴) (from Debye temperature 343 K). Electronic equals lattice when γT = βT³, i.e. T = √(γ/β) = √(0.695/0.048) = 3.8 K. Below about 4 K, copper's heat capacity is mostly electronic. Check units: γ in mJ/(mol·K²), β in mJ/(mol·K⁴), ratio in K², square root in K. Correct.

**Check 4 — energy bookkeeping.** Heating one mole of copper electrons from 0 to 300 K stores ∫γT dT = (1/2)γT² = 0.5 × 0.000695 × 90,000 = 31 J. The zero-temperature kinetic store is 4.05 × 10⁵ J/mol (Topic 3). Thermal addition is 0.008% of the store. Heat capacity is a derivative; a huge stored energy with a tiny temperature derivative is exactly the degenerate situation.

Practical thermal design consequence: when you size a heatsink or estimate how fast a copper busbar warms under fault current, use the measured total specific heat (385 J/(kg·K) for copper); the electronic part is already inside it and negligible. But when you work at cryogenic temperatures — superconducting magnets, dilution refrigerators, low-temperature sensors — the γT term is the heat capacity, and using room-temperature values overestimates thermal mass by orders of magnitude. Regime awareness, again.

## Calculation exercises

1. Compute the classical prediction for total molar heat capacity of a monovalent metal (lattice 3R plus electrons (3/2)R) and compare with copper's measured 24.4 J/(mol·K). What percentage excess did classical theory predict?
2. Using γ = (π²/2)R/T_F, compute γ for silver (T_F = 64,000 K) and C_el at 300 K. Measured γ = 0.646 mJ/(mol·K²); find the ratio.
3. Aluminium has E_F = 11.7 eV and three conduction electrons per atom. Compute T_F, then γ per mole of atoms (note: N is 3N_A per mole of atoms). Measured γ = 1.35 mJ/(mol·K²). Compare.
4. At what temperature does C_el for copper (γ = 0.695 mJ/(mol·K²)) reach 1% of 3R? Is that temperature physically reachable for solid copper (melting point 1358 K)?
5. Estimate the fraction of electrons thermally active in silver at 300 K and at 1200 K, using k_B T/E_F with E_F = 5.50 eV.
6. A metal has measured γ = 3.0 mJ/(mol·K²) (lead-like). Infer an effective T_F from γ = (π²/2)R/T_F and an effective E_F in eV. Why call it "effective"?
7. Compute the electronic thermal energy stored per mole of copper heated from 0 to 1000 K, using measured γ. Compare with lattice energy roughly 3R × 1000 K.
8. Below what temperature is electronic heat capacity dominant in a metal with γ = 1.35 mJ/(mol·K²) and β = 0.025 mJ/(mol·K⁴)?

## Essay prompts

1. Explain the heat capacity puzzle and its resolution to a shopkeeper: what was predicted, what was measured, and why the electrons hide. Use the image of a full theatre where only the back row can move, and state where the image breaks.
2. Equipartition works for lattice vibrations at 300 K and fails for electrons in the same piece of copper at the same temperature. What single criterion decides, and how would you apply it to a new degree of freedom you had never seen?
3. Measured γ exceeds the free-electron value by about 30% in copper and sodium, and by a factor of 100 in heavy-fermion compounds. Does that weaken or strengthen confidence in Fermi-Dirac statistics? Distinguish the statistics from the free-electron model in your answer.

## Solutions

1. Classical total = 24.9 + 12.5 = 37.4 J/(mol·K). Excess over 24.4 is (37.4−24.4)/24.4 = 53%. Classical theory overpredicted by half — far outside experimental error, hence "puzzle", not "discrepancy".
2. γ = 4.93 × 8.314/64,000 = 6.4 × 10⁻⁴ J/(mol·K²) = 0.64 mJ/(mol·K²). C_el(300) = 0.19 J/(mol·K). Ratio measured/predicted = 0.646/0.64 ≈ 1.01. Silver is an excellent free-electron metal.
3. T_F = 11.7/(8.617 × 10⁻⁵) = 136,000 K. γ = 3 × 4.93 × 8.314/136,000 = 9.0 × 10⁻⁴ J/(mol·K²) = 0.90 mJ/(mol·K²) per mole of atoms. Measured 1.35; ratio 1.5. Forgetting the factor of 3 electrons per atom is the trap; state your N.
4. 1% of 3R = 0.249 J/(mol·K). T = 0.249/0.000695 = 359 K. Already above room temperature the electronic term passes 1% — and remains a small correction. To reach even 10% of 3R needs 3590 K, far above melting. The electrons never dominate at high T in a solid.
5. k_B T at 300 K = 0.0259 eV; fraction = 0.0259/5.50 = 0.0047 (0.47%). At 1200 K, k_B T = 0.103 eV; fraction 1.9%. Quadrupling T quadruples the active fraction, which is why C_el ∝ T.
6. T_F,eff = 4.93 × 8.314/0.0030 = 13,700 K; E_F,eff = 13,700 × 8.617 × 10⁻⁵ = 1.18 eV. "Effective" because the true band structure and interactions are being summarised as a renormalised density of states at E_F; the electron mass and density did not change.
7. ∫₀^1000 γT dT = 0.5 × 0.000695 × 10⁶ = 348 J/mol. Lattice: about 24.9 × 1000 = 24,900 J/mol. Electronic share about 1.4% of the heat you supply. Thermal design at ordinary temperatures is lattice physics.
8. T = √(γ/β) = √(1.35/0.025) = √54 = 7.3 K. Below about 7 K the linear term wins. Cryogenic calorimetry lives in this regime.

## Summary

Classical theory predicted electrons would add (3/2)R to a metal's heat capacity; measurement shows almost nothing at room temperature. Fermi-Dirac statistics explains it: only the fraction T/T_F of electrons near E_F can absorb thermal energy, giving C_el = γT with γ = (π²/2)R/T_F, about 0.2 J/(mol·K) for copper at 300 K instead of 12.5. At low temperature the linear electronic term beats the T³ lattice term. You can now compute γ, crossover temperatures, and suppression factors, and state when equipartition applies. Forward: Topic 5 turns to bosons, where the sign in the denominator flips and occupation can run away instead of being capped.
