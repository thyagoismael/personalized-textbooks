# 3. Linear systems and Gaussian elimination

Three unknowns, three facts. A farmer mixes three feeds to hit targets for protein, energy, and cost. Or a circuit has three unknown currents and three laws relating them. In PHYS-001 you solved two equations in two unknowns by substitution and elimination. That method collapses under its own weight at five unknowns, and real systems have thousands. Gaussian elimination is elimination made systematic: a procedure so mechanical a computer can run it on a million equations, and so transparent that when no solution exists, it tells you why.

A **linear equation** in unknowns x, y, z has the form ax + by + cz = d: unknowns appear only to the first power, no products of unknowns, no roots or sines of unknowns. A **linear system** is a set of such equations to satisfy simultaneously. In matrix form it is Ax = b: A holds the coefficients, x the unknowns, b the right-hand sides. The **augmented matrix** [A | b] writes coefficients and right-hand sides together, dropping the variable names, because the procedure only manipulates numbers.

## 3.1 Row operations: moves that preserve solutions

Three operations on equations never change the solution set. Swap two equations. Multiply an equation by a nonzero number. Add a multiple of one equation to another. Each is reversible, which is why solutions are preserved: you can always undo the move. On the augmented matrix these are **row operations**. The whole algorithm is: apply row operations until the system is triangular, then solve from the bottom up.

> **Misconception:** "Multiplying an equation by zero is also fine, it is just scaling." It destroys information. 2x = 6 has one solution; 0 = 0 has every x as solution. The move is not reversible, so it is forbidden. The same logic forbids adding an equation to itself scaled by −1, which zeroes it out.

## 3.2 The algorithm, worked

Solve: x + y + z = 6; 2x − y + z = 3; x + 2y − z = 2.

Augmented matrix rows: [1 1 1 | 6], [2 −1 1 | 3], [1 2 −1 | 2]. The first entry of row 1, the **pivot**, is 1. Eliminate x below it. Row 2 minus 2×row 1: [0 −3 −1 | −9]. Row 3 minus row 1: [0 1 −2 | −4]. Now pivot on row 2's −3, or swap rows 2 and 3 to get a nicer pivot 1 — swapping is allowed and often wise. Rows become [1 1 1 | 6], [0 1 −2 | −4], [0 −3 −1 | −9]. Row 3 plus 3×row 2: [0 0 −7 | −21]. Triangular. **Back substitution**: −7z = −21 gives z = 3. Then y − 2z = −4 gives y = 2. Then x + y + z = 6 gives x = 1. Check in the original second equation: 2(1) − 2 + 3 = 3. Correct. Always check in an original equation, not a transformed one — transformed equations inherit your arithmetic errors.

Choosing pivots: if a pivot is zero, swap with a row below that has a nonzero entry in that column. If the whole column below is zero, that unknown has no pivot; it becomes a **free variable** (below). Computers also swap to put the largest available pivot first, to control rounding error. By hand, prefer pivots of 1 or −1 to keep fractions away.

## 3.3 The three outcomes

Elimination ends in one of three states, and geometry explains each. Each equation in 3 unknowns is a plane. Three planes can meet at one point (unique solution), share a line or a whole plane (infinitely many solutions), or fail to have any common point (no solution).

**No solution** appears as a row [0 0 0 | c] with c ≠ 0: the equation 0 = c, false. Example: x + y = 2 and x + y = 5. Subtract: 0 = 3. The lines are parallel and distinct. In column language (Topic 2), b is outside the span of A's columns. In shop language: two demands that cannot both be met, however you choose.

**Infinitely many solutions** appear when a row becomes [0 0 0 | 0] and some unknown has no pivot. Example: x + y + z = 6 and x − y = 0 (two equations, three unknowns). From the second, y = x. Substituting: 2x + z = 6. Choose x freely, say x = t; then y = t and z = 6 − 2t. The solution set is a line, described by one **parameter** t. This is not failure. It is a family of valid designs, and you pick the member that suits cost or convenience. Free variables are design freedom.

**Unique solution** is the triangular case above: a pivot in every column.

The number of pivots is the **rank** of A. Rank counts independent equations — equations carrying new information. If rank equals the number of unknowns and the system is consistent, the solution is unique. If rank is smaller, either no solution or infinitely many. A square matrix with full rank (rank = size) is called **nonsingular**; Topic 4 connects this to nonzero determinant, Topic 5 to having an inverse.

> **Misconception:** "More equations than unknowns means no solution; fewer means infinitely many." Both halves fail. Three equations x = 1, y = 2, x + y = 3 have the solution (1, 2): the third equation is redundant but consistent. And two equations x + y = 2, x + y = 5 in two unknowns have no solution. What matters is rank and consistency, not raw counts.

## 3.4 Homogeneous systems

If b = 0, the system Ax = 0 is **homogeneous**. It always has the trivial solution x = 0. The question is whether nonzero solutions exist. They exist exactly when there is a free variable, that is, when rank is less than the number of unknowns. Nonzero solutions of Ax = 0 form a subspace, the **null space** of A: all inputs A crushes to zero. Example: A = [1 1; 2 2]. Ax = 0 means x + y = 0, so solutions are (t, −t), a line. A measures only the sum x + y; differences along (1, −1) are invisible to it. Remember this when a sensor system cannot distinguish two states: the difference lies in the null space.

