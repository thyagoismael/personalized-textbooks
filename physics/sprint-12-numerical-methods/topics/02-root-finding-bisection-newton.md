# 2. Root Finding: Bisection and Newton

A water tank drains through a pipe; the flow rate balances the pump inflow at some water level h, and the balance equation is a messy function f(h) = 0 with no closed-form solution. This is the normal situation in engineering, not the exception. Most equations that matter — equilibrium temperatures, break-even prices, resonant frequencies, Kepler's equation for a planet's position — cannot be solved by algebra. They are solved by **iteration**: start with a guess, improve it by a rule, repeat until the change is below a tolerance you choose. This topic covers the two foundational rules. Bisection is slow and nearly impossible to break. Newton's method is fast and can fail spectacularly. Knowing both, and when each fails, is the real content.

## The problem and the vocabulary

A **root** (or zero) of f is a value r with f(r) = 0. Root finding means computing r to a stated tolerance. Two error measures matter: the error in x, |x − r|, and the **residual**, |f(x)|. They are not interchangeable. If f is flat near the root, a tiny residual can hide a large error in x; if f is steep, a good x can have a largish residual. Decide which one your application cares about — usually x, in physical units.

An **iterative method** generates a sequence x₀, x₁, x₂, … . Its **order of convergence** p describes how the error shrinks: |eₙ₊₁| ≈ C|eₙ|ᵖ. Order 1 (linear) with C = 1/2 halves the error each step: steady, predictable. Order 2 (quadratic) squares it: error 10⁻² becomes 10⁻⁴, then 10⁻⁸, then 10⁻¹⁶. Quadratic convergence is why Newton needs only a handful of steps once it is close.

## Bisection: guarantee by sign change

If f is continuous on [a, b] and f(a) and f(b) have opposite signs, the intermediate value theorem guarantees a root inside. Bisection evaluates f at the midpoint m = (a+b)/2 and keeps the half-interval that still has a sign change. Each step halves the interval width. After n steps the width is (b−a)/2ⁿ, and the midpoint is within (b−a)/2ⁿ⁺¹ of a root. That bound is a certificate: you know your error, not just hope.

The cost is speed: one binary digit per iteration, about 3.3 iterations per decimal digit. To get width below 10⁻⁶ from an initial width of 1 needs n with 2ⁿ > 10⁶, i.e. n ≥ 20. Twenty function evaluations is cheap for a formula, expensive if each evaluation is a physical experiment or a large simulation. Bisection also needs a sign change: it cannot find a root where f merely touches zero, like f(x) = (x−1)², and it finds only one root per bracket.

> **Misconception:** "Bisection is too slow to be useful in real work." Wrong. It is the safety net inside professional solvers: methods that combine Newton's speed with a maintained bracket (Brent's method is the standard example) fall back on bisection whenever a Newton step looks untrustworthy. Guaranteed convergence is a feature, not a consolation prize.

## Newton's method: follow the tangent

Newton's method replaces f by its tangent line at the current guess and jumps to where the tangent crosses zero:

xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ).

Geometrically: draw the tangent, slide down it to the axis, repeat. Near a simple root (f′(r) ≠ 0), convergence is quadratic. Far from the root, anything can happen: the tangent may overshoot into a region where f behaves badly, cycle forever, or diverge.

Classic failure: f(x) = x³ − 2x + 2, starting at x₀ = 0. Then f(0) = 2, f′(0) = −2, so x₁ = 0 − 2/(−2) = 1. Then f(1) = 1, f′(1) = 1, so x₂ = 1 − 1 = 0. The iteration cycles 0, 1, 0, 1, … forever, never approaching the real root near −1.77. Other failures: f′(xₙ) near zero sends the next guess to a huge value; a root of even multiplicity converges only linearly; starting on the wrong side of a local extremum can converge to a different root than intended. None of this makes Newton bad. It makes an unguarded Newton, with no bracket and no iteration cap, bad engineering.

