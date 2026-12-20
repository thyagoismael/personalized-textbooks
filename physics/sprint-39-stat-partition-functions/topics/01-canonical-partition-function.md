# Topic 1 — The Canonical Partition Function Z

A small electronic device sits on a bench at 300 K. Inside it, one impurity atom can be in a ground state of energy 0 or an excited state 0.10 eV higher. It constantly exchanges energy with the surrounding crystal, which acts as a heat reservoir. How often is it excited? The Boltzmann distribution from the last sprint answers this: the ratio of probabilities is exp(−ΔE/kT). But a real system has not two states but an astronomical list of them, and we need pressure, entropy, heat capacity, and free energy, not only one ratio. The partition function is the single sum that stores all of that. Compute Z once, correctly, and thermodynamics follows by differentiation. That is the practical promise of this sprint: one sum in, every macroscopic quantity out.

## The canonical ensemble and the definition of Z

An **ensemble** is a mental collection of copies of a system, each in a different microscopic state, used to compute averages. The **canonical ensemble** is the collection for a system with fixed particle number N, fixed volume V, and fixed temperature T, in thermal contact with a large reservoir. Energy is not fixed: it fluctuates as heat flows in and out. A **microstate** is one complete microscopic specification — for a quantum system, one allowed quantum state of all N particles; for a classical system, one point in phase space. Each microstate s has a definite energy E_s, which may depend on V and N because changing the box changes the allowed states.

The **canonical partition function** is defined as

Z(N, V, T) = Σ_s exp(−βE_s), where β = 1/(kT).

The sum runs over all microstates s. The factor exp(−βE_s) is the **Boltzmann factor** (or Boltzmann weight) of that microstate. k is Boltzmann's constant, 1.381 × 10⁻²³ J/K, so at 300 K, kT = 4.14 × 10⁻²¹ J = 0.0259 eV. β has units of inverse energy; βE_s is dimensionless, as an exponent must be. Z itself is dimensionless: it is a weighted count of states. The name "partition" is historical: Z is the normalising sum that partitions probability among the states, as Topic 2 makes precise.

Often many microstates share the same energy. If an energy level E_i has **degeneracy** g_i, meaning g_i distinct microstates at that energy, group them:

Z = Σ_i g_i exp(−βE_i).

Forgetting g_i is the most common bookkeeping error in this subject. A level that can be realised in three ways is three times as likely as a single state at the same energy, and Z must count it three times.

## What Z depends on, and the energy zero

Z is a function of N, V, T. Temperature enters through β. Volume enters because confinement changes energy levels: a particle in a smaller box has higher kinetic-energy levels, so its Boltzmann factors shrink. Particle number enters because more particles means more microstates and more total energy. These dependences are not decoration — Topics 3 and 4 extract pressure from the V-dependence and internal energy from the T-dependence.

Only energy differences matter for probabilities, so the zero of energy is a choice. If every E_s is shifted by a constant E₀, each Boltzmann factor gains exp(−βE₀), so Z is multiplied by exp(−βE₀). Probabilities are unchanged, because numerator and denominator gain the same factor. Free energy and internal energy shift by E₀, which is correct: they inherit the arbitrary zero. Entropy and heat capacity do not shift. When a calculation looks easier with the ground state set to zero, set it to zero — but remember that you did, if absolute energies are later compared with another system using a different zero.

Two limits build intuition. At very low T, β is huge, every excited state is suppressed by exp(−βΔE), and Z approaches g₀ exp(−βE₀): only the ground state survives. At very high T, β → 0, every Boltzmann factor approaches 1, and Z approaches the total number of microstates — if that number is finite. For systems with infinitely many states, such as an oscillator or a gas, Z grows without bound as T rises, because ever higher states become accessible. In both limits Z behaves like an effective number of thermally accessible states, weighted by how accessible each one is. At βΔE = 1, a state one step up counts as e⁻¹ = 0.37 of a state; at βΔE = 5, as 0.0067, almost nothing.

## Factorisation: independent parts multiply

If a system consists of two independent parts A and B, with total energy E = E_A + E_B and every combination of states allowed, then the sum factorises:

Z = Z_A × Z_B.

The reason is plain algebra: Σ_{a,b} exp(−β(E_a + E_b)) = [Σ_a exp(−βE_a)] [Σ_b exp(−βE_b)]. This is the workhorse of the subject. For N independent, distinguishable particles each with single-particle partition function z, Z_N = z^N. For identical indistinguishable particles, counting each physical arrangement once requires dividing by N!, giving Z_N = z^N/N! in the classical limit; Topic 6 shows why that factor is not optional, because without it entropy fails to scale correctly with system size. Taking logarithms converts products into sums: ln Z = ln Z_A + ln Z_B. Since free energy is −kT ln Z (Topic 3), free energies of independent parts add, as extensive quantities should. Whenever you see ln Z, think "extensive quantity in disguise."

For a classical system the sum over microstates becomes an integral over positions and momenta, divided by h³ᴺ N! to make it dimensionless and avoid overcounting identical particles, where h is Planck's constant. We will not need the full machinery; Topic 6 uses its result for a gas. The point to keep is that Z is always a sum or integral of Boltzmann factors over everything the system could be doing.

> **Misconception:** "Z is a probability, so it must be at most 1." No. Z is an unnormalised weighted count and is usually enormous — for a mole of gas, ln Z is of order 10²⁴. Probabilities are Boltzmann factors divided by Z (Topic 2), and those are at most 1. A Z below 1 usually just means the energy zero was placed above the ground state.

