# Topic 8 — Chemical Potential and Particle Exchange

Water flows downhill, heat flows from hot to cold, and particles flow from high chemical potential to low. Evaporation, osmosis, battery voltage, rust, and the direction of every chemical reaction are μ differences in disguise. This topic defines μ precisely, derives the equilibrium condition μ₁ = μ₂ for particle exchange, and computes μ for the ideal gas and simple sites. With μ understood, the sprint closes: Z for closed systems, Ξ for open ones, and μ as the price that governs traffic between them.

## Definition: the cost of one more particle

The **chemical potential** of a substance is

μ = (∂F/∂N)_{T,V} = (∂G/∂N)_{T,p},

the change in free energy when one particle is added at fixed temperature and volume (or pressure). Units: energy per particle, often quoted per mole as kJ/mol (multiply by Avogadro's number; 1 eV per particle = 96.5 kJ/mol). For a pure substance G = Nμ, so μ is the Gibbs free energy per particle. μ can be negative — the ideal gas at room conditions has μ ≈ −0.40 eV (Topic 6) — because adding a particle to a dilute gas increases entropy enough to lower F. Negative μ does not mean particles are created from nothing; it means the system, offered a particle from a reservoir at higher μ, lowers its free energy by accepting it.

The full thermodynamic identity now reads dU = TdS − pdV + μdN, and correspondingly dF = −SdT − pdV + μdN. Temperature is the price of entropy, pressure the price of volume, μ the price of particles. Every equilibrium condition is a price-equality: thermal equilibrium T₁ = T₂, mechanical p₁ = p₂, chemical μ₁ = μ₂. This parallel is worth memorising; it organises all of thermodynamics.

## Direction of flow and equilibrium

Let two subsystems exchange particles at fixed total N, T, V. Moving dN particles from 1 to 2 changes total F by dF = (μ₂ − μ₁)dN. Spontaneous change requires dF < 0, so particles flow from higher μ to lower μ, and equilibrium — no further gain — is μ₁ = μ₂. That single condition generates: vapour pressure (μ_liquid = μ_gas at saturation), solubility, osmotic pressure, electrode potentials (μ of electrons differing by e times voltage), and chemical equilibrium, where Σν_iμ_i = 0 with stoichiometric coefficients ν_i, leading to the law of mass action and equilibrium constants K = exp(−ΔG°/RT) from earlier chemistry. A reaction runs forward while the μ-weighted sum says products are cheaper; it stops when prices balance, not when reactants run out. Equilibrium is a truce of prices, generally with everything present.

Concentration dependence makes μ a working tool. For an ideal gas μ = kT ln(nλ³) = μ°(T) + kT ln(p/p°): each tenfold pressure rise raises μ by kT ln 10 = 0.0596 eV at 300 K, or 5.75 kJ/mol. For a dilute solute, μ = μ° + kT ln(c/c°) similarly. These logarithmic terms are why diluting a solution drives dissolution and why compressing a gas drives adsorption (Topic 7) and condensation: raising μ makes the gas phase expensive per particle, so particles leave for any phase offering lower μ. Conversely, a phase with very low μ — a stable solid, a deep binding site — scavenges particles from its surroundings until its μ rises to match, as sites fill or the solid grows.

Two special values matter next sprint. Photons and phonons have μ = 0 because their number is not conserved and equilibrium minimises F over N freely, giving (∂F/∂N) = μ = 0. Electrons in a metal have μ near the Fermi energy, several eV positive, because Pauli exclusion forces added electrons into high-energy states: adding one is expensive. Same definition, opposite regimes, both read off μ.

## μ from partition functions

From F = −kT ln Z, μ = −kT (∂ln Z/∂N)_{T,V}. For the ideal gas this gave μ = kT ln(nλ³). For a set of M independent sites with occupancy θ, inverting the Langmuir result gives μ = −ε_b + kT ln(θ/(1 − θ)): μ rises steeply as θ → 1 because the last empty sites are scarce — entropy of placement runs out. That logarithmic divergence is general: forcing particles into a nearly full set of states costs ever more μ, which is why saturation exists. In grand canonical language μ is the input dial and ⟨N⟩ the output; in canonical language N is input and μ the output derivative. Same physics, chosen direction.

Practical estimation habit: whenever particles move between phases or react, write both μ values, including kT ln(concentration) terms, and compare. Differences of a few kT per particle decide direction decisively, because equilibrium ratios go as exp(−Δμ/kT): Δμ = 0.10 eV at 300 K is a factor e^3.87 ≈ 48 in populations. Small energies, large consequences — the recurring theme of this sprint.

> **Misconception:** "Particles flow from high concentration to low concentration." They flow from high μ to low μ. Concentration usually tracks μ, but binding energy, pressure, electric potential, and temperature also enter μ, so flow can go against a concentration gradient — active transport in cells, reverse osmosis under pressure, charging a battery. μ is the correct generalisation; concentration is its dilute-solution shadow.

> **Misconception:** "At equilibrium the reaction stops." Microscopic exchange continues; net flow stops because μ values balance. Isotope labelling shows molecules swapping across an equilibrium interface constantly. Equilibrium is dynamic, and μ equality is a statement about net traffic, not stillness.

## Worked checks

**Check 1 — evaporation equilibrium.** Liquid water and its vapour at 300 K: saturation vapour pressure is 3.56 kPa. Gas μ at that pressure versus at 1 atm (101 kPa): Δμ = kT ln(3.56/101) = kT × (−3.35) = −0.087 eV per molecule. In air at 50% relative humidity, vapour μ is lower by a further kT ln 2 = 0.018 eV than at saturation, so μ_gas < μ_liquid and water evaporates net, as observed. Raise humidity to 100% and μ values equalise: evaporation and condensation balance. The entire concept of relative humidity is μ bookkeeping.

**Check 2 — battery voltage as μ difference.** A cell delivering 1.5 V moves electrons through a μ difference of 1.5 eV per electron between electrodes, by definition of the volt. Per mole of electrons that is 1.5 × 96.5 = 145 kJ/mol of Gibbs free energy. Comparing with chemical ΔG values from tables is then direct: a reaction with ΔG = −290 kJ per mole transferring 2 electrons per formula unit gives E = 290/(2 × 96.5) = 1.50 V. Electrochemistry is μ with wires.

**Check 3 — site filling cost.** Adsorption sites, ε_b = 0.50 eV, T = 300 K. μ needed for θ = 0.5 is −0.50 eV; for θ = 0.99, μ = −0.50 + kT ln 99 = −0.50 + 0.119 = −0.381 eV; for θ = 0.01, μ = −0.50 − 0.119 = −0.619 eV. Sweeping occupancy from 1% to 99% costs only 0.24 eV in μ, i.e. a pressure ratio e^(0.24/0.0259) ≈ 10⁴. Four decades of pressure fill a surface: steep, but not infinitely steep, and sensor design uses exactly this slope.

## Calculation exercises

1. Ideal gas μ at 300 K and 1 atm is −0.40 eV. Compute μ at 10 atm and at 0.01 atm, same T.
2. Particles can move between phase A (μ_A = −0.30 eV) and phase B (μ_B = −0.45 eV). Which way do they flow net? What changes at equilibrium?
3. A reaction A → B has μ_B − μ_A = +0.060 eV per particle at 300 K at current concentrations. Compute the equilibrium population ratio factor exp(−Δμ/kT) and state the spontaneous direction.
4. Sites with ε_b = 0.80 eV at 300 K are in equilibrium with gas μ = −0.40 eV. Compute occupancy θ.
5. Convert μ = −39 kJ/mol to eV per particle. Then compute the pressure ratio needed to raise μ by 0.10 eV at 300 K.
6. A cell reaction has ΔG = −193 kJ/mol and transfers 2 electrons per formula unit. Compute the cell voltage.
7. Solute μ = μ° + kT ln(c/c°). Two compartments separated by a membrane permeable only to solvent... instead: solute concentrations differ by factor 100 across a membrane permeable to solute. Compute Δμ per particle at 300 K in eV and state flow direction.
8. Show that if N is free to adjust at fixed T, V with no reservoir constraint, equilibrium requires μ = 0. Name two particle types where this applies.

## Essay prompts

1. Explain to a shopkeeper why salt dissolves in water, why it stops at saturation, and why heating usually lets more dissolve — in μ language without equations first, then with one equation.
2. "Concentration gradients drive diffusion" versus "μ gradients drive particle flow": give two concrete cases where the first statement fails and the second succeeds.
3. Temperature, pressure, and μ are all "prices." Develop the parallel and use it to predict, without calculation, what happens when a gas is compressed over a liquid it dissolves in.

## Solutions

1. Δμ = kT ln(p₂/p₁). At 10 atm: −0.40 + 0.0259 × ln 10 = −0.40 + 0.060 = −0.34 eV. At 0.01 atm: −0.40 + 0.0259 × ln 0.01 = −0.40 − 0.119 = −0.52 eV. Dilute gas, cheap particles, very negative μ.
2. Flow from A (higher μ) to B (lower μ). As B fills and A empties, μ_B rises and μ_A falls until μ_A = μ_B; net flow stops with both phases generally still populated.
3. exp(−0.060/0.0259) = exp(−2.32) = 0.098. Products are disfavoured roughly ten-to-one at equilibrium under these conditions; net reaction runs B → A until concentrations shift μ values into balance.
4. θ = 1/(exp(−β(μ + ε_b)) + 1), μ + ε_b = 0.40 eV, β(μ + ε_b) = 15.4, θ ≈ 1 − 2 × 10⁻⁷. Essentially full: binding this deep against this gas μ saturates the surface.
5. −39/96.5 = −0.40 eV per particle. Pressure ratio = exp(0.10/0.0259) = e^3.87 ≈ 48. A 48-fold compression raises μ by 0.10 eV.
6. E = −ΔG/(nF) in per-particle terms: 193 kJ/mol over 2 electrons = 96.5 kJ per mole of electrons = 1.00 eV per electron, so E = 1.00 V.
7. Δμ = kT ln 100 = 0.0259 × 4.61 = 0.119 eV per particle, higher on the concentrated side. Solute flows net from concentrated to dilute until μ equalises (or pressure builds, in osmosis, to compensate).
8. Equilibrium at fixed T, V minimises F over all variables including N, so (∂F/∂N)_{T,V} = μ = 0. Photons in a cavity and phonons in a solid: number not conserved, μ = 0, Planck distribution next sprint.

## Summary

μ = (∂F/∂N)_{T,V} is the free-energy price of one particle; particles flow from high μ to low μ and exchange equilibrium is μ₁ = μ₂, alongside T₁ = T₂ and p₁ = p₂. Ideal gas μ = kT ln(nλ³) rises logarithmically with pressure or concentration, so a few kT of μ difference means orders of magnitude in equilibrium populations. You can now compute μ, predict flow direction, and read vapour pressure, adsorption, osmosis, and cell voltage as μ balance. Forward: the next sprint, stat-quantum-statistics, factorises Ξ over single-particle states to get Bose–Einstein and Fermi–Dirac distributions, with μ = 0 for photons and μ ≈ Fermi energy for electrons.
