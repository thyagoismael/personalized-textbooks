# 4. Numerical Integration: Trapezoid and Simpson

A power meter logs a workshop's consumption every hour. The energy used, in kilowatt-hours, is the area under the power-versus-time curve — but there is no formula for that curve, only hourly readings. Or consider ∫₀¹ e^(−x²) dx, which has no antiderivative in elementary functions at all. **Numerical integration** (quadrature) approximates a definite integral by a weighted sum of function values. Unlike differentiation, integration is forgiving: averaging smooths noise instead of amplifying it. The two workhorse rules are the trapezoid rule and Simpson's rule. Both are simple; the engineering content is in their error behaviour — how fast they converge, how to estimate the error from the computation itself, and when they fail.

## The trapezoid rule

Divide [a, b] into n subintervals of width h = (b−a)/n, with points x₀, …, xₙ. On each subinterval, approximate the curve by the straight segment between its endpoints; the area is a trapezoid, h(f(xᵢ) + f(xᵢ₊₁))/2. Summing, interior points appear twice:

Tₙ = h[ (f(x₀) + f(xₙ))/2 + f(x₁) + … + f(xₙ₋₁) ].

The error is O(h²) overall: halving h (doubling n) divides the error by about 4. More precisely the error is about −(b−a)h²f″(ξ)/12 for some ξ in the interval, so the rule is exact for linear f (f″ = 0) and its sign depends on concavity: for a convex function (f″ > 0) the trapezoids lie above the curve and Tₙ overestimates. That sign knowledge is a free check.

## Simpson's rule

Use parabolas instead of straight lines. On a double subinterval [x₀, x₂] with midpoint x₁, fit the parabola through the three points and integrate it exactly; the result is (h/3)(f(x₀) + 4f(x₁) + f(x₂)), where h is the single-subinterval width. For n even, summing gives the composite Simpson rule:

Sₙ = (h/3)[ f(x₀) + f(xₙ) + 4(f(x₁) + f(x₃) + …) + 2(f(x₂) + f(x₄) + …) ].

The 4-2-4-2 weight pattern is the thing to memorise. Simpson's rule is exact for polynomials up to degree 3 — one degree better than the parabola suggests, again thanks to symmetry cancelling an error term — and its error is O(h⁴): halving h divides the error by about 16. For smooth functions this is a large win for the same number of function evaluations.

> **Misconception:** "Simpson's rule is always better than the trapezoid rule." Wrong. Simpson assumes the function is well approximated by parabolas over each double interval — that f is smooth. For functions with a kink, a sharp peak, or noisy tabulated data, the O(h⁴) promise collapses, and Simpson's larger weights (4 versus 1) can amplify noise and overshoot. For periodic functions over a full period, the trapezoid rule is famously excellent, often better than Simpson. Method choice depends on the integrand, not on a league table.

## Worked example 1: ∫₀¹ eˣ dx, exact value e − 1 ≈ 1.718281828

Trapezoid: n = 2 (h = 0.5) gives T₂ ≈ 1.753931, error +0.035649. n = 4: T₄ ≈ 1.727222, error +0.008940. n = 8: T₈ ≈ 1.720519, error +0.002237. Each doubling of n divides the error by almost exactly 4 (ratios 3.99, 4.00), confirming O(h²). The sign is positive because eˣ is convex, as predicted.

Simpson: n = 2 gives S₂ ≈ 1.718861, error +0.000579 — already better than T₈ with a quarter of the points. n = 4: S₄ ≈ 1.718319, error +3.70×10⁻⁵. n = 8: error +2.33×10⁻⁶. Ratios about 15.7 and 15.9, confirming O(h⁴). Check the pattern you should always run: compute at two resolutions, verify the error ratio matches the theoretical order, and only then extrapolate or trust the finer value. If the ratio is wrong, the function is not smooth enough, or there is a bug.

