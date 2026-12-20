# Topic 3 — Spin-1/2 States, Spinors, and Measurement

A polarising filter for sunglasses passes light vibrating one way and blocks the perpendicular way. Rotate a second filter 45° and half the light gets through. Spin-1/2 behaves similarly, with one twist: probabilities use cos²(θ/2), the half-angle from Topic 2. This topic gives the bookkeeping: two numbers, called a spinor, describe any spin state and predict every measurement.

## Basis states and superposition

Choose the z-axis. Two **basis states** are spin up and spin down along z. Write them as |↑⟩ and |↓⟩, read "ket up" and "ket down". As columns of numbers:

$$ |↑⟩ = (1, 0), |↓⟩ = (0, 1) $$

A general spin state is a **superposition**:

$$ |ψ⟩ = a|↑⟩ + b|↓⟩ = (a, b) $$

Here a and b are **amplitudes**, generally complex numbers. This two-component object is a **spinor**. Measurement of S_z gives up with probability |a|² and down with probability |b|². Probabilities must sum to one, so |a|² + |b|² = 1. That condition is **normalisation**.

Example: a = 0.6, b = 0.8. Then P(up) = 0.36, P(down) = 0.64. Check normalisation: 0.36 + 0.64 = 1. Good. If a = 1/√2 and b = 1/√2, each probability is 0.50. That state is spin up along x, as shown below.

Phase matters. Amplitudes a = 1/√2, b = 1/√2 and a = 1/√2, b = −1/√2 give identical S_z probabilities, 50/50, but different S_x results: the first is certainly x-up, the second certainly x-down. The relative sign, more generally relative **phase**, carries physical information that S_z alone cannot see. Overall phase does not: multiplying both a and b by −1, or by any phase factor of magnitude one, changes no probability in any measurement.

## States pointing along other axes

Spin up along x and along y are:

$$ |↑x⟩ = (|↑⟩ + |↓⟩)/√2, |↓x⟩ = (|↑⟩ − |↓⟩)/√2 $$

$$ |↑y⟩ = (|↑⟩ + i|↓⟩)/√2, |↓y⟩ = (|↑⟩ − i|↓⟩)/√2 $$

Here i is the imaginary unit, i² = −1. The i in the y states is essential; without complex numbers, three perpendicular axes cannot all be described. That is one reason quantum mechanics needs complex amplitudes, not as decoration but as structure.

General direction: spin up along an axis at polar angle θ from z, azimuth φ around z, is:

$$ |↑ along n⟩ = cos(θ/2)|↑⟩ + e^{iφ} sin(θ/2)|↓⟩ $$

where e^{iφ} = cos φ + i sin φ. Check limits. θ = 0: cos 0 = 1, sin 0 = 0, state is |↑⟩. Correct. θ = 180°: cos 90° = 0, sin 90° = 1, state is e^{iφ}|↓⟩, down along z, as required for up along −z. θ = 90°, φ = 0: (|↑⟩ + |↓⟩)/√2 = |↑x⟩. Correct. θ = 90°, φ = 90°: e^{iφ} = i, giving |↑y⟩. Correct.

Probability that a z-up spin is found up along n is |cos(θ/2)|² = cos²(θ/2), recovering Topic 2. The spinor formula and the Stern-Gerlach rule are the same statement.

## Expectation values

The **expectation value** ⟨S_z⟩ is the average of many measurements on identically prepared spins:

$$ ⟨S_z⟩ = (h/(4π))(|a|² − |b|²) $$

For a = 0.6, b = 0.8: ⟨S_z⟩ = (h/(4π))(0.36 − 0.64) = −0.28 h/(4π). Individual results are still only ±h/(4π); the average sits between. Similarly, with a and b real, ⟨S_x⟩ = (h/(2π))ab. For |↑x⟩, a = b = 1/√2: ⟨S_x⟩ = (h/(2π))(1/2) = h/(4π), the maximum, certainty. And ⟨S_z⟩ = 0. Averages behave like a classical vector of length h/(4π) pointing along the state's axis, even though single measurements are discrete. The **Bloch sphere** pictures every pure spin state as a point on a sphere: north pole z-up, equator x and y states, south pole z-down. Qubit engineers use this picture daily; Topic 4 and the appendix return to it.

