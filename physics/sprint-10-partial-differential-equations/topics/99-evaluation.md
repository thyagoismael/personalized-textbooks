# Evaluation — PHYS-010 Partial Differential Equations

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show your steps, state units where relevant, and check solutions by substitution when asked. Partial answers with correct setup are worth more than a bare final number.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

## Calculation questions

1. Classify each PDE as parabolic, hyperbolic, or elliptic, and give its order: (a) uₜₜ = 9uₓₓ; (b) uₜ = 2uₓₓ; (c) uₓₓ + u_yy = sin x; (d) uₜₜ + 3uₜ = 4uₓₓ.
2. Verify by substitution that u(x, t) = e^(−9α²π²t/L²)sin(3πx/L) solves uₜ = α²uₓₓ with u(0, t) = u(L, t) = 0. What is u(x, 0)?
3. A steel rod (α² = 1.7×10⁻⁵ m²/s) is 0.2 m long. Estimate the diffusion time L²/α² and the fundamental mode time constant L²/(α²π²). Give both in minutes.
4. Rod 0 ≤ x ≤ π, ends held at 0, uₜ = uₓₓ, initial u(x, 0) = sin x + 2sin 4x. Write u(x, t). Which term dominates at large t, and why?
5. Rod 0 ≤ x ≤ L, ends held at 0, initial temperature f(x) = 60 (constant). Write the first two nonzero terms of u(x, t) with coefficients evaluated.
6. Insulated rod 0 ≤ x ≤ L, initial f(x) = 30 + 12cos(2πx/L). Write u(x, t) for uₜ = α²uₓₓ and state the limit as t → ∞. Explain the limit in one sentence using conservation.
7. String: tension T = 90 N, mass per length μ = 0.0025 kg/m, length L = 0.6 m, fixed ends. Compute c, fundamental frequency ν₁, and third harmonic ν₃.
8. Infinite string, c = 2, initial displacement f(x) = e^(−x²), initial velocity g(x) = 0. Use d'Alembert's formula to write u(x, t) and evaluate u(0, 0.5) numerically (e^(−0.25) ≈ 0.779, e⁻¹ ≈ 0.368).
9. String 0 ≤ x ≤ π, fixed ends, uₜₜ = uₓₓ, u(x, 0) = 3sin 2x, uₜ(x, 0) = sin x. Write u(x, t) in closed form.
10. Which of these are harmonic? Verify with ∇²u: (a) x² − y²; (b) x² + y²; (c) e^y sin x; (d) xy.
11. Disk radius R = 3, ∇²u = −2, u = 0 on the boundary. Solve by particular plus homogeneous. Give u at the centre and check the sign physically.
12. Square 0 ≤ x ≤ π, 0 ≤ y ≤ π, u = 0 on all sides, ∇²u = −3sin 2x sin y. Find u in closed form and verify by substitution.

## Essay questions

1. A rod's temperature profile is a straight line from 100 °C to 0 °C, ends held fixed. A student says it must be changing because heat is flowing. Explain why the student is wrong, using curvature and the slice argument. Then describe a profile that is changing fast despite small gradients far from one point.
2. Compare heat and wave equations: order in time, reversibility, propagation speed, fate of fine structure (high modes), and what data each needs. Connect at least two of these differences to each other causally, not just as a list.
3. Explain separation of variables as a machine: what goes in (PDE, BCs, ICs), what the eigenvalue problem produces, why superposition is allowed, and how coefficients are found. Then state one kind of problem where the machine fails or must be modified, and why.
4. An engineer solves a steady heated-plate problem and gets an interior temperature higher than every boundary point, with no internal heating in the model. Using the maximum principle, argue something is wrong, and list two distinct possible causes (one numerical, one modelling) with a check for each.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: classifying PDEs; separation for heat; separation for wave; Laplace/Poisson BVPs; eigenfunction picture.
4. Did any explanation rely on a prerequisite you did not actually have (ODEs, Calculus III, Fourier series)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
