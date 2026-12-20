# Topic 6 — Chemical Potential: The Price of Adding One More Mole

Salt dissolves in water until it stops. Water evaporates into air until the air is saturated, then stops. Oxygen moves from lungs to blood, carbon dioxide the other way, each stopping at balance rather than exhaustion. In every case matter moves from where it is "more eager to leave" to where it is less, and equilibrium is equality of that eagerness. Thermodynamics gives the eagerness a precise name and units: the **chemical potential** μ, Gibbs free energy per mole of a substance in a given phase and composition. This topic introduces μ, shows that equality of μ between phases is the master equilibrium condition behind Topics 1–3, and computes how μ depends on pressure and concentration for the simplest cases. It is an introduction; full solution thermodynamics belongs to later sprints, but the core idea is needed now to finish the phase-equilibrium story.

Definition: μ_i = (∂G/∂n_i) at constant T, p, and other amounts. In words, μ_i is the change in Gibbs energy when one mole of substance i is added to a large system, composition otherwise unchanged. For a pure substance, G = n g where g is molar Gibbs energy, so μ = g: chemical potential is just molar Gibbs energy, which is why Topic 3 could use g₁ = g₂ at coexistence. For mixtures, μ_i depends on composition, and that dependence is where solubility, osmosis, and equilibrium constants come from. The full differential of G becomes

dG = −S dT + V dp + Σ μ_i dn_i,

and correspondingly dU = T dS − p dV + Σ μ_i dn_i. Each μ_i dn_i term is the free-energy cost of adding matter, parallel to −p dV for volume and T dS for entropy. The pattern of conjugate pairs — (T, S), (−p, V), (μ, n) — is the skeleton of thermodynamics.

Equilibrium condition: at constant T and p, G is minimised (Topic 5). Moving dn moles of a substance from phase α to phase β changes G by (μ_β − μ_α) dn. If μ_β < μ_α, the move lowers G and happens spontaneously: matter flows from high μ to low μ. Equilibrium requires μ_α = μ_β for every substance that can move between phases. This one condition generates the whole phase diagram: the vapour-pressure curve is the set of (T, p) where μ_liquid(T, p) = μ_vapour(T, p); the triple point is where all three μ values coincide; Topic 3's Clapeyron derivation was differentiation of this equality. Chemical reactions obey the same logic with stoichiometry: equilibrium when Σ ν_i μ_i = 0 over products minus reactants.

How does μ depend on pressure? For a pure substance, (∂μ/∂p)_T = v, molar volume (from dG, dividing by n). For an ideal gas, v = RT/p, so integrating from a reference pressure p° gives

μ(T, p) = μ°(T) + RT ln(p/p°).

The logarithm is the important part. Doubling gas pressure at 300 K raises μ by RT ln 2 = 1729 J/mol; a tenfold pressure raises it by RT ln 10 = 5743 J/mol. This is why evaporation stops: vapour μ rises with its partial pressure until it matches liquid μ. Set μ_liquid = μ°_vapour + RT ln(p_sat/p°) and you recover a definite saturation pressure at each T — and differentiating that relation returns Clausius–Clapeyron. The machinery is consistent because it is one machinery.

For a substance in a mixture, the analogous idealised result replaces pressure ratio with mole fraction or concentration ratio: μ_i = μ_i° + RT ln x_i for an ideal solution component, μ_i = μ_i° + RT ln(c_i/c°) in dilute-solution form. Since x_i < 1, mixing lowers each component's μ below its pure value. That lowering drives osmosis (solvent μ lower on the solution side, so solvent flows in), freezing-point depression (liquid solvent μ lowered by solute, so ice equilibrium shifts to lower T), boiling-point elevation, and the entropy of mixing. Compute that last one: mixing 1 mol of gas A with 1 mol of gas B at constant T, p, each mole fraction becomes 0.5, so ΔG_mix = RT(1 × ln 0.5 + 1 × ln 0.5) = 2RT ln 0.5 = −3458 J at 300 K. With ΔH_mix = 0 for ideal gases, ΔS_mix = −ΔG/T = 11.5 J/K. Mixing is spontaneous purely from entropy, and unmixing them again costs at least 3458 J of work — the thermodynamic floor under every separation process, from desalination to air separation.

Real systems deviate: μ_i = μ_i° + RT ln a_i, where **activity** a_i replaces mole fraction or pressure ratio and absorbs non-ideality. For gases a is fugacity ratio; for solutions, activity coefficient times concentration ratio. The form survives; the correction factor carries the mess. Knowing the ideal form and that activities repair it is the right level for now.

