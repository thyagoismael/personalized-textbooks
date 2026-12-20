# 7. Runge–Kutta Methods and Step-Size Error

Euler's defect is that it uses the slope only at the start of the step, then walks blindly for the whole step. The obvious repair: sample the slope at a few points inside the step and average them intelligently. That is the **Runge–Kutta** family. The classical fourth-order method, RK4, is probably the most used ODE algorithm in existence: four slope evaluations per step, global error O(h⁴), and accuracy so much better than Euler that the comparison is almost unfair. This topic defines the midpoint method and RK4, measures them against Euler on the same problem, and then covers the professional half of the subject: estimating your own error by step doubling and adapting h automatically.

## Midpoint method: second order from two samples

Take an Euler half-step to the midpoint, evaluate the slope there, and use that slope for the full step:

k₁ = f(tₙ, yₙ); k₂ = f(tₙ + h/2, yₙ + (h/2)k₁); yₙ₊₁ = yₙ + h k₂.

The midpoint slope represents the step far better than the starting slope. Global error is O(h²): halving h quarters the error. Two evaluations per step buy a whole order.

## RK4: four samples, fourth order

Classical RK4 samples at the start, twice at the midpoint, and at the end, with weights 1, 2, 2, 1 — Simpson's weights again, no coincidence:

k₁ = f(tₙ, yₙ)

k₂ = f(tₙ + h/2, yₙ + (h/2)k₁)

k₃ = f(tₙ + h/2, yₙ + (h/2)k₂)

k₄ = f(tₙ + h, yₙ + h k₃)

yₙ₊₁ = yₙ + (h/6)(k₁ + 2k₂ + 2k₃ + k₄).

Local error O(h⁵), global error O(h⁴). The weights and sample points are chosen so the Taylor expansion of the step matches the true solution through the h⁴ term. For systems, y and each k are vectors and the same formulas apply componentwise; this is how pendulums, circuits and orbits are actually stepped in introductory simulation.

## Worked example 1: decay, three methods, same h

y′ = −y, y(0) = 1, target y(1) = e⁻¹ ≈ 0.367879441. With h = 0.5 (two steps): Euler gives 0.25, error −0.117879. Midpoint gives 0.390625, error +0.022746. RK4 gives 0.368171, error +0.000291. Same step size, errors in the ratio roughly 400 : 78 : 1. With h = 0.25: Euler error −0.051473, midpoint +0.004650, RK4 +1.48×10⁻⁵. With h = 0.1: Euler −0.019201, midpoint +0.000662, RK4 +3.33×10⁻⁷. Verify orders from the table: RK4 error from h = 0.5 to 0.25 shrinks by 0.000291/0.0000148 ≈ 19.7, close to 2⁴ = 16 (not exact because h is not yet tiny); midpoint shrinks by about 4.9, near 2² = 4; Euler by about 2.3, near 2. The orders are real, measurable, and the first thing to check in any solver you write.

Cost accounting: RK4 uses 4 evaluations per step against Euler's 1. But to reach error 10⁻⁶ on this problem, Euler needs h around 5×10⁻⁶, about 200,000 steps and evaluations. RK4 at h = 0.1 already has error 3.3×10⁻⁷ with 10 steps, 40 evaluations. Higher order is not a luxury; it is a factor of thousands in cost at tight tolerances. At loose tolerances the gap narrows, which is why method choice still depends on the accuracy you actually need.

## Stability, briefly and honestly

RK4 is still explicit, so it still has a stability limit for decay: for y′ = λy it is stable roughly for h|λ| below about 2.78, versus Euler's 2. Better, not magic. A stiff problem with λ = −1000 still forces h below about 0.0028 for stability even if accuracy would allow far larger steps after the transient. That is the boundary of explicit Runge–Kutta, and the reason implicit methods (backward Euler, Rosenbrock, BDF) exist. Use RK4 where it belongs — non-stiff problems, which include most mechanics, orbits, and introductory physics — and recognise stiffness when step sizes collapse for no accuracy reason.

The oscillator check from Topic 6, repeated: x″ = −x, h = 0.1, 63 steps. Euler grew the energy from 0.5 to about 0.936. RK4 ends at x ≈ 0.999858, v ≈ −0.016809 (near the true return point), energy about 0.4999996. RK4 does not conserve energy exactly — no fixed-step explicit method does — but its drift at this h is negligible for most purposes. Long-term orbital work still prefers symplectic or high-order adaptive methods; know the limitation, then choose.

