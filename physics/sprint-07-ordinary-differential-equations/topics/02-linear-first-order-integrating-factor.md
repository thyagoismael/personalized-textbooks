# 2. Linear first-order ODEs and the integrating factor

A small workshop heater warms a room. Heat leaks out at a rate proportional to how much warmer the room is than outside. The heater adds heat at a steady rate. If T is the indoor temperature excess over outdoors, then dT/dt = −kT + P: loss term plus input term. Topic 1 could solve dT/dt = −kT alone. The added constant P breaks pure proportionality, but not by much. Equations of this shape — derivative plus a multiple of the unknown equals a known input — are the workhorses of engineering. They describe RC circuits, mixing tanks, cooling with a heat source, a falling body with drag, and a bank balance with deposits.

## 2.1 Standard form

A first-order ODE is **linear** if the unknown y and its derivative appear only to the first power, with no products like y·dy/dx and no functions like sin y. Standard form:

dy/dx + p(x)y = q(x).

Here p and q are known functions of x. If q(x) = 0 the equation is **homogeneous**; otherwise **inhomogeneous** (or non-homogeneous). The heater equation is dT/dt + kT = P, so p = k, q = P. Note the sign: bring the y term to the left before reading off p. Most errors in this topic are sign errors at exactly this step.

Linearity buys a powerful structure. If y₁ and y₂ solve the homogeneous equation, so does any combination Ay₁ + By₂. And the general solution of the inhomogeneous equation is: one particular solution, plus the general homogeneous solution. Topic 6 uses the same structure at second order. Learn it here where it is simple.

> **Misconception:** "Linear means the graph is a straight line." No. It describes how y enters the equation, not the shape of the solution. dy/dx + y = e^x is linear and its solutions are curves. dy/dx = y² has straight-line-looking simplicity and is nonlinear. The word refers to the unknown, not the picture.

## 2.2 The integrating factor

Idea: multiply the equation by a cleverly chosen function μ(x) (mu) so the left side becomes the derivative of a product, d/dx[μy]. By the product rule, d/dx[μy] = μ dy/dx + μ' y. Compare with μ(dy/dx + p y) = μ dy/dx + μp y. These match if μ' = μp, that is, μ'/μ = p. That is separable: ln μ = ∫p(x) dx, so

μ(x) = exp(∫p(x) dx).

This μ is the **integrating factor**. No constant is needed in the integral; any one μ works. Then the equation becomes d/dx[μy] = μq, integrate once, divide by μ:

y = (1/μ)[∫μ(x)q(x) dx + C].

That formula solves every linear first-order ODE whose integrals you can do. Memorise the method, not just the formula; the method survives sign checks, the formula does not.

Worked example 1. Solve dy/dx + 2y = e^x. Here p = 2, μ = e^(2x). Multiply: e^(2x)dy/dx + 2e^(2x)y = e^(3x), i.e. d/dx[e^(2x)y] = e^(3x). Integrate: e^(2x)y = e^(3x)/3 + C. Divide: y = e^x/3 + Ce^(−2x). Check: dy/dx = e^x/3 − 2Ce^(−2x). Then dy/dx + 2y = e^x/3 − 2Ce^(−2x) + 2e^x/3 + 2Ce^(−2x) = e^x. Correct. Read the structure: e^x/3 is a particular solution driven by the input; Ce^(−2x) is the homogeneous part, dying away. Long-term, the input wins.

Worked example 2, the heater. dT/dt + kT = P, T(0) = 0, with k = 0.5 per hour and P = 4 °C per hour. μ = e^(kt) = e^(0.5t). Then d/dt[e^(0.5t)T] = 4e^(0.5t). Integrate: e^(0.5t)T = 8e^(0.5t) + C. T(0) = 0 gives C = −8. So T = 8(1 − e^(−0.5t)) °C. Check: dT/dt = 8(0.5e^(−0.5t)) = 4e^(−0.5t); kT = 4(1 − e^(−0.5t)); sum = 4 = P. Correct. Units: P/k = 4/0.5 = 8 °C is the **steady state**, the temperature where loss kT balances input P. Time constant τ = 1/k = 2 hours. After 2 h, T = 8(1 − e⁻¹) ≈ 5.06 °C; after 10 h (5τ), T ≈ 7.95 °C. Limiting behaviour is the design question: a bigger heater raises P and the ceiling; better insulation lowers k, raising the ceiling and slowing the approach. Two different interventions, visible separately in the formula. That is why the formula is worth having.

