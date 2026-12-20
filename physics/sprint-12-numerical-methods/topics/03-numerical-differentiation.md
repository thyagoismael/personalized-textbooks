# 3. Numerical Differentiation

A temperature sensor on a motor logs T every second: 61.2, 61.5, 61.9, 62.4 °C. How fast is the motor heating, in °C per second? You have no formula for T(t), only samples, so the derivative definition must be approximated from differences of the data. That is **numerical differentiation**. It looks trivial — subtract, divide by the time step — and it is one of the most treacherous operations in applied computing, because differentiation amplifies noise. Integration smooths; differentiation roughens. This topic derives the standard formulas, measures their errors, and explains why making the step smaller eventually makes the answer worse. That last fact surprises almost everyone the first time, and understanding it prevents a whole class of bad engineering.

## Forward, backward and central differences

Given values of f at spacing h, three basic estimates of f′(x) are:

- **Forward difference:** (f(x+h) − f(x))/h. Uses the point and the next one.
- **Backward difference:** (f(x) − f(x−h))/h. Uses the point and the previous one.
- **Central difference:** (f(x+h) − f(x−h))/(2h). Uses both neighbours, symmetric.

Taylor series tells you the error of each. Expand f(x+h) = f(x) + h f′(x) + (h²/2) f″(x) + (h³/6) f‴(x) + … . Substituting into the forward difference gives f′(x) + (h/2) f″(x) + …, so the error is about (h/2)f″(x): proportional to h. We say the forward difference is **first-order accurate**, error O(h). Halving h halves the error.

For the central difference, expand both f(x+h) and f(x−h) and subtract: the f(x) terms cancel, the h² f″ terms cancel by symmetry, and what remains is f′(x) + (h²/6) f‴(x) + … . Error O(h²), **second-order accurate**: halving h quarters the error. Symmetry buys an order for free. This is a general pattern in numerical methods — symmetric constructions cancel odd error terms — and it returns in Simpson's rule and Runge–Kutta.

The second derivative has a similar symmetric formula: f″(x) ≈ (f(x+h) − 2f(x) + f(x−h))/h², with error O(h²). Adding the two Taylor expansions shows why: the odd terms cancel, leaving h²f″ plus an h⁴ term.

## Worked example 1: differentiating eˣ at x = 1

Exact f′(1) = e ≈ 2.718281828. With h = 0.1: forward difference gives (e¹·¹ − e)/0.1 ≈ 2.858842, error about 0.1406. Central gives (e¹·¹ − e⁰·⁹)/0.2 ≈ 2.722815, error about 0.00453 — thirty times better at the same h. With h = 0.01: forward error ≈ 0.01364 (ten times smaller, as O(h) promises), central error ≈ 4.53×10⁻⁵ (a hundred times smaller, as O(h²) promises). Check against theory: forward error ≈ (h/2)e = 0.05×2.718 ≈ 0.136 at h = 0.1, close to 0.1406. Central error ≈ (h²/6)e = 0.01/6×2.718 ≈ 0.00453, matching. When the measured error matches the predicted order and size, you understand your method; when it does not, something else — noise, a bug, a non-smooth f — is present.

A polynomial check: f(x) = x³ at x = 2, exact f′ = 12. h = 0.1 forward: (2.1³ − 8)/0.1 = (9.261 − 8)/0.1 = 12.61. Central: (9.261 − 6.859)/0.2 = 12.01. The central error 0.01 equals h² = 0.01 here because f‴ = 6 makes (h²/6)f‴ = h² exactly.

## The noise floor: why smaller h eventually hurts

> **Misconception:** "To get a better derivative, just take h as small as possible." Wrong, twice over. First, cancellation: f(x+h) − f(x) subtracts nearly equal numbers when h is tiny, so roundoff in f, of size about ε|f|, becomes an error of about ε|f|/h in the difference quotient — growing as h shrinks. Second, if f comes from measurements with noise δ, the quotient inherits noise of size about δ/h. Differentiation divides by h; whatever dirt is in the data gets amplified by 1/h.

