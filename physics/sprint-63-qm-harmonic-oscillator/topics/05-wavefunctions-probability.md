# Topic 5 — Wavefunctions, Nodes, and Probability

Measure the position of a molecule's atoms, prepared in the ground vibrational state, on many identical molecules. The results do not cluster at one separation. They form a bell curve centred on equilibrium, with a tail reaching separations the classical oscillator could never reach at that energy. This topic gives the wavefunctions behind that curve, for the ground state and above, and reads off nodes, parity, and the approach to classical behaviour at large n.

## The ground-state Gaussian

Topic 4 ended with a |0⟩ = 0. In position form, a combines x and p = −i (h/(2π)) d/dx, so a ψ₀ = 0 becomes a first-order differential equation:

$$ (x + ((h/(2π))/(m ω)) d/dx) ψ₀ = 0 $$

Rearrange: dψ₀/dx = −(m ω/(h/(2π))) x ψ₀. The function whose derivative is −(constant) x times itself is a Gaussian. Normalising so ∫_{−∞}^{∞} |ψ₀|² dx = 1:

$$ ψ₀(x) = (m ω/(π (h/(2π))))^(1/4) exp(−m ω x²/(2 (h/(2π)))) $$

Define the length scale x_zp = √((h/(2π))/(2 m ω)) from Topic 3. Then ψ₀ is a Gaussian with position spread σ_x = x_zp, peaked at x = 0, decaying smoothly, never exactly zero at any finite x. Probability density |ψ₀|² is also Gaussian, variance x_zp². About 68% of measurements fall within ±x_zp, about 95% within ±2 x_zp.

Compare the classical turning point. At E₀ = (1/2) h f, (1/2) m ω² A² = (1/2)(h/(2π)) ω gives A = √2 x_zp ≈ 1.41 x_zp. Probability of finding the particle beyond ±A, in the **classically forbidden region**, is the Gaussian tail beyond 1.41 standard deviations, about 16%. Not a rare correction: one measurement in six finds the ground-state oscillator where classical physics says it cannot be, with negative classical kinetic energy. This is tunnelling into the parabola's walls, the same physics as barrier penetration in PHYS-062, here with soft walls. The wavefunction decays there rather than stopping, because the Schrödinger equation in a forbidden region gives decaying exponentials, not zero.

## Excited states and Hermite polynomials

Applying a† repeatedly to ψ₀ generates all wavefunctions. Each is a polynomial times the same Gaussian:

$$ ψ_n(x) = (polynomial of degree n in x) × exp(−m ω x²/(2 (h/(2π)))) $$

The polynomials are the **Hermite polynomials**. With the dimensionless variable ξ = x/(√2 x_zp), the first few, up to normalisation constants, are:

- n = 0: 1. No nodes. Even parity.
- n = 1: 2ξ. One node at x = 0. Odd parity.
- n = 2: 4ξ² − 2. Two nodes, symmetric. Even parity.
- n = 3: 8ξ³ − 12ξ. Three nodes. Odd parity.

A **node** is a point where ψ = 0, so probability density vanishes. State n has exactly n nodes. This matches the general rule from PHYS-062: higher energy, more oscillation, more nodes, shorter local wavelength. **Parity** is behaviour under x → −x: ψ_n(−x) = (−1)ⁿ ψ_n(x). Even n states are symmetric, odd n antisymmetric. Parity is conserved by the symmetric parabola, and it controls selection rules in Topic 6: an operator odd in x, like x itself, connects states of opposite parity, so Δn must be odd; combined with ladder algebra, Δn = ±1 exactly.

Probability density |ψ_n|² has n + 1 humps separated by nodes. For n = 1, density is zero at the centre, where the classical oscillator moves fastest and spends least time, and peaks at x = ±√2 x_zp. The pattern is what matters: quantum probability avoids the centre in odd states and piles toward the turning points as n grows.

## Correspondence: large n looks classical

Classically, the oscillator spends most time near turning points, where it moves slowly. Its probability density, fraction of time spent near x, is:

$$ P_cl(x) = 1/(π √(A² − x²)),   |x| < A $$

This diverges at x = ±A and is smallest at the centre. Quantum |ψ_n|² for large n, say n = 50, oscillates rapidly with 51 humps, but the envelope of the humps follows P_cl, largest near turning points, smallest at centre, with small tails beyond. Averaged over any detector resolution coarser than the hump spacing, quantum and classical probabilities agree. This is the **correspondence principle**: quantum predictions approach classical ones at large quantum numbers, here visibly, hump by hump.

The ground state is the opposite extreme: quantum probability peaks at the centre, classical probability at that energy would peak at the turning points. Small n is where quantum behaviour is most unclassical, which is why ground-state cooling matters for quantum technology and why molecules at room temperature, mostly n = 0 for vibration, are quantum objects in that degree of freedom.

## Expectation values from wavefunctions

The **expectation value** ⟨x⟩ = ∫_{−∞}^{∞} x |ψ_n|² dx vanishes for every n, by parity: integrand is odd, integration symmetric. ⟨x²⟩ = x_zp² (2n + 1), as derived algebraically in Topic 4. Wavefunction and ladder methods agree, as they must; choose whichever is faster. For probabilities in an interval, integrate |ψ|² over that interval. For the ground state those are Gaussian integrals, tabulated as the error function. Within ±x_zp: 68%. Within ±A = ±√2 x_zp: 84%, leaving the 16% forbidden tail above. Within ±2 x_zp: 95%.

Momentum-space wavefunction is also Gaussian for n = 0, width σ_p = (h/(4π))/x_zp, saturating uncertainty. For excited states it has the same Hermite structure. Position and momentum distributions are Fourier transforms of each other; narrow in one means broad in the other. The oscillator is symmetric between x and p in a way the square well is not, another consequence of the parabola's special shape.

> **Misconception:** "The wavefunction shows the particle smeared out like a cloud of matter, so measuring position finds a piece of it." Wrong. Each measurement finds the whole particle at one position. |ψ|² predicts the distribution of outcomes over many identical preparations. The cloud is a probability distribution, not a material density, and a single measurement does not reveal a fraction of an atom.

## Worked examples

**Example 1 — HCl ground-state probabilities.** x_zp = 7.7 × 10⁻¹² m. Probability the bond stretch |x| exceeds 1.54 × 10⁻¹¹ m, twice x_zp: about 5%. Exceeds the classical turning point √2 x_zp ≈ 1.09 × 10⁻¹¹ m: about 16%. An experiment measuring bond length distribution by scattering should see that tail. It does; vibrational wavefunctions are measured this way.

**Example 2 — node counting as diagnosis.** A measured or simulated |ψ|² shows 4 humps and 3 nodes, symmetric overall density, ψ antisymmetric. Then n = 3, energy E₃ = (7/2) h f. If f = 5.0 × 10¹³ Hz, E₃ = 3.5 × 0.207 eV ≈ 0.72 eV. Node count reads quantum number directly off a plot, no fitting needed.

**Example 3 — classical versus quantum at n = 0 and n = 50.** At n = 0, most likely position is x = 0. Classically at the same energy, least likely region is the centre. At n = 50, envelope peaks near the turning point A. From E_n = (1/2) m ω² A², A = x_zp √(4n + 2) ≈ x_zp √202 ≈ 14.2 x_zp, while σ_x = x_zp √101 ≈ 10.0 x_zp. Ratio A/σ_x = √2 always. Envelope follows classical P_cl. Same system, opposite probability shapes, decided by n.

## Calculation exercises