## Estimating error: step doubling

A solver that cannot estimate its own error is asking for blind trust. **Step doubling** takes one step of size h and two steps of size h/2 from the same point, and compares. For a method of order p, the difference between the two results estimates the error of the finer one: error_fine ≈ (y_fine − y_coarse)/(2ᵖ − 1). For RK4, p = 4, divide by 15.

Numbers: decay problem, one RK4 step h = 1 from y = 1 gives y_coarse = 0.375 exactly (the RK4 polynomial 1 − 1 + 1/2 − 1/6 + 1/24). Two steps h = 0.5 give y_fine ≈ 0.368171. Difference ≈ −0.006829; estimated error in y_fine ≈ −0.006829/15 ≈ −0.000455. True error is +0.000291. The estimate has the right order of magnitude — which is what an error estimate is for — without knowing e⁻¹. Adding the estimate to y_fine (Richardson extrapolation) gives 0.367716, error −0.000163, better than either. Professional adaptive solvers (the Runge–Kutta–Fehlberg and Dormand–Prince pairs inside `scipy.integrate.solve_ivp`) get the same information more cheaply from embedded formulas sharing the same slope evaluations, then adjust h: accept the step if the estimated error is within atol + rtol·|y|, grow h if the error is far below tolerance, shrink and retry if above. When you call solve_ivp with rtol and atol, this machinery is what you are invoking; now it is not magic.

> **Misconception:** "RK4 with a small enough h is always the right solver." Wrong in two directions. For stiff problems, stability, not accuracy, caps h, and implicit methods win by orders of magnitude. And for very long integrations where a conserved quantity matters — energy in an orbit over 10⁶ periods — even RK4's tiny drift accumulates; structure-preserving methods are the right tool. Matching method to problem class is the skill; RK4 is the default, not the universe.

## Worked example 2: growth with RK4 by hand

y′ = y, y(0) = 1, one RK4 step h = 0.5. k₁ = 1. k₂ = 1 + 0.25×1 = 1.25. k₃ = 1 + 0.25×1.25 = 1.3125. k₄ = 1 + 0.5×1.3125 = 1.65625. Step: y₁ = 1 + (0.5/6)(1 + 2.5 + 2.625 + 1.65625) = 1 + (0.5/6)(7.78125) ≈ 1.648438. Exact e⁰·⁵ ≈ 1.648721. Error −0.000284 in one big step. A second step multiplies by the same factor: y₂ ≈ 2.717346 against e ≈ 2.718282, error −0.000936. Compare Euler h = 0.5: 2.25, error −0.468. Midpoint h = 0.5: factor 1.625 per step, y₂ = 2.640625, error −0.077657. The hierarchy Euler, midpoint, RK4 is visible in a single hand calculation. Units and magnitude check: growth factor per step near e⁰·⁵ ≈ 1.65 for RK4, sensibly below it, since all these methods underestimate convex growth at coarse h.

Implementation, kept short; note it works unchanged for NumPy array states:

`def rk4_step(f, t, y, h):`

`    k1 = f(t, y)`

`    k2 = f(t + h/2, y + h*k1/2)`

`    k3 = f(t + h/2, y + h*k2/2)`

`    k4 = f(t + h, y + h*k3)`

`    return y + h*(k1 + 2*k2 + 2*k3 + k4)/6`

Test it on decay and growth against exact values, verify the error ratio near 16 when h halves, and only then point it at a problem without a known answer.

## Exercises