So total error has two competing parts: truncation error shrinking with h, and roundoff/noise error growing like 1/h. There is an optimal h in between. For the forward difference with clean double-precision function values, balancing (h/2)|f″| against ε|f|/h gives h roughly √ε ≈ 1.5×10⁻⁸, and best achievable error around √ε ≈ 10⁻⁸ relative — you lose half your digits. For the central difference, balance h² against ε/h gives h roughly ε^(1/3) ≈ 6×10⁻⁶ and error around ε^(2/3) ≈ 4×10⁻¹¹. Central differences are not just a bit better; their error floor is far lower. You can see the floor in the eˣ example: at h = 10⁻⁸ the central difference error stops following h² and is about −6.6×10⁻⁹, dominated by roundoff, and shrinking h further makes it grow.

With measured data the numbers are harsher. Suppose the motor sensor has noise δ = 0.05 °C and you difference samples 1 s apart: noise in the rate is about 0.05 °C/s (central: δ/h). If the true heating rate is 0.3 °C/s, your estimate carries roughly 17% noise. Differencing samples 10 s apart cuts the noise to 0.005 °C/s but averages the rate over 10 s, missing fast changes. There is no free lunch; there is a trade-off between noise and time resolution, and smoothing or fitting a curve before differentiating is often the right engineering answer.

## Richardson extrapolation: cancel the leading error

If a method's error has a known form, combining two step sizes can cancel the leading term. For the central difference, D(h) = f′ + c h² + … and D(h/2) = f′ + c h²/4 + … . Then (4D(h/2) − D(h))/3 = f′ with the h² term eliminated: fourth-order accuracy from two second-order estimates. This is **Richardson extrapolation**, and the same idea estimates errors in integration and ODE solvers (step doubling, Topic 7). It also gives an error estimate for free: the difference D(h/2) − D(h) indicates the size of the remaining error. A method that estimates its own error is worth far more than one that merely hopes.

One more practical point: one-sided formulas of higher order exist for endpoints, where central differences are unavailable — for example f′(x) ≈ (−3f(x) + 4f(x+h) − f(x+2h))/(2h), second-order using three points on one side. Boundary points in simulations live on such formulas, and their accuracy often limits the whole computation.

## Worked example 2: velocity from position samples

A cart's position is sampled every 0.1 s: x = 1.00, 1.12, 1.26, 1.42 m at t = 0, 0.1, 0.2, 0.3 s. Central velocity at t = 0.1: (1.26 − 1.00)/0.2 = 1.30 m/s. At t = 0.2: (1.42 − 1.12)/0.2 = 1.50 m/s. Acceleration estimate at t = 0.1 from the second-difference: (1.26 − 2×1.12 + 1.00)/0.01 = 0.02/0.01 = 2.0 m/s². Checks: velocities increase by 0.20 m/s per 0.1 s, consistent with a ≈ 2 m/s². Units work: metres over seconds, metres over seconds squared. But note the danger: positions quoted to 0.01 m carry rounding δ ≈ 0.005 m; the acceleration formula divides by h² = 0.01, so rounding alone can shift a by about 4δ/h² = 2 m/s² — as large as the answer. Second derivatives from raw data are guilty until proven innocent.

## Exercises

