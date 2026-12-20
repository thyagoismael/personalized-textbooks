# 4. Analytic Functions and the Cauchy–Riemann Equations

Differentiate f(z) = z² and you get 2z, exactly as in real calculus. Differentiate f(z) = z* (the conjugate) and something breaks: the difference quotient depends on the direction from which you approach, so no derivative exists. That contrast is the doorway to complex analysis. A complex derivative is a much stronger condition than a real derivative, because the limit must be the same from every direction in the plane, not just from left and right. Functions that pass this test are called analytic, and they turn out to be astonishingly rigid and well-behaved — rigid enough that knowing one on a small patch determines it everywhere, and well-behaved enough that contour integrals and residues (Topics 5–6) become powerful tools.

## Complex functions as pairs of real functions

A complex function f(z) with z = x + iy can be split into real and imaginary parts:

f(z) = u(x, y) + i v(x, y),

where u and v are real-valued functions of two real variables. Examples: f(z) = z² = (x + iy)² = (x² − y²) + i(2xy), so u = x² − y², v = 2xy. f(z) = e^z = eˣe^(iy) = eˣcos y + i eˣsin y, so u = eˣcos y, v = eˣsin y. f(z) = z* = x − iy, so u = x, v = −y. Every complex function is two real functions; the question is what extra condition links them when f is differentiable.

## The complex derivative

Define f′(z) = limit of [f(z + h) − f(z)]/h as the complex increment h → 0. The catch: h can approach zero along any path — horizontally, vertically, spiraling. For the derivative to exist, all paths must give the same limit. A function differentiable at every point of an open region is **analytic** (also called holomorphic) in that region. Differentiable at a single isolated point is possible but not very useful; analyticity in a region is the working concept.

Test f(z) = z² at a general point: [(z+h)² − z²]/h = 2z + h → 2z regardless of direction. Analytic everywhere; such functions are called **entire**. Polynomials, e^z, sin z, cos z are entire. Test f(z) = 1/z: difference quotient gives −1/z² for z ≠ 0, so analytic everywhere except the origin, where it is not even defined. Test f(z) = z*: [ (z+h)* − z* ]/h = h*/h. If h is real, h*/h = 1. If h is purely imaginary, h* = −h, so h*/h = −1. Direction-dependent: no derivative anywhere. The conjugate function, and likewise Re(z), Im(z), |z|, are nowhere analytic. This surprises people because z* looks simple. Simplicity is not the criterion; direction-independence is.

> **Misconception:** "If u and v are each smooth functions, f must be analytic." Wrong. u = x and v = −y are as smooth as functions get, yet z* is nowhere differentiable. Analyticity is a coupling condition between u and v, not smoothness of each separately. The Cauchy–Riemann equations below state that coupling exactly.

## The Cauchy–Riemann equations

Approach along the horizontal direction (h real): f′(z) = uₓ + i vₓ, where subscripts denote partial derivatives. Approach along the vertical direction (h = i·(real)): f′(z) = (u_y + i v_y)/i = v_y − i u_y. For these to agree, real and imaginary parts must match:

uₓ = v_y,   u_y = −vₓ.

These are the **Cauchy–Riemann equations**. If u and v have continuous partial derivatives and satisfy these equations in a region, f is analytic there, and f′ = uₓ + i vₓ. The derivation shows necessity; sufficiency with continuous partials is a standard theorem we use without proof.

Check f(z) = z²: u = x² − y², v = 2xy. uₓ = 2x, v_y = 2x. Equal. u_y = −2y, −vₓ = −2y. Equal. Analytic, f′ = 2x + i2y = 2z. Correct. Check f(z) = e^z: u = eˣcos y, v = eˣsin y. uₓ = eˣcos y = v_y. u_y = −eˣsin y = −vₓ. Analytic everywhere, f′ = eˣcos y + i eˣsin y = e^z. The exponential is its own derivative in the complex world too — which is why phasor differentiation in Topic 3 was just multiplication by iω. Check f(z) = z*: u = x, v = −y. uₓ = 1 but v_y = −1. Fails everywhere, as the limit argument showed.

## Consequences: harmonic functions and rigidity

Differentiate the Cauchy–Riemann equations and combine: uₓₓ + u_yy = v_yx − v_xy = 0 (mixed partials are equal for smooth v). So u satisfies **Laplace's equation** uₓₓ + u_yy = 0; such functions are called **harmonic**. The same holds for v. Real and imaginary parts of an analytic function are harmonic, and each determines the other (up to a constant) via the Cauchy–Riemann equations; v is called the harmonic conjugate of u.

This is where the physics enters. Laplace's equation governs electrostatic potential in charge-free regions, steady heat conduction, incompressible irrotational fluid flow, and gravitational potential. So analytic functions are a machine for producing solutions to those problems in two dimensions: pick an analytic f, and u and v give, for example, the potential and the stream function of a flow. The curves u = constant and v = constant cross at right angles (their gradients are perpendicular, by Cauchy–Riemann), which is why electric field lines meet equipotentials perpendicularly. Topic 5's appendix develops this; the point here is that analyticity is not abstract decoration — it is the mathematics of two-dimensional potential fields.