Check the length: for a pure state, ⟨S_x⟩² + ⟨S_y⟩² + ⟨S_z⟩² = (h/(4π))². The expectation vector always has that length. But |S| from Topic 2 is (√3/2)h/(2π), larger. The difference is fluctuation: each component varies around its average, and total variance makes up the rest. Do not confuse average vector with magnitude operator.

## Measurement and state update

Measuring S_z and getting up leaves the spin in |↑⟩, whatever a and b were, provided a was not zero. This is **state update**, often called collapse. It explains sequential Stern-Gerlach: after x measurement, the state is |↑x⟩ or |↓x⟩, each 50/50 in z, so earlier z certainty is gone. No signal travels; the description updates because the physical system was interacted with and selected.

A useful discipline: before computing, name the preparation axis and measurement axis. Most errors come from mixing them. Probabilities depend only on the angle between preparation direction and measurement direction for a pure state: P(same) = cos²(θ/2), P(opposite) = sin²(θ/2).

Engineering analogy, with limits: a spinor is like a two-channel signal with amplitude and phase, similar to in-phase and quadrature components in radio. The analogy helps with complex numbers. It fails on measurement: a radio signal can be split and read in both channels; a spin measurement gives one discrete outcome and disturbs the state.

## Worked check: reading a spinor as a direction

Given amplitudes, extract direction before calculating probabilities. Ratio b/a, magnitude and phase, gives θ and φ through tan(θ/2) = |b/a| and φ = phase of b relative to a. Example: a = 0.50, b = 0.866. Ratio = 1.732, so θ/2 = 60°, θ = 120° from z, φ = 0. The Bloch vector points 120° from north pole toward x-z plane, mostly down, partly positive x. Then P(z-up) = 0.25 without further work, P(x-up) should exceed one half because x component positive. Compute overlap: (0.50 + 0.866)/√2 = 0.966, square = 0.933. Consistent: direction near x axis tilted down. This geometric reading catches algebra slips. If computed probabilities contradict direction, stop and find error. Similarly, a = 0.50, b = 0.866i has same θ but φ = 90°, pointing toward y. P(z-up) unchanged, P(y-up) now 0.933, P(x-up) = 0.50. Phase rotates direction around z. Amplitudes, direction, probabilities are three views of one object; fluency is moving between them without recalculating from zero each time. In qubit work this is daily practice; in spectroscopy it is how polarisation of emitted light connects to M_J changes, ΔM_J = 0, ±1 giving linear or circular polarisation. Spinor phase is observable through polarisation, not abstract bookkeeping.

> **Misconception:** "a = 0.6, b = 0.8 means the electron is 60% up and 80% down, partly both." No. Amplitudes are not fractions of a thing. Probabilities are squares, 36% and 64%, for outcomes that are fully up or fully down when measured. Superposition is a statement about possible outcomes and phases, not a blended classical arrow. The Bloch vector describes averages, not a hidden arrow giving each result.

## Worked examples

**Example 1 — normalise and predict.** A state is given unnormalised as (3, 4). Normalise, then find P(up), P(down), ⟨S_z⟩. Norm: √(9+16) = 5. So a = 3/5 = 0.6, b = 4/5 = 0.8. P(up) = 0.36, P(down) = 0.64, ⟨S_z⟩ = −0.28 h/(4π) = −0.28 × 5.27 × 10⁻³⁵ = −1.48 × 10⁻³⁵ J·s. Check: average between −5.27 × 10⁻³⁵ and +5.27 × 10⁻³⁵, closer to down. Consistent.

**Example 2 — x measurement of a z state.** State |ψ⟩ = 0.6|↑⟩ + 0.8|↓⟩. Find P(x-up). Amplitude for x-up is overlap with |↑x⟩: (0.6 + 0.8)/√2 = 1.4/1.414 = 0.990. Probability = 0.980. So this state is almost x-up, despite being mostly z-down. Check via ⟨S_x⟩ = (h/(2π))ab = (h/(2π))(0.48), near maximum h/(4π) = (h/(2π))(0.50). Yes, nearly aligned with x. The Bloch point is near the x point on the equator, tilted slightly down.

