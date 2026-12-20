# 7. Parametric curves, arc length and curvature (intro)

A CNC machine cuts a curved slot. The tool head's position is given as a function of time: x(t), y(t), z(t). The path is not a graph y = f(x); it may loop back, go vertical, or circle. You need its length (how much cutting, how much wire, how much road) and how sharply it bends (whether the tool, the car, or the roller coaster can follow it). Parametric curves are the language for paths, and this topic builds velocity, arc length, and curvature on them.

A **parametric curve** is r(t) = (x(t), y(t)) in the plane or (x(t), y(t), z(t)) in space, where t is a parameter, often time. Each t gives one point. As t varies, the point traces the curve. The same geometric path can have many parametrisations: fast, slow, backwards. Distinguish the path (set of points) from the motion (how t traverses it).

## 7.1 Velocity, speed, tangent

Differentiate component-wise: **velocity** v(t) = r'(t) = (x'(t), y'(t), z'(t)). **Speed** is |v(t)|, a scalar. The velocity vector points tangent to the curve (when nonzero). The **unit tangent** is T = v/|v|.

Worked example. Circle: r(t) = (3 cos t, 3 sin t). v(t) = (−3 sin t, 3 cos t). Speed = √(9 sin²t + 9 cos²t) = 3, constant. At t = 0, position (3, 0), velocity (0, 3): moving in +y direction, tangent to the circle, correct for counterclockwise motion. One full turn takes t from 0 to 2π.

Worked example. r(t) = (t², t³). v(t) = (2t, 3t²). At t = 1: v = (2, 3), speed √13 ≈ 3.61. At t = 0: v = (0, 0). The motion momentarily stops; the curve y² = x³ has a cusp there. Zero velocity is a warning sign for sharp points, though a bad parametrisation can also cause it on a smooth path (r(t) = (t³, t³) traces a straight line but stops at t = 0). Check the path, not just the parametrisation.

Eliminating the parameter recovers a Cartesian equation when possible: x = 2 cos t, y = 2 sin t gives x² + y² = 4. But elimination loses direction and speed information. Keep the parametrisation when motion matters.

> **Misconception:** "The parameter t is always time." Often it is, but t can be angle, arc length, or any convenient variable. Formulas care about derivatives with respect to t, whatever t means. Units of r'(t) are length per unit of t; only if t is time is that a physical velocity.

## 7.2 Arc length

Chop the curve into small pieces. Each piece is approximately a straight segment of length |v(t)| dt (speed × time, in general |r'(t)| dt). Sum and take the limit:

L = ∫_a^b |r'(t)| dt = ∫_a^b √((x')² + (y')² + (z')²) dt.

Worked example. Circle radius 3 above: speed 3, t from 0 to 2π, L = ∫₀^{2π} 3 dt = 6π ≈ 18.85. Circumference 2πR = 6π. Correct.

Worked example. Helix: r(t) = (cos t, sin t, t). v = (−sin t, cos t, 1), speed = √(sin²t + cos²t + 1) = √2. Length for t from 0 to 2π (one turn, rising 2π): L = 2π√2 ≈ 8.89. Check: unroll the cylinder; one turn becomes the hypotenuse of a rectangle with sides 2π (circumference) and 2π (rise): √( (2π)² + (2π)² ) = 2π√2. Correct. A screw thread, a coil spring, and a spiral staircase are helices; this is their wire length per turn.

Worked example. Line segment r(t) = (1 + 2t, 3 − t), t from 0 to 2. v = (2, −1), speed √5, L = 2√5 ≈ 4.47. Check by distance: endpoints (1, 3) and (5, 1), distance √(16 + 4) = √20 = 2√5. Correct.

Honest warning: most arc-length integrals have no elementary closed form. Ellipse circumference is the famous case. Then integrate numerically. The formula still tells you what to compute and lets you check approximations: length must exceed the straight-line distance between endpoints, and for a closed convex curve it must be comparable to π × (average width).

## 7.3 Curvature (intro)

**Curvature** κ (kappa) measures how fast the direction of travel turns per unit arc length. A straight line has κ = 0. A circle of radius R has κ = 1/R everywhere: small circles bend sharply, large circles gently. The **radius of curvature** is 1/κ, the radius of the circle that best fits the curve at that point (the osculating circle).

Formulas. For a plane parametric curve:

κ = |x'y'' − y'x''| / ((x')² + (y')²)^(3/2).

