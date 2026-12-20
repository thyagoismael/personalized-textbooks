# 5. Solving Linear Systems Numerically

A truss has joints connected by bars; force balance at each joint gives one linear equation per unknown bar force. A circuit gives one equation per node voltage. A discretised heat problem gives one equation per grid point — easily a million equations. Solving Ax = b, where A is a matrix, x the unknown vector and b the known right-hand side, is arguably the single most common computation in engineering. You met Gaussian elimination in linear algebra as exact algebra. Here the questions are numerical: what does it cost, what goes wrong in floating point, why does row swapping matter, and how do you know whether to trust the answer? The answers — pivoting, conditioning, residuals — are the difference between a solver and a liability.

## Gaussian elimination as an algorithm

Elimination reduces A to upper-triangular form by row operations: for each pivot column k, subtract a multiple of row k from each row below to zero out that column. Then back substitution solves the triangular system from the last equation up. The cost is about n³/3 multiply-add operations for an n×n system, plus n² for back substitution. For n = 100 that is about 333,000 operations, trivial. For n = 1000, about 3.3×10⁸, still fast. For n = 100,000, about 3.3×10¹⁴, which is not feasible densely — which is why large sparse systems (most entries zero, as in grid problems) use iterative methods instead. Knowing the n³ scaling tells you when dense elimination is the wrong tool before you waste an afternoon.

Never compute A⁻¹ to solve Ax = b. Forming the inverse costs more, is less accurate, and throws away structure. Factor once (the elimination, stored as an LU factorisation: A = LU with L unit lower-triangular, U upper-triangular), then each new right-hand side costs only n². If you have many load cases for the same truss, factorisation reuse is the whole game.

## Pivoting: why row swaps are not optional

> **Misconception:** "Pivoting is a bookkeeping detail; elimination works in the given row order." Wrong. A tiny pivot forces huge multipliers, and huge multipliers amplify rounding errors catastrophically. Partial pivoting — at each step, swap the largest-magnitude available entry in the column into the pivot position — is what makes Gaussian elimination a stable algorithm in practice. Every serious solver does it; omitting it is a bug.

Concrete example. Solve 0.0001x + y = 1 and x + y = 2. Exact solution: subtract, 0.9999x = 1, x ≈ 1.000100, y ≈ 0.999900. Eliminate without swapping: multiplier = 1/0.0001 = 10000. Row 2 minus 10000×row 1 gives (1 − 10000)y = 2 − 10000, i.e. −9999y = −9998, y ≈ 0.999900. In exact arithmetic, fine. In floating point with, say, 8-digit arithmetic, the entries −9999 and −9998 are stored with absolute error around 10⁻⁴ relative to their size, and recovering x from 0.0001x = 1 − y then divides a tiny difference of nearly equal numbers by 0.0001: cancellation, Topic 1's villain, destroying the result. Swap rows first: pivot 1, multiplier 0.0001, row operations stay small, and both x and y come out accurate. Same equations, same elimination, opposite reliability. Partial pivoting keeps all multipliers at most 1 in magnitude, which bounds error growth.

## Conditioning of a matrix

Topic 1's condition number generalises: for Ax = b, κ(A) = ||A||·||A⁻¹|| (in a chosen norm) bounds how much relative errors in A or b amplify into relative error in x. κ near 1 is ideal; κ = 10⁶ means you may lose six of your sixteen digits; κ near 10¹⁶ means the computed solution may have no correct digits at all, however good the algorithm.

Example. A = [[1, 1], [1, 1.0001]], b = [2, 2.0001] gives x = [1, 1]. Change b slightly to [2, 2.0002] — a relative change of about 5×10⁻⁵ — and the solution jumps to x = [0, 2]. The condition number is about 40000, and it shows: the two equations are nearly the same line, so their intersection is exquisitely sensitive to tiny shifts. Geometrically, nearly parallel lines. In a truss, this is a mechanism that is almost unstable; in data fitting, nearly dependent variables. No algorithm fixes ill-conditioning. The fixes are better data, a better formulation, or accepting and reporting the uncertainty. Hilbert matrices, Hᵢⱼ = 1/(i+j−1), are the standard horror example: κ grows from about 19 at n = 2 to about 1.5×10⁷ at n = 6 and past 10¹⁶ soon after, which is why high-degree polynomial fitting in the monomial basis collapses numerically.

## Residual versus error

Given a computed solution x̂, the **residual** is r = b − Ax̂: how well x̂ satisfies the equations. The **error** is x − x̂: how far it is from the true solution. They are related by r = A(x − x̂), so a small residual implies a small error only if A is well-conditioned. For the near-parallel example, x̂ = [0, 2] against b = [2, 2.0001] has residual [0, 0.0001] — tiny — while the error is [1, −1], enormous. Checking the residual is necessary and cheap; treating it as proof of accuracy in an ill-conditioned system is a classic self-deception. Report both the residual and an estimate of κ when the answer matters. Libraries such as NumPy's `numpy.linalg.solve` do pivoting for you, and `numpy.linalg.cond` estimates κ; use them rather than hand-rolling elimination, and spend your effort on formulation and checking.

## Worked example: elimination with a check

Solve 2x + y − z = 8; −3x − y + 2z = −11; −2x + y + 2z = −3. Pivot column 1: largest magnitude is −3, swap rows 1 and 2. Eliminate below, then column 2 with partial pivoting, reaching triangular form; back substitution gives z = −1, y = 3, x = 2. Verify by substitution into the original equations, not the triangular ones: 2(2) + 3 − (−1) = 8. −3(2) − 3 + 2(−1) = −11. −2(2) + 3 + 2(−1) = −3. All three hold, residual zero. That substitution check, into the original system, is the habit to keep: it catches row-swap bookkeeping errors, which are the most common implementation bug.

