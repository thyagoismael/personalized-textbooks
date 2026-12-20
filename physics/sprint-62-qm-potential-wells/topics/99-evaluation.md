# Evaluation — PHYS-062 Potential Wells, Barriers, and Tunnelling

Sprint UUID: 07b1b7f7-e076-4545-a3a8-d9ba9c052865

This evaluation is fed back: your answers are graded and used to adapt the next sprint's material, so visible working matters more than final digits. A wrong answer with clear reasoning locates the exact gap; a blank locates nothing. Rules: answer all calculation and essay questions, show units and state approximations (for example, dropping the tunnelling prefactor), and use the constants from the sprint: h = 6.626 × 10⁻³⁴ J·s, h/(2π) = 1.055 × 10⁻³⁴ J·s, electron mass 9.11 × 10⁻³¹ kg, 1 eV = 1.602 × 10⁻¹⁹ J, E₁(electron) ≈ 0.376 eV × (1 nm/L)², κ(electron) ≈ 5.12 nm⁻¹ × √((V₀−E)/eV). No solutions are printed in this PDF. Submit your answers together with the sprint UUID above, which also appears in the QR code on the sprint cover; quote it exactly so grading attaches to the right sprint. The practical project and appendix are not evaluated.

## How to answer

Work in eV and nanometres wherever possible; the sprint's scaling forms, E₁ ≈ 0.376 eV × (1 nm/L)² and κ ≈ 5.12 nm⁻¹ × √((V₀−E)/eV), exist to keep arithmetic short and errors visible. Convert to joules and metres only when a question asks for SI units. For tunnelling estimates, state whether you dropped the prefactor and used T ~ e^(−2κa); either is acceptable if declared, because grading checks the exponent first. For probabilities, name the interval and the state before integrating; most errors in this sprint are interval errors, not calculus errors. For step questions, write k₂/k₁ explicitly before computing R, and check R + T = 1 before moving on. For rate questions, separate attempt frequency from transmission probability in two labelled lines; conflating them is the single most common failure mode in tunnelling estimates, in examinations and in industry alike.

Sanity checks worth writing down: energies in a finite well must sit below infinite-well values; bound-state counts must fall when the well narrows or shallows; R must approach 1 near step threshold and 0 far above it; T must fall when width, height, or mass rises; STM current must fall when gap grows. If a result violates one of these, find the error before submitting. A stated check that catches nothing still shows the grader your reasoning is sound. Essay answers should use numbers from the sprint, not adjectives: a claim with an exponent attached is worth more than a paragraph of qualitative tunnelling talk. Length is not graded; precision is.

## What this evaluation tests

Questions 1–2 test the infinite-well ladder and size-tuned transitions. Questions 3–5 test probability, expectation, uncertainty, and superposition, the interpretive core of the sprint. Questions 6–7 test finite-well leakage: κ, penetration depth, bound-state counting, and effective-width estimation. Questions 8–9 test the potential step above and below threshold, including the evanescent tail. Questions 10–11 test barrier transmission and its conversion into lifetimes, the exponent arithmetic everything else depends on. Question 12 tests STM distance sensitivity and barrier extraction from I(z) data. The essays test whether the pieces connect: confinement, conservation, device comparison, and exponential sensitivity. If time is short, prioritise one question from each pair over polishing arithmetic in a single area; breadth of correct method grades better than one perfect calculation beside blanks, and it gives the adaptation process a cleaner map of what to reteach.

## Calculation questions

1. An electron is confined in an infinite well of width 0.80 nm. Find E₁, E₂, and E₄ in eV, and the wavelength of the photon emitted in the n = 4 to n = 2 transition.
2. Design a quantum dot (infinite-well model, free electron mass) whose n = 2 to n = 1 photon is 520 nm, green. Find the required width L and state two reasons a real dot emitting green is larger.
3. Ground state, well width L. Compute the probability of finding the particle in the central half and in the leftmost tenth of the well. Compare both with classical values and explain the difference in one sentence each.
4. For n = 2 in a well of width 2.0 nm, find ⟨x⟩, σₓ, and σ_p, and verify the uncertainty product against h/(4π). State where the probability density peaks.
5. Energy is measured on the state ψ = 0.8ψ₁ + 0.6ψ₃ in a 1 nm electron well. List outcomes, probabilities, and ⟨E⟩ in eV. At what frequency does |ψ|² oscillate?
6. Finite well: electron bound by V₀ − E = 0.16 eV. Find κ and penetration depth. By what factor does probability density fall 1.0 nm into the barrier?
7. Estimate the number of bound states for an electron in a finite well L = 4 nm, V₀ = 0.40 eV. Estimate E₁ by the effective-width method, iterating once.
8. Potential step: electron E = 6 eV, V₀ = 5 eV. Find R and T. Repeat for E = 5.05 eV and explain the change physically.
9. Electron E = 1 eV strikes a step V₀ = 3 eV. Find κ, penetration depth, R, and T. A second electrode is placed 0.5 nm beyond the step; estimate the tunnelling factor e^(−2κa) for crossing that gap.
10. Rectangular barrier: V₀ − E = 2.25 eV, width 0.60 nm, electron. Estimate T ~ e^(−2κa). Width grows to 0.80 nm; factor change in T? What width gives T = 10⁻⁸?
11. A trapped particle attempts escape f = 10¹⁵ s⁻¹ with T = 10⁻¹⁸. Find lifetime and half-life. What exponent 2κa does this T imply, and what barrier width at κ = 9 nm⁻¹?
12. STM: κ = 10.5 nm⁻¹, current 1.0 nA at gap 0.60 nm. Estimate current at gap 0.45 nm and 0.75 nm, same bias. An I(z) measurement gives ln I slope −19 nm⁻¹; find apparent barrier height in eV.

## Essay questions

1. "Confinement costs energy." Develop this claim across the sprint: zero-point energy in the infinite well, leakage lowering finite-well energies, and penetration depth diverging as binding vanishes. Include one numerical example per stage and state where the classical picture fails each time.
2. A colleague says tunnelling violates energy conservation because the particle crosses a region where kinetic energy would be negative. Correct the claim precisely: what is conserved, what is undefined inside the barrier, what measurements inside would do, and why transmitted particles emerge with unchanged energy.
3. Compare three tunnelling technologies from the sprint, STM, flash memory, and Josephson junctions: barrier material and thickness, what tunnels, how the exponent is controlled or exploited, and the dominant failure mode of each. Use numbers.
4. Alpha-decay half-lives span over twenty orders of magnitude while alpha energies vary by a factor of two. Explain using attempt frequency and the WKB exponent, and connect the same sensitivity to one device from Topic 8 where it is a manufacturing problem.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which results can you write from memory without looking: Eₙ ladder, ψₙ normalisation, κ scaling, step R and T, tunnelling T ~ e^(−2κa), STM current-distance relation, Josephson f = 2eV/h? Mark each solid, shaky, or absent.
3. Did exponential estimates cause errors, for example confusing T with rate, or forgetting the k₂/k₁ factor in step transmission? Which check would have caught it?
4. How long did the sprint take, in how many sittings, and was the topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
