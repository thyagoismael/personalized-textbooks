# Topic 1 — The Wavefunction, Probability, and Normalization

Fire electrons one at a time at a double slit in a laboratory vacuum chamber. Each electron makes one small spot on the detector. No electron makes half a spot. After ten thousand electrons, the spots form bright and dark interference bands. One particle, one spot. Many particles, a wave pattern. Quantum mechanics needs an object that predicts where spots are likely, without claiming the electron travelled as a tiny ball on one definite path. That object is the wavefunction.

## What the wavefunction is

The **wavefunction**, written ψ(x, t) in one dimension, is a complex-valued function of position and time that encodes the state of a quantum system. Complex means ψ has a real part and an imaginary part, or equivalently a magnitude and a phase. The phase matters. Two wavefunctions with the same magnitude but different phases can interfere differently, just as two water waves of equal height can add or cancel depending on timing.

ψ itself is not directly measured. It is not a material wave in a medium, and it is not a smeared-out electron. For one particle in one dimension, the **probability density** is:

$$ P(x, t) = |ψ(x, t)|² = ψ*(x, t) ψ(x, t) $$

Here ψ* is the **complex conjugate**: replace i by −i everywhere. The probability of finding the particle between x = a and x = b in a position measurement is:

$$ Prob(a ≤ x ≤ b) = ∫_{a}^{b} |ψ(x, t)|² dx $$

Read the integral as adding probability density over small intervals. P(x) has units of probability per metre, 1/m. P(x) dx is dimensionless, as a probability must be. This is the **Born rule**. It is a postulate, tested every day in detectors, chemistry, and semiconductor devices. It is not derived from classical mechanics.

A probability density can exceed 1. A density of 4 m⁻¹ over a width of 0.10 m gives probability near 0.40 if roughly constant. Densities are not probabilities. Only the integral over an interval is a probability, and it must lie between 0 and 1.

## Normalization

The particle is somewhere. Total probability over all space must equal 1:

$$ ∫_{−∞}^{∞} |ψ(x, t)|² dx = 1 $$

A wavefunction satisfying this is **normalized**. If a calculation gives ψ with total integral N ≠ 1, multiply ψ by 1/√N. That factor is the **normalization constant**. Normalization is not cosmetic. Every expectation value and probability in this sprint assumes it, or divides by the total integral explicitly.

Normalization also restricts allowed wavefunctions. A constant ψ = A over all infinite space cannot be normalized, because its integral diverges. Such a plane wave is an idealization, useful as a building block, not a literal state of one localized particle. Real particles are described by wave packets, Topic 6, which are normalizable.

The wavefunction must also be **single-valued** (one value at each point), **finite**, and, for finite potentials, **continuous** with continuous first derivative. These are not bureaucratic rules. A jump in ψ would make its derivative infinite, and kinetic energy involves the second derivative. Infinite potential walls are the controlled exception where the derivative may jump, Topic 7.

## Superposition and interference

If ψ₁ and ψ₂ are possible states, then ψ = c₁ψ₁ + c₂ψ₂ is also a possible state. This is **superposition**. The complex numbers c₁ and c₂ are **amplitudes**. Probability is not additive:

$$ |ψ₁ + ψ₂|² = |ψ₁|² + |ψ₂|² + ψ₁*ψ₂ + ψ₂*ψ₁ $$

The last two terms are **interference terms**. They can be positive or negative. That is why dark bands exist: amplitudes cancel before squaring. Classical probabilities never cancel. Amplitudes do. This single algebraic fact separates quantum mechanics from ordinary statistics of ignorance. The electron is not merely unknown to us, secretly in one slit. If it were, probabilities would add and dark bands would fill in.

Multiplying the whole wavefunction by a constant phase, ψ → e^(iα) ψ with real α, changes nothing measurable, because |e^(iα)|² = 1. This is a **global phase**. A relative phase between ψ₁ and ψ₂ changes interference and is physical. Keep the distinction sharp.