## 2.3 Variable coefficients

p and q need not be constants. Worked example 3. Solve dy/dx + (1/x)y = x, x > 0. p = 1/x, ∫p(x) dx = ln x, μ = x. Then d/dx[xy] = x², so xy = x³/3 + C, y = x²/3 + C/x. Check: dy/dx = 2x/3 − C/x²; (1/x)y = x/3 + C/x²; sum = x. Correct. Note the homogeneous part C/x blows up near x = 0. The equation itself is singular at x = 0 (p undefined), so solutions are stated for x > 0 or x < 0 separately. Singular points of p or q split the line into intervals; an initial condition picks one interval and the solution stays there.

Worked example 4. Solve dy/dx − y = 2e^x, y(0) = 1. p = −1, μ = e^(−x). d/dx[e^(−x)y] = 2. So e^(−x)y = 2x + C, y = (2x + C)e^x. y(0) = 1 gives C = 1: y = (2x + 1)e^x. Check: dy/dx = 2e^x + (2x + 1)e^x = (2x + 3)e^x; dy/dx − y = 2e^x. Correct. Here the homogeneous part grows (e^x) instead of decaying, because p was negative: the system is unstable, small differences amplify. Sign of p is stability. Positive p (in standard form) means disturbances die; negative p means they grow. Remember this when Topic 5 adds oscillation.

> **Misconception:** "The integrating factor is a trick to memorise for exams." It is the product rule read backwards, and it is the same idea as completing the square or adding a constant to make a perfect square: modify the equation until it is a derivative you recognise. Laplace transforms in Topic 8 are a second, more mechanical way to do the same job.

## 2.4 A method checklist

1. Write standard form dy/dx + p(x)y = q(x). Check the sign of p.
2. Compute μ = exp(∫p(x) dx). Drop the constant.
3. Write d/dx[μy] = μq. Integrate the right side.
4. Divide by μ. Apply the initial condition to find C.
5. Check by substitution. Check units, steady state, and long-term behaviour.

If q is constant and p is a positive constant, you can also guess the steady state y = q/p and write y = q/p + Ce^(−pt) directly. That shortcut covers half of Topic 3. But derive it once, as above, so you know why it works and when it does not (variable p or q).

## Exercises

1. Solve dy/dx + 3y = 6 with y(0) = 0. Give the steady state and time constant.
2. Solve dy/dx + y = e^(−x) with y(0) = 2. (Careful: input and homogeneous part have the same exponential.)
3. Solve dy/dx − 2y = 4 with y(0) = 1. Is the system stable?
4. Solve dy/dx + (2/x)y = x² for x > 0, general solution.
5. Solve dy/dx + 4y = 8 sin x, general solution. (Hint: guess A sin x + B cos x, or integrate by parts.)
6. A tank temperature obeys dT/dt + 0.25T = 5, T(0) = 20 (°C excess, t in hours). Find T(t) and T after 4 hours.
7. Solve dy/dx + y cos x = cos x, general solution.
8. Solve dy/dx + 2xy = 2x with y(0) = 3.

## Solutions