A second, smaller check on conditioning intuition: A = [[2, 1], [1, 3]] has κ ≈ 2.62, well-conditioned. Perturbing b by 1% moves x by at most about 2.6%. Contrast the 40000 above. When you formulate a system, asking "are any equations nearly duplicates of others?" is asking about κ in plain language.

## Scaling and formulation

Units and scaling matter. If one equation is in newtons and another in kilonewtons, rows differ by 1000 in size and pivoting decisions get distorted; rescale rows and variables so entries are of comparable magnitude (equilibration). Similarly, choosing variables that are naturally O(1) — displacements in millimetres rather than metres, if those are the natural size — improves both conditioning and the meaning of tolerances. Formulation is not cosmetic. It is numerics.

## Exercises

1. Solve by elimination: 2x + y = 5, x + 3y = 5. Check by substitution.
2. Estimate operations for dense elimination at n = 2000 and n = 20000 using n³/3. At 10¹⁰ operations per second, how long is each? What conclusion follows for grid problems?
3. System: 10⁻⁶x + y = 1, x + y = 2. Give the exact solution approximately, state the multiplier with and without row swap, and say which you would trust in floating point and why.
4. A = [[1, 1], [1, 1.0001]], b = [2, 2.0001], solution [1, 1]. Perturb b to [2.0001, 2.0001] and solve. What relative change in b caused what change in x? Relate to κ ≈ 40000.
5. Computed x̂ = [1.01, 0.99] for A = [[2, 1], [1, 3]], b = [3, 4] (exact x = [1, 1]). Compute the residual and the error. Is the residual a fair picture here? Why?
6. Why is computing A⁻¹ explicitly to solve Ax = b discouraged? Give two reasons, one about cost and one about accuracy or structure.
7. A truss model returns bar forces with residual 10⁻¹² but κ estimated at 10¹³. How many digits of the forces do you trust, roughly? What do you do next?
8. Rows of a system have entries of size 10⁶ (one equation in pascals) and 10⁻³ (another in kilonewtons per millimetre, say). What numerical problem can this cause for pivoting, and what is the fix?

## Solutions

1. From the first, y = 5 − 2x; substitute: x + 15 − 6x = 5, x = 2, y = 1. Check: 4 + 1 = 5; 2 + 3 = 5.
2. n = 2000: (8×10⁹)/3 ≈ 2.7×10⁹ operations, about 0.27 s. n = 20000: 2.7×10¹², about 270 s, and memory for the dense matrix is 4×10⁸ doubles, 3.2 GB. Dense elimination stops scaling; sparse iterative methods are required for large grids.
3. Exact: x = 1/(1 − 10⁻⁶) ≈ 1.000001, y ≈ 0.999999. Without swap, multiplier 10⁶, huge intermediate entries and cancellation recovering x. With swap, multiplier 10⁻⁶. Trust the swapped version: multipliers bounded by 1 keep rounding errors from amplifying.
4. Solve: subtract equations, 0.0001y = 0, y = 0, x = 2.0001. A relative b change of about 5×10⁻⁵ moved x from [1, 1] to about [2, 0] — order-100% change. Amplification around 20000, consistent with κ ≈ 40000 as an upper bound.
5. Ax̂ = [2.02 + 0.99, 1.01 + 2.97] = [3.01, 3.98]; residual r = b − Ax̂ = [−0.01, 0.02]. Error = [−0.01, 0.01]. Comparable sizes, fair picture, because κ ≈ 2.62 is small: residual and error are within a small factor.
6. Cost: forming the inverse is more operations than one factorisation plus solves, and each solve with the inverse is n² anyway, so nothing is saved. Accuracy/structure: the inverse is generally dense even when A is sparse, destroying sparsity, and multiplying by an explicit inverse typically introduces larger errors than triangular solves with pivoting.
7. κ = 10¹³ means up to thirteen digits may be lost; with sixteen available, perhaps three digits survive, and the tiny residual proves nothing about the error. Next: investigate near-dependence in the model (almost-mechanism, redundant constraint), rescale, improve data, or reformulate; report forces with honest uncertainty.
8. Partial pivoting compares magnitudes across rows; badly scaled rows make that comparison meaningless and can select a pivot that is relatively tiny within its own row, reintroducing large multipliers. Fix: equilibrate — scale each row (and if needed each variable) so entries are O(1) — and use consistent units.

## Essay prompts

1. Explain partial pivoting to a shopkeeper using the 0.0001x + y example: what goes wrong without the swap, in terms of big intermediate numbers and cancellation?
2. "The residual is tiny, so the solution is accurate." Refute with the near-parallel-lines example, then state the extra quantity that makes the claim checkable.
3. A colleague solves every system by computing the matrix inverse in a spreadsheet. Give the cost, accuracy and sparsity arguments against it, and describe the factorise-once workflow that replaces it.

## Summary

Gaussian elimination with partial pivoting solves Ax = b in about n³/3 operations; LU factorisation makes repeat right-hand sides cheap. Pivoting is essential for stability, keeping multipliers ≤ 1 and preventing cancellation blow-ups. The condition number κ(A) bounds error amplification from data to solution; ill-conditioned systems lose digits no algorithm can recover. A small residual certifies accuracy only when κ is modest. Scale equations and variables to O(1), never invert explicitly, and verify by substitution into the original system.

What you can now do: eliminate a small system by hand with pivoting, estimate cost at scale, recognise ill-conditioning geometrically, and judge a computed solution by residual plus condition number together.

Forward link: linear systems appear inside implicit ODE and PDE solvers; the stability-versus-conditioning distinction returns immediately in Euler's method (Topic 6).
