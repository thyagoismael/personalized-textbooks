# 7. Coupled ODEs and normal modes (introduction)

Two masses on a bench, connected by springs: wall—spring—mass 1—spring—mass 2—spring—wall. Push mass 1 and both move, exchanging energy in a complicated-looking dance. Yet the motion decomposes into two simple patterns: both masses swinging together, and both swinging oppositely, each at its own frequency. Those patterns are **normal modes**. Molecules vibrate in normal modes. Buildings sway in normal modes. Coupled pendulums, electrical networks, and predator-prey models all need the same idea: several unknowns, several equations, solved together using the linear algebra of PHYS-004.

## 7.1 Systems and matrix form

A **system** of ODEs has several unknown functions. First-order linear systems with constant coefficients are written

x' = Ax,

where x is a vector of unknowns and A is a constant matrix. Second-order systems can be converted: introduce velocities as new variables. For one spring-mass, x'' = −(k/m)x becomes, with v = x': x' = v, v' = −(k/m)x, matrix [[0, 1], [−k/m, 0]]. Every higher-order linear ODE is a first-order system in disguise. That is why control theory and numerical solvers standardise on x' = Ax + Bu form.

Guess exponential solutions as in Topic 4: x = v e^(λt), where v is a constant vector and λ (lambda) a number. Then x' = λv e^(λt) = A v e^(λt), so Av = λv. Exactly the eigenvalue problem from linear algebra: λ must be an **eigenvalue** of A, v an **eigenvector**. Each eigenpair gives a solution v e^(λt); the general solution combines them, coefficients set by initial conditions. Real λ: exponential growth/decay along direction v. Complex λ = α ± iβ: oscillation at frequency β with envelope e^(αt), in the plane spanned by the eigenvector's real and imaginary parts. Topic 4's root table was this, for a 2×2 companion matrix.

> **Misconception:** "Coupled means unsolvable except numerically." Linear constant-coefficient systems are solved exactly by eigenvalues, however many equations, provided enough independent eigenvectors exist. Nonlinear coupling is where exact methods usually die. Know which world you are in.

## 7.2 Worked example: two tanks exchanging salt

Two 100 L tanks, flows exchange liquid between them at 5 L/min each way, no inflow or outflow. Salt amounts x₁, x₂ (grams). Tank 1 loses 5(x₁/100) per minute to tank 2 and gains 5(x₂/100): x₁' = −0.05x₁ + 0.05x₂. Symmetrically x₂' = 0.05x₁ − 0.05x₂. Matrix A = [[−0.05, 0.05], [0.05, −0.05]].

Eigenvalues: trace −0.10, determinant 0.0025 − 0.0025 = 0, so λ(λ + 0.10) = 0, λ = 0 and λ = −0.10. Eigenvector for λ = 0: −0.05v₁ + 0.05v₂ = 0, v = (1, 1): equal amounts, nothing changes. Eigenvector for λ = −0.10: 0.05v₁ + 0.05v₂ = 0, v = (1, −1): opposite amounts, difference decays. General solution: x = C₁(1, 1) + C₂(1, −1)e^(−0.10t). Start x₁(0) = 200, x₂(0) = 0: C₁ + C₂ = 200, C₁ − C₂ = 0, C₁ = C₂ = 100. So x₁ = 100 + 100e^(−0.1t), x₂ = 100 − 100e^(−0.1t). Check: x₁' = −10e^(−0.1t); −0.05x₁ + 0.05x₂ = −0.05(200e^(−0.1t)) = −10e^(−0.1t). Correct. Total salt 200 g conserved — the λ = 0 mode is conservation. Difference decays with τ = 10 min. Limit: both 100 g, equal concentration. Every part is interpretable. That interpretability is the point of modes.

## 7.3 Worked example: two masses, normal modes

