# 3. Multivariable chain rule, optimisation and Lagrange multipliers (intro)

A drone flies through air whose temperature varies with position: T(x, y, z). The drone's position changes with time: x(t), y(t), z(t). Its thermometer reads T along the path. How fast does the reading change? Temperature changes because x changes, and because y changes, and because z changes. Add the contributions. That sum is the multivariable chain rule, and it is the tool behind every "rate of change along a moving path" in physics.

This topic then turns to optimisation: finding where a function of several variables is largest or smallest, first freely, then under a constraint. Optimisation is where calculus pays rent in engineering — cheapest tank, strongest beam, least material for a given volume.

## 3.1 The chain rule

If z = f(x, y) and x = x(t), y = y(t), then

dz/dt = f_x · dx/dt + f_y · dy/dt = ∇f · r'(t),

where r(t) = (x(t), y(t)) is the path. Each term is (sensitivity to that variable) × (rate that variable changes). Units check: f_x is output per metre, dx/dt is metres per second, product is output per second. Both terms share those units, so adding them is legal.

Worked example. z = x²y, with x = t², y = sin t. f_x = 2xy, f_y = x². dx/dt = 2t, dy/dt = cos t. So dz/dt = 2xy·2t + x² cos t = 2t²·sin t·2t + t⁴ cos t = 4t³ sin t + t⁴ cos t. Check by substitution: z = t⁴ sin t, and the product rule gives dz/dt = 4t³ sin t + t⁴ cos t. Same. Substitution is a valid check when it is easy; the chain rule is what you use when substitution is impossible or ugly, for instance when f is measured data rather than a formula.

If x and y themselves depend on two variables, say x(r, s) and y(r, s), then

∂z/∂r = f_x·∂x/∂r + f_y·∂y/∂r,

and similarly for s. Same pattern: sum over intermediate variables. This version powers changes of coordinates, which Topic 6 uses heavily.

> **Misconception:** "dz/dt = f_x + f_y." No. The partials must be weighted by how fast x and y actually move. If x is not changing (dx/dt = 0), the f_x term contributes nothing, however steep the surface is in the x-direction. A parked drone's thermometer changes only if the air itself changes.

## 3.2 Critical points and classification

A **critical point** of f(x, y) is where ∇f = 0, that is, f_x = 0 and f_y = 0 (or where a partial fails to exist). Interior maxima and minima occur at critical points. So do saddles. Finding them is algebra: solve the two equations together.

Worked example. f(x, y) = x² + y² − 2x − 4y. f_x = 2x − 2 = 0 gives x = 1. f_y = 2y − 4 = 0 gives y = 2. Critical point (1, 2), f(1, 2) = 1 + 4 − 2 − 8 = −5. Complete the square to check: f = (x − 1)² + (y − 2)² − 5, clearly minimised at (1, 2) with value −5. 

To classify without completing squares, use the **second derivative test**. Compute D = f_xx·f_yy − (f_xy)² at the critical point.

| Case | Conclusion |
|---|---|
| D > 0 and f_xx > 0 | local minimum |
| D > 0 and f_xx < 0 | local maximum |
| D < 0 | saddle point |
| D = 0 | test fails; investigate directly |

The quantity D is the determinant of the Hessian matrix of second partials — linear algebra (PHYS-004) returning. D < 0 means the surface curves up in one direction and down in another: a saddle, like a mountain pass. D > 0 means curvature has the same sign in all directions: a bowl or a dome.

Worked example. f(x, y) = x² − y². f_x = 2x, f_y = −2y, critical point (0, 0). f_xx = 2, f_yy = −2, f_xy = 0, D = −4 < 0: saddle. Indeed along the x-axis f = x² grows; along the y-axis f = −y² falls. Neither max nor min.

Warning: local is not global. On a bounded region, the global extreme may sit on the boundary, where ∇f need not vanish. Checking boundaries is not optional.

> **Misconception:** "Set the derivative to zero, done." In several variables that finds candidates. Classification, boundaries, and behaviour far away decide the actual optimum. Skipping those steps is how a "minimum-cost" design turns out to be a saddle or a boundary case you never examined.

## 3.3 Lagrange multipliers: optimisation under a constraint

Often you cannot choose x and y freely. Maximise the area xy of a rectangular pen with 20 m of fence: constraint 2x + 2y = 20, or x + y = 10. The constraint is a curve; you want the best point on that curve.

**Lagrange's method:** to optimise f(x, y) subject to g(x, y) = c, solve

∇f = λ∇g, together with g(x, y) = c.

The number λ (lambda) is the **Lagrange multiplier**. Why this works: at the optimum on the constraint curve, moving along the curve changes f not at all to first order, so ∇f is perpendicular to the curve. But ∇g is also perpendicular to the curve (Topic 2: gradient perpendicular to level curve, and the constraint is a level curve of g). Two vectors perpendicular to the same curve are parallel: ∇f = λ∇g. Geometry first, algebra second.

