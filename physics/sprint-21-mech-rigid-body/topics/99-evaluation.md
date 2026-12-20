# Evaluation — PHYS-021 Rigid Body Dynamics

This evaluation covers all eight topics. It is the only part of the sprint fed back into the system. Your answers will be used to find gaps and adapt future material. A wrong answer is data, not a verdict. A blank answer is also data, but less useful: attempt everything, and write what you tried.

Rules. Work on paper, without looking back at the topics. A calculator is allowed for arithmetic. Show your steps, not only final answers: a correct answer with no visible method teaches the system nothing, and a wrong answer with visible method shows exactly where the reasoning broke. Attach units to physical quantities. Check each answer by units, size, or a limiting case, and write the check when you do one. Use g = 9.8 m/s². Principal moments are ordered I₁ ≤ I₂ ≤ I₃ unless a question states otherwise.

Suggested time: 100 minutes for Part A, 50 minutes for Part B. If you run long, note where you stopped. Speed is information too.

When you finish, scan the QR code above to copy the sprint UUID and send it to Muse with your answers (photos of your pages are fine). Submit the whole evaluation at once, not question by question.

## Part A — Calculation

1. (Centre of mass) Masses 2.0 kg at (0, 0), 3.0 kg at (0.60, 0), and 5.0 kg at (0, 0.80) m form a rigid frame. Find the CM coordinates. Then state the CM acceleration if external forces total (20, −10, 0) N.

2. (Centre of mass, energy split) A solid disc M = 6.0 kg, R = 0.30 m rolls without slipping at V = 4.0 m/s. Find ω, K_trans, K_rot, and total K. State which theorem justifies adding the two parts.

3. (Inertia tensor) A 3.0 kg mass sits at (0.40, −0.30, 0) m on a massless frame, about the origin. Compute I_xx, I_yy, I_zz, and I_xy. Then find L for ω = (0, 0, 10) rad/s.

4. (Inertia tensor) For the body of Question 3, find L for ω = (10, 0, 0) rad/s and the angle between L and ω. Explain in one sentence why they are not parallel.

5. (Principal axes) A tensor has xy block [[10, −3], [−3, 2]] kg·m² and I_zz = 11 kg·m², other products zero. Find the three principal moments, order them, and give the eigenvector direction for the smallest moment. Check a triangle inequality.

6. (Principal axes) A uniform block M = 12 kg has sides 0.60 × 0.40 × 0.20 m. Find its principal moments about the CM, order them I₁ ≤ I₂ ≤ I₃, say which physical axis carries I₂, and classify the top.

7. (Energy and L vector) Principal moments (3, 5, 9) kg·m², ω = (2, 2, 1) rad/s. Find L, K by (1/2)Σ Iᵢωᵢ², and verify K = (1/2) ω · L.

8. (Energy, dissipation) A dissipative satellite has moments (80, 100, 160) kg·m² and |L| = 400 kg·m²/s, initially spinning about the I₁ axis. Find initial K, final K after settling about I₃, and energy dissipated. State what is conserved and what is not.

9. (Euler's equations) Moments (3, 5, 9) kg·m², torque-free, instant ω = (1, 2, 1) rad/s. Find ω̇₁, ω̇₂, ω̇₃ and verify dK/dt = 0 numerically.

10. (Torque-free precession and instability) (a) A symmetric top I₁ = I₂ = 0.050, I₃ = 0.080 kg·m² spins with ω₃ = 40 rad/s, torque-free. Find Ω_body. (b) An asymmetric body with moments (2, 4, 7) kg·m² spins at Ω = 15 rad/s about its intermediate axis. Find the instability growth rate λ and e-folding time.

11. (Gyroscope/top) A top M = 0.25 kg, d = 0.040 m, I₁ = 9.0 × 10⁻⁵, I₃ = 6.0 × 10⁻⁵ kg·m² spins at ω₃ = 250 rad/s. Find (a) fast-top precession rate Ω, (b) minimum ω₃ for a stable sleeping top, (c) approximate nutation frequency I₃ω₃/I₁.

12. (Rolling and slipping) (a) A solid sphere rolls without slipping down a 25° slope. Find A_CM and minimum μ_s. (b) The same sphere is thrown sliding on horizontal ground at V₀ = 14 m/s with ω₀ = 0, μ_k = 0.25. Find time to grip and final rolling speed, and state the fraction of kinetic energy lost.

## Part B — Essay

Write in your own words. Short paragraphs. Formulas may support the explanation but cannot replace it. Aim for 120–200 words per answer.

1. A student says: "No torque means the spin vector ω is constant, so a torque-free body cannot wobble or flip." Correct this precisely, distinguishing L, ω, inertial frame, and body frame, and give one concrete motion that refutes the claim.

2. Explain the intermediate-axis instability: why spin about I₂ is unstable while spin about I₁ and I₃ is stable, what the Dzhanibekov flip looks like, and why angular momentum conservation is obeyed throughout.

3. A spinning top precesses instead of falling, and precesses faster as it slows down. Explain using τ = dL/dt, state the fast-top formula and its assumptions, and describe the sequence from sleeping top to fall as friction acts.

4. Rolling without slipping needs friction, yet ideal rolling dissipates no energy, while slipping dissipates energy until grip. Explain both halves using the contact point's velocity, and give one case where friction on a rolling body points in the direction of travel.

## Self-report (answer honestly; this adapts the next sprint)

1. Which topic felt hardest? Which felt already known?
2. Where did you get stuck longest, and what unstuck you, if anything?
3. Did you use the solutions in the topics before attempting the exercises? Be exact; there is no penalty, only calibration.
4. How many sittings did the sprint take, roughly, and how long was each?