## Dimensions and scale

In one dimension ψ has units m^(−1/2), because |ψ|² dx must be dimensionless. In three dimensions ψ has units m^(−3/2). Check this whenever you normalize. If your constant has wrong units, the algebra is wrong, however neat it looks.

Scale matters for engineering intuition. An electron confined to an atom, width near 10⁻¹⁰ m, has probability density of order 10¹⁰ m⁻¹. A dust grain of width 10⁻⁵ m would have density near 10⁵ m⁻¹ if its wavefunction were that narrow, but in practice its de Broglie wavelength is absurdly small and classical mechanics works. Quantum behaviour is not switched on by smallness alone. It appears when confinement, wavelength, and energy spacing are comparable to the scales set by Planck's constant h = 6.626 × 10⁻³⁴ J·s.

> **Misconception:** "ψ is the electron spread out like jam, and measurement squeezes it back into a ball." Wrong. Each detection finds a whole electron with full charge and mass. ψ predicts probabilities for outcomes. Whether some deeper picture exists is interpretation. The predictive rules in this sprint do not require the jam picture, and the jam picture predicts fractional charge in partial detections, which is not observed.

## Reading a wavefunction plot

A plot of Re ψ or Im ψ alone misleads. Plot |ψ|² for probability and, when interference matters, plot phase as colour or as a second curve. Two states can share identical |ψ|² at one instant and evolve differently because their phases differ. Example: ψ = √(2/L) sin(πx/L) and ψ = √(2/L) sin(πx/L) e^(i k x) have same density now, but second carries momentum expectation (h/(2π))k and its density moves. Density is a snapshot. Phase is the instruction for what happens next, through probability current j of Topic 2.

Normalization in practice: numerical wavefunctions from solvers are normalized by sums approximating integrals, grid spacing included, as in the practical project. Experimental histograms normalize by total counts. In both cases, ask what domain the integral covers. A wavefunction normalized inside a detector region only, ignoring tails outside, gives conditional probabilities given detection inside. That is legitimate if stated, and an error if forgotten. Bound-state tails outside wells carry real probability, sometimes ten percent or more for shallow states, and tunnelling devices live on those tails. Always state domain, normalization, and whether probabilities are absolute or conditional. Those three declarations prevent most disputes about quantum numbers in engineering reports.

## Worked examples

**Example 1 — normalization on an interval.** A particle is confined to 0 ≤ x ≤ L with ψ = A sin(πx/L), and ψ = 0 outside. Normalize. ∫_0^L A² sin²(πx/L) dx = A²L/2, using average sin² = 1/2 over a half cycle. Set equal to 1: A = √(2/L). For L = 1.0 nm, A = √(2.0 × 10⁹) ≈ 4.5 × 10⁴ m^(−1/2). Check units and magnitude: |ψ|² peaks at 2/L = 2.0 × 10⁹ m⁻¹, times width 10⁻⁹ m gives order 1. Correct.

**Example 2 — probability in a subinterval.** With the normalized ψ above, find the probability in the middle half, L/4 ≤ x ≤ 3L/4. Integral: (2/L) ∫_(L/4)^(3L/4) sin²(πx/L) dx. Using sin²θ = (1 − cos 2θ)/2 gives 1/2 + 1/π ≈ 0.818. Check: density peaks in the middle, so probability exceeds the naive 0.50 for half the width. Plausible. Near the walls density falls to zero, so the outer quarters together hold only 0.182.

**Example 3 — interference arithmetic.** At one detector point, ψ₁ = 3 units and ψ₂ = −3 units, real for simplicity. Separately each gives density 9. Together ψ = 0, density 0. If ψ₂ = +3i instead, |3 + 3i|² = 18, the sum of separate densities, no net interference at that point. Phase decides. Check by expanding: cross terms 2 Re(ψ₁*ψ₂) are −18 in the first case and 0 in the second.

## Calculation exercises

