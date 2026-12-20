# Evaluation — PHYS-003 Calculus II: Integrals and Series

This evaluation covers all eight topics. It is the only part of the sprint fed back into the system. Your answers will be used to find gaps and adapt the next sprint. A wrong answer is data, not a verdict. A blank answer is also data, but less useful: attempt everything, and write what you tried. Partial mastery is normal; the point is to locate exactly where the reasoning holds and where it breaks, measured against your own previous answers, not against anyone else.

Rules. Work on paper, without looking back at the topics. A calculator is allowed for arithmetic. Show your steps, not only final answers: a correct answer with no visible method teaches the system nothing, and a wrong answer with visible method shows exactly where the reasoning broke. For every antiderivative, write the differentiation check. Attach units to physical quantities. State a size, unit, or limiting-case check where the question asks for one.

Suggested time: 120 minutes for Part A, 45 minutes for Part B. If you run long, note where you stopped. Speed is information too.

When you finish, scan the QR code above to copy the sprint UUID and send it to Muse with your answers (photos of your pages are fine). Submit the whole evaluation at once, not question by question.

## Part A — Calculation

1. (Accumulation from data) A pump's flow rate is logged every minute: at t = 0, 1, 2, 3, 4 min the rates are 2, 5, 8, 8, 5 L/min. Estimate the volume delivered in 4 minutes using the trapezoidal rule. State the units and one reason the true volume could differ from your estimate.

2. (Fundamental theorem) A motor's power draw is P(t) = 3t² + 2 kW, t in hours, from t = 0 to t = 2. Find the energy used, in kWh, showing the antiderivative. Give a size check using the minimum and maximum power on the interval.

3. (Antiderivative and initial condition) A tank's volume changes at rate dV/dt = 6t − 4 litres per minute. At t = 0 the tank holds 50 litres. Find V(t), and the volume at t = 3 min. When is the volume back to 50 litres (other than t = 0)?

4. (Substitution, definite) Evaluate ∫₀¹ 3x²/(x³ + 1) dx, converting the limits to the new variable. Give a size check.

5. (Substitution, indefinite) Find ∫sin x · e^(cos x) dx and verify by differentiating.

6. (Integration by parts) Evaluate ∫₀¹ x eˣ dx exactly. State u and dv, show the boundary term separately, and give a decimal approximation with a size check.

7. (Partial fractions) Find ∫(x + 4)/((x + 1)(x + 3)) dx. Show how you found the constants, and verify by differentiating or recombining.

8. (Trig integral) Evaluate ∫₀^π sin²x dx. Explain in one sentence why the average value of sin²x on this interval makes the answer predictable before computing.

9. (Improper integral) Determine whether ∫₁^∞ dx/x^(4/3) converges. If it does, find its value as a limit. Then state, without computing, whether ∫₁^∞ dx/(x^(4/3) + 5) converges, and why.

10. (Series classification) Classify each series as convergent or divergent, naming the test used: (a) Σ_{n=1}^∞ 1/n³, (b) Σ_{n=1}^∞ n/(2n + 1), (c) Σ_{n=1}^∞ 3ⁿ/n!.

11. (Geometric and alternating) (a) Sum Σ_{n=0}^∞ (2/3)ⁿ exactly. (b) The series Σ(−1)ⁿ⁺¹/√n: does it converge? Absolutely or conditionally? Bound the error if you stop after 100 terms.

12. (Taylor approximation) Use the Maclaurin series of cos x to approximate cos(0.4) with three nonzero terms. The true value is 0.921061. Compute your error and compare it with the first omitted term. Then state the radius of convergence of the cos series and what that implies about using it at x = 10 (with enough terms).

## Part B — Essay

Write in your own words. Short paragraphs. Formulas may support the explanation but cannot replace it. Aim for 120–200 words per answer.

1. A student computes ∫₋₁¹ dx/x = 0 "because the function is odd". Explain precisely why this is wrong, what the correct conclusion is, and what general habit would have caught the error before computing.

2. Explain why ∫₁^∞ dx/x diverges but ∫₁^∞ dx/x² converges, to someone who says "both integrands go to zero and both intervals are infinite, so they should behave the same". Use accumulation language, not just the p-test name.

3. Integration by parts is described as "trading a hard integral for an easier one plus a correction". Explain the trade using ∫x eˣ dx, including why the choice of u matters and what a bad choice does.

4. A sensor engineer linearises a response curve around its operating point and uses the linear model far from that point, where it fails badly. Explain this using Taylor series: what the linear model is, what determines where it can be trusted, and how she could have estimated the failure in advance.

## Part C — Self-report (answer honestly; this adapts the next sprint)

1. Which topic felt hardest? Which felt already known?
2. Where did you get stuck longest, and what unstuck you, if anything?
3. Did you use the solutions in the topics before attempting the exercises? Be exact; there is no penalty, only calibration.
4. How many sittings did the sprint take, roughly, and how long was each?
