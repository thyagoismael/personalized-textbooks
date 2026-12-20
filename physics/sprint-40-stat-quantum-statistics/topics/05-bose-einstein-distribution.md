# Topic 5 — The Bose-Einstein Distribution

A laser is, statistically speaking, an occupation-number runaway: one mode of the electromagnetic field accumulates an astronomical number of photons in exactly the same state, and every additional photon makes the next emission into that mode more likely. Fermions forbid this absolutely. Bosons encourage it. The Bose-Einstein distribution is the formula behind the encouragement, and it differs from Fermi-Dirac by a single sign — the most consequential sign in statistical mechanics.

Bosons have integer spin and unlimited occupation per state: n = 0, 1, 2, 3, ... (Topic 1). Repeat the grand-canonical derivation of Topic 2 with all n allowed. The weights for a state of energy ε are exp(−n(ε−μ)/k_B T) for n = 0, 1, 2, ..., a geometric series. Summing it and computing the average occupation gives:

$$ ⟨n⟩ = 1 / (exp((ε−μ)/k_B T) − 1) $$

The **Bose-Einstein distribution**. Compare Fermi-Dirac: same form, +1 instead of −1. That sign encodes exclusion versus bunching. Everything else — temperature, chemical potential, the method — is identical. If you can derive one, you can derive both, and you should be able to: weights, geometric series, average. The series converges only if exp(−(ε−μ)/k_B T) is less than 1, i.e. μ is less than ε for every state, in particular μ ≤ ε_min, the lowest single-particle energy. If μ tried to exceed the ground-state energy, the average occupation of that state would diverge or go negative — the mathematics announcing that something macroscopic happens. That something is Bose-Einstein condensation, Topic 7. For fermions no such constraint bites, because occupation is capped at 1 and μ can sit deep inside the sea.

## Reading the function

Let x = (ε−μ)/k_B T as before. For large x, ⟨n⟩ ≈ exp(−x): the Boltzmann tail again. Bosons, fermions, and classical particles all agree in the tail, where occupation is far below 1 and double occupancy is rare. The statistics differ where occupation is of order 1 or more. At x = 2, ⟨n⟩ = 1/(e²−1) = 0.157, versus Fermi-Dirac 0.119 and Boltzmann e⁻² = 0.135: bosons above classical, fermions below, as bunching and exclusion require. At x = 1: Bose-Einstein 0.582, Boltzmann 0.368, Fermi-Dirac 0.269. At x = 0.5: 1.54. At x = 0.1: 9.51. As x → 0, ⟨n⟩ ≈ 1/x = k_B T/(ε−μ), diverging. A bosonic state at energy close to μ holds many particles; a state exactly at μ would hold infinitely many in this idealised average, signalling condensation into the ground state when μ reaches ε_min.

There is no half-occupation definition of μ for bosons. μ is still the energy cost of adding a particle, but for bosons it is pinned at or below the ground-state energy. Two important cases have μ = 0 exactly: photons and phonons, particles whose number is not conserved. Creating a photon costs energy ε but there is no fixed photon budget to enforce; equilibrium minimises free energy with respect to photon number, giving μ = 0. That single fact, inserted into Bose-Einstein, produces the Planck spectrum in Topic 6. For a gas of atoms, number is conserved, μ adjusts to fit N particles into the states, and μ rises toward the ground-state energy as T falls. Topic 7 follows that adjustment to its limit.

Fluctuations deserve one paragraph, because they are where bunching becomes directly visible. For a bosonic mode, the variance of n is ⟨n⟩(⟨n⟩+1): fluctuations are as large as the mean itself when ⟨n⟩ is large. Thermal light therefore arrives in clumps — photon bunching, measured in Hanbury Brown–Twiss interferometry — while laser light, in a coherent state, has Poisson fluctuations, variance equal to mean. Established fact: thermal photons bunch, fermions antibunch. Interpretation caution: "bosons attract each other" is a summary of counting, not a force. An ideal Bose gas has no interactions at all, yet bunches. Do not invent a potential to explain a combinatorial effect.

## Density of states, again

As with fermions, measurable quantities need ⟨n(ε)⟩ times the density of states g(ε), integrated. For massive bosons in a box, g(ε) ∝ √ε, same as electrons. For photons, ε = pc and g(ε) ∝ ε² (Topic 6). The √ε vanishing at low energy matters enormously in Topic 7: even though ⟨n⟩ diverges as ε → μ, the number of low-energy states shrinks, and whether the excited states can hold all the particles decides if condensation occurs. In three dimensions they cannot below a critical temperature; in two dimensions, for a uniform ideal gas, they can at any T above zero, so no true condensation — a result worth knowing before believing claims about exotic films. Dimension and density of states are not decoration; they decide phases of matter.

