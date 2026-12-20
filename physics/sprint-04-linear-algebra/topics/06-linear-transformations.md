# 6. Linear transformations

A CNC router cuts a pattern. The design is drawn in coordinates (x, y), but the machine's bed is rotated 30° relative to the drawing, and its y-axis scale is in inches while the drawing is in centimetres. Every point of the design must be converted: rotate, then rescale. That conversion — same rule applied to every point, straight lines staying straight, the origin staying fixed — is a **linear transformation**. Matrices are not really tables. They are these transformations, written down. Topic 2 defined multiplication as composition; this topic shows what is being composed.

## 6.1 Definition and the column rule

A transformation T is **linear** if it respects the two vector operations: T(u + v) = T(u) + T(v) and T(cv) = cT(v) for any vectors u, v and scalar c. Consequences: T(0) = 0 (take c = 0), lines through the origin map to lines through the origin, and parallelograms map to parallelograms. A shift (translation) x → x + (5, 0) is not linear: it moves the origin. Graphics handles shifts with a trick (extra coordinate); pure linear algebra does not.

Key fact: a linear transformation of R^n is completely determined by where it sends the standard unit vectors, and those images are the **columns** of its matrix. Reason: x = x₁î + x₂ĵ, so by linearity T(x) = x₁T(î) + x₂T(ĵ), a combination of the two image vectors with coefficients x₁, x₂ — which is exactly matrix-times-vector with those columns (Topic 2). So to build the matrix of any linear transformation: apply it to î, ĵ (and k̂ in 3D), write results as columns. To read a matrix: its columns are the images of the basis vectors. This one rule replaces memorising formulas.

Worked example. Reflect across the x-axis: î = (1, 0) stays (1, 0); ĵ = (0, 1) goes to (0, −1). Matrix: [1 0; 0 −1]. Determinant −1: flip, area preserved (Topic 4). Consistent.

## 6.2 The standard zoo

**Scaling:** [2 0; 0 3] stretches x by 2, y by 3. Determinant 6, areas ×6. **Uniform scaling** kI scales everything by k; determinant k² in 2D, k³ in 3D.

**Rotation** by angle θ counterclockwise: î goes to (cos θ, sin θ), ĵ goes to (−sin θ, cos θ). Matrix R = [cos θ −sin θ; sin θ cos θ]. For θ = 90°: [0 −1; 1 0], which you computed in Topic 4. Determinant 1 always.

**Shear:** [1 1; 0 1] sends (x, y) to (x + y, y): horizontal layers slide, more at greater height, like a deck of cards pushed sideways. Determinant 1: area preserved, shape distorted. î stays; ĵ leans to (1, 1).

**Reflection** across the line y = x: swap coordinates, matrix [0 1; 1 0], determinant −1 (Topic 2, Exercise 6).

**Projection** onto the x-axis: [1 0; 0 0], sends (x, y) to (x, 0). Determinant 0: collapse onto a line, not invertible, y-information destroyed. Projections are the honest singular transformations.

Worked example. Rotate (3, 4) by 90° counterclockwise: [0 −1; 1 0](3, 4) = (−4, 3). Magnitude check: √(16 + 9) = 5, same as |(3, 4)|. Rotation preserves length. Direction check: (3, 4) points about 53° from x-axis; (−4, 3) points about 143°; difference 90°. Correct.

> **Misconception:** "Linear means the graph is a straight line, so T(x) = 2x + 3 is linear." In algebra of functions that is an affine function; in linear algebra, T(x) = 2x + 3 is not linear because T(0) = 3 ≠ 0 and T(u + v) ≠ T(u) + T(v). The word is overloaded between school algebra and this subject. Here, linear means respects addition and scaling. The constant term breaks both.

## 6.3 Composition, and why order matters

Applying S then T is the transformation T∘S, with matrix (matrix of T) × (matrix of S) — note the reversal: the first-applied sits on the right, closest to the vector, because we write T(S(x)). This is the same reversal as inverses (Topic 5). Rotate 90° then reflect across x-axis, versus reflect then rotate: compute both. R = [0 −1; 1 0], F = [1 0; 0 −1]. FR = [1 0; 0 −1][0 −1; 1 0] = [0 −1; −1 0]. RF = [0 −1; 1 0][1 0; 0 −1] = [0 1; 1 0]. Different matrices, different results: FR sends î to (0, −1); RF sends î to (0, 1). Non-commutativity (Topic 2) is geometry: order of motions matters.

Powers: T² means apply twice. Rotation by θ, squared, is rotation by 2θ. Projection squared is itself: projecting an already-projected vector changes nothing, P² = P. Shear [1 1; 0 1] to the power n is [1 n; 0 1]: slide accumulates linearly.

## 6.4 Kernel and image

The **image** (or range) of T is the set of all outputs: the span of the columns. The **kernel** (null space, Topic 3) is the set of inputs sent to zero. For projection onto the x-axis, image is the x-axis, kernel is the y-axis. Dimensions obey the **rank-nullity relation**: dimension of image + dimension of kernel = dimension of input space. Nothing is lost in the accounting: each input direction either survives into the image or is crushed in the kernel. Rank (Topic 3) is the dimension of the image.