Worked example. Maximise f = xy subject to x + y = 10. ∇f = (y, x), ∇g = (1, 1). Equations: y = λ, x = λ, so x = y. With x + y = 10, x = y = 5. Area = 25 m². Check neighbours: 4 × 6 = 24, 3 × 7 = 21. Yes, the square wins. This is why square pens, square cross-sections, and equal splits keep appearing in design: for a fixed sum, the product is maximised when the parts are equal.

The multiplier λ has meaning: it is the rate at which the optimal value improves if the constraint c is relaxed. Here λ = 5: one more metre of fence (c from 10 to 11 in x + y = c) raises max area by about 5 m². Check: x = y = 5.5, area = 30.25, increase 5.25 ≈ 5. In economics λ is a shadow price; in engineering it prices the constraint. If λ is large, fight for a bigger budget. If λ is small, the constraint barely matters.

Procedure: solve ∇f = λ∇g with g = c; evaluate f at all candidates; check boundary or degenerate cases (for example ∇g = 0). Report the best value with its location.

## Summary

The chain rule adds contributions: dz/dt = f_x x' + f_y y'. Critical points satisfy ∇f = 0; the sign of D = f_xx f_yy − f_xy² classifies them as minimum, maximum, or saddle. Under a constraint g = c, optima satisfy ∇f = λ∇g, because both gradients are perpendicular to the constraint curve; λ prices relaxing the constraint.

What you can now do: differentiate along paths, find and classify critical points, and solve constrained optimisation with Lagrange multipliers, including interpreting λ.

Forward link: optimisation returns in mechanics (least action, equilibrium as minimum potential energy) and in every design problem. The chain rule underlies coordinate changes in Topic 6 and PDEs later (math-pdes).

## Exercises

1. z = x² + y² with x = cos t, y = sin t. Find dz/dt and interpret.
2. z = e^(xy) with x = t, y = t². Find dz/dt at t = 1, by the chain rule.
3. z = f(x, y), and at some point f_x = 4, f_y = −2, ∂x/∂r = 3, ∂y/∂r = 1. Find ∂z/∂r.
4. Find and classify the critical point of f(x, y) = x² − 4x + y² + 6y. Give the extreme value.
5. Classify the critical point of f(x, y) = x² − y² + 2x using D.
6. Find and classify all critical points of f(x, y) = −x² − 2y² + 4x − 8y.
7. Maximise f = xy subject to x + y = 12. Give λ and interpret it.
8. Minimise f = x² + y² subject to x + y = 4. Interpret geometrically: what point on the line is closest to the origin?

## Solutions

1. dz/dt = 2x(−sin t) + 2y(cos t) = −2 cos t sin t + 2 sin t cos t = 0. The path is the unit circle, where x² + y² = 1 always. Moving along a level curve changes nothing — consistent with Topic 2.
2. f_x = y·e^(xy), f_y = x·e^(xy). At t = 1: x = 1, y = 1, f_x = e, f_y = e. dx/dt = 1, dy/dt = 2t = 2. dz/dt = e × 1 + e × 2 = 3e ≈ 8.15. Check by substitution: z = e^(t³), dz/dt = 3t²e^(t³) = 3e at t = 1. Correct.
3. ∂z/∂r = 4 × 3 + (−2) × 1 = 10.
4. f_x = 2x − 4 = 0 gives x = 2. f_y = 2y + 6 = 0 gives y = −3. f_xx = 2, f_yy = 2, f_xy = 0, D = 4 > 0 and f_xx > 0: local minimum. Value f(2, −3) = 4 − 8 + 9 − 18 = −13.
5. f_x = 2x + 2 = 0 gives x = −1. f_y = −2y = 0 gives y = 0. f_xx = 2, f_yy = −2, f_xy = 0, D = −4 < 0: saddle at (−1, 0).
6. f_x = −2x + 4 = 0 gives x = 2. f_y = −4y − 8 = 0 gives y = −2. f_xx = −2, f_yy = −4, D = 8 > 0, f_xx < 0: local maximum, f(2, −2) = −4 − 8 + 8 + 16 = 12.
7. ∇f = (y, x), ∇g = (1, 1): y = λ, x = λ, so x = y = 6, f = 36, λ = 6. One extra unit in the constraint sum raises the maximum product by about 6. Check: x = y = 6.5 gives 42.25, an increase of 6.25 ≈ 6 for a unit increase. Correct.
8. ∇f = (2x, 2y) = λ(1, 1) gives x = y. With x + y = 4: x = y = 2, f = 8. Geometrically (2, 2) is the point on the line x + y = 4 closest to the origin; distance √8 = 2√2. The line from origin to (2, 2) is perpendicular to the constraint line, as Lagrange geometry requires.

## Essay prompts

1. Why does the chain rule multiply each partial derivative by a rate, rather than just adding partials? Use units and the parked-drone case in your argument.
2. What would break if engineers only checked critical points and never boundaries? Give a concrete design example where the optimum is on the boundary.
3. Explain to a shopkeeper why a square pen gives the most area for a fixed length of fencing, and what λ means in terms of buying one more metre of fence.
