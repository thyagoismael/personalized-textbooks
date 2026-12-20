# Evaluation — PHYS-012 Numerical Methods

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show your steps, state units where relevant, and give error estimates where asked. Partial answers with correct setup are worth more than a bare final number. A calculator is allowed; writing and running code is allowed if you say so, but show the method, not only the output.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

## Calculation questions

1. An approximation to a mass is 9.98 kg against a true 10.00 kg. Give absolute and relative error. Then compute the condition number κ for f(x) = x³ and state what relative error in x³ follows from a relative error of 10⁻⁴ in x.
2. In double precision the spacing near 1 is about 2.22×10⁻¹⁶. Estimate the spacing near 10⁹, and explain in one sentence why 10¹⁶ + 1 = 10¹⁶ in floating point.
3. Bisection for a root starts with bracket width 2. How many iterations guarantee width below 10⁻⁷? After 10 iterations, what is the width?
4. One Newton step for √3 (f(x) = x² − 3) from x₀ = 1.7: compute x₁ and its error against √3 ≈ 1.7320508. What error do you expect after one more step, and why?
5. Newton applied to f(x) = x³ − 2x + 2 from x₀ = 0 cycles. Show the cycle explicitly, and state two safeguards a production solver would use.
6. Central difference for f(x) = eˣ at x = 1 with h = 0.01 gives about 2.718327. Exact derivative is e ≈ 2.718282. Give the error, predict the error at h = 0.005, and state what eventually stops the error from shrinking as h decreases further.
7. A position sensor has noise δ = 0.001 m and samples every h = 0.02 s. Estimate the noise in a central-difference velocity and in a second-difference acceleration. Which is usable if the true acceleration is about 2 m/s²?
8. ∫₀¹ x² dx by trapezoid and by Simpson, both with n = 2. Give both values, both errors against 1/3, and explain the Simpson result.
9. Trapezoid values for some integral are T₄ = 1.727222 and T₈ = 1.720519. Estimate the error in T₈ and give a Richardson-extrapolated value. State the assumption behind the estimate.
10. Solve by Gaussian elimination with partial pivoting: 2x + y − z = 8; −3x − y + 2z = −11; −2x + y + 2z = −3. Verify by substitution into the original equations. Then explain, using A = [[1, 1], [1, 1.0001]], why a tiny residual does not guarantee an accurate solution.
11. Euler for y′ = −y, y(0) = 1, h = 0.1, ten steps: give y₁₀ (0.9¹⁰ may be used) and the error against e⁻¹ ≈ 0.367879. Then give the stability limit on h for y′ = −20y and describe what Euler does at h = 0.15.
12. One RK4 step for y′ = −2y, y(0) = 1, h = 0.5, and two such steps to t = 1: give both values and compare the second with e⁻² ≈ 0.135335. If step doubling on some RK4 run gives y_coarse and y_fine differing by 0.00015, estimate the error in y_fine.

## Essay questions

1. Explain catastrophic cancellation and conditioning to a shopkeeper, with one concrete example each. Then distinguish: which of the two can a better algorithm fix, which can it not, and why?
2. Bisection is slow and guaranteed; Newton is fast and fragile. Describe how a combined solver gets both properties, what invariant it maintains, and two distinct Newton failure modes it must guard against.
3. "Differentiation amplifies noise; integration smooths it." Explain both halves from the formulas, with a sensor example for differentiation and a data-table example for integration. What practical consequence follows for estimating velocity and acceleration from position data?
4. You simulate a pendulum in Python and get a period. Describe the four validation checks you would run before believing the number, what each check can catch, and what you would record so the run is reproducible in six months.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: error and conditioning; bisection and Newton; numerical differentiation; trapezoid and Simpson; Gaussian elimination and pivoting; Euler stability; RK4 and step doubling; simulation validation.
4. Did any explanation rely on a prerequisite you did not actually have (calculus, linear algebra, ODEs, Python)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
