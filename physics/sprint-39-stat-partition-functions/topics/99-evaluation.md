# Evaluation — PHYS-039 Partition Functions

Answer all questions. Show your working: setup, formula, substitution, result with units, and one check (units, magnitude, or limiting case). A correct number with no working earns partial credit at most. Constants: k = 1.381 × 10⁻²³ J/K, R = 8.314 J/(mol·K), kT = 0.0259 eV at 300 K, 1 eV per particle = 96.5 kJ/mol. β = 1/(kT). State your energy-zero convention where it affects U or F. This evaluation is the only part fed back into the system; it is a measurement, not a verdict. Partial mastery is normal data.

## Calculation questions

1. A system has levels 0, ε, 2ε with degeneracies 1, 2, 1, at βε = 1. Compute Z, the probability of each level, and ⟨E⟩/ε.
2. A two-level system has ε = 0.050 eV. Compute the excited-state probability at 300 K and at 600 K, and the ratio of the two probabilities.
3. A two-level system at βε = 0.5. Compute Z, F/(kT), U/(kT), and S/k. Compare S/k with the maximum k ln 2 value 0.693 and explain the comparison in one sentence.
4. A harmonic oscillator has characteristic temperature θ = ħω/k = 600 K. Compute ⟨n⟩ and C_V per mole of such oscillators at T = 300 K, 600 K, and 1200 K. State the classical limit C_V approaches.
5. An Einstein solid has θ_E = 240 K. Compute C_V per mole of atoms at T = 120 K and T = 240 K, and compare each with the Dulong–Petit value 3R = 24.9 J/(mol·K).
6. An ideal gas at 300 K has n = 2.5 × 10²⁵ m⁻³ and λ = 2.0 × 10⁻¹¹ m. Compute nλ³, judge whether classical statistics is valid, compute μ in eV per particle, and compute the Sackur–Tetrode entropy per mole.
7. One mole of ideal gas is compressed isothermally at 300 K from V to V/4. Compute ΔF, ΔS, and the minimum work input. Where does the work go in a reversible compression?
8. A mole of independent two-level systems has ε = 0.020 eV. Estimate the Schottky peak temperature, the peak C_V per mole, and U per mole at the peak (use U = 0.0832ε per system at the peak).
9. Adsorption sites have binding energy ε_b = 0.35 eV and are in equilibrium with gas at μ = −0.40 eV, T = 300 K. Compute the occupancy θ. The gas pressure then rises by a factor 100 at fixed T; compute the new μ and the new θ.
10. A nanopore in grand canonical equilibrium holds ⟨N⟩ = 400 molecules with Var(N) = ⟨N⟩. Compute the standard deviation and relative fluctuation of N. If μ rises by kT ln 2, what is the new ⟨N⟩ for ideal-gas-like exchange, and the new relative fluctuation?
11. A reaction step has Δμ = μ_products − μ_reactants = +0.12 eV per particle at 300 K at current concentrations. Compute exp(−Δμ/kT), state the spontaneous direction, and compute the factor by which concentrations must shift μ to reach balance, expressed as an equilibrium ratio.
12. One mole of a solid has C_V = 12.5 J/(mol·K) at 300 K. Using C_V = Var(E)/(kT²), compute Var(E) and the standard deviation of E. Compare the standard deviation with a typical U of order C_V T, as a relative fluctuation.

## Essay questions

1. "Compute Z and thermodynamics is just calculus." Defend this claim using F = −kT ln Z and two derivative relations, then state its limits: where the hard physics hides, and one class of question Z never answers.
2. Explain freeze-out and saturation as opposite failures of equipartition, using the oscillator at kT far below ħω and the two-level system at kT far above ε. Include what C_V does in each limit and why.
3. A colleague omits the 1/N! factor and predicts entropy creation when two identical gases mix. Reconstruct the error, show with Sackur–Tetrode how correct counting removes it, and state the general lesson for reading entropy formulas.
4. Particles flow from high μ to low μ, not simply from high concentration to low concentration. Explain μ as a price, give two cases where flow goes against a concentration gradient, and connect μ equality to one of: vapour pressure, adsorption, osmosis, or cell voltage, with numbers.

## Self-report

Answer briefly and honestly; this guides the next sprint and is not graded for correctness.

- Which topic (1–8) was hardest, and what exactly was hard: the concept, the algebra, the signs, or knowing which formula applies?
- Which calculation question took longest, and where did you get stuck, if anywhere?
- Rate your confidence from 1 (guessing) to 5 (could teach it) for: writing Z with degeneracy; derivatives of ln Z for U, C_V, p; two-level and oscillator models; grand canonical occupancy and μ.
- Did any misconception box describe an error you actually held at the start? Which one?
- How long did the sprint take you, roughly, and were the topic sizes right for one sitting each?