A worked comparison table is the fastest way to internalise the three statistics. At x = 0.1, 0.5, 1, 2, 5: Bose-Einstein gives 9.51, 1.54, 0.582, 0.157, 0.0068. Boltzmann gives 0.905, 0.607, 0.368, 0.135, 0.0067. Fermi-Dirac gives 0.475, 0.378, 0.269, 0.119, 0.0067. Read across: at x = 5 all three agree to two significant figures; at x = 0.1 they differ by a factor of 20. Quantum statistics is a low-x phenomenon: states near or below μ, densely occupied. High-energy tails are classical in every system. This is why Topic 8's criterion for "when quantum statistics matters" is about occupation, not about the particle's name.

> **Misconception:** "Bosons all pile into the ground state at any temperature, since occupation diverges at ε = μ." The divergence is at ε = μ, and μ is below the ground-state energy at ordinary temperatures for a conserved gas, so no state actually sits at the divergence. Only when cooling drives μ up to the ground-state energy does macroscopic occupation begin. At room temperature, a dilute Bose gas is classical and uncondensed; helium-4 condenses only below 2.17 K.

> **Misconception:** "Photons have μ = 0 because they are massless." Mass is not the reason. Phonons, also effectively massless, have μ = 0 for the same reason: number not conserved. A massive boson gas with conserved number, like rubidium atoms in a trap, has μ below zero (taking ground energy as zero) adjusting to fit N. If photon number were conserved, μ would adjust too. Conservation law first, mass second.

## Worked checks

**Check 1 — occupation numbers.** T = 300 K, μ = 0 (photons), state energy ε = k_B T = 0.0259 eV: x = 1, ⟨n⟩ = 0.582. At ε = 0.10 eV: x = 3.86, ⟨n⟩ = 1/(e^3.86−1) = 0.0215, nearly the Boltzmann value e^(−3.86) = 0.0210. At ε = 0.00259 eV (x = 0.1): ⟨n⟩ = 9.51. Low-energy photon modes at room temperature are highly occupied; that is the classical-wave regime of radio engineering, where Bose-Einstein with ⟨n⟩ ≈ k_B T/ε reproduces equipartition per mode. Check: energy per mode ε⟨n⟩ ≈ k_B T, the classical result. Quantum formula, classical limit, consistent.

**Check 2 — the (n+1) enhancement.** Emission into a mode with n photons is enhanced by (n+1) over emission into an empty mode (Topic 1). A laser mode with n = 10¹⁰ gives enhancement 10¹⁰: stimulated emission utterly dominates spontaneous. Conversely, absorption is proportional to n. The balance of these rates in thermal equilibrium is one route to deriving the Bose-Einstein mean; Einstein's 1917 argument along these lines also predicted stimulated emission before lasers existed. Established history, and a good example of a distribution formula forcing a new physical process.

**Check 3 — μ constraint.** Suppose a boson gas has ground-state energy 0 and someone proposes μ = +0.01 eV at 300 K. Then for the ground state x = −0.01/0.0259 = −0.386, and ⟨n⟩ = 1/(e^(−0.386)−1) = 1/(−0.32) = −3.1. Negative occupation is nonsense; the proposal is impossible in equilibrium. μ ≤ 0 is a hard constraint, and μ → 0 is the condensation threshold. Checking the sign of the denominator is a one-second sanity test for any Bose-Einstein calculation.

**Check 4 — fluctuations.** A thermal mode with ⟨n⟩ = 9.51 has standard deviation √(⟨n⟩(⟨n⟩+1)) = √(9.51 × 10.51) = 10.0, larger than the mean. A fermionic state with f = 0.475 has standard deviation √(f(1−f)) = 0.50, the maximum possible for a 0/1 variable. Bosonic modes are wildly fluctuating; fermionic states are bounded. Detector noise calculations in optics and radio astronomy live on this distinction.

Engineering stakes: laser design, LED and solar-cell detailed balance, black-body calibration sources, cryogenic phonon heat conduction, and Bose-Einstein condensate sensors all use this distribution directly. The μ = 0 case is the workhorse; the conserved-number case is the frontier. Know which one your problem is before touching a calculator: is particle number fixed by preparation, or free to adjust to equilibrium?

## Calculation exercises

