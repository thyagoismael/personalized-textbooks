# 7. Eigenvalues and eigenvectors

Push a washing machine during its spin cycle. At most speeds it shakes a little. At one speed it tries to walk across the floor. That speed is a **resonant frequency**: the machine's structure has a natural pattern of vibration, and pushing in rhythm with that pattern makes the motion grow. Bridges, buildings, guitar strings, and electrical circuits all have such natural patterns. Mathematically, a vibration pattern is a direction that a transformation does not rotate — it only stretches or shrinks it. Those special directions are eigenvectors, and the stretch factors are eigenvalues. This is arguably the most important idea in applied linear algebra.

## 7.1 The defining equation

A nonzero vector v is an **eigenvector** of a square matrix A if Av = λv for some scalar λ, the **eigenvalue**. The transformation sends v to a multiple of itself: same line, possibly flipped (λ negative), possibly crushed to zero (λ = 0, meaning v is in the kernel), possibly stretched (λ = 3) or shrunk (λ = 0.5). Eigen is German for "own": the transformation's own directions.

Worked example. A = [2 1; 1 2]. Try v = (1, 1): Av = (3, 3) = 3v. Eigenvector, λ = 3. Try v = (1, −1): Av = (1, −1) = 1v. Eigenvector, λ = 1. Try v = (1, 0): Av = (2, 1), not a multiple of (1, 0). Not an eigenvector. So A stretches the diagonal direction by 3 and leaves the anti-diagonal direction unchanged. Every other vector is a mix of these two and gets pulled toward the diagonal. Check the determinant: det A = 4 − 1 = 3, and 3 × 1 = 3. Eigenvalues multiply to the determinant. Trace: 2 + 2 = 4, and 3 + 1 = 4. Eigenvalues sum to the trace. Both are general facts for 2×2 (and beyond), and both are free checks on your arithmetic.

> **Misconception:** "The zero vector is an eigenvector with every eigenvalue." Excluded by definition, precisely because  A0 = λ0 holds for all λ and says nothing. Eigenvectors are nonzero; the zero vector belongs to every eigenspace as a member, but is never called an eigenvector.

## 7.2 Finding eigenvalues: the characteristic equation

Av = λv rearranges to (A − λI)v = 0. A nonzero v exists iff A − λI is singular (Topic 3, homogeneous systems) iff det(A − λI) = 0. That equation in λ is the **characteristic equation**; det(A − λI) is the **characteristic polynomial**. For 2×2 it is quadratic: λ² − (trace)λ + det = 0, which is why sum and product of roots match trace and determinant.

Worked example. A = [3 1; 0 2] (upper triangular). det(A − λI) = (3 − λ)(2 − λ) − 0 = 0, so λ = 3 or λ = 2: the diagonal entries. Triangular matrices wear their eigenvalues on the diagonal. Eigenvectors: for λ = 3, (A − 3I)v = [0 1; 0 −1]v = 0 gives y = 0, so v = (1, 0) direction. For λ = 2, (A − 2I) = [1 1; 0 0], so x + y = 0, v = (1, −1) direction. Verify by substitution: A(1, −1) = (3 − 1, −2) = (2, −2) = 2(1, −1). Correct. Always verify eigenpairs by direct substitution; it is fast and catches sign errors.

The set of all eigenvectors for one λ, plus zero, is the **eigenspace**: a subspace, the kernel of A − λI. Any nonzero multiple of an eigenvector is an eigenvector with the same λ, so we report a direction, not a specific vector. Normalising to unit length is a convention, not a requirement.

## 7.3 Cases that teach

**Rotation** by 90°, R = [0 −1; 1 0]. Characteristic: λ² + 1 = 0, no real roots. Correct: rotation moves every real direction, so no real eigenvector exists. Complex eigenvalues λ = ±i exist and encode the rotation; complex numbers get their own treatment later in the graph. For now: no real eigenvalue is a legitimate answer, not a calculation failure.

**Projection** P = [1 0; 0 0]. Eigenvalues 1 (direction î, preserved) and 0 (direction ĵ, crushed). Determinant 0 = 1 × 0. Consistent.

**Shear** S = [1 1; 0 1]. Characteristic (1 − λ)² = 0, λ = 1 twice. Eigenspace: (S − I)v = [0 1; 0 0]v = 0 gives y = 0: only the î direction. One eigenvalue, one direction, but the matrix is 2×2. Such matrices are **defective**: not enough eigenvectors to form a basis. Topic 8's diagonalisation will fail for shear, and that failure is real geometry — shear genuinely has only one unrotated direction.

> **Misconception:** "Eigenvalues are always positive, since they are stretch factors." λ = −2 means stretch by 2 and flip direction, as in reflection-scaling [−2 0; 0 1]. Negative eigenvalues are normal; in dynamics they mean oscillation (flip each step), and |λ| > 1 means growth, |λ| < 1 decay. Sign and size both carry meaning.

## 7.4 Why engineers care: powers and stability

If v is an eigenvector, A^n v = λ^n v: repeated application is trivial along eigen-directions. Write a general starting vector as a combination of eigenvectors, and A^n of it is the same combination with each coefficient multiplied by λ^n. Long-term behaviour is dominated by the largest |λ|. This one idea runs: stability of structures and control systems (eigenvalues inside the unit circle, or with negative real part, means disturbances die out); vibration modes (each eigenvector a mode shape, each eigenvalue giving a natural frequency); population and epidemic models (growth factor per generation); and ranking algorithms, where the dominant eigenvector is the answer. When a simulation "blows up," an eigenvalue with |λ| > 1 is usually the culprit.