Worked example with meaning. A junction: currents I₁, I₂, I₃ (amperes) satisfy I₁ + I₂ = I₃ (charge conservation), 2I₁ + 3I₃ = 12, and I₂ − I₃ = −2. Rewrite: I₁ + I₂ − I₃ = 0; 2I₁ + 0I₂ + 3I₃ = 12; 0I₁ + I₂ − I₃ = −2. Eliminate: row 2 minus 2×row 1 gives [0 −2 5 | 12]. Swap rows 2 and 3: [1 1 −1 | 0], [0 1 −1 | −2], [0 −2 5 | 12]. Row 3 plus 2×row 2: [0 0 3 | 8], so I₃ = 8/3 ≈ 2.67 A. Then I₂ = I₃ − 2 = 2/3 ≈ 0.67 A, and I₁ = I₃ − I₂ = 2 A. Check charge: 2 + 0.67 = 2.67. Correct. Fractions are normal in real systems; a decimal-only expectation is a school artefact.

Cost: elimination on n equations takes roughly n³/3 operations. n = 1000 means about 3×10⁸, under a second for a computer, impossible by hand. The algorithm's value is that it scales and that it diagnoses: pivot structure tells you uniqueness, freedom, or contradiction.

## Exercises

1. Solve by elimination: 2x + y = 7; x − y = 2. Check by substitution.
2. Solve: x + y + z = 9; x − y + z = 5; x + y − z = 1.
3. Solve: 2x + 3y = 12; 4x + 6y = 24. Describe the solution set with a parameter.
4. Solve: x + 2y = 4; 2x + 4y = 10. State the outcome and the row that proves it.
5. Find all solutions of Ax = 0 for A = [1 2; 2 4]. Describe the null space geometrically.
6. A mix needs: x + y = 10 kg total, and cost 3x + 5y = 42 reais. Solve, with units in the check.
7. Solve: x + 2y + z = 8; 2x + y + z = 7; x + y + 2z = 9.
8. System: x + y = 3; y + z = 5; x + z = 4. Solve it. Then change the third right-hand side to 6 and solve again; what changed, and what stayed structurally the same?

## Solutions

1. Add equations: 3x = 9, x = 3. Then y = x − 2 = 1. Check: 2(3) + 1 = 7. Correct.
2. Subtract second from first: 2y = 4, y = 2. Subtract third from first: 2z = 8, z = 4. Then x = 9 − 2 − 4 = 3. Check second: 3 − 2 + 4 = 5. Correct.
3. Second equation is twice the first: rank 1, one free variable. Let y = t; then 2x = 12 − 3t, x = 6 − 1.5t. Solutions (6 − 1.5t, t) for any t: a line. Check t = 2: (3, 2); 2(3) + 3(2) = 12. Correct.
4. Row 2 minus 2×row 1: [0 0 | 2], i.e. 0 = 2. No solution. Parallel distinct lines.
5. Equation: x + 2y = 0. Solutions (−2t, t), a line through the origin in direction (−2, 1). A sees only x + 2y; motion along that line is invisible.
6. Multiply first by 3: 3x + 3y = 30. Subtract from cost equation: 2y = 12, y = 6 kg. x = 4 kg. Check cost: 3(4) + 5(6) = 12 + 30 = 42 reais, and mass 4 + 6 = 10 kg. Correct.
7. Row 2 − 2×row 1: [0 −3 −1 | −9]. Row 3 − row 1: [0 −1 1 | 1]. From these: multiply second by −3: [0 3 −3 | −3]; add to first: −4z = −12, z = 3. Then −y + z = 1 gives y = 2. Then x = 8 − 4 − 3 = 1. Check third: 1 + 2 + 6 = 9. Correct.
8. Add all three: 2(x + y + z) = 12, so x + y + z = 6. Subtract each equation: z = 3, x = 1, y = 2. With third right-hand side 6: sum gives x + y + z = 7, so z = 4, x = 2, y = 1. Same coefficient matrix, same method, different b, different unique solution. Structure (unique solution) is a property of A; the values depend on b.

## Essay prompts

1. Why do the three row operations preserve the solution set? Which property do they share that multiplying by zero lacks?
2. What would break in a design problem if you treated "infinitely many solutions" as an error instead of design freedom? Give a concrete case.
3. Explain to a shopkeeper, with prices and quantities, what it means for two demands to be inconsistent, and how elimination exposes it.

## Summary

A linear system Ax = b is solved by Gaussian elimination: row operations (swap, scale by nonzero, add multiples) to triangular form, then back substitution. Outcomes are unique solution, no solution (row 0 = c), or infinitely many (free variables, parametrised). Rank counts pivots and independent equations. Ax = 0 always has x = 0; its other solutions form the null space.

**What you can now do:** solve 3×3 systems systematically, recognise and describe all three outcomes, and parametrise solution families.

**Used later in:** inverses (Topic 5), least squares (Topic 8), and every simulation that solves for unknowns from constraints (graph node math-linear-algebra).
