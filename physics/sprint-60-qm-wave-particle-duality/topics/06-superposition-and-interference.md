# Topic 6 — Superposition and Interference of Amplitudes

Two loudspeakers playing the same tone can produce silence at a point midway between them, if one is wired in reverse. Sound pressures add with sign, and opposite signs cancel. Quantum amplitudes do the same, with one upgrade: amplitudes are complex, so they add like phasors at any relative angle, not only in step or opposite. The double slit, the interferometer, and the quantum computer are all devices for controlling that relative phase. This topic is the arithmetic.

## The superposition principle

If ψ₁ and ψ₂ are possible states of a system, then any combination ψ = a ψ₁ + b ψ₂, with complex coefficients a and b, is also a possible state. This is the **superposition principle**, linear structure at the core of the theory. Normalisation requires |a|² + |b|² = 1 when ψ₁ and ψ₂ are distinct, orthogonal alternatives, such as "path A" and "path B" in an interferometer. |a|² is the probability associated with alternative 1 when a measurement distinguishes them.

Superposition is not a mixture. A mixture is classical ignorance: the system is in state 1 or state 2, you do not know which, probabilities add. A superposition has a definite relative phase between a and b, and that phase produces interference terms a mixture cannot. The experimental signature distinguishing them is exactly the fringe pattern: mixture gives no fringes, superposition gives fringes. Demonstrated, repeatedly, for electrons, neutrons, atoms, and molecules.

## Adding amplitudes: the cross term

At a screen point, let the amplitude from slit A be ψ_A and from slit B be ψ_B. Total amplitude ψ = ψ_A + ψ_B. Probability density:

$$ |ψ|² = |ψ_A|² + |ψ_B|² + 2 Re(ψ_A* ψ_B) $$

The last term is the **interference term**. The star denotes complex conjugate; Re means real part. If ψ_A and ψ_B have equal magnitude A and relative phase φ, then |ψ|² = 2|A|²(1 + cos φ) = 4|A|² cos²(φ/2). At φ = 0, constructive: four times one slit alone, not twice. At φ = π, destructive: zero. Averaged over φ, the result is 2|A|², the classical sum. Energy and particle number are conserved globally; interference redistributes probability, concentrating it at maxima, removing it at minima. Bright fringes are brighter than the classical sum precisely because dark fringes are emptier.

Phase accumulates along a path as φ = 2π × (path length)/λ. A path difference of one wavelength gives φ = 2π, constructive. Half a wavelength gives φ = π, destructive. In the double slit, path difference varies across the screen, producing the fringe sequence of Topic 3. In an interferometer with a sample in one arm, path difference is the measurement: neutron and atom interferometers detect tiny phase shifts from gravity, rotation, and magnetic fields this way. A phase shift of 0.001 rad, measurable with enough counts, corresponds to path changes far below one wavelength. That sensitivity is why interferometers are precision instruments.

## Phase is physical only in relative terms

Multiplying all of ψ by a constant phase factor, e^(iα), changes nothing measurable: |ψ|² is unchanged and all relative phases are unchanged. This **global phase** is unobservable. **Relative phase** between components is observable through interference. The distinction matters in quantum computing, where a qubit state a|0⟩ + b|1⟩ is steered by operations that change relative phase, and readout probabilities |a|², |b|² alone do not reveal that phase until interference converts it to probability differences. Every quantum algorithm is, at bottom, choreographed interference: amplitudes for wrong answers cancel, amplitudes for right answers reinforce.

Keep the demonstrated and the interpreted apart again. Demonstrated: probabilities follow |sum of amplitudes|² with phases from path lengths and applied fields. Interpretation: what superposition "means" for reality between measurements. The arithmetic is not optional in either camp.

## Coherence: when amplitudes may be added

Amplitudes add only for alternatives that are indistinguishable and phase-stable. If the relative phase fluctuates randomly during the measurement, cos φ averages to zero and the interference term vanishes, leaving the classical sum. Random phase comes from vibration, thermal motion, stray fields, and environmental entanglement, decoherence. The practical craft of quantum optics and interferometry is phase stability: rigid mounts, temperature control, shielding, fast measurement. A Michelson interferometer on a wobbly bench in a noisy room shows fringes washing in and out; the same physics, uncontrolled phase. Your earlier wave-optics experience with fringe stability transfers directly.

Partial distinguishability gives partial interference, the visibility trade-off of Topic 3. Quantitatively, for two-path interference, visibility V and which-path distinguishability D obey V² + D² ≤ 1. Perfect knowledge of path, D = 1, forces V = 0. No path knowledge, D = 0, allows V = 1. Intermediate cases fill the curve. This is a demonstrated quantitative relation, not a slogan about observers.

> **Misconception:** "Interference means the particle splits into two halves that recombine." Wrong. Detectors never register half an electron, half its charge, or half its mass. What splits, in the formalism, is amplitude over alternatives. The detection is whole and localised. Splitting language predicts fractional detections that never occur.

## Worked examples