Worked example. A = [2 1; 1 2] from §7.1, start x₀ = (2, 0) = (1, 1) + (1, −1). After n steps: x_n = 3^n(1, 1) + 1^n(1, −1). At n = 2: 9(1, 1) + (1, −1) = (10, 8). Direct check: A(2, 0) = (4, 2); A(4, 2) = (10, 8). Matches. As n grows, x_n aligns with (1, 1), the dominant eigenvector. Growth rate 3 per step, eventually exact.

## Exercises

1. Verify that v = (1, 2) is an eigenvector of A = [3 0; 2 1] or show it is not. If it is, give λ.
2. Find eigenvalues and eigenvector directions of A = [4 1; 2 3]. Check trace and determinant against your eigenvalues, and verify one eigenpair by substitution.
3. Find eigenvalues of [5 2; 0 −1] without expanding fully, and an eigenvector for each.
4. A = [0 2; 2 0]. Find eigenvalues and directions. Interpret geometrically (what transformation is this, scaled?).
5. Show that λ = 0 is an eigenvalue of A iff A is singular. One or two sentences, using the kernel.
6. A system evolves x_{n+1} = Ax_n with A = [0.5 0; 0 2]. Starting from (8, 1), find x_3. Which component dominates long-term, and what does that say about stability?
7. Find the characteristic polynomial of [1 2; 3 4], its eigenvalues (exact form with √), and check sum and product.
8. Shear-like matrix [2 1; 0 2]: find eigenvalues and eigenspace dimension. Is it defective?

## Solutions

1. Av = (3, 2 + 2) = (3, 4). Is (3, 4) a multiple of (1, 2)? 3×(1, 2) = (3, 6) ≠ (3, 4). Not an eigenvector.
2. Characteristic: λ² − 7λ + (12 − 2) = λ² − 7λ + 10 = (λ − 5)(λ − 2). λ = 5, 2. Sum 7 = trace. Product 10 = det. λ = 5: (A − 5I) = [−1 1; 2 −2], so y = x, direction (1, 1). Verify: A(1, 1) = (5, 5) = 5(1, 1). Correct. λ = 2: (A − 2I) = [2 1; 2 1], so 2x + y = 0, direction (1, −2). Verify: A(1, −2) = (2, −4) = 2(1, −2). Correct.
3. Triangular: λ = 5 and λ = −1 (diagonal). λ = 5: (A − 5I) = [0 2; 0 −6], so y = 0, direction (1, 0). λ = −1: (A + I) = [6 2; 0 0], so 6x + 2y = 0, direction (1, −3). Verify: A(1, −3) = (5 − 6, 3) = (−1, 3) = −1×(1, −3). Correct.
4. Characteristic λ² − 4 = 0, λ = 2, −2. λ = 2: −2x + 2y = 0, direction (1, 1). λ = −2: 2x + 2y = 0, direction (1, −1). Geometrically A is reflection across y = x, scaled by 2: diagonal direction stretched by 2, anti-diagonal flipped and stretched.
5. λ = 0 means Av = 0 for some nonzero v, i.e. kernel nontrivial, i.e. columns dependent, i.e. A singular. Each step is a Topic 3–4 equivalence.
6. x_n = (8×0.5^n, 2^n). x_3 = (1, 8). The second component (λ = 2) dominates and grows without bound: unstable in that direction, while the first decays. One bad eigenvalue ruins stability.
7. λ² − 5λ + (4 − 6) = λ² − 5λ − 2 = 0. λ = (5 ± √33)/2 ≈ (5 ± 5.74)/2, so λ ≈ 5.37 or λ ≈ −0.37. Sum 5 = trace (1 + 4). Product −2 = det. Checks pass. Irrational eigenvalues are normal.
8. Characteristic (2 − λ)² = 0, λ = 2 (double). (A − 2I) = [0 1; 0 0], so y = 0: eigenspace is the x-axis, dimension 1 < 2. Defective, like shear.

## Essay prompts

1. Why does det(A − λI) = 0 have to hold for an eigenvector to exist? Trace the logic through homogeneous systems.
2. What would break in a vibration analysis if you ignored eigenvalues and only simulated push-by-push? What question could you not answer?
3. Explain to a shopkeeper what an eigenvector is, using a machine that stretches a rubber sheet, and what λ = 0.5 would mean.

## Summary

An eigenvector is a direction a matrix only stretches: Av = λv, v nonzero. Eigenvalues solve det(A − λI) = 0; eigenvectors are kernels of A − λI. Trace is the sum, determinant the product, of eigenvalues. Rotation has no real eigenvalues; shear is defective. Powers act as λ^n along eigen-directions, so the largest |λ| governs growth, decay, and stability.

**What you can now do:** find and verify eigenpairs for 2×2 matrices, use trace/determinant checks, and predict long-term behaviour of repeated application.

**Used later in:** diagonalisation and least squares (Topic 8), vibration, stability, and quantum mechanics (graph node math-linear-algebra).
