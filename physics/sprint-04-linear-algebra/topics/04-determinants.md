# 4. Determinants

Stretch a rubber sheet printed with a 1 m × 1 m square. A transformation sends the square's edges (1, 0) and (0, 1) to new vectors (2, 1) and (1, 3). The square becomes a parallelogram. Its area is no longer 1. How much did the area change? That single number — the area scaling factor, with a sign for flipping — is the **determinant** of the matrix [2 1; 1 3] whose columns are those edge vectors. For this matrix the determinant is 2×3 − 1×1 = 5. Areas multiply by 5. If the determinant were 0, the sheet would collapse onto a line: area zero, information destroyed, no way back. That collapse test is the determinant's main job in this sprint.

## 4.1 The 2×2 formula and its meaning

For A = [a b; c d], det A = ad − bc. Columns are (a, c) and (b, d), the images of î and ĵ. The parallelogram they span has area |ad − bc|. The sign records orientation: positive if (b, d) is counterclockwise from (a, c) in the standard sense, negative if the transformation flips the plane like a mirror. A reflection [1 0; 0 −1] has determinant −1: area preserved, orientation reversed. A rotation matrix [cos θ −sin θ; sin θ cos θ] has determinant cos²θ + sin²θ = 1: area and orientation preserved, as rotation should.

Worked example. A = [3 1; 1 2]. det = 6 − 1 = 5. The unit square maps to a parallelogram of area 5. A 2 m² garden plot under this distortion becomes 10 m². Check by a second route later: eigenvalues of A (Topic 7) will multiply to 5 as well.

> **Misconception:** "Determinant zero means the matrix is zero, or nearly." A = [1 2; 2 4] has large entries and determinant 4 − 4 = 0. Its columns (1, 2) and (2, 4) point the same way; the parallelogram is flat. Zero determinant means columns are dependent (Topic 1), not that entries are small. Conversely [0.001 0; 0 0.001] has tiny determinant 10⁻⁶ but is perfectly invertible — it just scales down.

## 4.2 The 3×3 formula

For 3×3, the determinant is the signed volume of the parallelepiped (a slanted box) spanned by the three columns. Compute by **cofactor expansion** along the first row. For A with rows [a b c; d e f; g h i]:

$$ det A = a(ei − fh) − b(di − fg) + c(dh − eg) $$

Each bracket is a 2×2 determinant of what remains after deleting that entry's row and column, with signs +, −, + alternating. The same expansion works along any row or column, with a checkerboard of signs. Choose the row or column with the most zeros; arithmetic you avoid is arithmetic you cannot botch.

Worked example. A = [2 0 1; 1 3 2; 0 1 1]. Expand along row 1: 2×(3×1 − 2×1) − 0×(...) + 1×(1×1 − 3×0) = 2×(1) + 1×(1) = 3. Volume scales by 3. Check with expansion along column 1 instead: 2×(3×1 − 2×1) − 1×(0×1 − 1×1) + 0 = 2 + 1 = 3. Same, as it must be.

## 4.3 Properties that do the work

You rarely expand large determinants directly. Properties carry the load:

- **Product rule:** det(AB) = det A × det B. Scaling areas by 5 then by 3 scales by 15. Composition multiplies determinants — this is why the definition is right.
- **Transpose:** det(A^T) = det A.
- **Row swap** flips the sign. **Scaling a row** by k scales the determinant by k. **Adding a multiple of one row to another** leaves it unchanged — exactly the elimination move of Topic 3. So elimination to triangular form, tracking swaps and scalings, computes determinants of any size: a triangular matrix's determinant is the product of its diagonal.
- **Dependent rows or columns** give determinant 0. In particular, a zero row, or two equal rows, gives 0.
- **Inverse:** det(A⁻¹) = 1/det A, when the inverse exists (Topic 5).

Worked example via elimination. A = [1 2 3; 2 5 6; 1 0 1]. Row 2 − 2×row 1: [0 1 0]. Row 3 − row 1: [0 −2 −2]. Row 3 + 2×row 2: [0 0 −2]. Triangular with diagonal 1, 1, −2, no swaps, no row scaling. det A = 1×1×(−2) = −2. The negative sign says orientation flips; volumes scale by 2.

> **Misconception:** "det(A + B) = det A + det B." False. A = B = I: det(A + B) = det[2 0; 0 2] = 4, but det A + det B = 2. Determinants multiply over products, not sums. Scaling a whole n×n matrix by k multiplies the determinant by kⁿ, because each of the n rows scales — the example above is k = 2, n = 2, factor 4.

## 4.4 What zero determinant tells you