**Example 1 — two amplitudes.** At a screen point, ψ_A = 3 units (real), ψ_B = 4 units at phase 90°, that is ψ_B = 4i in complex notation. Total ψ = 3 + 4i, |ψ|² = 9 + 16 = 25. Classical sum would also give 9 + 16 = 25, because at 90° the interference term 2 Re(ψ_A* ψ_B) = 2 Re(12i) = 0. Quadrature phase means no interference contribution at that point.

**Example 2 — constructive and destructive.** Equal amplitudes |A| = 1. φ = 0: |ψ|² = 4. φ = 60°: |ψ|² = 2(1 + cos 60°) = 2(1.5) = 3. φ = 120°: 2(1 − 0.5) = 1. φ = 180°: 0. One slit alone gives 1. So at φ = 120° two open slits give the same density as one slit; beyond that, opening the second slit reduces arrivals. That reduction is the non-classical signature in miniature.

**Example 3 — phase from path.** Neutron interferometer, λ = 0.18 nm. A sample in one arm adds effective path difference 0.045 nm, a quarter wavelength. Phase shift φ = 2π × 0.045/0.18 = π/2. A point initially at a maximum, |ψ|² = 4|A|², moves to |ψ|² = 2|A|²(1 + cos π/2) = 2|A|², half maximum. Quarter-wave path changes are large signals; interferometers routinely resolve far smaller.

## Calculation exercises

1. Amplitudes ψ_A = 2, ψ_B = 2 at relative phase 0°, 90°, and 180°. Compute |ψ|² each time and compare with the classical sum.
2. ψ_A = 1, ψ_B = 0.5, in phase. Compute |ψ|² and the interference term separately.
3. A path difference of 0.30 λ separates two equal amplitudes. Find φ and |ψ|² in units of |A|².
4. Visibility is measured V = 0.60. What is the maximum distinguishability D allowed by V² + D² ≤ 1?
5. A qubit-like state has a = 0.8, b = 0.6, both real. Check normalisation and state the probabilities if the alternatives are distinguished. Then state what extra information the relative phase would carry if b had phase 90°.
6. Electron λ = 0.123 nm. What path difference gives φ = π? What path difference gives φ = 0.10 rad, and why is that a demanding mechanical tolerance?
7. At a fringe maximum the count rate is 4000 per second, at the minimum 0. Estimate the rate at φ = 90° and the average rate over a full fringe.
8. Two amplitudes have magnitudes 5 and 5. Find the range of possible |ψ|² as φ varies, and the value averaged over φ.

## Essay prompts

1. Distinguish mixture from superposition operationally: design the measurement that tells them apart in a double-slit setup, and state the predicted outcomes for each.
2. Global phase is unobservable, relative phase is measurable. Explain both claims with the |ψ|² formula, and give one device consequence of each.
3. "Quantum computers try all answers at once" is a slogan. Correct it using amplitude interference: what actually happens to amplitudes for right and wrong answers?

## Solutions

1. Classical sum: 4 + 4 = 8. φ = 0°: |ψ|² = |2 + 2|² = 16. φ = 90°: |2 + 2i|² = 8. φ = 180°: |2 − 2|² = 0. Interference doubles, matches, or annihilates the classical sum depending on phase.
2. |ψ|² = |1.5|² = 2.25. Separate terms: |ψ_A|² + |ψ_B|² = 1.25, interference term 2 Re(1 × 0.5) = 1.00. Total 2.25. The cross term is nearly half the answer; omitting it is not a small error.
3. φ = 2π × 0.30 = 1.88 rad = 108°. |ψ|² = 2|A|²(1 + cos 108°) = 2|A|²(1 − 0.31) = 1.38|A|².
4. D² ≤ 1 − 0.36 = 0.64, so D ≤ 0.80.
5. |a|² + |b|² = 0.64 + 0.36 = 1.00, normalised. Distinguished probabilities: 64 percent and 36 percent. With b at phase 90°, those probabilities are unchanged, but interference with a reference would differ: relative phase is real physical information invisible to that one measurement.
6. φ = π needs path difference λ/2 = 0.062 nm. φ = 0.10 rad needs Δ = φλ/(2π) = 0.0020 nm = 2.0 pm. Holding path lengths stable to picometres demands rigid, thermally controlled apparatus; this is the practical cost of phase sensitivity.
7. Rate follows cos²(φ/2) shape with maximum 4000: at φ = 90°, rate = 4000 × cos²45° = 2000 per second. Average over a fringe is also 2000 per second, equal to the sum of single-slit rates, 1000 + 1000. Conservation holds on average.
8. |ψ|² ranges from 0 (φ = 180°) to 100 (φ = 0°). Average over φ: 25 + 25 = 50, the classical sum. Interference redistributes; it does not create or destroy total probability.

## Summary

States superpose linearly with complex coefficients. Probabilities follow |ψ_A + ψ_B|², including an interference term set by relative phase, φ = 2π Δ/λ. Global phase is unobservable; relative phase is the working variable of interferometers and quantum computers. Phase randomness or which-path knowledge removes the interference term, quantitatively, V² + D² ≤ 1.

**What you can now do:** add amplitudes with phase, compute interference terms, convert path differences to phase shifts, and distinguish superposition from mixture by measurement.

Forward link: Topic 7 superposes many wavelengths at once to build a localised wave packet, the closest quantum analogue of a classical particle.