Worked example. T with matrix [1 2; 2 4]. Columns (1, 2) and (2, 4) are parallel, so image is the line in direction (1, 2), dimension 1. Kernel: x + 2y = 0, the line direction (−2, 1), dimension 1. Sum 2 = input dimension. Correct. T is invertible iff kernel is only {0} iff image is everything — the singular/nonsingular divide again, now in transformation language.

> **Misconception:** "If T(u) = T(v) for u ≠ v, something is broken in the definition." Nothing is broken; that is exactly a nontrivial kernel: T(u − v) = 0 with u − v ≠ 0. Many useful transformations identify distinct inputs — a camera projects 3D to 2D, and depth is the kernel direction. The mathematics names the loss instead of hiding it.

## 6.5 Change of basis, preview

The same transformation has different matrices in different bases. If P has columns that are the new basis vectors written in old coordinates, then matrix in new basis = P⁻¹AP. This is a change of viewpoint, not of the transformation itself — like describing the CNC bed in its own coordinates. Topic 8 uses this with a basis of eigenvectors, where the matrix becomes diagonal and the transformation becomes transparent. Hold the formula; its payoff is coming.

## Exercises

1. Write the matrix of: (a) scaling x by 3, y by −1; (b) reflection across the y-axis; (c) projection onto the y-axis. Give each determinant.
2. Apply rotation by 180° to (2, −5). Write the matrix and check magnitude.
3. T(x, y) = (2x + y, x − y). Verify linearity by checking T(u + v) symbolically for u = (a, b), v = (c, d), or state the matrix and cite the column rule. Find T(3, 1).
4. Shear S = [1 2; 0 1]. Compute S(1, 1), S², and S¹⁰ applied to (0, 1). Interpret the last.
5. Compose: first scale x by 2 ([2 0; 0 1]), then rotate 90°. Compute the combined matrix, then the reverse order. Apply both to (1, 0).
6. Find image and kernel dimensions for A = [1 0 2; 0 1 1] (2×3). Is A invertible? Why or why not, precisely?
7. A transformation sends î to (2, 1) and ĵ to (−1, 3). Write its matrix, compute T(2, 2), and its determinant. What happens to areas?
8. Show that T(x, y) = (x + 1, y) is not linear by testing T(0) and one addition. What kind of transformation is it?

## Solutions

1. (a) [3 0; 0 −1], det −3. (b) [−1 0; 0 1], det −1. (c) [0 0; 0 1], det 0.
2. Rotation 180° matrix [−1 0; 0 −1]. Applied: (−2, 5). Magnitude √(4 + 25) = √29, same as |(2, −5)|. Correct.
3. Matrix [2 1; 1 −1] by reading coefficients; columns are T(î) = (2, 1) and T(ĵ) = (1, −1), consistent with the column rule, and any matrix transformation is linear. T(3, 1) = (7, 2).
4. S(1, 1) = (3, 1). S² = [1 4; 0 1]. S¹⁰ = [1 20; 0 1], so S¹⁰(0, 1) = (20, 1): each application slides the point 2 units right (height y = 1, slide 2y), ten applications slide 20. Linear accumulation, as shears do.
5. Scale then rotate: R × S where S = [2 0; 0 1], R = [0 −1; 1 0]. RS = [0 −1; 2 0]. Applied to (1, 0): (0, 2). Reverse: SR = [2 0; 0 1][0 −1; 1 0] = [0 −2; 1 0]. Applied to (1, 0): (0, 1). Different: scaling before rotation stretches what becomes the vertical; scaling after stretches the horizontal, which (1, 0) rotated away from.
6. Columns span R² (first two columns are î, ĵ), so image dimension 2, rank 2. Rank-nullity: kernel dimension = 3 − 2 = 1. Not invertible: not square, and kernel is nontrivial (for example (−2, −1, 1) maps to zero: check row 1: −2 + 2 = 0; row 2: −1 + 1 = 0).
7. Matrix [2 −1; 1 3]. T(2, 2) = (4 − 2, 2 + 6) = (2, 8). det = 6 + 1 = 7: areas multiply by 7, orientation preserved.
8. T(0, 0) = (1, 0) ≠ 0, so not linear. Also T((1,0) + (1,0)) = (3, 0) but T(1,0) + T(1,0) = (4, 0). It is a translation (affine transformation).

## Essay prompts

1. Why does knowing T(î) and T(ĵ) determine T everywhere? Which two properties do the work, step by step?
2. What would break in a camera or a CNC conversion if the transformation had a nontrivial kernel you did not know about?
3. Explain to a shopkeeper why rotating then scaling a sign design differs from scaling then rotating, with a concrete sign.

## Summary

A linear transformation respects addition and scaling, fixes the origin, and is recorded by a matrix whose columns are the images of the basis vectors. Scaling, rotation, shear, reflection, and projection are the standard examples; determinant reads off area change and flipping. Composition is matrix multiplication with order mattering. Image and kernel dimensions sum to the input dimension.

**What you can now do:** build matrices from geometric descriptions, compose transformations in the right order, and analyse image and kernel.

**Used later in:** eigenvectors as directions a transformation merely stretches (Topic 7), diagonalisation (Topic 8), graphics, robotics, and mechanics (graph node math-linear-algebra).