Practical safeguards, in order of importance: keep a bracket when you have one and reject Newton steps that leave it (take a bisection step instead); cap the iterations and report failure honestly rather than looping; stop on a combined test — step size small relative to x, or residual small — and state which; if f′ is unavailable or expensive, use the **secant method**, which approximates f′ by the slope through the last two points and converges with order about 1.618, nearly as fast, one function evaluation per step.

## Worked example 1: bisection on x³ − x − 2 = 0

f(1) = −2, f(2) = 4: root in [1, 2]. Midpoints: 1.5 gives f = −0.125, keep [1.5, 2]. 1.75 gives f ≈ 1.609, keep [1.5, 1.75]. 1.625 gives f ≈ 0.666, keep [1.5, 1.625]. 1.5625 gives f ≈ 0.252, keep [1.5, 1.5625]. 1.53125 gives f ≈ 0.059, keep [1.5, 1.53125]. 1.515625 gives f ≈ −0.034, keep [1.515625, 1.53125]. After six steps the width is 1/64 ≈ 0.0156 and the root (about 1.5214) is certified inside. Check the logic: signs alternate correctly, width halves each time, and f at the ends straddles zero. To reach width 10⁻⁹ would take 30 steps. Predictable, boring, certain.

## Worked example 2: Newton for √2

Solve f(x) = x² − 2 = 0, f′(x) = 2x, so xₙ₊₁ = (xₙ + 2/xₙ)/2 — the Babylonian averaging rule. Start x₀ = 1.5. x₁ = (1.5 + 1.3333)/2 ≈ 1.416667, error about 2.45×10⁻³. x₂ ≈ 1.414216, error about 2.12×10⁻⁶. x₃ ≈ 1.41421356237, error about 1.6×10⁻¹². Each error is roughly the square of the previous: quadratic convergence made visible. Three steps beat thirty bisection steps — provided the start is sane. From x₀ = 0.01, Newton first jumps to about 100.005 and then halves its way down for many steps; from x₀ = 0 it divides by zero. Speed is conditional on a decent start, which is why real solvers combine methods: bisect until close, then let Newton finish.

A short Python version, with the safeguards named above. Note the tolerance test and the iteration cap; both are part of the method, not decoration.

`def newton(f, df, x, tol=1e-12, nmax=50):`

`    for i in range(nmax):`

`        step = f(x) / df(x)`

`        x = x - step`

`        if abs(step) <= tol * (1 + abs(x)):`

`            return x, i + 1`

`    raise RuntimeError("no convergence")`

Check the stopping test: it uses the step just taken as a proxy for the remaining error, scaled by the size of x — the atol/rtol idea from Topic 1 in miniature.

## Choosing and checking

Ask three questions. Do I have a bracket? If yes, a safeguarded method is available and should be used. Is f′ cheap and reliable? If yes, Newton; if no, secant or bisection. What does failure look like, and will I detect it? A solver that silently returns a non-root is worse than one that raises an error. Finally, verify independently: evaluate f at the answer, and if the equation came from physics, check the answer's units and magnitude against a rough estimate. A root of the wrong equation, computed perfectly, is still wrong.

## Exercises

1. Bisection starts on [0, 3]. How many iterations guarantee width below 10⁻⁴? Below 10⁻¹⁰?
2. Do three bisection steps for f(x) = x² − 3 on [1, 2]. Give the final interval and midpoint; compare with √3 ≈ 1.7320508.
3. One Newton step for f(x) = x² − 3 from x₀ = 1.7. Compute x₁ and its error against √3.
4. Newton for cos x = x from x₀ = 0.5: write f and f′, do two steps. (Known root ≈ 0.7390851.)
5. Show Newton cycles for f(x) = x³ − 2x + 2 from x₀ = 0, and find a starting point that converges instead. Test your claim with two steps.
6. f(x) = (x − 1)². Why does bisection fail on [0, 2]? What does Newton do from x₀ = 2 — compute two steps and the error ratio. What order is that?
7. A root is near x = 10⁴ and you need six significant digits. Convert that to an absolute tolerance on x. What goes wrong if you instead stop when |f(x)| < 10⁻⁶ and f′(r) ≈ 10⁻³?
8. Secant method: f(x) = x² − 2, x₀ = 1, x₁ = 2. Compute x₂ from the secant formula x₂ = x₁ − f(x₁)(x₁−x₀)/(f(x₁)−f(x₀)).

