# Evaluation — PHYS-063 The Quantum Harmonic Oscillator

Sprint UUID: f61f5adc-257f-43f2-adda-a751042ecce5

This evaluation is the only part of the sprint fed back. Your answers are graded and used to adapt the next sprint's material, so visible working matters more than final digits. A wrong answer with clear reasoning is data: it locates the exact gap. A blank locates nothing, and a correct number with no method cannot be distinguished from a guess. Rules: answer all calculation and essay questions, show units, state approximations, and write the check you used, unit, magnitude, or limiting case, at least once per question. Use constants from the sprint: h = 6.626 × 10⁻³⁴ J·s, h/(2π) = 1.055 × 10⁻³⁴ J·s, k_B = 1.381 × 10⁻²³ J/K, c = 3.00 × 10⁸ m/s, 1 eV = 1.602 × 10⁻¹⁹ J, 1 eV corresponds to 8,066 cm⁻¹, and 1 cm⁻¹ corresponds to h f/k_B of 1.44 K. No solutions are printed. Suggested time: 90 to 120 minutes in one or two sittings, without notes for the first attempt; if you consult the sprint, mark where. Submit answers together with the sprint UUID above, which also appears in the QR code on the sprint cover; quote it exactly so grading attaches to the right sprint. The practical project and appendix are not evaluated and are not fed back.

## How to answer

Work in the units each question invites. Molecular questions are shortest in eV and cm⁻¹; device questions in GHz, kelvin, and occupation number. Convert once, label the conversion, and stay there. For ladder-operator questions, write the action on |n⟩ explicitly before taking matrix elements; most errors come from applying √(n + 1) where √n belongs. For thermal questions, compute T* = h f/k_B first and state the regime, frozen, transitional, or classical, before using any formula. For wavefunction questions, state n, nodes, and parity before integrating or estimating probabilities.

Sanity checks worth writing down: level spacing must equal h f for every adjacent pair in the harmonic model; σ_x must grow as √(2n + 1); ⟨n⟩ must fall as T falls and approach k_B T/(h f) at high T; absorption strength from n must exceed emission strength from n by the factor (n + 1)/n; isotope substitution with heavier mass must lower f. If a result violates one of these, find the error before submitting. A stated check that catches nothing still shows the grader your reasoning is sound. Essay answers should carry numbers, not adjectives: a claim with an exponent or a ratio attached is worth more than a paragraph of qualitative talk. Length is not graded. Precision is.

## What this evaluation tests

Questions 1–2 test the classical oscillator and the quantised ladder. Questions 3–4 test zero-point energy, spread, and uncertainty. Questions 5–6 test ladder algebra and matrix elements. Questions 7–8 test wavefunctions, probability, and correspondence. Questions 9–10 test selection rules, superpositions, and coherent states. Question 11 tests molecular anharmonicity and isotopes. Question 12 tests fields, phonons, and thermal occupation in devices. The essays test whether the pieces connect: universality of the parabola, zero-point reality without free energy, equal spacing consequences, and regime judgement across scales. If time is short, prioritise one question from each pair over polishing arithmetic in a single area. Breadth of correct method grades better than one perfect calculation beside blanks, and gives the adaptation process a cleaner map of what to reteach.

## Calculation questions

1. A mass m = 0.20 kg on a spring k = 500 N/m is pulled to amplitude 0.030 m. Find ω, f, T, total energy, and maximum speed. Estimate the quantum number n of this motion and state whether quantum steps are observable.
2. A molecular mode absorbs at 1,650 cm⁻¹. Find f, wavelength, h f in eV, E₀, E₂, and T* = h f/k_B. At 300 K, estimate ⟨n⟩ and state the regime.
3. HCl has reduced mass 1.63 × 10⁻²⁷ kg and ω = 5.43 × 10¹⁴ rad/s. Compute zero-point spread σ_x and σ_p, verify σ_x σ_p = h/(4π), and give mean kinetic and potential energies separately.
4. A ground-state oscillator has σ_x = 2.0 × 10⁻¹¹ m. Find minimum σ_p. If mass is 3.0 × 10⁻²⁶ kg, find σ_v and mean kinetic energy. What ω does σ_x imply for that mass?
5. Compute a† |3⟩, a |3⟩, a² |3⟩, and (a†)² |1⟩ with prefactors. Then compute ⟨4| x |3⟩ and ⟨2| x |3⟩ in units of x_zp.
6. A cavity mode holds n = 24 photons. Compare absorption strength, emission strength into the mode, and spontaneous emission alone, as ratios. An atom in the mode's field: explain in one line why net gain needs population inversion.
7. State n = 5: give nodes, parity, humps in |ψ|², σ_x/x_zp, turning point A/x_zp, and E₅ in units of h f. For n = 0, what probability lies beyond the classical turning points, and why is it not zero?
8. Ground state with x_zp = 1.0 × 10⁻¹¹ m. Probability within ±x_zp, within ±2 x_zp, and beyond ±√2 x_zp, using Gaussian results from the sprint. A classical oscillator of the same energy spends what fraction of time in |x| < A/2? Compare shapes in one sentence.
9. An operator proportional to x² acts on |3⟩. Which states appear, with what coefficients in units of x_zp²? State the selection rule and one spectroscopic use.
10. Coherent state with |α| = 30. Find ⟨n⟩, σ_n, relative fluctuation. Superposition (|1⟩ + |2⟩)/√2: give ⟨x⟩(t) amplitude in units of x_zp and oscillation frequency in terms of ω.
11. A bond has spectroscopic constants ω̃_e = 2,400 cm⁻¹ and ω̃_e x_e = 40 cm⁻¹. Compute fundamental, first overtone, and hot band 1 → 2 wavenumbers. Estimate bound level count and D_e in eV. Predict fundamental shift if reduced mass doubles, harmonic scaling only.
12. A superconducting qubit mode has f = 6.0 GHz. Find h f in eV, T*, and ⟨n⟩ at 300 K, at 0.10 K, and at 0.010 K. An Einstein solid has T_E = 600 K; estimate C/(3R) at 300 K.

## Essay questions

1. "Any smooth potential is a parabola near its minimum, so the harmonic oscillator is everywhere." Develop this claim across the sprint: molecule, crystal, field mode, qubit. For each, state what x and ω mean, where harmonicity fails, and one number showing the regime. End with where the claim becomes false or useless.
2. Zero-point energy is real but not minable. Argue both halves quantitatively: two measurable consequences with numbers, then the thermodynamic accounting that blocks extraction, including the Casimir cycle. Address the strongest version of the free-energy claim, not a straw version.
3. Equal spacing is the oscillator's special feature. Trace its consequences: single spectral line, shape-preserving wavepackets, stimulated emission factor, Planck distribution, and the need for anharmonicity in qubits and molecular overtones. Contrast with the square well at each step.
4. You are given three oscillators: f = 3 Hz spring, f = 10¹³ Hz molecular mode, f = 5 GHz qubit. For each, decide classical, thermal-quantum, or ground-state regime at 300 K and at the lowest temperature you can justify. Use T*, ⟨n⟩, and σ_x against system size. State what measurement would prove your classification wrong.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which results can you write from memory without looking: E_n ladder, zero-point spread, ladder actions with square roots, selection rule Δn = ±1, Planck occupation, Morse level formula? Mark each solid, shaky, or absent.
3. Did square-root factors, √(n + 1) versus √n, or unit conversions between cm⁻¹, eV, and kelvin cause errors? Which check caught or would have caught them?
4. How long did the sprint take, in how many sittings, and was the topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
