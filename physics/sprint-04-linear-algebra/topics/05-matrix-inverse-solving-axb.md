# 5. Matrix inverse and solving Ax = b

A machine mixes two ingredients into two products: product amounts p₁ = 2x + y, p₂ = x + 3y, where x, y are ingredient amounts. A customer orders p = (13, 19). What ingredients? This is Ax = b with A = [2 1; 1 3], and you met this exact multiplication in Topic 2, where x = (4, 5) gave (13, 19). Solving is running the machine backwards. The **inverse** A⁻¹ is the matrix that undoes A: A⁻¹A = AA⁻¹ = I. Then x = A⁻¹b, one multiplication, for any order b. The inverse is division for matrices — with conditions, and with warnings about when not to use it.

## 5.1 When an inverse exists

A square matrix has an inverse exactly when it is nonsingular: determinant nonzero, full rank, columns independent (Topics 3–4). All these are one fact. If det A = 0, the machine collapses distinct inputs to the same output, or cannot reach some outputs; no undoing exists. Non-square matrices have no two-sided inverse, though Topic 8 meets a one-sided substitute for least squares.

> **Misconception:** "Every matrix has an inverse, like every nonzero number has a reciprocal." A = [1 2; 2 4] has none: it maps (2, 0) and (0, 1) both to (2, 4). An inverse would have to send (2, 4) back to two places at once. Collapse is irreversible. This is the same obstruction as determinant zero and dependent columns, seen from the undoing side.

## 5.2 The 2×2 inverse

For A = [a b; c d] with det = ad − bc ≠ 0:

$$ A⁻¹ = (1/(ad − bc)) × [d −b; −c a] $$

Swap the diagonal, negate the off-diagonal, divide by the determinant. Worked example. A = [2 1; 1 3], det = 5. A⁻¹ = (1/5)[3 −1; −1 2]. Solve Ax = (13, 19): x = (1/5)(3×13 − 1×19, −1×13 + 2×19) = (1/5)(39 − 19, −13 + 38) = (1/5)(20, 25) = (4, 5). Matches Topic 2. Check A⁻¹A: (1/5)[3 −1; −1 2][2 1; 1 3] = (1/5)[6 − 1, 3 − 3; −2 + 2, −1 + 6] = (1/5)[5 0; 0 5] = I. Correct.

Notice the determinant in the denominator. As det approaches 0, inverse entries explode: near-singular machines amplify small errors in b into large errors in x. A system can be technically solvable and practically useless. Engineers call this **ill-conditioning**, and it is why "determinant nonzero" is necessary but not sufficient for a trustworthy answer.

## 5.3 Computing inverses by Gauss–Jordan

For 3×3 and beyond, use elimination on the augmented matrix [A | I]: row operations that turn A into I simultaneously turn I into A⁻¹. Why? Each row operation is multiplication by a simple matrix; the total effect E satisfies EA = I, so E = A⁻¹, and applying E to I gives A⁻¹ itself. This extended elimination is **Gauss–Jordan elimination**.

Worked example. A = [1 2; 3 4] (small, to show the mechanics). Augmented: [1 2 | 1 0], [3 4 | 0 1]. Row 2 − 3×row 1: [0 −2 | −3 1]. Scale row 2 by −1/2: [0 1 | 3/2 −1/2]. Row 1 − 2×row 2: [1 0 | 1 − 3, 0 + 1] = [1 0 | −2 1]. So A⁻¹ = [−2 1; 3/2 −1/2]. Check with the formula: det = 4 − 6 = −2; (1/−2)[4 −2; −3 1] = [−2 1; 3/2 −1/2]. Same. If during the process a row of the A-side becomes all zeros, A is singular and no inverse exists — elimination tells you, as in Topic 3.

## 5.4 Solving Ax = b in practice

Three routes, one answer. Elimination on [A | b] (Topic 3): cheapest for a single b. Inverse then multiply: wasteful for one b, but if the same A meets many different b values — many orders, same machine — the inverse (or better, a stored factorisation) pays off. Cramer's rule (Topic 4): fine for 2×2, hopeless beyond.

Honest practice note: professional numerical software almost never forms A⁻¹ explicitly to solve Ax = b. It factorises A once (LU factorisation: A = LU, lower times upper triangular) and reuses the factors for each b, faster and more accurate than inverting. The inverse remains essential as a concept — sensitivity analysis reads its entries as "how much x_i moves per unit change in b_j" — and for theory. Knowing when not to compute something is part of competence.

Worked example, sensitivity. For A = [2 1; 1 3], A⁻¹ = (1/5)[3 −1; −1 2]. If the order p₁ increases by 5 units with p₂ fixed, x changes by 5 × first column of A⁻¹ = (3, −1): ingredient x up 3, ingredient y down 1. Check: A(3, −1) = (6 − 1, 3 − 3) = (5, 0). Correct. The inverse is a table of trade-offs.

> **Misconception:** "(AB)⁻¹ = A⁻¹B⁻¹, distributing like multiplication." The correct rule reverses order: (AB)⁻¹ = B⁻¹A⁻¹. Undo socks-then-shoes by removing shoes first. The same reversal appears in transposes: (AB)^T = B^T A^T. Order reversal under inversion is a pattern across mathematics; expect it.

Also (A⁻¹)⁻¹ = A, and det(A⁻¹) = 1/det A (Topic 4). For A above, det A⁻¹ = (1/25)(6 − 1) = 1/5. Consistent.