## Solutions

1. Width 3/2ⁿ < 10⁻⁴ needs 2ⁿ > 30000, n ≥ 15 (2¹⁵ = 32768). For 10⁻¹⁰: 2ⁿ > 3×10¹⁰, n ≥ 35.
2. m = 1.5, f = −0.75, keep [1.5, 2]. m = 1.75, f = 0.0625, keep [1.5, 1.75]. m = 1.625, f ≈ −0.359, keep [1.625, 1.75]. Midpoint 1.6875, error about 0.045, within the guaranteed half-width 0.0625.
3. x₁ = (1.7 + 3/1.7)/2 = (1.7 + 1.764706)/2 ≈ 1.732353. Error ≈ 3.02×10⁻⁴. One more step would square it to about 10⁻⁷.
4. f(x) = cos x − x, f′(x) = −sin x − 1. x₀ = 0.5: f ≈ 0.377583, f′ ≈ −1.479426, x₁ ≈ 0.5 + 0.255222 = 0.755222. Next step gives x₂ ≈ 0.739142, already within 6×10⁻⁵ of the root.
5. Shown in the text: 0 → 1 → 0. From x₀ = −1: f = 3, f′ = 1, x₁ = −4. That overshoots; from x₀ = −2: f = −2, f′ = 10, x₁ = −1.8, then f(−1.8) ≈ −0.232, f′ = 7.72, x₂ ≈ −1.770, converging to about −1.769. Starting near the root, on the correct side, works.
6. f ≥ 0 everywhere, no sign change, so no bracket exists. Newton: xₙ₊₁ = xₙ − (xₙ−1)²/(2(xₙ−1)) = (xₙ+1)/2. From 2: 1.5, 1.25, errors 0.5, 0.25 — halving, order 1. Multiple roots break quadratic convergence because f′(r) = 0.
7. Six significant digits at 10⁴ means absolute tolerance about 10⁴×10⁻⁶ = 0.01. With f′(r) ≈ 10⁻³, residual 10⁻⁶ corresponds to x-error about 10⁻⁶/10⁻³ = 10⁻³ — actually stricter than needed here; the danger is the reverse case, steep f, where a residual test stops too late or never. The lesson: convert between residual and x-error using the slope.
8. f(1) = −1, f(2) = 2. x₂ = 2 − 2(1)/(3) = 1.3333. Error about 0.081; next steps converge superlinearly without needing f′.

## Essay prompts

1. Bisection is slow and Newton is fragile. Explain how a combined method gets the best of both, and what invariant the combined method maintains.
2. A colleague's Newton solver "worked on all my tests" and then hung in production. List three distinct failure modes, the symptom of each, and a safeguard for each.
3. Explain order of convergence to a shopkeeper using the idea of correct digits: what do linear, secant and quadratic convergence do to the digit count per step?

## Summary

Root finding is iteration to a tolerance. Bisection halves a sign-change bracket every step: order 1, guaranteed, about 3.3 steps per decimal digit. Newton follows the tangent: quadratic near a simple root, but it can cycle, overshoot or divide by a near-zero derivative far from the root. Secant approximates the derivative. Professional practice safeguards Newton with a bracket, an iteration cap, and an honest failure report.

What you can now do: bracket and bisect a root with a certified error bound, run Newton by hand and in code, recognise its failure modes, and choose a stopping test that matches the physical quantity you care about.

Forward link: the secant slope is a finite difference — Topic 3 studies that approximation itself; root finding returns in equilibrium problems throughout mechanics and thermodynamics.
