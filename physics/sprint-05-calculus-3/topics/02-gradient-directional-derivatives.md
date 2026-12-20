# 2. Gradient and directional derivatives

You are on a hillside in fog. You can measure the slope eastward: it rises 0.3 metres per metre. Northward it rises 0.4 metres per metre. You want the steepest way up, perhaps to reach a road, or the steepest way down, because water will find it whether you do or not. East and north are only two of infinitely many directions. The gradient answers the general question: in which direction does the height increase fastest, and how fast?

Topic 1 gave slopes along the coordinate axes. This topic combines them into one vector, the gradient, and shows that the slope in any direction is a dot product with that vector. This is one of the most used objects in physics: electric fields, heat flow, and gravity are all gradients (with a sign) of some potential.

## 2.1 Directional derivatives

A **direction** is given by a unit vector u = (u₁, u₂), with |u| = 1. The **directional derivative** D_u f(a, b) is the rate of change of f per unit distance when moving from (a, b) in direction u. If u = (1, 0), it is f_x. If u = (0, 1), it is f_y. For other directions, there is a formula:

D_u f = f_x·u₁ + f_y·u₂ = ∇f · u

where the **gradient** ∇f is the vector (f_x, f_y). The symbol ∇ is called "nabla" or "del". In three variables, ∇f = (f_x, f_y, f_z) and the same formula holds with three components.

Why must u be a unit vector? Because "rate per unit distance" needs distance measured honestly. If you use u = (3, 4), with length 5, the dot product gives the change per 5 metres of travel, five times too big. Normalise first: divide by the length. This is the single most common error in the topic, and it is purely a bookkeeping error.

Worked example. f(x, y) = x²y − y³ at (2, 1). f_x = 2xy = 4. f_y = x² − 3y² = 4 − 3 = 1. So ∇f(2, 1) = (4, 1). In direction u = (3/5, 4/5) (already unit: 9/25 + 16/25 = 1), D_u f = 4 × 3/5 + 1 × 4/5 = 16/5 = 3.2. Check the scale: the eastward slope alone is 4, and this direction is mostly eastward but tilted north, where the slope is small. A value a bit below 4 is plausible. A value above the gradient's magnitude, computed next, would be impossible.

## 2.2 What the gradient tells you

Three facts, each with a job.

First, D_u f = |∇f|·|u|·cos θ = |∇f| cos θ, where θ is the angle between u and ∇f. This is largest when cos θ = 1, that is, when u points along ∇f. So **the gradient points in the direction of fastest increase, and its magnitude |∇f| is that fastest rate**. In the example, |∇f| = √(16 + 1) = √17 ≈ 4.12, in direction (4, 1)/√17. The directional derivative 3.2 found above is below 4.12, as it must be.

Second, the fastest decrease is in direction −∇f, at rate −|∇f|. Water flows downhill along −∇h, where h is height. Heat flows along −∇T. A ball on a surface rolls, initially, along −∇f. Nature does gradient descent constantly and without being asked.

Third, D_u f = 0 when u is perpendicular to ∇f. Moving perpendicular to the gradient changes f not at all, to first order. That direction runs along the level curve. So **the gradient is perpendicular to the level curve** through the point. On a contour map, the steepest path crosses contours at right angles. Rivers on topographic maps do exactly this, which is a check you can perform with your eyes.

> **Misconception:** "The gradient is the slope." A slope is one number. The gradient is a vector: direction plus magnitude. The slope depends on which way you walk; the gradient packages all those slopes into one object. Confusing them is like confusing a wind with its eastward component.

> **Misconception:** "If ∇f = 0, nothing is happening." At a summit, a pit, or a saddle pass, the gradient vanishes. Those are the most interesting points on the surface, not boring ones. Topic 3 is about finding and classifying them.

## 2.3 Gradient in three variables and physical fields

For f(x, y, z), ∇f = (f_x, f_y, f_z). The level sets are surfaces, and ∇f is perpendicular to the level surface. Example: temperature inside a solid block, T(x, y, z). The heat flux — energy per unit area per unit time — is q = −k∇T, where k is thermal conductivity. The minus sign says heat flows from hot to cold. If T = 100 − 2x² − 3y² − z² (degrees, metres), then ∇T = (−4x, −6y, −2z). At (1, 1, 1), ∇T = (−4, −6, −2), pointing back toward the hot centre. Heat flows opposite: (4, 6, 2) direction, outward. Magnitude |∇T| = √(16 + 36 + 4) = √56 ≈ 7.5 °C per metre in the steepest direction.

The same pattern defines conservative forces: F = −∇U, where U is potential energy. Gravity near Earth: U = mgz, ∇U = (0, 0, mg), F = (0, 0, −mg). Correct. Electric field: E = −∇V. One piece of mathematics, many physical costumes. When you meet a field in physics, ask first whether it is a gradient; if it is, a single scalar function contains everything.

## 2.4 Estimating change: the differential

For a small displacement Δr = (Δx, Δy), the change in f is approximately

Δf ≈ ∇f · Δr = f_x Δx + f_y Δy.