1. One midpoint step, y′ = y, y(0) = 1, h = 0.5. Compute y₁ and the error against e⁰·⁵ ≈ 1.648721.
2. One RK4 step, y′ = −2y, y(0) = 1, h = 0.5. Use the polynomial factor or the k's; compare with e⁻¹ ≈ 0.367879. (Note hλ = −1.)
3. RK4 error at h = 0.2 for some problem is 8×10⁻⁶. Predict the error at h = 0.1 and h = 0.05, and the evaluation count to reach t = 10 at h = 0.05.
4. Step doubling: RK4 gives y_coarse = 1.648438 (h = 0.5) and two steps h = 0.25 give y_fine ≈ 1.648699 for y′ = y at t = 0.5. Estimate the error in y_fine and the extrapolated value; compare with e⁰·⁵ ≈ 1.648721.
5. A stiff decay λ = −500 must be integrated to t = 10. Estimate the RK4 stability limit on h and the minimum step count. Why is this wasteful after t = 0.05?
6. Adaptive solver: estimated error is 100 times the tolerance, method order p = 4. By roughly what factor should h shrink? (Error scales as h⁵ locally; use the local exponent.)
7. Oscillator energy: explain why RK4's energy drift, though tiny per period, still matters for a 10⁶-period integration, and name the class of methods designed for that.
8. Your RK4 code's error only halves when h halves, instead of dividing by 16. List two likely bugs.

## Solutions

1. k₁ = 1; k₂ = 1 + 0.25 = 1.25; y₁ = 1 + 0.5×1.25 = 1.625. Error −0.023721. Better than Euler's 1.5, worse than RK4's 1.648438.
2. Factor = 1 + z + z²/2 + z³/6 + z⁴/24 with z = −1: 1 − 1 + 0.5 − 0.166667 + 0.041667 = 0.375. y₁ = 0.375, error +0.007121 against e⁻¹. One coarse step, already within 2%.
3. O(h⁴): h = 0.1 error ≈ 8×10⁻⁶/16 = 5×10⁻⁷; h = 0.05 error ≈ 3.1×10⁻⁸. Steps to t = 10 at h = 0.05: 200 steps, 800 evaluations.
4. Difference = 0.000262. The correction (y_fine − y_coarse)/15 ≈ 1.75×10⁻⁵ estimates y_exact − y_fine; the true gap is 1.648721 − 1.648699 ≈ 2.2×10⁻⁵, same order. Extrapolated: 1.648699 + 0.000017 ≈ 1.648717, error about −4×10⁻⁶. Better than both inputs, estimated without knowing e⁰·⁵.
5. h < 2.78/500 ≈ 0.00556; steps to t = 10 at least about 1800. After t = 0.05 the fast component is e⁻²⁵ ≈ 10⁻¹¹, utterly dead, yet stability still forces small steps. That waste is the definition of stiffness pain; implicit methods take large steps once the transient dies.
6. Local error ∝ h⁵; need error down by 100, so h shrinks by 100^(1/5) ≈ 2.51. New h ≈ h/2.5, with a safety factor in practice.
7. Drift accumulates roughly linearly with step count; 10⁻⁷ relative energy error per period becomes 0.1 over 10⁶ periods, changing the orbit qualitatively. Symplectic integrators conserve a nearby energy exactly, so error stays bounded instead of growing secularly.
8. Likely: using k₁ in place of k₂/k₃ somewhere (degrading to Euler-like behaviour), wrong weights (e.g. averaging k's equally), updating t incorrectly for non-autonomous f, or comparing at different final times. Check against y′ = y with known exact solution and inspect each k.

## Essay prompts

1. Explain why RK4's weights 1-2-2-1 resemble Simpson's rule, and what both are doing conceptually: sampling inside the interval to cancel error terms.
2. An adaptive solver asks for atol and rtol. Explain what each controls, why both are needed, and what goes wrong with rtol alone when y crosses zero.
3. "Just use RK4 with tiny h" — argue against this for (a) a stiff circuit, (b) a million-period orbit, naming the better tool in each case and why.

## Summary

Midpoint (2 evaluations) is second-order; RK4 (4 evaluations, weights 1-2-2-1) is fourth-order, dividing error by about 16 per halving of h and beating Euler by orders of magnitude in cost at tight tolerance. Explicit RK methods remain conditionally stable (h|λ| below about 2.78 for RK4), so stiff problems need implicit methods. Step doubling estimates error from two resolutions — divide the difference by 15 for RK4 — and adaptive solvers automate h selection against atol/rtol tolerances.

What you can now do: implement and verify RK4, measure convergence order from a table, estimate error by step doubling, and judge when RK4 is the wrong tool.

Forward link: Topic 8 assembles solvers, validation and reproducibility into a simulation workflow; RK4 returns in mechanics, circuits and every later modelling sprint.
