# 8. Inner products, orthogonality, and diagonalisation

A worker pushes a cart with 100 N of force, but at 60° to the direction of travel. Only part of the push moves the cart forward: 100 × cos 60° = 50 N. The rest presses sideways, wasted. "How much of this vector lies along that direction?" is one of the most useful questions in physics, and the **inner product** (dot product) answers it. This final topic builds geometry on top of algebra — length, angle, perpendicularity, projection — then cashes in Topic 7: diagonalisation, and the least squares idea for fitting models to imperfect data.

## 8.1 The dot product

For u = (u₁, u₂, u₃) and v = (v₁, v₂, v₃), the dot product is u·v = u₁v₁ + u₂v₂ + u₃v₃, a scalar. Geometrically, u·v = |u||v|cos θ, where θ is the angle between them. Both forms matter: components for computing, cosine for meaning. Work, in physics, is F·d: force dotted with displacement, which is exactly the cart calculation: 100 × d × cos 60°.

Special cases carry the intuition. u·u = |u|². If u·v = 0 with both nonzero, they are **orthogonal** (perpendicular, θ = 90°). If θ is acute, the dot product is positive; obtuse, negative. The sign alone tells you whether vectors broadly agree or oppose — a fast check used everywhere from force analysis to comparing data vectors in R^n, where "angle" generalises even when nobody can draw it.

Worked example. u = (3, 4), v = (4, −3). u·v = 12 − 12 = 0: orthogonal. Both have magnitude 5. Indeed (4, −3) is (3, 4) rotated 90° clockwise and the 3-4-5 triangle appears yet again. Check with cosine: cos θ = 0/(5×5) = 0, θ = 90°. Consistent.

> **Misconception:** "Dot product zero means one vector is zero." The example refutes it: two nonzero vectors, dot product zero, because they are perpendicular. Zero dot product is information about angle, not about size. This mistake also corrupts the singular-matrix test in some students' minds; keep the two zeros separate.

## 8.2 Projection: the part along a direction

The **projection** of u onto v is the component of u parallel to v: proj = ((u·v)/(v·v)) v. The scalar (u·v)/|v| is the signed length along v; dividing by |v| again and multiplying by v turns length into vector. The remainder u − proj is orthogonal to v. Verify that claim once: (u − ((u·v)/(v·v))v)·v = u·v − (u·v)/(v·v) × (v·v) = 0. Yes. So every vector splits into parallel plus perpendicular parts, relative to any chosen direction. Force analysis, signal filtering, and least squares are all this split.

Worked example. u = (3, 4), v = (1, 0) (the x-direction). Projection: ((3)/(1))(1, 0) = (3, 0). Remainder (0, 4), vertical, orthogonal to v. That is just components again — projection onto axis directions returns components, as it must. Less trivial: u = (2, 3) onto v = (1, 1). u·v = 5, v·v = 2, projection = 2.5×(1, 1) = (2.5, 2.5). Remainder (−0.5, 0.5). Check orthogonality: (−0.5)(1) + (0.5)(1) = 0. Correct. Sizes: |u|² = 13; |proj|² + |remainder|² = 12.5 + 0.5 = 13. Pythagoras holds for the split.

An **orthonormal** set is mutually orthogonal unit vectors, like î, ĵ, k̂. In an orthonormal basis, components are dot products and lengths are Pythagoras — coordinates behave as nicely as possible. A matrix with orthonormal columns, Q, satisfies Q^T Q = I, preserves lengths and angles, and its inverse is its transpose: Q⁻¹ = Q^T. Rotations and reflections are exactly the square examples. Undoing a rotation is transposing, no elimination needed.

## 8.3 Symmetric matrices and diagonalisation

A matrix is **symmetric** if A^T = A: entry (i, j) equals entry (j, i). Symmetric matrices are special in the best way: eigenvalues are real, and eigenvectors for different eigenvalues are orthogonal. A = [2 1; 1 2] from Topic 7: eigenvectors (1, 1) and (1, −1), dot product 0. Orthogonal, as promised. Inertia tensors, stiffness matrices, and covariance matrices are symmetric, which is why this case dominates applications.

**Diagonalisation**: if A has a full basis of eigenvectors, assemble them as columns of P and the eigenvalues into a diagonal matrix D. Then A = PDP⁻¹. In the eigenvector basis (Topic 6, change of basis), A acts as pure independent scaling per axis. Powers become easy: A^n = PD^nP⁻¹, and D^n just raises diagonal entries to n. For symmetric A, P can be chosen orthonormal, so P⁻¹ = P^T and A = PDP^T.

Worked example. A = [2 1; 1 2], eigenvalues 3, 1, unit eigenvectors (1/√2)(1, 1) and (1/√2)(1, −1). P = (1/√2)[1 1; 1 −1], D = [3 0; 0 1]. Then A¹⁰ = PD¹⁰P^T: the (1, 1) direction scaled by 3¹⁰ = 59049, the other by 1. Any starting vector's component along (1, 1) eventually dominates completely. This is the machinery behind Topic 7's growth analysis, now in closed form. Defective matrices like shear cannot be diagonalised — not enough eigenvectors — which is a genuine limitation, handled by more advanced forms beyond this sprint.

## 8.4 Least squares: fitting when no exact solution exists