For a square matrix, these are all the same fact: det A = 0; columns dependent; rank less than size; Ax = b fails to have a unique solution for some (in fact most) b; A has no inverse; the transformation collapses volume to zero. Such A is **singular**. Nonzero determinant means **nonsingular**: unique solution for every b, inverse exists, no collapse.

This gives a fast diagnostic before solving. A structure whose stiffness matrix is singular has a mechanism — a way to move without resistance. A sensor arrangement with singular matrix cannot distinguish some states. The determinant is one number summarising "does this system determine its unknowns?"

**Cramer's rule** solves Ax = b using determinants: each unknown is a ratio of determinants, x_i = det(A_i)/det A, where A_i is A with column i replaced by b. For 2×2 by hand it is quick. For large systems it is computationally terrible and numerically fragile; elimination wins. Know it exists, use it for 2×2 checks, do not build on it.

Worked example. Solve 3x + y = 7, x + 2y = 4 by Cramer. det A = 3×2 − 1×1 = 5. x = det[7 1; 4 2]/5 = (14 − 4)/5 = 2. y = det[3 7; 1 4]/5 = (12 − 7)/5 = 1. Check: 6 + 1 = 7 and 2 + 2 = 4. Correct.

## Exercises

1. Compute det[4 3; 2 5] and det[4 6; 2 3]. Interpret the second geometrically.
2. A transformation has matrix [0 −1; 1 0]. Compute its determinant and identify the transformation (what does it do to (1, 0) and (0, 1)?).
3. Compute det[1 2 0; 3 1 2; 0 1 1] by cofactor expansion. Choose a good row or column.
4. Compute det[2 1 3; 0 4 1; 0 0 −1] without expansion, and say why your method is valid.
5. A is 3×3 with det A = 6. Find det(2A), det(A^T), and det(A⁻¹) if it exists. Also det(BA) if det B = −2.
6. For which values of k is [k 2; 3 6] singular? Interpret: when are the columns parallel?
7. Solve 2x + 3y = 8, x − y = 1 by Cramer's rule, then check by substitution.
8. A unit cube is transformed by a matrix with determinant −3. What happens to volume and orientation? If the matrix is applied twice, what is the total volume factor?

## Solutions

1. det = 20 − 6 = 14. Second: 12 − 12 = 0. Columns (4, 2) and (6, 3) are parallel (second = 1.5 × first); the parallelogram collapses to a line, area zero.
2. det = 0×0 − (−1)×1 = 1. It sends (1, 0) to (0, 1) and (0, 1) to (−1, 0): rotation by 90° counterclockwise. Area and orientation preserved, determinant 1. Consistent.
3. Expand along row 1: 1×(1×1 − 2×1) − 2×(3×1 − 2×0) + 0 = (1 − 2) − 2×3 = −1 − 6 = −7.
4. The matrix is upper triangular, so determinant is the diagonal product: 2 × 4 × (−1) = −8. Valid because cofactor expansion repeatedly picks the single nonzero entry, or elimination needs no moves.
5. det(2A) = 2³ × 6 = 48 (three rows scale). det(A^T) = 6. det(A⁻¹) = 1/6. det(BA) = det B × det A = −12.
6. det = 6k − 6 = 0 when k = 1. Then columns (1, 3) and (2, 6) are parallel; for other k they span a genuine parallelogram.
7. det A = 2×(−1) − 3×1 = −5. x = det[8 3; 1 −1]/(−5) = (−8 − 3)/(−5) = 11/5 = 2.2. y = det[2 8; 1 1]/(−5) = (2 − 8)/(−5) = 6/5 = 1.2. Check: 2(2.2) + 3(1.2) = 4.4 + 3.6 = 8; 2.2 − 1.2 = 1. Correct.
8. Volume multiplies by |−3| = 3; orientation flips (mirror-like). Applied twice: determinant (−3)² = 9, volume factor 9, orientation restored (two flips cancel).

## Essay prompts

1. Why does det(AB) = det A × det B follow from the area-scaling meaning, and why is there no similar rule for det(A + B)?
2. What would break in a measuring device if its calibration matrix had determinant zero? Describe what the device could and could not distinguish.
3. Explain to a shopkeeper what determinant zero means, using a table that converts two ingredients into two products.

## Summary

The determinant is the signed area (2D) or volume (3D) scaling factor of a matrix. 2×2: ad − bc. 3×3: cofactor expansion, or elimination to triangular form and multiply the diagonal. Determinants multiply over products, flip sign on row swaps, and vanish exactly when columns are dependent — the singular case, where Ax = b has no unique solution.

**What you can now do:** compute 2×2 and 3×3 determinants two ways, use the properties, and diagnose singularity before solving.

**Used later in:** inverses (Topic 5), eigenvalues as roots of det(A − λI) = 0 (Topic 7), and change of variables in calculus (graph node math-linear-algebra).
