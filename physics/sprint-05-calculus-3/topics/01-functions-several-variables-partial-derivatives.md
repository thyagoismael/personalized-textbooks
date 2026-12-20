# 1. Functions of several variables and partial derivatives

A metal plate sits in the sun. Its temperature depends on where you touch it. Move east and it gets hotter. Move north and it gets cooler. One input is not enough. You need two: position (x, y). The output is one number, temperature. Write T(x, y). Say T(x, y) = 40 + 3x − 2y, with x, y in metres and T in °C. At (2, 1), T = 40 + 6 − 2 = 44 °C. At (2, 3), T = 40 + 6 − 6 = 40 °C. Same x, different y, different temperature. That is the whole idea of this sprint: outputs that depend on several inputs at once, and calculus for how they change.

In Calculus I, y = f(x) had one input. Real systems rarely cooperate: shed cost depends on width, length, and height; beam strength on width and depth. This topic defines functions of several variables, then asks: how fast does the output change when one input changes and the others are held fixed? That rate is a partial derivative.

## 1.1 Functions, domain, and graphs

A **function of two variables** f(x, y) assigns one output to each allowed pair (x, y). The set of allowed pairs is the **domain**. The set of outputs is the range. A function of three variables f(x, y, z) takes triples. In general, f can take any number of inputs. We write f: R² → R for two inputs, one output.

Domain restrictions come from formula and physics. f(x, y) = √(9 − x² − y²) needs x² + y² ≤ 9: a disk of radius 3; its graph is the top half of a sphere radius 3. f(x, y) = ln(x − y) needs x > y. Tank volume V(w, d, h) = w·d·h is defined for all numbers, but physically w, d, h > 0.

The **graph** of z = f(x, y) is a surface in 3D. Each point (x, y) in the plane lifts to height f(x, y). A flat plane is the graph of a linear function. A bowl is the graph of x² + y². A saddle — up in one direction, down in another — is the graph of x² − y². You cannot draw these here; the equations and slices below carry the information.

A **level curve** (or contour) is the set of points where f(x, y) = c, for a constant c. Weather maps draw level curves of pressure. Topographic maps draw level curves of height. For f(x, y) = x²/9 + y²/4, the level curve f = 1 is x²/9 + y²/4 = 1, an ellipse with semi-axes 3 and 2. Level curves close together mean the surface is steep there. Level curves far apart mean it is flat.

> **Misconception:** "f(x, y) is two functions, one in x and one in y." No. It is one function whose input is a pair. The pair (2, 1) is a single input, like a point on the plate. Splitting it into separate functions loses the interaction terms, such as xy, where the effect of x depends on the value of y.

## 1.2 Partial derivatives: freeze all but one

The **partial derivative** of f with respect to x, written ∂f/∂x or f_x, is the ordinary derivative you get by treating y as a constant and differentiating in x alone. Likewise f_y treats x as constant. The symbol ∂ (a rounded d) warns that other variables exist and are being held fixed.

Worked example. f(x, y) = x²y + 3y². Treat y as constant: f_x = 2xy + 0 = 2xy, because 3y² does not contain x. Treat x as constant: f_y = x² + 6y. At (1, 2): f_x = 4, f_y = 1 + 12 = 13. Meaning: near (1, 2), increasing x by 0.01 while holding y fixed raises f by about 4 × 0.01 = 0.04. Increasing y by 0.01 raises f by about 0.13. Check by direct evaluation: f(1.01, 2) = 1.0201 × 2 + 12 = 14.0402, and f(1, 2) = 14. The increase is 0.0402, close to 0.04. The small excess is the curvature the linear estimate ignores.

Units check: if f is in °C and x in metres, f_x is in °C per metre. A partial derivative always carries units of output over units of the variable you moved. If your units come out wrong, you differentiated with respect to the wrong thing or dropped a factor.

Rules from Calculus I carry over unchanged, applied to one variable at a time: power rule, product rule, chain rule. f(x, y) = e^(xy): f_x = y·e^(xy), because the derivative of the exponent xy with respect to x is y. f_y = x·e^(xy). f(x, y) = sin(x² + y): f_x = 2x·cos(x² + y), f_y = cos(x² + y). The inner derivative is where most errors live. Slow down there.

> **Misconception:** "When computing f_x, y is zero." No. y is constant, not zero. In f = x²y, f_x = 2xy, not 2x. Setting y = 0 would throw away the actual height of the surface slice you are standing on. Constant means "does not change during this differentiation", not "vanishes".

Geometrically, f_x(a, b) is the slope of the curve you get by slicing the surface with the vertical plane y = b. f_y(a, b) is the slope of the slice x = a. Two slopes, two perpendicular directions. Topic 2 combines them into the slope in any direction.

## 1.3 Second partials and Clairaut's theorem

Differentiate again. f_xx means differentiate f_x with respect to x. f_xy means differentiate f_x with respect to y. There are four second partials: f_xx, f_xy, f_yx, f_yy. They measure curvature: how the slope itself changes.