Error estimation without knowing the exact answer: if Tₙ has error about C h², then T₂ₙ has error about C h²/4, so T₂ₙ − Tₙ ≈ −(3/4)Ch² and the error in T₂ₙ is about (T₂ₙ − Tₙ)/3 in magnitude, with sign. Adding that correction is Richardson extrapolation again: (4T₂ₙ − Tₙ)/3, which for smooth f equals Simpson's rule on the finer grid — the methods are secretly relatives. For Simpson, the error estimate is (S₂ₙ − Sₙ)/15.

## Worked example 2: energy from hourly readings

Power readings (kW) at t = 0, 1, 2, 3, 4 h: 0, 10, 30, 20, 0. Trapezoid with h = 1: energy ≈ 1×[(0+0)/2 + 10 + 30 + 20] = 60 kWh. Simpson (n = 4): (1/3)[0 + 0 + 4(10 + 20) + 2(30)] = (1/3)(180) = 60 kWh. They agree here by coincidence of these numbers, not by theorem. Units check: kW × h = kWh, correct. The honest uncertainty statement: with hourly samples, a load spike between readings is invisible to both rules. Quadrature error formulas assume you can sample f where you like; with fixed data, the sampling itself is the limit. If the bill depends on it, log faster.

A second check with a known integral: ∫₀^π sin x dx = 2. Simpson n = 2 (h = π/2): (π/6)(0 + 4×1 + 0) = 2π/3 ≈ 2.094, error +0.094. n = 4: S₄ ≈ 2.004560, error +0.00456. n = 6: error +0.000863. The improvement from n = 2 to 4 is a factor of about 21, from 4 to 6 (h ratio 1.5, expect 1.5⁴ ≈ 5.1) a factor of about 5.3. Order confirmed. Trapezoid at n = 4 gives about 1.896, error −0.104: sin is concave on [0, π], so trapezoids underestimate, sign as predicted.

## Practical guidance

Choose n by convergence study, not by habit: double n until the change is below your tolerance, and report that change as your error estimate. Beware integrands with endpoint singularities — ∫₀¹ √x dx is fine as an integral but f′ blows up at 0, degrading both rules' orders; substitution (x = u²) fixes it. Beware narrow peaks: a rule can step over a spike entirely and converge to the wrong answer with apparent confidence; plotting or coarse scanning first is cheap insurance. Adaptive quadrature — the professional solution — applies Simpson on subintervals and subdivides only where the error estimate is large, spending evaluations where the function is difficult. You now know every ingredient of that idea.

Implementation is a loop with weights. Keep lines short and the weight logic explicit:

`def simpson(f, a, b, n):`

`    h = (b - a) / n`

`    s = f(a) + f(b)`

`    for i in range(1, n):`

`        w = 4 if i % 2 == 1 else 2`

`        s += w * f(a + i * h)`

`    return s * h / 3`

Check: n must be even; a production version asserts that instead of silently returning a wrong number.

## Exercises

1. ∫₀¹ x² dx = 1/3. Compute trapezoid n = 2 and Simpson n = 2. Which is exact, and why?
2. ∫₁² (1/x) dx = ln 2 ≈ 0.693147. Trapezoid and Simpson with n = 2 (h = 0.5). Compare errors and signs; relate the trapezoid sign to concavity of 1/x.
3. Simpson's rule on ∫₀² x³ dx with n = 2: compute it and compare with the exact value 4. Explain the exactness.
4. A trapezoid computation gives T₄ = 1.727222 and T₈ = 1.720519 for ∫₀¹ eˣ dx. Estimate the error in T₈ and the extrapolated value, without using e.
5. Readings of a flow rate (L/s) every 2 s: 0, 5, 9, 7, 0 at t = 0…8 s. Estimate the volume by trapezoid and by Simpson. State units and one reason the true volume could differ materially.
6. How many trapezoid subintervals guarantee error below 10⁻⁶ for ∫₀¹ eˣ dx, using error ≈ (b−a)h²e/12 as the bound? How many Simpson subintervals, using error ≈ (b−a)h⁴e/180? Round up to valid n.
7. ∫₀¹ √x dx = 2/3. Simpson n = 2 gives (0.5/3)(0 + 4√0.5 + 1). Evaluate it, find the error, and explain why it is much larger than Simpson errors for eˣ at the same n.
8. A function is periodic and you integrate over exactly one period. Why might trapezoid beat Simpson? (Think about endpoint derivatives matching.)

