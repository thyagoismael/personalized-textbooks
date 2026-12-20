# Topic 2 — Probability, Nodes, and Expectation Values in the Well

Prepare 10,000 identical electrons, each in the ground state of a 1 nm well, and measure each position once. You will not get 10,000 copies of the same answer. Results cluster near the centre, thin out toward the walls, and never land outside. Repeat with every electron in state n = 2 and the pattern changes completely: results cluster in two humps and never land at the exact centre. The wavefunction does not predict individual outcomes. It predicts the statistics of many outcomes, exactly and testably. This topic makes that statement quantitative.

## Probability density

The **probability density** is |ψ(x)|², probability per unit length. The probability of finding the particle between x = a and x = b is the integral of |ψ|² over that interval. For the well states ψₙ = √(2/L) sin(nπx/L):

$$ |ψₙ(x)|² = (2/L) sin²(nπx/L) $$

Three properties matter. First, |ψ|² is never negative and integrates to 1 over the well: the particle is somewhere. Second, it is zero at the walls and at the n − 1 interior **nodes**, points where the particle is never found in that state, despite being found on both sides. Third, it peaks at the **antinodes**, centres of the arches. A classical bouncing particle, by contrast, spends equal time everywhere if it moves at constant speed, so its position distribution is flat, 1/L. Quantum distributions are lumpy. Only at large n, averaging over many arches with a detector too coarse to resolve them, does the lumpy pattern blur into the classical flat one. That is the **correspondence principle** at work: quantum predictions approach classical ones for large quantum numbers, not by becoming identical point by point, but after realistic averaging.

## A concrete probability

What is the probability that a ground-state electron is in the central half of the well, x from L/4 to 3L/4? Integrate (2/L) sin²(πx/L). Using sin²θ = (1 − cos 2θ)/2, the integral gives 0.82. So 82% of measurements land in the central half, versus 50% classically. The ground state huddles at the centre, as far from the walls as possible. For n = 2, the same central half contains exactly one full arch out of two, so the probability is 50%, matching the classical value by symmetry, while the distribution inside is anything but flat: zero at centre, peaks at L/4 and 3L/4. Same total, different structure. Always ask which question a number answers.

The central quarter, x from 3L/8 to 5L/8, holds about 47.5% of ground-state probability, nearly half the particle in a quarter of the space. These integrals are the working tool for estimating tunnelling, overlap between neighbouring wells, and how much of an electron's charge cloud sits inside a given atom or device layer. Charge density in a semiconductor is literally −e|ψ|² summed over occupied states.

## Expectation values

The **expectation value** of a quantity is its average over many measurements on identically prepared systems. For position:

$$ ⟨x⟩ = integral of x |ψ(x)|² dx over the well $$

By symmetry every well state has ⟨x⟩ = L/2. The average position is the centre even for n = 2, where the particle is never found at the centre. An average need not be a likely value; a coin flip averages to neither heads nor tails. Expectation values describe ensembles, and for a single particle they describe the centre of its probability cloud, nothing more.

Spread matters as much as centre. The **variance** ⟨x²⟩ − ⟨x⟩² measures width, and its square root σₓ is the standard deviation of position. For well states:

$$ ⟨x²⟩ = L² × (1/3 − 1/(2n²π²)) $$

For n = 1: ⟨x²⟩ = 0.283 L², so variance = 0.283L² − 0.25L² = 0.033L² and σₓ = 0.18L. For large n, ⟨x²⟩ approaches L²/3, the classical flat-distribution value, and σₓ approaches 0.29L. Ground state is the most localised, as expected from its single central hump.

## Momentum in the well