For a graph y = f(x): κ = |f''(x)| / (1 + (f'(x))²)^(3/2).

In space: κ = |r' × r''| / |r'|³.

Worked example. Parabola y = x² at the vertex x = 0: f' = 0, f'' = 2, κ = 2/(1)^(3/2) = 2. Radius of curvature 1/2. Near the vertex, the parabola bends like a circle of radius 0.5. Far out, f' grows, denominator grows, κ falls: the parabola straightens in the curvature sense even as it steepens. Slope and curvature are different things; a steep straight ramp has large slope and zero curvature.

Worked example. Helix r(t) = (cos t, sin t, t). r' = (−sin t, cos t, 1), r'' = (−cos t, −sin t, 0). Cross product r' × r'' = (sin t, −cos t, 1) — verify one component: first component = (cos t)(0) − (1)(−sin t) = sin t. Magnitude = √(sin²t + cos²t + 1) = √2. |r'|³ = (√2)³ = 2√2. κ = √2/(2√2) = 1/2. Constant, as symmetry demands. Radius of curvature 2, larger than the helix radius 1, because the curve also rises, spreading the turn over more length.

Why engineers care: a vehicle following a curve of curvature κ at speed v needs centripetal acceleration v²κ toward the centre. Road and rail design limits κ (minimum curve radius) for a given speed. A bent beam's strain depends on curvature change. A CNC toolpath with high curvature at high feed rate demands acceleration the machine may not have, so it slows down or cuts the corner. Curvature is where geometry becomes force.

> **Misconception:** "Curvature is the second derivative." Only for a graph at a point where f' = 0 does κ = |f''|. In general the denominator (1 + (f')²)^(3/2) corrects for slope: turning per unit arc length, not per unit x. Forgetting the denominator overstates curvature on steep parts.

## Summary

A parametric curve r(t) describes a path and a motion along it. Velocity is r'(t), speed is |r'(t)|, tangent direction is r'/|r'|. Arc length is ∫ |r'(t)| dt. Curvature κ is turning rate per unit length: 1/R for a circle, 0 for a line, computed by the formulas above; it controls centripetal acceleration v²κ.

What you can now do: parametrise circles, lines, and helices; compute velocity, speed, unit tangent, arc length; compute curvature for graphs and parametric curves and interpret radius of curvature.

Forward link: Topic 8 extends parametrisation from curves to surfaces. Mechanics (kinematics, dynamics) and vector calculus (math-vector-calculus, line integrals) build directly on r(t).

## Exercises

1. r(t) = (t², t³). Find v(1) and speed at t = 1.
2. r(t) = (3 cos t, 3 sin t), 0 ≤ t ≤ 2π. Find speed, arc length, and curvature.
3. r(t) = (1 + 2t, 3 − t), 0 ≤ t ≤ 2. Find arc length two ways: integral and endpoint distance.
4. Helix r(t) = (cos t, sin t, t), 0 ≤ t ≤ 2π. Find speed, arc length, and curvature.
5. Find the curvature of y = x² at x = 0, and the radius of curvature.
6. For r(t) = (cos t, sin t), find the unit tangent at t = 0 and at t = π/2.
7. Eliminate the parameter from x = 2 cos t, y = 2 sin t. What curve is it, and what information did elimination discard?
8. r(t) = (3t, 4t), 0 ≤ t ≤ 2. Find speed and arc length. Check against endpoint distance.

## Solutions

1. v(t) = (2t, 3t²), v(1) = (2, 3), speed √13 ≈ 3.61.
2. Speed 3, length 6π ≈ 18.85, curvature 1/R = 1/3. Check with formula: x' = −3 sin t, y' = 3 cos t, x'' = −3 cos t, y'' = −3 sin t; numerator |9 sin²t + 9 cos²t| = 9; denominator (9)^(3/2) = 27; κ = 1/3. Correct.
3. Speed √5, length 2√5 ≈ 4.47. Endpoints (1, 3), (5, 1): distance √20 = 2√5. Agrees.
4. Speed √2, length 2π√2 ≈ 8.89, curvature 1/2. Worked in the text.
5. κ = 2, radius of curvature 1/2.
6. v(t) = (−sin t, cos t), already unit speed. At t = 0: T = (0, 1). At t = π/2: T = (−1, 0). Tangent rotates with the point, always perpendicular to the radius.
7. x² + y² = 4, circle radius 2. Discarded: direction of travel (counterclockwise), starting point, and speed. The equation knows the path, not the motion.
8. v = (3, 4), speed 5, length 10. Endpoints (0, 0) and (6, 8): distance √(36 + 64) = 10. Correct — a 3-4-5 triangle scaled by 2.

## Essay prompts

1. Why is arc length ∫ |r'(t)| dt rather than ∫ r'(t) dt? What would the second expression compute, and when is that the quantity you want?
2. What would break in road design if curvature were ignored and only slope considered? Connect κ, speed, and required centripetal acceleration.
3. Explain to a shopkeeper why a coil of wire wound as a helix is longer than the height of the coil, and how you would estimate the wire length for one turn.
