# Topic 3 — Free Energy from Z

A battery at fixed temperature can deliver only part of its internal energy as electrical work; the rest is tied up as heat that must be exchanged with the surroundings. The Helmholtz free energy F = U − TS is the part available for work at constant T and V. This topic proves the central identity of the sprint,

F = −kT ln Z,

and shows that every thermodynamic quantity is a derivative of F, hence of ln Z. Whoever can compute Z for a model can compute its equation of state, entropy, and heat capacity without further microscopic work. That is why partition functions are worth the algebra.

## Deriving F = −kT ln Z

Start from the entropy of a probability distribution, S = −k Σ_s p_s ln p_s, which generalises S = k ln Ω from the microstates sprint: if Ω states are equally likely, p_s = 1/Ω and S = k ln Ω. Insert the canonical probability p_s = exp(−βE_s)/Z, so ln p_s = −βE_s − ln Z. Then

S = −k Σ_s p_s (−βE_s − ln Z) = kβ⟨E⟩ + k ln Z = U/T + k ln Z,

using kβ = 1/T and ⟨E⟩ = U. Rearranging, U − TS = −kT ln Z. The left side is F by definition, so F = −kT ln Z. No approximation was made. Note the structure: ln Z = S/k − U/(kT), a competition between entropy, which raises ln Z, and energy, which lowers it. A system with many accessible states (large S) and low energy has large Z and very negative F: it is thermodynamically favoured, which is exactly the statement that equilibrium at fixed T, V minimises F.

Sign intuition: Z > 1 gives F < 0 relative to the chosen energy zero. Because the zero is arbitrary, the absolute F is arbitrary too; differences ΔF between states with the same zero are physical. ΔF at constant T, V is the maximum work obtainable from a change (or minimum work that must be supplied to force it). A chemical reaction, a discharging battery, a stretched rubber band: in each case −ΔF caps the useful work, and any irreversibility delivers less.

## Everything from derivatives of F

Classical thermodynamics gives, for F(T, V, N),

S = −(∂F/∂T)_{V,N},  p = −(∂F/∂V)_{T,N},  μ = (∂F/∂N)_{T,V},

where p is pressure and μ is the chemical potential, the free-energy cost of adding one particle (Topic 8). Substituting F = −kT ln Z converts each into a statement about Z. Pressure, for example, is p = kT (∂ln Z/∂V)_{T,N}: if enlarging the box increases the weighted count of states, the system pushes outward to do so. For an ideal gas ln Z contains N ln V, giving p = NkT/V immediately (Topic 6). Entropy is S = k ln Z + kT (∂ln Z/∂T)_{V,N}, equivalent to the U/T + k ln Z form above.

This is the division of labour to remember. Microscopic modelling — quantum levels, interactions, approximations — goes into computing Z. Thermodynamics then comes out by calculus, with no new assumptions. Errors in predicted pressure or heat capacity trace back to errors in the model inside Z, not to the derivative step. When a model fails against experiment, that clarity tells you where to fix it.

Because independent parts factorise, Z = Z_A Z_B, free energies add: F = F_A + F_B. F is extensive: doubling a system at fixed T and density doubles F, and correspondingly ln Z doubles. Any proposed Z whose ln Z does not scale with N is wrong or describes a system where surface or long-range effects matter; Topic 6 shows the classic case, where omitting 1/N! breaks extensivity and produces the Gibbs paradox.

## Work, equilibrium, and what F does not say

At fixed T and V, spontaneous change decreases F, equilibrium minimises F, and ΔF = 0 for a reversible change with no work extracted beyond expansion against... precisely: at constant T, V there is no expansion work, so ΔF is minus the maximum non-expansion work. At constant T and p the corresponding potential is the Gibbs free energy G = F + pV, met in earlier sprints; G = Nμ for a pure substance, which Topic 8 uses. Keep the conditions attached to each potential. F governs the bench-top situation of a sealed rigid container in a thermostat; G governs open beakers and engines exhausting to the atmosphere. Using the wrong potential for the constraints is a category error, not a small correction.

F also does not say how fast anything happens. A mixture of hydrogen and oxygen at 300 K has a large negative ΔF for forming water and sits unchanged for years without a spark, because kinetics — barriers between states — is separate from the equilibrium bookkeeping Z performs. Z counts states and weights them; it says nothing about transition rates between them. Thermodynamics from Z is a theory of destinations, not of travel time.

> **Misconception:** "F = −kT ln Z, and Z is huge, so F is hugely negative and the system can deliver enormous work." The magnitude of F depends on the arbitrary energy zero and on N. Only ΔF for a specified change, with a fixed zero, bounds work. A mole of gas has F of order −10⁵ J relative to a conventional zero and delivers nothing sitting in equilibrium, because no change is on offer.

> **Misconception:** "Entropy is k ln Z." No: S = k ln Z + U/T. The two terms are individually large and partly cancel. Forgetting U/T is equivalent to pretending all accessible states have zero energy.

## Worked checks