1. State n has 6 nodes. Give n, parity, E_n in units of h f, and number of humps in |ψ|².
2. Ground state, x_zp = 2.0 × 10⁻¹¹ m. Find classical turning point A and probability beyond ±A, using the 16% result. Probability within ±x_zp?
3. For n = 2, find σ_x in units of x_zp and turning point A in units of x_zp. Verify A/σ_x = √2.
4. ψ₁ is proportional to x exp(−x²/(4 x_zp²)). Where is |ψ₁|² maximal? Differentiate or reason. Where is it zero?
5. An oscillator wavefunction is measured to have ⟨x⟩ = 0, σ_x = 3 x_zp. What is n, assuming an energy eigenstate? What if it is a superposition?
6. Estimate fraction of time a classical oscillator spends in the central half of its range, |x| < A/2, using P_cl. Compare with ground-state quantum probability within ±A/2, where A = √2 x_zp, so interval is ±0.707 x_zp, Gaussian probability about 52%.
7. A state has E = (11/2) h f. Give n, nodes, parity, σ_x/x_zp.
8. Momentum spread in state n: σ_p = p_zp √(2n + 1) with p_zp = √(m ω (h/(2π))/2). Compute σ_x σ_p for general n and compare with h/(4π).

## Essay prompts

1. The ground state has 16% probability in the classically forbidden region. Explain why this does not violate energy conservation, what a position measurement there does to the state, and how it connects to tunnelling in PHYS-062.
2. Sketch in words |ψ|² for n = 0, 1, 2, and 50, and the classical P_cl. Explain correspondence: which features converge at large n and which, nodes and tails, never disappear?
3. Parity alternates with n. Explain why a symmetric potential forces eigenstates to have definite parity, and predict, before Topic 6, which transitions an operator proportional to x² can cause.

## Solutions

1. n = 6, even parity, E₆ = (13/2) h f = 6.5 h f, humps = 7.
2. A = √2 x_zp ≈ 2.83 × 10⁻¹¹ m. Beyond ±A: about 16%. Within ±x_zp: about 68%.
3. σ_x = x_zp √5 ≈ 2.24 x_zp. A = x_zp √(4n + 2) = x_zp √10 ≈ 3.16 x_zp. Ratio √10/√5 = √2. Correct.
4. |ψ₁|² proportional to x² exp(−x²/(2 x_zp²)). Take ln of density = 2 ln|x| − x²/(2 x_zp²); derivative 2/x − x/x_zp² = 0 gives x² = 2 x_zp², x = ±√2 x_zp. Zero at x = 0, the single node. Note peaks sit exactly at ground-state turning points, coincidence of small numbers.
5. σ_x = x_zp √(2n + 1) = 3 x_zp gives 2n + 1 = 9, n = 4. If a superposition, σ_x alone does not fix n; many mixtures give same spread. Eigenstate assumption is doing the work.
6. Classical: integral of P_cl from −A/2 to A/2 = (2/π) arcsin(1/2) = (2/π)(π/6) = 1/3, about 33%. Quantum ground state: about 52% in the same fractional interval. Quantum ground state concentrates centrally; classical concentrates at edges. Opposite shapes, as stated.
7. n + 1/2 = 11/2, n = 5. Nodes 5, odd parity, σ_x = x_zp √11 ≈ 3.32 x_zp.
8. σ_x σ_p = x_zp p_zp (2n + 1). x_zp p_zp = (h/(2π))/2 = h/(4π). So product = (h/(4π))(2n + 1), minimum at n = 0, growing with n. Excited states are not minimum-uncertainty states.

## Summary

Wavefunctions are Hermite polynomials times a universal Gaussian. State n has n nodes, parity (−1)ⁿ, n + 1 probability humps, and tails into the classically forbidden region, 16% for the ground state. Large-n probability envelopes reproduce the classical distribution peaked at turning points; the ground state peaks at the centre instead. Expectation values match ladder algebra: ⟨x⟩ = 0, σ_x = x_zp √(2n + 1).

**What you can now do:** read n, parity, and energy from a wavefunction plot; compute ground-state interval probabilities; and explain forbidden-region probability and correspondence quantitatively.

Forward link: Topic 6 asks what changes in time and under measurement: transitions, selection rules, superpositions that oscillate like classical motion, and coherent states.