1. Compute ⟨n⟩ for x = 0.2, 1.0, and 3.0. Compare each with the Boltzmann value e^(−x) and state the percentage difference.
2. For photons at T = 5800 K (solar surface), compute ⟨n⟩ for a mode with ε = 2.48 eV (wavelength 500 nm; k_B T = 0.500 eV). Compare with Boltzmann.
3. A bosonic state has ⟨n⟩ = 2.0. Find x = (ε−μ)/k_B T. Repeat for ⟨n⟩ = 0.10.
4. Show that for x much smaller than 1, ⟨n⟩ ≈ 1/x − 1/2, and evaluate the approximation at x = 0.1 against the exact 9.51.
5. A mode contains n = 10⁶ photons. Compare stimulated emission enhancement (n+1) with spontaneous emission (the 1). What fraction of emission into the mode is spontaneous?
6. An ideal Bose gas has μ = −0.0050 eV at T = 300 K, ground-state energy 0. Compute ground-state occupation. Repeat at T = 30 K with the same μ. What does the comparison suggest about μ as T falls at fixed N?
7. Compute the standard deviation of n for a thermal bosonic mode with ⟨n⟩ = 0.582 (x = 1) and with ⟨n⟩ = 100. Compare each with the mean.
8. Two statistics, one state: at x = 0.5, compute Bose-Einstein, Boltzmann, and Fermi-Dirac occupations and rank them. Explain the ranking in one sentence each.

## Essay prompts

1. Explain to a shopkeeper why a laser beam is not just "very bright torchlight", using occupation numbers and the (n+1) rule, and why electrons could never do the same trick.
2. "Bosons attract each other; that is why they bunch." Attack this as a mechanism while defending it as a summary. What would an attractive force predict that ideal-gas bunching does not?
3. Why does μ = 0 for photons but not for rubidium atoms in a trap? Trace the answer to a conservation law, and say what would change if photon number were conserved in a cavity.

## Solutions

1. x = 0.2: ⟨n⟩ = 1/(e^0.2−1) = 4.52; Boltzmann 0.819; Bose-Einstein is 452% larger. x = 1.0: 0.582 vs 0.368, 58% larger. x = 3.0: 0.0524 vs 0.0498, 5% larger. Convergence in the tail, divergence at small x, exactly as the table promised.
2. x = 2.48/0.500 = 4.96. ⟨n⟩ = 1/(e^4.96−1) = 0.00705. Boltzmann e^(−4.96) = 0.00700. Difference under 1%: visible photons from the Sun are in the Boltzmann tail per mode, even though the spectrum as a whole is Planckian. Occupation per mode is small; there are just very many modes.
3. ⟨n⟩ = 2 gives e^x = 1.5, x = 0.405. ⟨n⟩ = 0.10 gives e^x = 11, x = 2.40. Inverting the formula is a standard move; check by substitution.
4. e^x ≈ 1 + x + x²/2, so 1/(e^x−1) ≈ 1/(x + x²/2) ≈ (1/x)(1 − x/2) = 1/x − 1/2. At x = 0.1: 10 − 0.5 = 9.5, against exact 9.51. The 1/x term is the classical equipartition limit, ε⟨n⟩ → k_B T.
5. Enhancement factor 10⁶+1 ≈ 10⁶. Spontaneous fraction = 1/(n+1) ≈ 10⁻⁶. In a running laser, essentially all emission into the lasing mode is stimulated; spontaneous emission is the seed and the noise, not the output.
6. At 300 K: x = 0.0050/0.0259 = 0.193, ⟨n_0⟩ = 1/(e^0.193−1) = 4.70. At 30 K, k_B T = 0.00259 eV, x = 1.93, ⟨n_0⟩ = 0.169. At fixed μ, cooling empties the ground state; but at fixed N, μ must rise toward 0 as T falls to keep the particles somewhere. That forced rise is the road to condensation.
7. ⟨n⟩ = 0.582: σ = √(0.582 × 1.582) = 0.96, larger than the mean. ⟨n⟩ = 100: σ = √(100 × 101) = 100.5, essentially equal to the mean. Thermal bosonic modes always fluctuate at order 100%. Contrast a laser's Poisson σ = √100 = 10.
8. x = 0.5: Bose-Einstein 1.54, Boltzmann 0.607, Fermi-Dirac 0.378. Bosons bunch above classical; fermions are excluded below classical; Boltzmann is the no-correlation reference. The ordering BE > MB > FD holds at every x.

## Summary

The Bose-Einstein mean occupation ⟨n⟩ = 1/(exp((ε−μ)/k_B T)−1) differs from Fermi-Dirac by one sign, with unlimited occupation, divergence as ε approaches μ, the constraint μ ≤ ε_min, and μ = 0 when particle number is not conserved, as for photons and phonons. Tails are Boltzmann-like; small-x states bunch, fluctuate strongly, and enable lasers. You can now compute occupations, invert the formula, check the μ constraint, and distinguish conserved from non-conserved boson systems. Forward: Topic 6 applies μ = 0 bosons to photons and derives the black-body spectrum that started quantum physics.