Rigidity is the other consequence. An analytic function is determined everywhere in a connected region by its values on any small patch, even on a curve segment. It cannot be flat in one place and wild nearby unless it is constant. Relatedly, analytic functions have power series expansions (Taylor series) around every point of their region, converging in the largest disk avoiding singularities — a far stronger statement than real differentiability, where smooth functions need not equal their Taylor series. And a bounded entire function must be constant (Liouville's theorem); this is one route to proving the fundamental theorem of algebra from Topic 1.

## Singularities and branch points

Points where analyticity fails are **singularities**. For 1/z, the origin is a pole: |f| → ∞ as z → 0. For log z, the origin is worse: log is multivalued (Topic 2), and any single-valued branch must cut the plane along a ray from the origin — a **branch cut** — across which the function jumps by 2πi. The principal branch cuts along the negative real axis, where arg jumps from π to −π. Similarly √z needs a cut. In physics, branch cuts appear in dispersion relations and response functions; the location of poles and cuts in the complex frequency plane encodes causality and stability. You do not need the full theory now. You need the reflex: when a formula involves 1/z, log z, or √z, ask where it fails to be analytic, because Topics 5–6 show that integrals are controlled exactly by those failure points.

Worked check: is f(z) = z³ − 2z analytic? It is a polynomial, so yes, entire, f′ = 3z² − 2. Verify Cauchy–Riemann at one point for practice: z = 1 + i gives f = (1+i)³ − 2(1+i) = (−2 + 2i) − 2 − 2i = −4. And u = x³ − 3xy² − 2x, v = 3x²y − y³ − 2y. uₓ = 3x² − 3y² − 2; at (1,1): −2. v_y = 3x² − 3y² − 2 = −2. Match. u_y = −6xy = −6; −vₓ = −6xy = −6. Match. f′(1+i) = 3(1+i)² − 2 = 3(2i) − 2 = −2 + 6i, and uₓ + i vₓ at (1,1) is −2 + 6i since vₓ = 6xy = 6. Consistent.

## Exercises

1. Write u and v for f(z) = z² + 3z, and verify the Cauchy–Riemann equations.
2. Show f(z) = |z|² = x² + y² is differentiable only at z = 0 (use u = x² + y², v = 0).
3. Verify Cauchy–Riemann for f(z) = sin z using u = sin x cosh y, v = cos x sinh y. (You may use d/dy cosh y = sinh y, d/dy sinh y = cosh y.) What is f′?
4. Where is f(z) = 1/(z − 2i) analytic? Where is its singularity, and what type?
5. Given u = x² − y² + 2x, find a harmonic conjugate v (up to constant) and the analytic f = u + iv in terms of z.
6. Show u = eˣcos y is harmonic by computing uₓₓ + u_yy.
7. Is f(z) = Re(z) analytic anywhere? Justify with Cauchy–Riemann.
8. f(z) = z² maps the point 1 + i to 2i. Compute f′(1 + i) and interpret: by what factor does f stretch small displacements near 1 + i, and by what angle does it rotate them?

## Solutions

1. z² + 3z = (x² − y² + 3x) + i(2xy + 3y). uₓ = 2x + 3, v_y = 2x + 3. u_y = −2y, −vₓ = −2y. Satisfied everywhere; f′ = 2z + 3.
2. uₓ = 2x, v_y = 0 requires x = 0. u_y = 2y, −vₓ = 0 requires y = 0. Cauchy–Riemann holds only at the origin, so differentiable at most there (it is, with derivative 0), analytic in no region.
3. uₓ = cos x cosh y; v_y = cos x cosh y. Equal. u_y = sin x sinh y; −vₓ = −(−sin x sinh y) = sin x sinh y. Equal. f′ = uₓ + i vₓ = cos x cosh y − i sin x sinh y = cos z, as expected.
4. Analytic for all z ≠ 2i. Singularity at z = 2i, a simple pole (|f| → ∞ like 1/|z − 2i|).
5. v_y = uₓ = 2x + 2, so v = 2xy + 2y + g(x). vₓ = 2y + g′(x) must equal −u_y = 2y, so g′ = 0. v = 2xy + 2y + C. Then f = (x² − y² + 2x) + i(2xy + 2y) = z² + 2z (taking C = 0).
6. uₓ = eˣcos y, uₓₓ = eˣcos y. u_y = −eˣsin y, u_yy = −eˣcos y. Sum zero. Harmonic.
7. u = x, v = 0. uₓ = 1 ≠ v_y = 0. Nowhere analytic.
8. f′(1+i) = 2(1+i) = 2 + 2i, modulus 2√2 ≈ 2.83, angle 45°. Near 1 + i, f stretches small displacements by about 2.83 and rotates them 45° counterclockwise. Analytic maps are locally rotation-plus-uniform-stretch (conformal, angle-preserving) wherever f′ ≠ 0.

## Essay prompts

1. Why is complex differentiability so much stronger than real differentiability? Explain in terms of directions of approach, and give an example of a function that is smooth as a pair (u, v) but nowhere analytic.
2. Analytic functions are rigid: values on a tiny patch determine them everywhere in a region. Is that a help or a hazard for modeling physical systems, where data is noisy and local? Argue both sides briefly.
3. Laplace's equation appears in electrostatics, heat flow, and fluid flow. Why should one equation govern such different physics, and what does that imply about using complex methods across fields?

## Summary

f(z) = u + iv is analytic where uₓ = v_y and u_y = −vₓ (Cauchy–Riemann), with f′ = uₓ + i vₓ. Polynomials, e^z, sin z are entire; 1/z fails at its pole; z*, Re(z), |z| are nowhere analytic. Real and imaginary parts are harmonic.

**What you can now do:** split f into u and v; test analyticity with Cauchy–Riemann; find harmonic conjugates; locate poles and branch cuts; interpret f′ as local stretch and rotation.

**Forward link:** Topic 5 integrates analytic functions around closed contours and finds the integral is usually zero — unless a singularity is enclosed, which Topic 6 turns into a calculation method.