Masses m each, springs stiffness k each (wall springs and coupling spring all k), displacements x₁, x₂ from equilibrium, no damping. Forces: mass 1 feels −kx₁ from left spring and k(x₂ − x₁) from middle spring. So m x₁'' = −2kx₁ + kx₂. Similarly m x₂'' = kx₁ − 2kx₂. Divide by m, set k/m = 1 for clean numbers (units 1/s²):

x₁'' = −2x₁ + x₂, x₂'' = x₁ − 2x₂.

Guess x = v cos(ωt) (oscillation, no decay expected). Then x'' = −ω²v cos(ωt), so −ω²v = Mv where M = [[−2, 1], [1, −2]]. Eigenvalues of M: (−2 − λ)² − 1 = 0, λ = −1 or −3. So ω² = 1 or 3, ω = 1 or √3 ≈ 1.73 rad/s.

Mode 1, λ = −1: −v₁ + v₂ = 0, v = (1, 1). Masses move together, middle spring never stretches, each mass feels one spring: ω = √(k/m) = 1. Consistent. Mode 2, λ = −3: v₁ + v₂ = 0, v = (1, −1). Masses move oppositely, middle spring stretches double, effective stiffness 3k: ω = √(3k/m) = √3. Consistent. General motion: x = (1, 1)(A cos t + B sin t) + (1, −1)(C cos(√3 t) + D sin(√3 t)). Four constants, four initial conditions (two positions, two velocities). Any dance is a sum of the two modes. Energy sloshes between masses when both modes are present with similar size, because they drift in and out of phase — beats, the same phenomenon as two close musical notes.

Check mode 2 directly: x₁ = cos(√3 t), x₂ = −cos(√3 t). x₁'' = −3cos(√3 t). −2x₁ + x₂ = −2cos − cos = −3cos. Correct.

With general k, m: frequencies √(k/m) and √(3k/m). Stiffer or lighter raises both. A molecule like CO₂ has modes of exactly this character: symmetric stretch, asymmetric stretch, bending — each absorbing infrared light at its frequency, which is why greenhouse gases are selective about wavelengths. The bench-top springs and the atmosphere share linear algebra.

## 7.4 Stability from eigenvalues

For x' = Ax, eigenvalues decide fate. All real parts negative: every solution decays to zero, stable equilibrium. Any positive real part: growth along that mode, unstable. Zero or pure imaginary: persistent motion, conservation or undamped oscillation. This is Topic 4's root reading, generalised, and it is how engineers certify that a bridge mode, a power grid, or a control loop will not diverge — compute eigenvalues, check real parts. Damping shifts eigenvalues left; feedback control is, in large part, the art of moving eigenvalues where you want them.

A warning on scope: this works for linear systems. Linearise a nonlinear system near equilibrium and eigenvalues describe small disturbances only. Large disturbances can leave the neighbourhood where linearisation holds. The pendulum swung high, the tank overflowing, the population crashing: nonlinear territory, later tools.

> **Misconception:** "Normal modes are a physics curiosity." They are the coordinate system in which coupled problems become uncoupled. In mode coordinates each mode obeys its own single ODE from Topics 4–6. Diagonalisation in linear algebra and normal modes in mechanics are one idea: find coordinates where the system separates.

## Exercises

1. Write x'' + 4x = 0 as a first-order system x' = Ax. Find eigenvalues of A.
2. System x₁' = −x₁ + 2x₂, x₂' = 2x₁ − x₂. Find eigenvalues and eigenvectors. Is the origin stable?
3. Two tanks as in Section 7.2, but x₁(0) = 300, x₂(0) = 100. Find x₁(t), x₂(t).
4. Two masses as in Section 7.3 with k/m = 4. Find mode frequencies and mode shapes.
5. In Section 7.3 (k/m = 1), initial conditions x₁(0) = 2, x₂(0) = 0, velocities zero. Find x₁(t), x₂(t). (Equal mix of modes.)
6. A = [[0, 1], [−9, −0.6]]. Interpret as an oscillator: find ω₀ and ζ from the matrix, and eigenvalues approximately.
7. System x₁' = x₁, x₂' = −2x₂. Solve with x₁(0) = 1, x₂(0) = 3. Describe stability: which initial conditions decay?
8. Coupled pendulums have mode frequencies 1.0 and 1.1 rad/s. Starting with one pendulum displaced, roughly how long until energy mostly transfers to the other? (Beat period 2π/(difference); transfer at half that.)