## Solutions

1. T₂ = 0.5[(0+1)/2 + 0.25] = 0.375, error +0.0417. S₂ = (0.5/3)(0 + 4×0.25 + 1) = (0.5/3)(2) = 1/3, exact: Simpson is exact up to cubics, and x² is quadratic.
2. T₂ = 0.5[(1 + 0.5)/2 + 2/3] = 0.5[0.75 + 0.6667] ≈ 0.708333, error +0.015186. S₂ = (0.5/3)(1 + 4×(2/3) + 0.5) ≈ 0.694444, error +0.001297. 1/x is convex (f″ = 2/x³ > 0), so trapezoid overestimates, as seen.
3. h = 1: S₂ = (1/3)(0 + 4×1 + 8) = 4, exact. Simpson integrates cubics exactly by the symmetry cancellation.
4. Error in T₈ ≈ (T₈ − T₄)/3 = (−0.006703)/3 ≈ −0.002234, so T₈ overestimates by about 0.00223. Extrapolated: T₈ − 0.002234 ≈ 1.718285, within 3×10⁻⁶ of e − 1. The estimate worked without knowing the answer.
5. Trapezoid: 2×[(0+0)/2 + 5 + 9 + 7] = 42 L. Simpson: (2/3)[0 + 0 + 4(5 + 7) + 2×9] = (2/3)(66) = 44 L. Units: (L/s)×s = L. A surge between samples, or the flow not being smooth, could move the true value by litres; the 2 L disagreement between rules is itself an uncertainty signal.
6. Trapezoid: h² < 12×10⁻⁶/e ≈ 4.41×10⁻⁶, h < 0.0021, n > 476, so n = 477. Simpson: h⁴ < 180×10⁻⁶/e ≈ 6.62×10⁻⁵, h < 0.0902, n > 11.1, so n = 12 (even). Simpson needs about forty times fewer points here.
7. √0.5 ≈ 0.707107; S₂ = (1/6)(2.828427 + 1) ≈ 0.638071, error −0.028596. Large because f′(x) = 1/(2√x) diverges at 0: the function is not smooth at the endpoint, the O(h⁴) theory does not apply, and the parabola fits the vertical tangent badly.
8. For a smooth periodic integrand, the trapezoid error terms involve endpoint derivatives, which match over a full period and cancel, giving convergence faster than any fixed power of h. Simpson's weights break that cancellation. Hence trapezoid is the specialist for periodic integrals, e.g. Fourier coefficients.

## Essay prompts

1. Differentiation amplifies noise and integration smooths it. Explain both from the formulas, and give one engineering measurement where each behaviour helps or hurts.
2. Your Simpson results at n = 10, 20, 40 agree to nine digits. A sceptic says you might still be wrong. Construct a concrete integrand where the sceptic is right, and say what extra check you would run.
3. Explain adaptive quadrature to a shopkeeper: what is subdivided, what decides where, and why it beats uniform refinement when the integrand has one difficult region.

## Summary

Trapezoid approximates by straight segments: O(h²), exact for linear f, sign set by concavity. Simpson fits parabolas with 4-2 weights: O(h⁴), exact for cubics, but only for smooth integrands. Comparing two resolutions verifies the order and estimates the error — (T₂ₙ − Tₙ)/3 or (S₂ₙ − Sₙ)/15 — and Richardson extrapolation improves the value. Singularities, kinks, peaks and fixed noisy data are the failure modes.

What you can now do: integrate a formula or a data table, predict how error scales with n, estimate your own error, and choose between trapezoid and Simpson based on the integrand.

Forward link: quadrature is summation with weights, the same structure as solving linear systems by elimination (Topic 5) and stepping ODEs (Topics 6–7); it returns in energy, charge and probability calculations everywhere.