One more structural result: the **Gibbs–Duhem equation**. Because G = Σ n_i μ_i (Euler's theorem for homogeneous functions), differentiating and comparing with dG gives Σ n_i dμ_i = −S dT + V dp. At constant T and p, Σ n_i dμ_i = 0: chemical potentials in a mixture cannot all change independently. Raise one component's μ by adding it, and others must adjust. It is a constraint that quietly disciplines all solution thermodynamics and phase-rule counting.

> **Misconception:** "Matter flows from high concentration to low concentration, full stop." Concentration is a proxy. Matter flows from high μ to low μ, and μ depends on phase, pressure, temperature, and interactions, not concentration alone. Water flows by osmosis toward higher solute concentration because solvent μ is lower there. Oxygen can move against a concentration gradient if binding (haemoglobin) lowers its μ. When proxy and μ disagree, μ wins.

> **Misconception:** "Chemical potential is a kind of energy stored inside each molecule." μ is a property of the substance in its environment — phase, composition, T, p — not a label on a molecule. The same water molecule has different μ in ice, liquid, vapour, and salt solution. It is a marginal cost to the system of adding a mole, defined by a derivative, and only differences of μ drive anything.

## Worked checks

**Check 1 — saturation from μ equality.** At 25 °C, water vapour pressure is 3.17 kPa. Liquid water μ at 25 °C and 1 atm versus vapour μ° at 1 atm: equilibrium with vapour at 0.0313 atm gives μ_liquid = μ°_vapour + RT ln 0.0313 = μ°_vapour − 8580 J/mol. So liquid water sits 8.6 kJ/mol below standard-state vapour in G, which is why liquid is stable at 25 °C and 1 atm and vapour at 1 atm would condense. Sign and size both sane: RT ln 32 ≈ 8.6 kJ.

**Check 2 — pressure effect on liquid μ.** Raising liquid water pressure by 100 atm raises μ by vΔp = 18 × 10⁻⁶ × 100 × 101,325 ≈ 182 J/mol (Topic 5, Check 4). Beside RT = 2494 J/mol this is small, justifying the common approximation that condensed-phase μ ignores pressure unless pressures are huge or precision is high. For the vapour, 100-fold pressure changes μ by RT ln 100 = 11.5 kJ/mol. The contrast is the whole story of vapour-pressure equilibrium.

**Check 3 — mixing entropy.** Mixing equal moles of two ideal gases gave ΔS_mix = 11.5 J/K for 2 mol total. Per mole of mixture, 5.76 J/(mol·K) = R ln 2. Each molecule gains access to twice the volume, exactly like the free expansion of Topic 4 — because microscopically that is what mixing ideal gases is. If the two gases were identical, ΔS_mix would be zero; thermodynamics cares about distinguishability, a point statistical mechanics sharpens (Gibbs paradox).

**Check 4 — osmotic pressure scale.** Solvent μ lowering in a solution with solute mole fraction x_solute small: Δμ ≈ −RT x_solute. Balancing with pressure term vΔp gives osmotic pressure Π ≈ RT c_solute (van 't Hoff). For c = 0.10 mol/L = 100 mol/m³ at 300 K: Π = 100 × 8.314 × 300 = 249,000 Pa, about 2.5 atm. That is why osmosis is mechanically strong and why seawater desalination (roughly 0.6 mol/L salt, dissociating) needs tens of atmospheres. Magnitude matches reverse-osmosis plant pressures.

## Calculation exercises

1. At 300 K, by how much does μ of an ideal gas change when its pressure goes from 1 atm to 3 atm? From 1 atm to 0.2 atm? State the direction of spontaneous flow if the gas can move between two vessels at these pressures.
2. Water vapour at 25 °C has saturation pressure 3.17 kPa. Air at 25 °C holds vapour at partial pressure 1.50 kPa above liquid water. Compute μ_vapour − μ_liquid and state whether evaporation or condensation occurs. At what partial pressure does net flow stop?
3. Mix 3 mol of gas A with 1 mol of gas B at 300 K, constant T and p. Compute ΔG_mix and ΔS_mix, assuming ideal gases.
4. A solution has solute mole fraction 0.020. Estimate the lowering of solvent μ relative to pure solvent at 300 K using μ = μ° + RT ln x_solvent. Then estimate the freezing-point depression qualitatively: which phase's μ must the lowered liquid μ match, and why does that require lower T?
5. Estimate osmotic pressure of a 0.050 mol/L sugar solution at 298 K using Π = cRT. Express in atm. Why does the same molar concentration of NaCl give roughly double?
6. Carbon dioxide dissolves in water; μ_CO2 in gas at partial pressure p equals μ in solution at equilibrium (Henry's law form). If p doubles, what happens to equilibrium dissolved concentration in the idealised model, and which μ expression justifies it?
7. Two phases α and β of a pure substance at given T, p have μ_α = −10.0 kJ/mol and μ_β = −10.4 kJ/mol (relative values). Which phase is stable? If 0.50 mol converts α → β at constant T, p, what is ΔG? What would equality of μ signify?
8. Using Σ n_i dμ_i = 0 at constant T, p for a two-component mixture with n₁ = 9 mol, n₂ = 1 mol: if adding solute raises μ₂ by 100 J/mol in a small step, by how much does μ₁ change? Interpret.

## Essay prompts

1. Explain phase equilibrium entirely through chemical potential: why μ equality defines boundary curves, why matter flows from high to low μ, and how the triple point looks in this language.
2. "Diffusion goes down the concentration gradient." Give the μ-based correction and one example where the two rules predict opposite flows. Why does the μ rule survive?
3. Mixing ideal gases has ΔH = 0 yet is spontaneous and irreversible. Explain through μ and entropy, and state the minimum work to unmix, with a real separation process as illustration.

## Solutions

1. Δμ = RT ln 3 = 2494 × 1.099 = +2740 J/mol. To 0.2 atm: RT ln 0.2 = −4014 J/mol. Gas flows from the 3 atm vessel (higher μ) to the lower-pressure vessel until pressures, hence μ values, equalise.
2. μ_vapour − μ_liquid = RT ln(1.50/3.17) = 2478 × (−0.748) = −1853 J/mol. Vapour μ is lower, so evaporation proceeds (liquid to vapour lowers G). Net flow stops at 3.17 kPa, saturation.
3. Mole fractions 0.75 and 0.25. ΔG = RT(3 ln 0.75 + 1 ln 0.25) = 2494 × (−0.863 − 1.386) = 2494 × (−2.249) = −5610 J. ΔS = 5610/300 = 18.7 J/K.
4. x_solvent = 0.98. Δμ = RT ln 0.98 = 2494 × (−0.0202) = −50 J/mol. Liquid μ is lowered, so at the old freezing point liquid now beats ice (μ_liquid < μ_ice); equilibrium with ice is restored only at lower T, where μ_ice has fallen relative to μ_liquid along their G curves. Hence freezing-point depression.
5. c = 50 mol/m³. Π = 50 × 8.314 × 298 = 123,900 Pa ≈ 1.22 atm. NaCl dissociates into two ions, roughly doubling particle concentration and hence Π in the ideal model.
6. Equilibrium dissolved concentration doubles (Henry's law linearity). Gas μ rises by RT ln 2; solution μ = μ° + RT ln c must rise equally, requiring c to double. This is why pressurised CO₂ carbonates drinks and why opening the bottle degasses them.
7. β is stable (lower μ). ΔG = 0.50 × (−10.4 + 10.0) kJ = −0.20 kJ = −200 J. Equality μ_α = μ_β would mean coexistence with no net conversion — a point on the phase boundary.
8. 9 dμ₁ + 1 dμ₂ = 0, so dμ₁ = −100/9 ≈ −11 J/mol. Adding solute lowers solvent μ slightly while raising solute μ strongly; the weighted changes cancel. Chemical potentials move in linked opposition, Gibbs–Duhem in action.

## Summary

Chemical potential μ_i = (∂G/∂n_i) is the marginal Gibbs cost of adding a mole; for pure substances it is molar G. Matter flows from high μ to low μ, and phase equilibrium is μ equality, which generates phase boundaries, saturation pressure, osmosis, and mixing behaviour. Ideal-gas μ rises as RT ln p, solution μ as RT ln x, and activities repair the ideal forms for real systems. You can now state the master equilibrium condition, compute μ changes with pressure and mixing, and explain evaporation limits and osmotic pressure quantitatively. Forward: Topic 7 extracts relations between derivatives of the potentials (node thermo-phase-transitions); chemical equilibrium and electrochemistry later run entirely on μ.
