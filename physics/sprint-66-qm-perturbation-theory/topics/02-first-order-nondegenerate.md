# Topic 2 — First-Order Corrections for Nondegenerate Levels

Raise one half of a particle's box floor by a small step V_0, much less than the level spacing. The particle spends half its time, on average, over the raised half. Its energy should rise by about V_0/2. First-order perturbation theory turns that intuition into an exact formula: the first-order energy shift is the average of the perturbation in the unperturbed state. This topic derives it, and the companion formula for how the state itself changes.

## Derivation in four lines

Start from the expansions of Topic 1. Insert H = H_0 + λ H', E_n = E_n⁰ + λ E_n¹ + …, |n⟩ = |n⁰⟩ + λ |n¹⟩ + … into H |n⟩ = E_n |n⟩. Collect the terms proportional to λ¹:

$$ H_0 |n¹⟩ + H' |n⁰⟩ = E_n⁰ |n¹⟩ + E_n¹ |n⁰⟩ $$

Take the inner product with ⟨n⁰|. Since H_0 is Hermitian, ⟨n⁰| H_0 = E_n⁰ ⟨n⁰|, so the first term on the left cancels the first term on the right. What survives is the central result of this topic:

$$ E_n¹ = ⟨n⁰| H' |n⁰⟩ $$

The **first-order energy correction** is the **expectation value** of H' in the unperturbed state. If H' is a potential-energy function V'(x), this is ∫_{−∞}^{∞} |ψ_n⁰(x)|² V'(x) dx: the perturbation averaged over where the particle actually is. That is exactly the box-floor intuition, made precise. Note what did not enter: no other states, no denominators, no degeneracy problem yet, as long as state n is **nondegenerate**, alone at its energy.

## The first-order state correction

Now take the inner product of the same λ¹ equation with ⟨m⁰|, for m ≠ n. The H_0 term gives E_m⁰ ⟨m⁰|n¹⟩. Rearranging:

$$ ⟨m⁰|n¹⟩ = ⟨m⁰|H'|n⁰⟩ / (E_n⁰ − E_m⁰) $$

So the corrected state is:

$$ |n⟩ ≈ |n⁰⟩ + Σ_{m≠n} [ ⟨m⁰|H'|n⁰⟩ / (E_n⁰ − E_m⁰) ] |m⁰⟩ $$

Read it physically. H' mixes in every other state m. The mixing amplitude is the coupling matrix element divided by the energy gap. Nearby levels mix most. Distant levels barely mix. This is Topic 1's smallness criterion in formula form: perturbation theory works when every amplitude in the sum is much smaller than 1. If some E_m⁰ equals E_n⁰, the denominator vanishes. That divergence is the method telling you the state was degenerate and you used the wrong tool. Topic 4 is the right tool.

The corrected state is normalized only up to second order, which is consistent: you are keeping first-order accuracy. The probability of finding the system in state m, if it started in perturbed state n, is the square of the mixing amplitude, a second-order small quantity.

## Symmetry does half the work

Before computing any integral, ask whether symmetry kills it. If ψ_n⁰ has definite **parity**, even or odd under x → −x, then |ψ_n⁰|² is even. If H' is an odd function of x, like e E x, the integrand is odd and E_n¹ = 0. This is why the hydrogen ground state has no first-order Stark shift, Topic 7, and why a symmetric well with a linear tilt has no first-order shift. Zero is an answer, and getting it by symmetry in one line beats a page of integration.

Selection rules generalize this. Matrix elements ⟨m|H'|n⟩ vanish unless the parities and angular momenta of m, n, and H' are compatible. In practice: check parity first, then compute what survives. Half of perturbation theory is knowing which integrals are zero before touching them.

## A warning about wavefunctions versus energies

Energies are forgiving; states are not. E_n¹ needs only the unperturbed state. But an observable computed from the corrected state picks up first-order changes through the admixture, even when the energy shift is second order. The Stark effect is the standard case: ground-state energy shifts at second order in E, but the induced dipole moment, a property of the state, is first order in E. Do not conclude "nothing happens at first order" from E_n¹ = 0. The state may already have changed.

> **Misconception:** "E_n¹ = ⟨n|H'|n⟩ means I should use the corrected wavefunction in the average." Wrong, and it double-counts. The formula is exact at first order precisely with the unperturbed state. Using the corrected state changes the result only at second order, which belongs to E_n², Topic 3. Order discipline: each formula uses inputs of the order it claims, no more.

## Worked examples

**Example 1 — step in a box.** Infinite well, width a, states ψ_n = √(2/a) sin(nπx/a). Perturbation: H' = V_0 for x > a/2, zero for x < a/2. Then E_n¹ = ∫_{a/2}^{a} (2/a) sin²(nπx/a) V_0 dx = V_0/2, for every n. The particle spends half its probability in each half, by symmetry of sin². Check: V_0 = 0.10 eV gives a 0.050 eV shift. Against a 1 eV spacing, ratio 0.05, first order is trustworthy.

**Example 2 — delta bump.** Same well, H' = α δ(x − a/2), a narrow bump at the centre, α with units energy × length. E_n¹ = α |ψ_n(a/2)|² = α (2/a) sin²(nπ/2). For n = 1: 2α/a. For n = 2: zero, because ψ_2 has a node at the centre. The bump sits where the n = 2 particle never is, so at first order it does nothing. Check units: α/a is energy, correct. This node argument is the fastest sanity check in the subject: a perturbation where the probability density vanishes cannot shift the energy at first order.

**Example 3 — stiffened oscillator.** Oscillator, frequency ω_0, perturbation H' = (1/2) δk x² with δk small. E_0¹ = (1/2) δk ⟨x²⟩_0, and ⟨x²⟩_0 = (h/(2π))/(2 m ω_0). With m ω_0² = k, this gives E_0¹ = (h/(2π)) ω_0 × δk/(4k). Exact answer: ground energy (1/2)(h/(2π)) ω with ω = ω_0 √(1 + δk/k) ≈ ω_0 (1 + δk/(2k)). Shift: (1/2)(h/(2π)) ω_0 × δk/(2k) = (h/(2π)) ω_0 δk/(4k). Exact match. First order reproduces the exact expansion. It always does, when the split is honest; that is a check on your algebra, not a coincidence.

## Calculation exercises

1. Infinite well width a, H' = V_0 x/a, a linear ramp. Compute E_n¹ for general n. Use ⟨x⟩ = a/2 by symmetry, or integrate.
2. Same well, H' = α δ(x − a/4). Compute E_1¹ and E_2¹ in terms of α and a.
3. Harmonic oscillator ground state, H' = b x⁴. Given ⟨x⁴⟩_0 = 3 [(h/(2π))/(2 m ω_0)]², write E_0¹. State the units b must have.
4. Oscillator, H' = c x, a constant force term. Show E_n¹ = 0 for all n by parity. What does the exact solution do instead? Hint: completing the square shifts the equilibrium position.
5. Two unperturbed levels at 0 and 2.0 eV are coupled by ⟨2|H'|1⟩ = 0.10 eV. Estimate the admixture amplitude of state 2 in corrected state 1, and the probability.
6. Hydrogen ground state, H' = e E z. Argue E_1¹ = 0 without integrating. Which symmetry, and what is even, what is odd?
7. A particle in a box, a = 1 nm, E_1⁰ = 0.376 eV, gets H' = V_0 for x > a/2 with V_0 = 0.020 eV. Compute E_1 to first order and the ratio of shift to gap E_2 − E_1.
8. State n has E_n¹ = 0 but ⟨m|H'|n⟩ ≠ 0 for some m. Give two distinct physical consequences that still occur, and their order in H'.

## Essay prompts

1. Explain E_n¹ = ⟨n⁰|H'|n⁰⟩ to an engineer as an averaging statement. Where does the weighting come from, and when does the average mislead?
2. The state correction has energy gaps in denominators. Explain physically why near-degenerate states mix strongly, and connect it to resonance in classical driven systems.
3. "Symmetry does half the work." Give two examples from this topic where a parity argument replaces an integral, and state the general habit this teaches for calculations.

## Solutions

1. E_n¹ = (V_0/a) ⟨x⟩_n. For sin² states in a symmetric well, ⟨x⟩ = a/2 for all n. So E_n¹ = V_0/2. Same as the step, different perturbation, same average. First order sees only the average; differences appear at second order.
2. E_n¹ = α (2/a) sin²(nπ/4). n = 1: sin²(π/4) = 1/2, so E_1¹ = α/a. n = 2: sin²(π/2) = 1, so E_2¹ = 2α/a. The n = 2 state has an antinode at a/4.
3. E_0¹ = 3b [(h/(2π))/(2 m ω_0)]². Units: b x⁴ is energy, so b has units energy/length⁴, for example eV/nm⁴ or J/m⁴.
4. |ψ_n|² is even, x is odd, integrand odd, integral zero. Exactly: (1/2) m ω_0² x² + c x = (1/2) m ω_0² (x + c/(m ω_0²))² − c²/(2 m ω_0²). Every level shifts down by c²/(2 m ω_0²), a second-order effect in c, and the states shift position. First-order energy zero, real physics present. Topic 3 computes this shift by sum over states.
5. Amplitude = 0.10/(0 − 2.0) = −0.050. Probability = 0.0025, a quarter of a percent. Small mixing, method healthy.
6. Ground state ψ_100 depends only on r, even under z → −z. H' = e E z is odd. Integrand |ψ|² z is odd in z, integral over symmetric space zero. No first-order shift; the atom has no permanent dipole moment.
7. E_1 ≈ 0.376 + 0.010 = 0.386 eV. Gap E_2 − E_1 = 3 × 0.376 = 1.13 eV. Ratio 0.010/1.13 ≈ 0.009. First order accurate to roughly a percent of the shift.
8. The state acquires admixture of m at first order, so observables with off-diagonal matrix elements change at first order. The energy shifts at second order through virtual transitions to m, Topic 3. Example: induced dipole in the Stark effect.

## Summary

For a nondegenerate level, E_n¹ = ⟨n⁰|H'|n⁰⟩, the perturbation averaged over the unperturbed probability density. The state mixes in other states with amplitude ⟨m|H'|n⟩/(E_n⁰ − E_m⁰): coupling over gap. Parity and selection rules kill many integrals before computation. E_n¹ = 0 does not mean nothing happens; the state still changes at first order.

**What you can now do:** compute first-order shifts for wells, oscillators, and atoms, estimate state mixing, and use parity to zero out integrals on sight.

Forward link: Topic 3 goes to second order, where levels repel each other and the ground state always shifts down.