## Solutions

1. Let v = x'. State (x, v): x' = v, v' = −4x. A = [[0, 1], [−4, 0]]. Characteristic λ² + 4 = 0, λ = ±2i. Oscillation ω = 2, matching Topic 4.
2. Trace −2, determinant 1 − 4 = −3. λ² + 2λ − 3 = (λ + 3)(λ − 1), λ = 1, −3. λ = 1: −2v₁ + 2v₂ = 0, v = (1, 1), growing mode. λ = −3: 2v₁ + 2v₂ = 0, v = (1, −1), decaying. Positive eigenvalue: origin unstable. Generic solutions grow along (1, 1).
3. x = C₁(1, 1) + C₂(1, −1)e^(−0.1t). C₁ + C₂ = 300, C₁ − C₂ = 100, C₁ = 200, C₂ = 100. x₁ = 200 + 100e^(−0.1t), x₂ = 200 − 100e^(−0.1t). Total 400 conserved, limit 200 each. Check t = 0: 300, 100. Correct.
4. M = [[−8, 4], [4, −8]], eigenvalues −4 and −12 (scale Section 7.3 by 4). ω = 2 and √12 = 2√3 ≈ 3.46 rad/s. Shapes (1, 1) and (1, −1) unchanged: scaling k/m changes frequencies, not shapes, here.
5. x = (1, 1)A cos t + (1, −1)C cos(√3 t) (sine terms zero: zero initial velocities). x₁(0) = A + C = 2, x₂(0) = A − C = 0, A = C = 1. x₁ = cos t + cos(√3 t), x₂ = cos t − cos(√3 t). Check x₁(0) = 2, x₂(0) = 0. Energy exchanges as modes drift in phase.
6. v' = −9x − 0.6v means x'' + 0.6x' + 9x = 0. ω₀ = 3 rad/s, 2ζω₀ = 0.6, ζ = 0.1. Eigenvalues −ζω₀ ± iω_d = −0.3 ± i(3√0.99) ≈ −0.3 ± 2.99i. Stable, light damping.
7. x₁ = e^t, x₂ = 3e^(−2t). Eigenvalues 1, −2: saddle. Only initial conditions with x₁(0) = 0 exactly decay; any x₁ component grows. Unstable in practice, since exact zero is unattainable.
8. Difference 0.1 rad/s, beat period 2π/0.1 ≈ 62.8 s, transfer at half: ≈ 31 s. Weak coupling, slow exchange. Stronger coupling splits frequencies more and transfers faster.

## Essay prompts

1. Why do eigenvalues of A decide stability of x' = Ax? Explain using the mode decomposition, and state the limitation for nonlinear systems.
2. In the two-tank example, one eigenvalue was exactly zero. What physical fact does that encode, and what change to the plumbing would make it negative?
3. Explain to a shopkeeper with two coupled pendulums on his counter why energy moves from one to the other and back, using the idea of two modes drifting in and out of phase. Avoid the word eigenvalue, then add one sentence with it.

## Summary

Linear systems x' = Ax are solved by eigenvalues: x = v e^(λt) with Av = λv. Oscillatory second-order systems give normal modes, patterns moving at single frequencies, and general motion is their sum. Eigenvalue real parts decide stability. In mode coordinates the coupled system uncouples into single ODEs you already know.

**What you can now do:** write coupled problems in matrix form, find modes and frequencies for small systems, and judge stability from eigenvalues.

**Used later in:** vibrations of structures and molecules, coupled circuits, control theory, and partial differential equations by mode expansion (node math-ordinary-differential-equations).