Real data overdetermines. Measure a spring: force versus stretch at 10 points, fit F = kx. Ten equations, one unknown k, measurement noise: no exact solution. Ax = b is inconsistent (Topic 3). **Least squares** asks instead for x minimising the error |Ax − b|², the sum of squared residuals. The geometry: Ax ranges over the column space of A; the best approximation to b in that subspace is the projection of b onto it (§8.2, generalised). The error vector b − Ax must be orthogonal to every column of A, giving the **normal equations**:

$$ A^T A x = A^T b $$

Solve those (square, usually nonsingular) by Topic 3 methods. This is the mathematical core of regression, curve fitting, GPS position solving, and much of machine learning's linear layer.

Worked example. Fit y = mx (line through origin) to points (1, 2), (2, 3), (3, 7). Here A is the column (1, 2, 3), b = (2, 3, 7), x = m. A^T A = 1 + 4 + 9 = 14. A^T b = 2 + 6 + 21 = 29. So m = 29/14 ≈ 2.07. Predictions: 2.07, 4.14, 6.21. Residuals: −0.07, −1.14, 0.79. Check orthogonality of residual to A: 1×(−0.07) + 2×(−1.14) + 3×(0.79) ≈ −0.07 − 2.28 + 2.37 ≈ 0.02 ≈ 0 (rounding). Correct — the normal equations did their job. No other m gives smaller squared error; try m = 2: residuals 0, −1, 1, squared sum 2. Ours: 0.005 + 1.30 + 0.62 ≈ 1.93 < 2. Better, barely, as expected near an optimum.

> **Misconception:** "Least squares finds the true parameters." It finds the parameters minimising squared error for this data and this model. If the model is wrong (spring is nonlinear) or errors are outliers, the answer is precisely computed and physically misleading. The method is exact; the modelling judgement is yours.

## Exercises

1. Compute (2, −1, 3)·(4, 0, −1) and the angle's cosine sign: acute, right, or obtuse?
2. Find the angle between (1, 1) and (1, 0) using the dot product. Check against geometry.
3. Project u = (4, 2) onto v = (1, 1). Give projection, remainder, and verify orthogonality and Pythagoras.
4. For which k are (k, 2) and (3, −1) orthogonal?
5. Q = [0 −1; 1 0] (rotation 90°). Verify Q^T Q = I and state Q⁻¹. Interpret Q⁻¹ geometrically.
6. A = [3 1; 1 3] is symmetric. Find eigenvalues and eigenvector directions; verify orthogonality of the directions.
7. Using Exercise 6, write A = PDP^T form qualitatively: give P (unit columns) and D. What is the dominant growth factor of A^n, and along which direction?
8. Fit y = mx to points (1, 1), (2, 2), (3, 4) by least squares. Compute residuals and check they are orthogonal to A = (1, 2, 3).

## Solutions

1. 8 + 0 − 3 = 5. Positive, so acute angle.
2. Dot = 1. Magnitudes √2 and 1. cos θ = 1/√2 ≈ 0.707, θ = 45°. Geometry: (1, 1) is the diagonal, halfway between axes. Correct.
3. u·v = 6, v·v = 2, projection = 3×(1, 1) = (3, 3). Remainder (1, −1). Orthogonality: (1)(1) + (−1)(1) = 0. Pythagoras: |u|² = 20; |proj|² = 18, |remainder|² = 2; 18 + 2 = 20. Correct.
4. Dot = 3k − 2 = 0, so k = 2/3.
5. Q^T = [0 1; −1 0]. Q^T Q = [0 1; −1 0][0 −1; 1 0] = [1 0; 0 1] = I. So Q⁻¹ = Q^T = [0 1; −1 0], rotation by −90° (clockwise), undoing the counterclockwise rotation. Correct.
6. Characteristic λ² − 6λ + 8 = 0, λ = 4 or 2. λ = 4: −x + y = 0, direction (1, 1). λ = 2: x + y = 0, direction (1, −1). Dot: 1 − 1 = 0, orthogonal. Symmetric matrix, as promised.
7. P = (1/√2)[1 1; 1 −1], D = [4 0; 0 2]. Dominant factor 4^n along (1, 1) direction; the (1, −1) component grows only as 2^n and becomes relatively negligible.
8. A^T A = 14, A^T b = 1 + 4 + 12 = 17, m = 17/14 ≈ 1.214. Predictions: 1.214, 2.429, 3.643. Residuals: −0.214, −0.429, 0.357. Orthogonality check: 1×(−0.214) + 2×(−0.429) + 3×(0.357) = −0.214 − 0.858 + 1.071 ≈ 0. Correct.

## Essay prompts

1. Why does the least squares error have to be orthogonal to the column space at the optimum? Explain with the projection picture, not calculus.
2. What would break if you fitted noisy data by demanding an exact solution through two chosen points and ignoring the rest?
3. Explain to a shopkeeper what projection means, using pushing a cart at an angle, and why the sideways part is wasted.

## Summary

The dot product u·v = |u||v|cos θ measures alignment; zero means orthogonal. Projection splits a vector into parallel and perpendicular parts. Orthonormal bases give Q⁻¹ = Q^T. Symmetric matrices have real eigenvalues and orthogonal eigenvectors, and diagonalisation A = PDP⁻¹ reduces powers to scaling. Least squares projects b onto the column space, solving A^T Ax = A^T b.

**What you can now do:** compute angles and projections, diagonalise symmetric 2×2 matrices, and fit a line to data by least squares with residual checks.

**Used later in:** mechanics (work, components), data fitting, signal processing, and quantum mechanics (graph node math-linear-algebra, feeding physics nodes onward).
