# Evaluation — PHYS-027 Coupled Oscillators and Normal Modes

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show your steps, state units, and state which formulas you used. Partial answers with correct setup are worth more than a bare final number.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

Definitions you may use: for two identical oscillators, ω_s = ω₀, ω_a = √(ω₀² + 2κ), κ = k_c/m, q_s = (x₁ + x₂)/2, q_a = (x₁ − x₂)/2, Δω = ω_a − ω_s, t_swap = π/Δω; chain modes ω_j = 2√(k/m) sin(jπ/(2(N+1))), shape sin(njπ/(N+1)); string c = 2L f₁ = √(T/μ); g = 9.81 m/s², c_light = 3.0×10⁸ m/s if needed.

## Calculation questions

1. Two masses m = 0.50 kg, wall springs k = 72 N/m, coupling spring k_c = 6.0 N/m. Find ω₀, κ, ω_s, ω_a, f_s, f_a, and Δω.
2. For the system of Question 1, mass 1 is displaced 0.060 m, mass 2 undisplaced, both released from rest. Write q_s(t), q_a(t), x₁(t), x₂(t), and give t_swap and the beat period.
3. Two pendulums of length L = 0.64 m are coupled with κ = 0.77 s⁻². Find ω₀, ω_a, Δω, t_swap, and the ratio κ/ω₀². Is the coupling weak?
4. Two oscillators (equal masses) have ω₁ = 15 rad/s, ω₂ = 12 rad/s, κ = 20 s⁻². Using the eigenvalue formula, find both normal frequencies and the amplitude ratio A₂/A₁ in the faster mode. State which oscillator each mode mostly belongs to.
5. Two identical coupled oscillators have measured mode frequencies f_s = 5.0 Hz and f_a = 5.4 Hz, with m = 0.20 kg. Find κ, k_c, Δω, and t_swap.
6. A fixed-end chain has N = 4 masses, k = 90 N/m, m = 0.10 kg. Find all four mode frequencies ω_j, and write the shape (relative amplitudes, signs included) of mode j = 2.
7. A fixed-end chain of N = 3 masses has √(k/m) = 6.0 rad/s. The centre mass alone is displaced and released. Which modes are excited, what are their frequencies, and why is the remaining mode absent?
8. The bench system of the sprint (m = 0.50 kg, k = 50 N/m, k_c = 5.0 N/m) has damping γ = 0.20 s⁻¹ on each mass. Mass 1 only is driven with F₀ = 0.40 N at ω = ω_s. Find Q_s, the modal force amplitude for q_s, the steady q_s amplitude, and estimate the q_a amplitude at that drive frequency.
9. Same bench system. (a) Forces F₁ = −F₂ = 1.0 cos(ωt) N are applied; which mode is driven and which is silent, and why? (b) What γ would make each peak's bandwidth 2γ equal to the mode splitting, and what Q_s does that correspond to?
10. A string of length L = 0.80 m has fundamental f₁ = 100 Hz and mass per unit length μ = 0.0040 kg/m. Find wave speed c, tension T, and the frequencies and wavelengths of harmonics 2 and 3. Which harmonics are suppressed if the string is plucked at L/4?
11. A chain has spacing a = 0.0050 m and long-wavelength wave speed c = 2.0 m/s. For wavelength λ = 0.020 m, compute q, the continuum prediction ω = c q, and the exact chain ω from the dispersion relation. Give the percentage error of the continuum prediction and the group velocity.
12. (a) A diatomic molecule has bond stiffness k_bond = 600 N/m and reduced mass μ_r = 2.0×10⁻²⁷ kg. Find ω, f, and the infrared wavelength. (b) How many vibrational modes do CH₄ (5 atoms, nonlinear) and CO₂ (3 atoms, linear) have, and which CO₂ mode is infrared-inactive and why?

## Essay questions

1. Explain to a shopkeeper, with numbers from one concrete system, why displacing one of two coupled pendulums makes the other swing and then gives the motion back. Use normal modes and interference; do not claim energy is carried across like a bucket, and address where the energy is at the swap moment.
2. Two identical machines on one slab alternately shake hard; a third, slightly different machine nearby never joins in. Explain both observations with mode splitting, beats, and detuning, and propose two design fixes with their trade-offs.
3. A structure is driven by a motor whose speed sweeps upward. Describe the response as it passes each of two close modes, including shapes, phase relation between two points, antiresonance, the role of damping in peak height and resolvability, and why a sensor at a node can miss a dangerous mode.
4. Trace one idea across scales: a chain of masses, a guitar string, a crystal lattice, and a CO₂ molecule. Explain mode counting, what sets the frequencies, where the continuum description works and fails, and one selection rule that decides which modes get excited in each case.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: coupled equations; symmetric/antisymmetric modes; eigenvalue method; beats and energy exchange; many-oscillator modes; driven modes and antiresonance; discrete-to-continuum limit; molecular and engineering modes.
4. Did any explanation rely on a prerequisite you did not actually have (simple harmonic motion, damped/driven response, trig identities, matrices/eigenvalues, logarithms)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
