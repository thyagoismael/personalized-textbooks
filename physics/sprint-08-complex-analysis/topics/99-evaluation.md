# Evaluation — PHYS-008 Complex Numbers and Complex Analysis

This evaluation covers all eight topics: complex arithmetic and the plane, polar form and Euler's formula, phasors, analytic functions and the Cauchy–Riemann equations, contour integrals and Cauchy's theorem, residues and real integrals, complex amplitude in waves and oscillations, and AC circuits and signals. It is the only part of the sprint fed back into the system to adapt future material. Topic exercises were for practice; this is the measurement. A wrong answer here is data about what to reteach, not a verdict on ability. Partial credit in the real sense: show your method, state conventions (cosine reference, peak or RMS, sign convention for waves), and include checks where you can. An answer with a stated convention and a check is worth more than a bare number, even if the number slips.

Work without looking back at the topics if you can; if you must look something up, note which item and what you looked up in the self-report. That distinction — recall versus recognition — is exactly what the adaptation needs. Use radians unless a problem states degrees. Calculator arithmetic is fine; symbolic steps must be yours.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code below) together with your answers, so they are matched to this sprint.

## Calculation problems

1. Compute (4 − 3i)(2 + i) and (4 − 3i)/(2 + i). Give modulus and argument (principal, degrees) of each result, and verify one modulus by the product/quotient rule.
2. Write −2 − 2i and 3√3 − 3i in polar form r e^(iθ) with principal θ in radians. Then compute ((−2 − 2i))⁴ using polar form.
3. Find all cube roots of −27i. Give each in polar and rectangular form, and verify one by cubing.
4. Signals x₁ = 6 cos(ωt + 30°) and x₂ = 6 cos(ωt − 90°) (peak). Find the phasor sum, and the resulting time signal amplitude and phase. Check your result at t = 0 against the original signals.
5. A current i(t) = 2 cos(500t + 45°) A (peak). Find phasors and time expressions for di/dt and ∫i dt (ignore integration constant). State units.
6. For f(z) = z³ − 2iz, write u(x, y) and v(x, y), verify the Cauchy–Riemann equations, and compute f′(1 − i).
7. Determine where f(z) = 1/(z² + 4) is analytic, classify its singularities, and compute its residues at each singularity.
8. Compute ∫_C (z² + 1)/(z − 2i) dz around |z| = 3 counterclockwise, and ∫_C (z² + 1)/(z − 2i) dz around |z| = 1 counterclockwise. Justify each by naming the theorem used and where the singularity sits.
9. Evaluate ∫ from −∞ to ∞ of dx/(x² + 2x + 5) by residues. State the poles, which one is enclosed, the residue, and why the arc contribution vanishes. Then give ∫ from 0 to ∞ if you can obtain it — or explain why the half-line value is not simply half the full-line value here.
10. Evaluate ∫ from −∞ to ∞ of cos(3x)/(x² + 9) dx by residues. State which half-plane you close in and why.
11. An oscillator has ω₀ = 30 rad/s and γ = 3 /s. Find ω_d, Q, the decay factor after 0.5 s, and the resonant amplitude relative to static deflection under sinusoidal force. If damping doubles, what happens to Q and resonant amplitude?
12. Series RLC: R = 20 Ω, L = 0.05 H, C = 200 µF, source 220 V RMS at 60 Hz. Compute Z (rectangular, modulus, angle), current RMS and phase, average power P, reactive power Q, power factor, and the resonant frequency f₀. Is the circuit net inductive or capacitive at 60 Hz? Show a check (element voltages or power balance).

## Essay prompts

1. Explain why multiplication by i is rotation, and how that single fact grows into phasors for AC circuits. Your explanation should work for an intelligent reader who has never seen complex numbers, and should include one measurable consequence (phase, power factor, or resonance).
2. Analyticity is a strong condition: Cauchy–Riemann coupling, harmonic parts, rigidity, contour integrals vanishing unless singularities are enclosed. Explain what physical or computational power this buys, using at least two examples from the sprint (potential fields, residue integrals, stability/poles, or filters). Where does the power stop — what can complex methods not do for nonlinear or multi-frequency problems in one step?
3. A colleague insists the imaginary part is "not real" and should be discarded as soon as it appears. Refute or qualify this using waves/interference and circuits: identify exactly when taking the real part is correct, when discarding early destroys the answer, and what the imaginary part encodes in each case.
4. Resonance appears in Topic 7 (mechanical) and Topic 8 (electrical) with the same mathematics. Map the quantities between the two systems (force, displacement/velocity, mass, stiffness, damping versus voltage, current, inductance, capacitance, resistance), explain Q and phase in both, and give one design decision that transfers across the analogy and one place where the analogy misleads.

## Self-report

Answer briefly, honestly; this guides the next sprint's difficulty.

- Which topics felt solid, which felt shaky, and which felt like reading a foreign language? Name topic numbers.
- Which evaluation items did you look up, guess, or leave incomplete? What exactly was missing — a formula, a concept, arithmetic speed, convention confusion?
- Time taken, and whether you worked in one sitting or several.
- Confidence per section (arithmetic/polar, phasors, analytic/contour/residues, waves, circuits): low / medium / high.
- Anything in the sprint that seemed wrong, unclear, or not worth the pages. Specific beats polite.