1. f(x) = sin x at x = 0, h = 0.1. Forward and central differences both give sin(0.1)/0.1 ≈ 0.998334. Why are they equal here, and what is the error against f′(0) = 1? Compare with (h²/6)|f‴(0)|.
2. f(x) = ln x at x = 1, h = 0.01. Compute forward and central differences; exact f′ = 1. (ln 1.01 ≈ 0.00995033, ln 0.99 ≈ −0.01005034.)
3. A central difference has error 4×10⁻⁴ at h = 0.02. Predict the error at h = 0.01 and h = 0.005, assuming truncation dominates.
4. Sensor noise δ = 0.02 units, central difference with h = 0.001 s. Estimate the noise in the derivative. What h makes the noise 0.1 units/s?
5. Use the second-difference formula for f(x) = eˣ at x = 1, h = 0.1: values e⁰·⁹ ≈ 2.459603, e ≈ 2.718282, e¹·¹ ≈ 3.004166. Compare with f″(1) = e.
6. Richardson: central differences for some f′ give D(0.1) = 2.722815 and D(0.05) ≈ 2.719414 (this is eˣ at 1). Extrapolate and compare with e.
7. Explain, with the error-balance argument, why the optimal h for a forward difference in double precision is near 10⁻⁸ and not 10⁻¹⁶.
8. Position samples every 0.05 s have noise 1 mm. Estimate noise in central-difference velocity and in second-difference acceleration. Which is usable if true a ≈ 1 m/s²?

## Solutions

1. sin is odd, so f(−h) = −f(h) and the central formula collapses to f(h)/h, same as forward from 0. Error ≈ 0.001666. Theory: (0.01/6)×1 ≈ 0.001667, since f‴(0) = −1. Matches.
2. Forward: 0.00995033/0.01 = 0.995033, error −0.004967. Central: (0.00995033 + 0.01005034)/0.02 = 1.0000335, error 3.35×10⁻⁵. Central wins by about 150×.
3. O(h²): halving h quarters error: 1×10⁻⁴ at 0.01, 2.5×10⁻⁵ at 0.005.
4. Noise ≈ δ/h = 0.02/0.001 = 20 units/s — enormous. For noise 0.1: h = δ/0.1 = 0.2 s.
5. (3.004166 − 2×2.718282 + 2.459603)/0.01 = 0.027205/0.01 ≈ 2.720548. Error ≈ 0.002266, consistent with O(h²): (h²/12)f⁽⁴⁾ = 0.01/12×2.718 ≈ 0.002265.
6. (4×2.719414 − 2.722815)/3 = (10.877656 − 2.722815)/3 ≈ 2.718280. Error about 2×10⁻⁶, far better than either input. (More digits in D would improve it further.)
7. Truncation ≈ (h/2)|f″| falls with h; roundoff ≈ ε|f|/h rises. They cross when h² ≈ ε, h ≈ 1.5×10⁻⁸. At h = 10⁻¹⁶, f(x+h) often equals f(x) exactly in floating point and the quotient is 0 or garbage.
8. Velocity noise ≈ δ/h = 0.001/0.05 = 0.02 m/s, usable. Acceleration noise ≈ 4δ/h² = 0.004/0.0025 = 1.6 m/s², larger than the signal. Smooth first, or fit a parabola over a window.

## Essay prompts

1. "Differentiation amplifies noise, integration smooths it." Explain why, using the 1/h factor and a sensor example. What does this imply for control systems that need velocity from position encoders?
2. Symmetry gave the central difference an extra order. Explain the cancellation in words, and name one other place in this sprint where symmetry or cancellation of error terms is exploited.
3. Your derivative estimate stops improving as h shrinks and starts getting worse. Diagnose: what are the two error sources, how do you tell which dominates, and what do you do next?

## Summary

Forward and backward differences are O(h); the symmetric central difference is O(h²), and the second-difference formula for f″ is O(h²). Truncation error falls with h while roundoff and measurement noise grow like 1/h (or 1/h² for second derivatives), so an optimal h exists and tiny h is a bug, not a virtue. Richardson extrapolation cancels the leading error term and estimates what remains.

What you can now do: choose a difference formula, predict its error scaling, pick a sane h for clean functions and for noisy data, and distrust raw second derivatives from samples.

Forward link: integration (Topic 4) is the well-behaved inverse operation; finite differences return as the spatial discretisation in PDE simulation and in gradient estimates for optimisation.