Worked example. f(x, y) = x³y². f_x = 3x²y², f_y = 2x³y. Then f_xx = 6xy², f_xy = 6x²y, f_yx = 6x²y, f_yy = 2x³. Notice f_xy = f_yx. This is general: **Clairaut's theorem** says that if the mixed partials are continuous, f_xy = f_yx. Order of differentiation does not matter. Use it as a check: if your f_xy and f_yx disagree, one of them is wrong. It is a free error detector, rare in calculus. Take it.

## 1.4 The tangent plane and linear approximation

In Calculus I, the tangent line approximates a curve near a point: f(a + h) ≈ f(a) + f'(a)h. In two variables, the **tangent plane** does the same job:

z = f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b)

Worked example. f(x, y) = x² + y² at (1, 2). f(1, 2) = 5, f_x = 2x = 2, f_y = 2y = 4. Tangent plane: z = 5 + 2(x − 1) + 4(y − 2) = 2x + 4y − 5. Estimate f(1.1, 1.9): plane gives 2.2 + 7.6 − 5 = 4.8. Exact: 1.21 + 3.61 = 4.82. Error 0.02 on a value near 5. Good, because the step was small. Double the step and the error roughly quadruples; the approximation is local, and it knows it.

This linear approximation drives engineering error analysis: partial derivatives show how measurement errors propagate, and a quantity very sensitive to one input demands a better instrument for that input.

> **Misconception:** "If f_x = 0 and f_y = 0 at a point, f is constant near there." No. For f = x² + y² at (0, 0), both partials are zero, yet f grows in every direction. Zero partials mean flat to first order — a minimum, maximum, or saddle. Topic 3 sorts out which.

## Summary

A function of several variables takes a point as input and returns a number. Its graph is a surface; its level curves are contours. A partial derivative is the rate of change in one coordinate direction with the rest frozen. Mixed partials are equal when continuous. The tangent plane is the best flat approximation near a point and the basis of error propagation.

What you can now do: find domains, read level curves, compute first and second partials, use Clairaut as a check, and build a tangent plane to estimate nearby values.

Forward link: Topic 2 combines the partials into the gradient, the direction of fastest increase — used later in vector calculus (math-vector-calculus) and in every optimisation and field problem in physics.

## Exercises

1. f(x, y) = 3x² − 2xy + 5y². Find f_x and f_y, and evaluate both at (1, 2).
2. f(x, y) = x³y². Find f_x(−1, 2) and f_y(−1, 2).
3. f(x, y) = e^(xy). Find f_x(0, 3) and f_y(0, 3).
4. f(x, y) = ln(x² + y²). Find f_x and f_y in general, then at (1, 1). State the domain.
5. f(x, y) = √(x² + y²). Find f_x(3, 4) and f_y(3, 4). Interpret: what surface is this, and what do the numbers mean?
6. f(x, y) = x⁴y − 2xy³. Find all four second partials and confirm Clairaut.
7. For f(x, y) = x²/9 + y²/4, describe the level curve f = 1 and the level curve f = 4. What happens to the ellipse as c grows?
8. Find the tangent plane to f(x, y) = x² + y² at (1, 2), and use it to estimate f(0.9, 2.1). Compare with the exact value.

## Solutions

1. f_x = 6x − 2y, f_y = −2x + 10y. At (1, 2): f_x = 6 − 4 = 2, f_y = −2 + 20 = 18.
2. f_x = 3x²y² = 3 × 1 × 4 = 12. f_y = 2x³y = 2 × (−1) × 2 = −4.
3. f_x = y·e^(xy) = 3·e⁰ = 3. f_y = x·e^(xy) = 0. At x = 0 the exponent is 0 whatever y does, so f_y = 0 makes sense.
4. f_x = 2x/(x² + y²), f_y = 2y/(x² + y²). At (1, 1): both equal 2/2 = 1. Domain: x² + y² > 0, everything except the origin.
5. f_x = x/√(x² + y²) = 3/5 = 0.6. f_y = 4/5 = 0.8. The surface is a cone, z = distance from the origin. Moving in the x-direction at (3, 4) raises the distance at 0.6 metres per metre, because part of your motion is sideways relative to the radial direction.
6. f_x = 4x³y − 2y³, f_y = x⁴ − 6xy². f_xx = 12x²y, f_xy = 4x³ − 6y², f_yx = 4x³ − 6y², f_yy = −12xy. Mixed partials agree, as Clairaut requires.
7. f = 1: ellipse with semi-axes 3 (x) and 2 (y). f = 4: x²/36 + y²/16 = 1, semi-axes 6 and 4. Doubling c's square root doubles the axes; the ellipse scales up, same shape.
8. From the text: z = 2x + 4y − 5. Estimate f(0.9, 2.1) ≈ 1.8 + 8.4 − 5 = 5.2. Exact: 0.81 + 4.41 = 5.22. Error 0.02, as expected for a step of size about 0.14.

## Essay prompts

1. Why does holding y constant give useful information, when in real systems x and y usually change together? What does the partial derivative isolate, and what does it hide?
2. What would break if mixed partials were not equal — if f_xy ≠ f_yx for ordinary smooth surfaces? Which later ideas (potential energy, exact differentials) would fail?
3. Explain to a shopkeeper, without symbols, what a level curve on a weather map means and why closely spaced curves matter for his delivery route.