This is the tangent plane of Topic 1 rewritten as a dot product. Worked example: a resistor's power P = V²/R. Treat P(V, R). ∂P/∂V = 2V/R, ∂P/∂R = −V²/R². At V = 12 V, R = 6 Ω, P = 24 W. ∂P/∂V = 24/6 = 4 W per volt. ∂P/∂R = −144/36 = −4 W per ohm. If voltage rises 0.1 V and resistance rises 0.05 Ω, ΔP ≈ 4 × 0.1 − 4 × 0.05 = 0.2 W. Check exactly: 12.1²/6.05 = 146.41/6.05 ≈ 24.19 W. Increase 0.19 W, close to 0.2. The differential earns its keep in tolerance analysis: it tells you which component's tolerance actually matters.

Note the sensitivity lesson: ∂P/∂V and ∂P/∂R have equal magnitude here, but a 0.1 V error and a 0.05 Ω error are not equally likely or equally cheap to prevent. The gradient gives sensitivity; engineering judgment prices it.

## Summary

The gradient ∇f = (f_x, f_y) packages all directional slopes: D_u f = ∇f · u for unit u. It points uphill steepest, with magnitude equal to that rate; it is perpendicular to level curves; downhill is −∇f. In 3D it generates heat flux, gravity, and electric fields from scalar potentials. Small changes obey Δf ≈ ∇f · Δr.

What you can now do: compute gradients, directional derivatives in any direction, find steepest ascent/descent and their rates, and estimate changes and error propagation with the differential.

Forward link: Topic 3 uses ∇f = 0 to find optima, and the perpendicularity to level curves becomes Lagrange multipliers. Later, vector calculus (math-vector-calculus) builds divergence and curl on ∇.

## Exercises

1. f(x, y) = x²y − y³. Find ∇f at (2, 1).
2. For the same f and point, find D_u f in direction u = (3/5, 4/5). Then find the direction and rate of fastest increase.
3. f(x, y) = e^x sin y. Find ∇f at (0, π/2) and D_u f there in direction (1, 1)/√2.
4. Temperature T(x, y) = 50 − x² − 4y². At (1, 1), in which direction does temperature increase fastest, and at what rate? In which direction should you walk to keep temperature constant, to first order?
5. At some point ∇f = (6, −8). What are the maximum, minimum, and zero directional derivatives, and in which unit directions do they occur?
6. f(x, y, z) = x² + y² + z². Find ∇f at (1, 2, 2) and its magnitude. What is the geometric meaning of the direction?
7. A quantity Q(x, y) has ∇Q = (3, −4) at a point. Estimate ΔQ for displacement (0.02, 0.01). Then estimate it for displacement (0.04, 0.03) and explain the second result.
8. Height h(x, y) = 100 − 0.01x² − 0.04y² metres. At (10, 5), find ∇h. A stream flows along −∇h; give its initial direction as a unit vector.

## Solutions

1. f_x = 2xy = 4, f_y = x² − 3y² = 1. ∇f = (4, 1).
2. D_u f = 4(3/5) + 1(4/5) = 16/5 = 3.2. Fastest increase: direction (4, 1)/√17 ≈ (0.97, 0.24), rate √17 ≈ 4.12.
3. f_x = e^x sin y = 1 × 1 = 1. f_y = e^x cos y = 1 × 0 = 0. ∇f = (1, 0). D_u f = 1/√2 ≈ 0.71.
4. ∇T = (−2x, −8y) = (−2, −8) at (1, 1). Fastest increase toward (−2, −8)/√68 = (−1, −4)/√17, rate √68 = 2√17 ≈ 8.25 °C per metre. Constant temperature: perpendicular to ∇T, e.g. direction (4, −1)/√17 or its negative. Check: (−2)(4) + (−8)(−1) = 0. Correct.
5. |∇f| = √(36 + 64) = 10. Maximum 10 in direction (0.6, −0.8). Minimum −10 in direction (−0.6, 0.8). Zero in perpendicular directions (0.8, 0.6) and (−0.8, −0.6). Check: (6)(0.8) + (−8)(0.6) = 4.8 − 4.8 = 0.
6. ∇f = (2x, 2y, 2z) = (2, 4, 4), magnitude √(4 + 16 + 16) = 6. The direction is radially outward from the origin — f is squared distance, its level surfaces are spheres, and the gradient is perpendicular to the sphere, pointing out. Note |∇f| = 2r = 2 × 3 = 6. Consistent.
7. ΔQ ≈ 3 × 0.02 − 4 × 0.01 = 0.06 − 0.04 = 0.02. Second: 3 × 0.04 − 4 × 0.03 = 0.12 − 0.12 = 0. The displacement (0.04, 0.03) is perpendicular to ∇Q = (3, −4) (dot product zero), so Q is unchanged to first order: you walked along a level curve.
8. ∇h = (−0.02x, −0.08y) = (−0.2, −0.4) at (10, 5). Stream direction: −∇h = (0.2, 0.4), unit vector (0.2, 0.4)/√0.2 = (1, 2)/√5 ≈ (0.45, 0.89). Mostly northward, because the y-slope is steeper.

## Essay prompts

1. Why is the gradient perpendicular to level curves? Give an argument using D_u f = 0 along the curve, not just a picture.
2. What would break in physics if heat flowed along +∇T instead of −∇T? Trace the consequences for a hot object in a cold room.
3. Explain to a shopkeeper why a delivery driver crossing contour lines at right angles on a hill map is taking the steepest route, and when that is a bad idea for a loaded truck.