## 5.5 The complete picture for Ax = b

Assemble Topics 1–5. Ax is a combination of A's columns with coefficients x. A solution exists iff b is in the column span. The solution is unique iff columns are independent (null space only {0}). For square A: unique solution for every b iff det A ≠ 0 iff A⁻¹ exists. If det A = 0, then for each b either no solution or infinitely many — never exactly one. Elimination decides which, case by case. This is the central theorem of the sprint so far; everything after is refinement: transformations (Topic 6), special directions (Topic 7), geometry and approximation (Topic 8).

Worked check of the singular case. A = [1 2; 2 4], b = (3, 6): equations x + 2y = 3 and 2x + 4y = 6, the second twice the first. Infinitely many solutions: (3 − 2t, t). With b = (3, 7): second equation contradicts the first doubled (6 ≠ 7). No solution. Same A, both bad outcomes, exactly as the theorem says.

## Exercises

1. Compute the inverse of [4 1; 2 3] by the formula, and verify by multiplying A⁻¹A.
2. Solve [4 1; 2 3]x = (9, 8) using your inverse from Exercise 1. Check by substitution into the original.
3. Does [2 6; 1 3] have an inverse? Justify two ways.
4. Compute the inverse of [1 1 0; 0 1 1; 0 0 1] by Gauss–Jordan or by reasoning about what it does. Verify one entry of the product.
5. A = [3 0; 0 −2]. Find A⁻¹ and solve Ax = (9, 10).
6. If A⁻¹ = [2 −1; 1 1], find A. (Hint: invert the inverse.)
7. A machine A = [5 4; 4 3] (det = 15 − 16 = −1) versus B = [5 4; 4 3.2] (det = 16 − 16 = 0). Compute A⁻¹. What goes wrong with B, and what does near-singularity imply for error amplification?
8. Solve the system x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 (Topic 3) — but first state, using a determinant, whether a unique solution is guaranteed.

## Solutions

1. det = 12 − 2 = 10. A⁻¹ = (1/10)[3 −1; −2 4]. Verify: (1/10)[3 −1; −2 4][4 1; 2 3] = (1/10)[12 − 2, 3 − 3; −8 + 8, −2 + 12] = (1/10)[10 0; 0 10] = I. Correct.
2. x = (1/10)(3×9 − 8, −2×9 + 4×8) = (1/10)(19, 14) = (1.9, 1.4). Check: 4(1.9) + 1.4 = 7.6 + 1.4 = 9; 2(1.9) + 3(1.4) = 3.8 + 4.2 = 8. Correct.
3. No. det = 6 − 6 = 0. Also columns (2, 1) and (6, 3) are parallel: second = 3 × first, so collapse occurs.
4. A adds each component to the previous: A(x, y, z) = (x + y, y + z, z). Undo from the bottom: z stays, y = (y + z) − z, x = (x + y) − y. So A⁻¹ = [1 −1 1; 0 1 −1; 0 0 1]. Verify entry (1,2) of A⁻¹A: row 1 of A⁻¹ dot column 2 of A = 1×1 + (−1)×1 + 1×0 = 0, as identity requires.
5. A⁻¹ = [1/3 0; 0 −1/2]. x = (9/3, 10/(−2)) = (3, −5). Check: 3×3 = 9, −2×(−5) = 10. Correct.
6. det(A⁻¹) = 2×1 − (−1)×1 = 3. A = (1/3)[1 1; −1 2]. Check A × A⁻¹: (1/3)[1 1; −1 2][2 −1; 1 1] = (1/3)[3 0; 0 3] = I. Correct.
7. A⁻¹ = (1/−1)[3 −4; −4 5] = [−3 4; 4 −5]. B is singular (det 0): no inverse, columns parallel. A matrix near B, with tiny determinant, would have huge inverse entries, so small measurement errors in b become large errors in x — ill-conditioning.
8. det A for A = [1 1 1; 2 −1 1; 1 2 −1]: expand row 1: 1×((−1)(−1) − 1×2) − 1×(2×(−1) − 1×1) + 1×(2×2 − (−1)×1) = (1 − 2) − (−3) + 5 = 7 ≠ 0. Unique solution guaranteed. It is x = 1, y = 2, z = 3, as found in Topic 3. Check: 1 + 2 + 3 = 6; 2 − 2 + 3 = 3; 1 + 4 − 3 = 2. Correct.

## Essay prompts

1. Why does collapse (dependent columns) make an inverse impossible, in terms of what an inverse would have to do?
2. What would break if you solved every system by explicitly computing A⁻¹, in a simulation with 10,000 unknowns and rounding errors? Name two distinct problems.
3. Explain to a shopkeeper what an inverse matrix is, using a machine that turns ingredients into products, and when the reverse machine cannot exist.

## Summary

A⁻¹ undoes A and exists iff A is nonsingular (det ≠ 0, full rank). 2×2 formula: swap diagonal, negate off-diagonal, divide by determinant. Gauss–Jordan on [A | I] computes general inverses. (AB)⁻¹ = B⁻¹A⁻¹. For Ax = b, elimination is the practical solver; the inverse's entries are trade-off sensitivities, and near-singular matrices amplify errors.

**What you can now do:** invert 2×2 matrices, run Gauss–Jordan on small systems, solve Ax = b three ways, and state exactly when each outcome occurs.

**Used later in:** transformations and their undoing (Topic 6), diagonalisation (Topic 8), and sensitivity analysis in engineering (graph node math-linear-algebra).