Momentum expectation ⟨p⟩ = 0 for every stationary well state: the standing wave is an equal mixture of right-moving and left-moving components, so average momentum vanishes while kinetic energy does not. The spread σ_p is what carries the energy: Eₙ = σ_p²/(2m), giving σ_p = nπ(h/(2π))/L = nh/(2L). Check the uncertainty product for n = 1: σₓσ_p = 0.18L × h/(2L) = 0.09h. The Heisenberg bound is σₓσ_p ≥ h/(4π) ≈ 0.080h. The ground state sits just above the bound, 0.09h versus 0.080h: nearly a minimum-uncertainty state, as ground states usually are. This is a real check, not decoration: if your computed spreads ever violate h/(4π), you made an arithmetic error.

Momentum measurement itself is subtler. If the walls vanished suddenly and the particle flew freely, its momentum distribution would be centred at zero with peaks near ±nh/(2L), the two travelling components of the standing wave. Inside the intact well, momentum is not a sharp property. The state has definite energy and indefinite momentum and position. That trade is fundamental, not a measurement defect.

## Superposition: states that move

Stationary states have time-independent |ψ|²; nothing visibly happens. Combine two states, ψ = (ψ₁ + ψ₂)/√2, and the probability density sloshes left and right, oscillating at frequency (E₂ − E₁)/h. This is a **superposition**, and the oscillation is the quantum version of a particle bouncing back and forth. Add many states with the right phases and you build a localised wave packet that bounces almost classically, spreading slowly. Superposition is also how transitions work: an oscillating electric field mixes states whose energy difference matches hf. Every laser, LED, and absorption line in this sprint rests on that mixing.

Orthogonality keeps the bookkeeping clean: distinct well states satisfy integral of ψₘψₙ dx = 0 for m ≠ n. Any wavefunction in the well can be expanded as a sum over ψₙ, and |coefficient|² gives the probability that an energy measurement returns Eₙ. Energy measurement always returns one of the ladder values, never anything between. Position measurement returns a continuum. Which quantities are quantised depends on the confinement, a point students routinely invert.

> **Misconception:** "The electron in n = 2 jumps over the central node, or splits in two." Neither. There is one electron, described by one wavefunction with a node. Position measurements find it left or right of centre, never at centre, and never half an electron anywhere. The wavefunction is not a smeared-out material; it is the complete description from which outcome statistics follow. Asking which side it was on before measurement assumes a classical fact the theory does not contain, and experiments agree with the theory.

## Worked examples

**Example 1 — probability near a wall.** Ground state, L = 1 nm. Probability of finding the electron in the leftmost 0.1 nm: integrate (2/L) sin²(πx/L) from 0 to 0.1L. The result is 0.1 − sin(0.2π)/(2π) ≈ 0.1 − 0.094 = 0.0065, about 0.65%. Classically it would be 10%. The wavefunction is squeezed to zero at the wall, so near-wall probability is strongly suppressed. This suppression is why finite walls matter: a real wavefunction does not vanish at the boundary, and the leaked tail carries real probability (Topic 3).

**Example 2 — uncertainty check, n = 2.** σₓ: ⟨x²⟩ = L²(1/3 − 1/(8π²)) = 0.321L², variance 0.071L², σₓ = 0.27L. σ_p = 2h/(2L) = h/L. Product: 0.27h, comfortably above 0.080h. Higher states are less minimum-uncertainty, wider in both position structure and momentum.

**Example 3 — sloshing frequency.** Superposition of n = 1 and n = 2 for electron, L = 1 nm: ΔE = 1.13 eV, frequency = ΔE/h = 1.13 × 1.602 × 10⁻¹⁹ / 6.626 × 10⁻³⁴ ≈ 2.7 × 10¹⁴ Hz. That is the same frequency as the emitted photon in Topic 1, period 3.7 femtoseconds. The probability cloud sloshes at optical frequency; no mechanical detector follows it, but spectroscopy sees exactly this number.

## Calculation exercises