1. ψ = A on 0 ≤ x ≤ 2.0 nm, zero elsewhere. Find A and the probability in 0 ≤ x ≤ 0.50 nm.
2. ψ = A e^(−x/a) for x ≥ 0, zero for x < 0, with a = 0.10 nm. Normalize and find the probability x > a.
3. A normalized ψ has |ψ|² = 3.0 × 10⁹ m⁻¹ roughly constant over a 0.20 nm interval. Estimate the probability in that interval.
4. At a point ψ₁ = 2 + i and ψ₂ = 1 − 2i, in common units. Compute |ψ₁|², |ψ₂|², and |ψ₁ + ψ₂|².
5. Show ψ and e^(iπ/3) ψ give the same probability density everywhere.
6. ψ = A x(L − x) on 0 ≤ x ≤ L. Find A in terms of L. Hint: ∫_0^L x²(L − x)² dx = L⁵/30.
7. For Example 1 with L = 0.50 nm, find A and peak probability density.
8. A wavefunction integral over all space equals 4.0. By what factor must ψ be multiplied to normalize it? What happens to probabilities computed before correction?

## Essay prompts

1. Explain the double-slit result to an electrician in an equatorial town who trusts only things he can measure. Separate what is measured, what ψ predicts, and what ψ is not claimed to be.
2. Why can probability density exceed 1 while probability cannot? Give a numerical example and state the units at each step.
3. A colleague says superposition just means we do not know which state the particle is in. Use the interference cross terms to show where that claim fails.

## Solutions

1. A² × 2.0 × 10⁻⁹ m = 1, so A = 1/√(2.0 × 10⁻⁹) ≈ 2.24 × 10⁴ m^(−1/2). Probability in a quarter of the interval: 0.25.
2. ∫_{0}^{∞} A² e^(−2x/a) dx = A²a/2 = 1, so A = √(2/a). Probability x > a: e^(−2) ≈ 0.135.
3. Probability ≈ 3.0 × 10⁹ × 0.20 × 10⁻⁹ = 0.60.
4. |ψ₁|² = 5, |ψ₂|² = 5, ψ₁ + ψ₂ = 3 − i, |ψ₁ + ψ₂|² = 10. Here cross terms cancel.
5. |e^(iπ/3) ψ|² = |e^(iπ/3)|² |ψ|² = 1 × |ψ|².
6. A² L⁵/30 = 1, so A = √(30/L⁵). Units: L^(−5/2) times x(L − x) units m² gives m^(−1/2). Correct.
7. A = √(2/L) = √(4.0 × 10⁹) ≈ 6.3 × 10⁴ m^(−1/2). Peak density 2/L = 4.0 × 10⁹ m⁻¹.
8. Multiply by 1/√4 = 1/2. Uncorrected probabilities were four times too large in total.

Common failure mode: normalizing ψ instead of |ψ|², or forgetting complex conjugate for complex ψ. Test with ψ = A e^(i k x) on finite interval: |ψ|² = |A|², phase drops out of density, normalization fixes |A| only. Another failure: reporting probability density as probability, units expose it immediately. Density carries 1/m in one dimension, probability carries no unit. Write units beside every intermediate quantity in early practice. Speed comes after correctness is automatic, not before. In laboratory data, histogram bin width plays role of dx: counts per bin divided by total counts and bin width estimates density. Compare theory density to that quantity, not to raw counts.

## Summary

The wavefunction ψ is a complex amplitude. The Born rule gives probability density |ψ|², and interval probabilities by integration. Normalization forces total probability to 1 and fixes constants and units. Superposition adds amplitudes, so interference cross terms can cancel probability at a point. Global phase is unphysical; relative phase is physical. ψ must be finite, single-valued, and normally continuous.

**What you can now do:** normalize simple wavefunctions, compute interval probabilities, check units, and explain interference as amplitude cancellation rather than classical ignorance.

Forward link: Topic 2 gives the law that moves ψ in time, the time-dependent Schrödinger equation, and shows where it comes from and what it conserves.
