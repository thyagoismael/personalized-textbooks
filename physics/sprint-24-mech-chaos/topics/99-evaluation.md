# Evaluation — PHYS-024 Nonlinear Dynamics and Chaos

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show your steps, state units, and state which formulas you used. Partial answers with correct setup are worth more than a bare final number. For iterates, show each step; do not just report a final value from a calculator without the sequence.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

Constants and formulas you may use: g = 9.81 m/s²; pendulum period T ≈ T₀(1 + θ₀²/16 + 11θ₀⁴/3072), T₀ = 2π√(L/g); Feigenbaum δ ≈ 4.669; horizon t ≈ (1/λ) ln(Δ/δ₀).

## Calculation questions

1. A pendulum has L = 2.00 m and swings with amplitude θ₀ = 1.20 rad. Compute T₀, the corrected period T, and the percentage difference. State the physical reason the correction is positive.
2. Find all fixed points of x' = 2x − x³, classify each by f'(x*), and give the time constant at each stable point. Where does a trajectory starting at x = 0.1 end, and where does one starting at x = −3 end?
3. A fixed point has Jacobian J = [[−0.3, 2], [−2, −0.3]]. Compute trace, determinant, eigenvalues, and type. Give decay time constant, oscillation period, and amplitude factor per loop.
4. Saddle-node system x' = r + x² with r = −0.09. Find fixed points, classify, give the stable time constant. Then r increases slowly through 0: describe what happens to a trajectory resting on the stable branch, and name the phenomenon when r is decreased again in a fuller system.
5. Pitchfork x' = r x − x³ at r = 0.25: stable amplitudes, f' at those points, time constant. At what r would amplitude be 0.8? Why does amplitude grow only as √r?
6. Hopf normal form r' = μ r − r³, θ' = 5, with μ = 0.16. Limit cycle radius and period. What is the behaviour for μ = −0.16, and what changes at μ = 0?
7. van der Pol oscillator with μ = 0.3: linearized eigenvalues at the origin, amplitude growth rate and doubling time, and the approximate limit-cycle amplitude. Explain in one line why amplitude settles there.
8. A chaotic system has λ = 0.4 per day. Initial error δ₀ = 10⁻⁵, tolerance Δ = 0.05. Compute error doubling time and predictability horizon. How much horizon does a 1000-fold improvement in δ₀ buy?
9. Logistic map r = 2.9, x₀ = 0.2: iterate four steps showing each value. Find the fixed point, f' there, Lyapunov exponent per iteration, and state whether convergence alternates.
10. Logistic map r = 3.3: compute the exact 2-cycle values from x = [(r+1) ± √((r−3)(r+1))]/(2r), the multiplier (product of f' around the cycle), and stability. Verify by applying f to one cycle point.
11. An experiment shows period doublings at parameter values 3.40, 3.47, 3.56 (successive). Use Feigenbaum scaling to estimate the accumulation point where chaos begins, state the formula used, and name one assumption behind the estimate.
12. Driven pendulum θ'' + 0.4θ' + sin θ = A cos(0.8t) in its chaotic regime, λ₁ = 0.25 per time unit. Compute drive period, phase-volume contraction factor per drive period, sum of the three Lyapunov exponents, and predictability horizon for δ₀ = 10⁻⁷, Δ = 0.1.

## Essay questions

1. Explain to a shopkeeper how a regularly pushed swing can move irregularly forever with nothing random involved, why starting it almost the same way does not repeat the motion, and what can still be predicted. Use sensitivity, one horizon number, and avoid claiming the motion is lawless.
2. Distinguish fixed point, limit cycle, quasiperiodic motion, and chaos by: Poincaré section appearance, sign of the largest Lyapunov exponent, and whether long-term point prediction works. Then explain why chaos is impossible in an autonomous plane system but possible in the driven pendulum.
3. Supercritical versus subcritical bifurcations: explain the difference using amplitude versus parameter and finite disturbances, give one engineering example of each, and state what design margin each demands. Include hysteresis and critical slowing down where they belong.
4. "Simple equations give simple behaviour, and chaotic behaviour proves the model is wrong or incomplete." Refute both halves using the logistic map and the driven pendulum, then state what a chaotic model does predict well and how you would test a claim that a real data set is chaotic rather than noisy.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: nonlinear versus linear; fixed points and Jacobian stability; phase portraits and separatrices; bifurcations; limit cycles and van der Pol; Lyapunov exponents and horizons; logistic map and period doubling; driven pendulum and strange attractors.
4. Did any explanation rely on a prerequisite you did not actually have (ODEs, eigenvalues, Taylor expansion, logarithms, polar coordinates)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