1. For the ground state, find the probability of finding the particle in the left half of the well. Then in the left quarter.
2. For n = 3, list all node positions in a well of width L, and the antinode positions.
3. Compute σₓ for n = 1 and n = 3 as fractions of L, using the ⟨x²⟩ formula.
4. An electron in L = 2 nm, n = 1: compute σ_p in kg·m/s and verify σₓσ_p against h/(4π).
5. What fraction of ground-state probability lies within σₓ of the centre, approximately? Use the central-quarter result (47.5% within ±L/8) and σₓ = 0.18L to bracket your answer; state your method.
6. A classical particle bounces in the well at constant speed. Sketch its position distribution and compare ⟨x⟩ and σₓ with the n = 1 and large-n quantum values.
7. Superposition (ψ₁ + ψ₃)/√2, electron, L = 1 nm. At what frequency does |ψ|² oscillate? What photon wavelength matches?
8. Energy is measured on ψ = 0.6ψ₁ + 0.8ψ₂ (normalised, since 0.36 + 0.64 = 1). What outcomes occur, with what probabilities, and what is ⟨E⟩ in units of E₁?

## Essay prompts

1. "The average position is the centre, but the particle is never at the centre" for n = 2. Resolve the apparent contradiction and give a classical statistics analogy.
2. Explain the correspondence principle using this well: what exactly becomes classical at large n, and what never does, no matter how large n gets?
3. A student claims nodes prove the electron must pass through the centre to get from left arch to right arch, so probability there cannot be zero. Dismantle the claim using stationary states and superposition.

## Solutions

1. Left half: 50% by symmetry. Left quarter: integral 0 to L/4 gives 0.25 − sin(π/2)/(2π) = 0.25 − 0.159 = 0.091, about 9.1%, versus 25% classical.
2. Nodes at x = L/3 and 2L/3 (plus walls). Antinodes at L/6, L/2, 5L/6.
3. n = 1: σₓ = 0.18L (text). n = 3: ⟨x²⟩ = L²(1/3 − 1/(18π²)) = 0.328L², variance 0.078L², σₓ = 0.28L, near the classical 0.29L.
4. σ_p = h/(2L) = 6.626 × 10⁻³⁴/(4 × 10⁻⁹) = 1.66 × 10⁻²⁵ kg·m/s. σₓ = 0.36 nm. Product = 0.36 × 10⁻⁹ × 1.66 × 10⁻²⁵ = 6.0 × 10⁻³⁵ J·s. Bound h/(4π) = 5.27 × 10⁻³⁵ J·s. Product above bound, ratio 1.13, as in text.
5. ±L/8 = ±0.125L holds 47.5%. ±σₓ = ±0.18L is wider, so fraction is larger, roughly 60–65% by integrating or estimating the sin² shape; any bracketed estimate with method stated is acceptable. Exact integration gives about 62%.
6. Classical distribution flat at 1/L. ⟨x⟩ = L/2, same as all quantum states. σₓ classical = L/√12 = 0.29L, matching large-n quantum, larger than ground-state 0.18L.
7. ΔE = E₃ − E₁ = 8 × 0.376 = 3.01 eV. Frequency = 3.01 eV/h ≈ 7.3 × 10¹⁴ Hz. λ = 1240/3.01 ≈ 412 nm, violet.
8. Outcomes E₁ with probability 0.36, E₂ = 4E₁ with probability 0.64. ⟨E⟩ = 0.36E₁ + 0.64 × 4E₁ = 2.92E₁. No measurement returns 2.92E₁; it is an ensemble average.

## Summary

Probability density |ψₙ|² = (2/L) sin²(nπx/L) gives outcome statistics: nodes where the particle is never found, antinodes where it clusters, 82% of ground-state probability in the central half. Expectation ⟨x⟩ = L/2 always; spread σₓ grows from 0.18L toward the classical 0.29L. Momentum averages to zero with spread nh/(2L), respecting σₓσ_p ≥ h/(4π). Superpositions slosh at ΔE/h and underlie all spectroscopy.

**What you can now do:** integrate |ψ|² for interval probabilities, compute expectation values and spreads, and check uncertainty products numerically.

Forward link: Topic 3 removes the infinite walls. The wavefunction leaks out, energies drop, and only finitely many bound states survive.