> **Misconception:** "The sum is over energy levels, so degeneracy is a detail." Degeneracy is often the whole physics. Entropy, mixing, and the N! factor all come from counting how many microstates share an energy. Dropping g_i silently changes the system you are describing.

## Worked checks

**Check 1 — three levels.** Levels at 0, ε, 2ε, each non-degenerate, with βε = 1. Z = 1 + e⁻¹ + e⁻² = 1 + 0.368 + 0.135 = 1.503. The ground state therefore carries probability 1/1.503 = 0.665 (Topic 2). Limiting cases: βε → 0 gives Z → 3, all states equal; βε → ∞ gives Z → 1, ground state only. Both correct.

**Check 2 — degeneracy.** Ground level non-degenerate at 0, excited level threefold degenerate at ε, βε = 1. Z = 1 + 3e⁻¹ = 1 + 1.104 = 2.104. Despite the energy penalty, the excited level in total is now more probable than the ground state: 1.104/2.104 = 0.525 against 0.475. Counting states beat the Boltzmann penalty. This competition between energy and multiplicity is statistical mechanics in one line.

**Check 3 — shifting the zero.** Same three levels as Check 1, but energies measured from the middle level: −ε, 0, +ε. Z′ = e¹ + 1 + e⁻¹ = 2.718 + 1 + 0.368 = 4.086. Ratio Z′/Z = 4.086/1.503 = 2.718 = e¹, exactly the predicted factor exp(−βE₀) with E₀ = −ε. Probabilities: ground 2.718/4.086 = 0.665, unchanged. The check passes.

## Calculation exercises

1. A system has levels 0 and ε, with βε = 2. Compute Z and the ground-state probability 1/Z.
2. Levels 0, ε, 2ε with degeneracies 1, 2, 1 and βε = 0.5. Compute Z.
3. At what βε does a two-level system (0, ε) have Z = 1.5? What is T if ε = 0.050 eV? Use kT = 0.0259 eV at 300 K to scale.
4. Two independent two-level systems, each Z₁ = 1 + e⁻¹. Compute Z for the pair directly from the four combined states and confirm it equals Z₁².
5. A level at energy 3kT has degeneracy 10; the ground level at 0 has degeneracy 1. Compare their total weights g exp(−βE). Which dominates?
6. N = 100 independent distinguishable particles, each z = 2.0. Compute ln Z_N. Repeat with the 1/N! correction using ln(100!) ≈ 363.7, and state ln Z_N then.
7. Ground state energy E₀ = −0.50 eV, no excited states accessible. Write Z at 300 K in the form exp(a) and give a. Why is Z huge yet harmless?
8. A system has 1000 microstates all at energy 0 and one microstate at energy 5kT. Compute Z and the probability of the high state.

## Essay prompts

1. Explain to a shopkeeper what Z counts, using shelves and weights rather than equations. Why can Z be far larger than 1 while no probability exceeds 1?
2. "Choosing the energy zero changes Z, so Z is arbitrary and useless." Attack this claim: what changes, what does not, and why is the change exactly the right one?
3. Why does factorisation Z = Z_A Z_B require independence? Give a concrete coupled system where it fails, and say what goes wrong in the algebra.

## Solutions

1. Z = 1 + e⁻² = 1 + 0.135 = 1.135. Ground probability 1/1.135 = 0.881. Check: βε = 2 means the excited state is suppressed but not negligible.
2. Z = 1 + 2e⁻⁰·⁵ + e⁻¹ = 1 + 2(0.607) + 0.368 = 1 + 1.213 + 0.368 = 2.581.
3. 1 + e^(−βε) = 1.5 gives e^(−βε) = 0.5, βε = ln 2 = 0.693. So kT = ε/0.693 = 0.0722 eV, and T = 300 × 0.0722/0.0259 ≈ 836 K.
4. Combined energies 0, ε, ε, 2ε with βε = 1: Z = 1 + 2e⁻¹ + e⁻² = 1 + 0.736 + 0.135 = 1.871. Z₁² = 1.368² = 1.871. Equal, as factorisation requires. Note the doubly-counted middle energy: degeneracy appeared by itself.
5. Excited weight 10e⁻³ = 10 × 0.0498 = 0.498, against ground weight 1. Ground still dominates, but only two-to-one despite a 3kT penalty, because of the factor 10. Degeneracy 21 would flip the result.
6. ln Z_N = 100 ln 2 = 69.3. With 1/N!: 69.3 − 363.7 = −294.4, so Z_N = e^(−294), tiny. That is fine: identical-particle counting removes a huge overcount, and only ln Z differences and derivatives are physical.
7. Z = exp(0.50/0.0259) = exp(19.3) ≈ 2.4 × 10⁸. Harmless because probabilities divide by Z; a large Z from a negative ground energy simply records that the zero sits 0.50 eV above the actual state.
8. Z = 1000 + e⁻⁵ = 1000.0067. High-state probability = 0.0067/1000.0067 ≈ 6.7 × 10⁻⁶. Multiplicity of the ground manifold buries the single high state.

## Summary

The canonical partition function Z(N, V, T) = Σ_s exp(−βE_s), with β = 1/(kT), is a Boltzmann-weighted count of all microstates at fixed N, V, T, with degeneracies counted explicitly. Shifting the energy zero multiplies Z by a known factor and changes no probability. Independent parts factorise, Z = Z_A Z_B, so ln Z adds like an extensive quantity. You can now write Z for small level schemes, handle degeneracy and zero shifts, and factorise independent subsystems. Forward: Topic 2 turns Z into probabilities and average energies, the first macroscopic output.