1. μ = e^(3x); d/dx[e^(3x)y] = 6e^(3x); e^(3x)y = 2e^(3x) + C; y = 2 + Ce^(−3x). y(0) = 0 gives C = −2: y = 2(1 − e^(−3x)). Steady state 2, τ = 1/3. Check: dy/dx = 6e^(−3x), 3y = 6 − 6e^(−3x), sum 6. Correct.
2. μ = e^x; d/dx[e^x y] = 1; e^x y = x + C; y = (x + C)e^(−x). y(0) = 2 gives C = 2: y = (x + 2)e^(−x). Check: dy/dx = e^(−x) − (x + 2)e^(−x) = (−x − 1)e^(−x); dy/dx + y = e^(−x). Correct. The factor x appears because input resonates with the natural decay — a first sight of resonance, Topic 5.
3. μ = e^(−2x); d/dx[e^(−2x)y] = 4e^(−2x); e^(−2x)y = −2e^(−2x) + C; y = −2 + Ce^(2x). y(0) = 1 gives C = 3: y = −2 + 3e^(2x). Unstable: the homogeneous part grows. Check: dy/dx = 6e^(2x), dy/dx − 2y = 6e^(2x) + 4 − 6e^(2x) = 4. Correct.
4. ∫(2/x)dx = 2 ln x, μ = x². d/dx[x²y] = x⁴, x²y = x⁵/5 + C, y = x³/5 + C/x². Check: dy/dx = 3x²/5 − 2C/x³; (2/x)y = 2x²/5 + 2C/x³; sum x². Correct.
5. Guess y_p = A sin x + B cos x. dy_p/dx = A cos x − B sin x. Then dy_p/dx + 4y_p = (4A − B) sin x + (A + 4B) cos x = 8 sin x. So 4A − B = 8 and A + 4B = 0, giving B = −A/4, 4A + A/4 = 8, A = 32/17, B = −8/17. General: y = (32 sin x − 8 cos x)/17 + Ce^(−4x). Check the particular part by the equations just solved; homogeneous part Ce^(−4x) satisfies dy/dx + 4y = 0. Correct.
6. Steady state 5/0.25 = 20. So T = 20 + Ce^(−0.25t), and T(0) = 20 gives C = 0: T = 20 for all t. The tank starts exactly at balance. T(4) = 20 °C. Check: dT/dt = 0, 0.25 × 20 = 5. Correct. A trivial answer is still an answer; do not invent motion.
7. μ = exp(∫cos x dx) = e^(sin x). d/dx[e^(sin x)y] = cos x e^(sin x). Integrate (substitute u = sin x): e^(sin x)y = e^(sin x) + C, so y = 1 + Ce^(−sin x). Check: dy/dx = −C cos x e^(−sin x); y cos x = cos x + C cos x e^(−sin x); sum = cos x. Correct.
8. μ = exp(∫2x dx) = e^(x²). d/dx[e^(x²)y] = 2xe^(x²), integrate: e^(x²)y = e^(x²) + C, y = 1 + Ce^(−x²). y(0) = 3 gives C = 2: y = 1 + 2e^(−x²). Check: dy/dx = −4xe^(−x²); 2xy = 2x + 4xe^(−x²); sum 2x. Correct. As x → ∞, y → 1, the steady balance.

## Essay prompts

1. Why does the sign of p in standard form decide stability? Explain without formulas first, then with them.
2. What breaks if you try the integrating-factor method on dy/dx + y² = x? Where exactly does the product-rule matching fail?
3. Explain to a shopkeeper why a heated room approaches a ceiling temperature instead of warming forever, and what insulation changes: the ceiling, the speed, or both?

## Summary

Linear first-order ODEs in standard form dy/dx + p(x)y = q(x) are solved by the integrating factor μ = exp(∫p(x) dx), which turns the left side into d/dx[μy]. The solution is a particular part driven by q plus a homogeneous part carrying the initial condition. Positive constant p means decay to steady state q/p with time constant 1/p; negative p means growth.

**What you can now do:** solve any linear first-order IVP with doable integrals, and read off steady state, time constant, and stability from p and q.

**Used later in:** Topic 3 applications, RC and RL circuits, first-order control systems, and as the template for second-order structure in Topics 4–6 (node math-ordinary-differential-equations).