**Example 3 — phase decides.** Compare |ψ₁⟩ = (|↑⟩ + |↓⟩)/√2 and |ψ₂⟩ = (|↑⟩ − |↓⟩)/√2 under x and y measurements. First is |↑x⟩: P(x-up) = 1. Second is |↓x⟩: P(x-up) = 0. For y: overlap of first with |↑y⟩ = (|↑⟩ + i|↓⟩)/√2 gives amplitude (1 − i)/2, magnitude squared = (1+1)/4 = 0.50. Second likewise gives 0.50. Same z and y statistics, opposite x. Relative phase is measurable, but only with the right axis.

## Calculation exercises

1. Normalise (1, 1), (1, −1), and (2, 0). Give P(up) for each.
2. State a = cos 30°, b = sin 30°. Find P(up), P(down), ⟨S_z⟩ in units of h/(4π). Which axis angle θ does this correspond to?
3. A spin is up along an axis 90° from z in the x-z plane. Write its spinor and P(z-up).
4. A spin is up along an axis at θ = 120° from z, φ = 0. Write amplitudes and P(z-up), P(z-down).
5. For |↑y⟩, compute P(z-up), P(x-up). Use overlaps.
6. State (a, b) = (0.8, 0.6i). Check normalisation. Find P(z-up) and ⟨S_z⟩.
7. How many z-up results expected from 2,000 spins prepared as in Exercise 2? Give fluctuation scale √N p(1−p) roughly.
8. A state has ⟨S_z⟩ = 0 and ⟨S_x⟩ = h/(4π). Identify the state. What is P(y-up)?

## Essay prompts

1. Why must amplitudes be complex? Use x and y states to argue, not authority.
2. Explain state update using sequential Stern-Gerlach, and why it is not merely learning a pre-existing value.
3. The Bloch sphere is used for qubits. Explain what its points, equator, and poles mean for spin, and one way the picture can mislead.

## Solutions

1. (1,1)/√2: P(up) = 0.50. (1,−1)/√2: P(up) = 0.50. (2,0) normalises to (1,0): P(up) = 1.
2. a = 0.866, b = 0.500. P(up) = 0.75, P(down) = 0.25. ⟨S_z⟩ = (0.75 − 0.25)h/(4π) = 0.50 h/(4π). Since a = cos(θ/2), θ/2 = 30°, θ = 60° from z.
3. θ = 90°, φ = 0: (|↑⟩ + |↓⟩)/√2 = |↑x⟩. P(z-up) = 0.50.
4. a = cos 60° = 0.50, b = sin 60° = 0.866. P(z-up) = 0.25, P(z-down) = 0.75.
5. |↑y⟩ = (|↑⟩ + i|↓⟩)/√2. P(z-up) = 0.50. Overlap with |↑x⟩: (1 + i)/2, magnitude squared 0.50. Perpendicular axes give 50/50.
6. |a|² + |b|² = 0.64 + 0.36 = 1. Normalised. P(z-up) = 0.64. ⟨S_z⟩ = (0.64 − 0.36)h/(4π) = 0.28 h/(4π).
7. p = 0.75, expected 1,500. Fluctuation scale √(2000 × 0.75 × 0.25) = √375 ≈ 19. So 1,500 ± about 19 typical.
8. That is |↑x⟩. P(y-up) = 0.50, since x and y are perpendicular.

## Summary

A spin-1/2 state is a spinor (a, b), normalised |a|² + |b|² = 1, with S_z probabilities |a|² and |b|². Relative phase distinguishes x and y states. Up along direction at angle θ from z is cos(θ/2)|↑⟩ + e^{iφ} sin(θ/2)|↓⟩, giving P = cos²(θ/2). Expectation values form a Bloch vector of length h/(4π). Measurement selects one outcome and updates the state.

**What you can now do:** normalise spinors, write states along any axis, compute overlaps, probabilities, and expectation values, and track sequential measurements.

Forward link: Topic 4 introduces the Pauli matrices, the operators that extract S_x, S_y, S_z from a spinor and encode incompatibility algebraically.