**Check 1 — two-level free energy.** Levels 0, ε, βε = 1: Z = 1.368, F = −kT ln 1.368 = −0.313kT = −0.313ε (since ε = kT here). Meanwhile U = 0.269ε (Topic 2), so S = (U − F)/T = (0.269 + 0.313)ε/T = 0.582k. Direct check with S = −k Σ p ln p: p₀ = 0.731, p₁ = 0.269 gives −k[0.731 ln 0.731 + 0.269 ln 0.269] = −k[−0.229 − 0.353] = 0.582k. Two routes, same entropy. Maximum possible for two states is k ln 2 = 0.693k, reached at equal populations; 0.582k is below it, as required.

**Check 2 — pressure from a volume-dependent Z.** Suppose one particle has z = aV/λ³ with a, λ independent of V (Topic 6 justifies this). For N indistinguishable particles ln Z = N ln V + terms independent of V, so p = kT ∂ln Z/∂V = NkT/V. Units: kT is energy, divided by volume gives energy/volume = pressure. The ideal-gas law has fallen out of a logarithm; no collisions were modelled.

**Check 3 — work bound.** A change at constant T, V multiplies Z by e¹⁰ per particle for N = 10²⁰ particles, i.e. Δln Z = 10²¹. Then ΔF = −kT Δln Z = −4.14 × 10⁻²¹ × 10²¹ = −4.14 J at 300 K. At most 4.14 J of work is extractable. Note the bookkeeping: microscopic factors of e¹⁰, invisible individually, become joules through Avogadro-scale N. Always convert ln Z changes to joules before judging importance.

## Calculation exercises

1. Two-level system, βε = 2. Compute Z, F/(kT), U/ε, and S/k. Compare S/k with k ln 2 limit value 0.693.
2. A system has ln Z = 50 at T = 300 K. Compute F in joules. If a change raises ln Z to 60 at the same T, what is ΔF and the maximum work obtainable?
3. Show that if Z = C V^N with C independent of V, then pV = NkT. State which derivative you used.
4. A model gives F = −NkT ln(V/V₀) − NkT ln(T/T₀) with V₀, T₀ constants. Compute p and S. (Treat N fixed.)
5. Two independent subsystems have F_A = −2.0 J and F_B = −3.0 J at the same T. What is F of the combined system, and what is Z_combined in terms of Z_A, Z_B?
6. Ground state degeneracy g₀ = 4, excited states inaccessible. Compute F and S in terms of E₀, T, k. Interpret S.
7. At constant T, V a reaction has ΔF = −50 kJ per mole of reaction. A device extracts 30 kJ of electrical work per mole. Is this allowed? What is the minimum work input to reverse the reaction?
8. ln Z for a system is 10²⁴ at 300 K. Estimate F. Then explain why this does not mean 10³ J of work is available from the equilibrium system.

## Essay prompts

1. Explain to a shopkeeper why only part of a battery's energy can become work at fixed temperature, and what the TS term represents in plain language.
2. "Compute Z and thermodynamics is just calculus." Defend this claim, then state its limits: where can the hard physics hide, and what questions does Z never answer?
3. Why must F be extensive, and what would go wrong in engineering — scaling a reactor, say — if a model's F did not double when the system doubled?

## Solutions

1. Z = 1 + e⁻² = 1.135, ln Z = 0.127, F = −0.127kT. U = p₁ε with p₁ = 0.119, so U = 0.119ε = 0.238kT. S/k = U/(kT) + ln Z = 0.238 + 0.127 = 0.365, well below 0.693 because populations are unequal (0.881/0.119).
2. F = −kT × 50 = −4.14 × 10⁻²¹ × 50 = −2.07 × 10⁻¹⁹ J. ΔF = −kT × 10 = −4.14 × 10⁻²⁰ J; maximum work obtainable is 4.14 × 10⁻²⁰ J. Tiny, because one microscopic system is involved.
3. F = −kT ln Z = −NkT ln V − kT ln C. p = −(∂F/∂V)_{T,N} = NkT/V, so pV = NkT.
4. p = −∂F/∂V = NkT/V. S = −∂F/∂T = Nk ln(V/V₀) + Nk ln(T/T₀) + Nk. Check units: Nk has units J/K, correct for entropy.
5. F = F_A + F_B = −5.0 J. Z_combined = Z_A Z_B, since F = −kT ln Z converts the sum of F into a product of Z.
6. Z = 4e^(−βE₀), F = E₀ − kT ln 4, S = k ln 4. Even at T → 0 the entropy stays k ln 4 because four ground microstates remain: residual entropy from ground-state degeneracy, realised in real materials such as ice.
7. Allowed: 30 kJ is below the 50 kJ ceiling; the missing 20 kJ is dissipated. Reversing requires at least +50 kJ input per mole, more in any real device.
8. F = −4.14 × 10⁻²¹ × 10²⁴ = −4140 J. No work is available because work is bounded by ΔF for a change, and at equilibrium no spontaneous change with ΔF < 0 remains; the large |F| reflects the zero of energy and the size of N, not a store of extractable work.

## Summary

F = −kT ln Z exactly, derived from S = −k Σ p ln p and the canonical probabilities. Entropy, pressure, and chemical potential are derivatives of F, hence of ln Z, so computing Z is the whole microscopic task and thermodynamics follows by calculus. ΔF at constant T, V bounds useful work; F is extensive because ln Z adds over independent parts. You can now convert between Z, F, S, U, and p for simple models and judge work claims against ΔF. Forward: Topic 4 differentiates ln Z with respect to temperature to get internal energy and heat capacity, including their fluctuation meaning.
