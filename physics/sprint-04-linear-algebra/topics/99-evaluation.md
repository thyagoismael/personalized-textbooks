# Evaluation — PHYS-004 Linear Algebra

This evaluation covers all eight topics. It is the only part of the sprint fed back into the system. Your answers will be used to find gaps and adapt future sprints. A wrong answer is data, not a verdict. A blank answer is also data, but less useful: attempt everything, and write what you tried.

Rules. Work on paper, without looking back at the topics. A calculator is allowed for arithmetic. Show your steps, not only final answers: a correct answer with no visible method teaches the system nothing, and a wrong answer with visible method shows exactly where the reasoning broke. Where a question asks for a check — substitution, orthogonality, size, trace/determinant — write the check. An unchecked answer that happens to be right is worth less, as evidence, than a checked one.

Suggested time: 100 minutes for Part A, 45 minutes for Part B. If you run long, note where you stopped. Speed is information too. Partial mastery is normal; this sprint is a foundation, not a gate.

When you finish, scan the QR code above to copy the sprint UUID and send it to Muse with your answers (photos of your pages are fine). Submit the whole evaluation at once, not question by question.

## Part A — Calculation

1. (Vectors in 3D) A cable force is F = (100, 200, 200) N. (a) Find |F| and the unit vector in F's direction, with a magnitude check on the unit vector. (b) A second cable adds G = (−100, 100, 0) N. Find the resultant and its magnitude.

2. (Span and independence) Let u = (1, 1, 0), w = (0, 1, 1). (a) Find coefficients a, b with a·u + b·w = (2, 5, 3), or show it is impossible. (b) Is (1, 0, 1) in the span of u and w? Justify. (c) What is the dimension of the span of u and w, and why?

3. (Matrix arithmetic) A = [2 0; 1 3], B = [1 2; 0 1]. Compute AB and BA. Then compute A x for x = (3, −1) and write the result as a combination of A's columns.

4. (Gaussian elimination) Solve by elimination, showing row operations: x + y + z = 10; x − y + z = 4; x + y − z = 2. Check your solution in an original equation.

5. (Determinants) Compute det[2 1 0; 1 3 1; 0 1 2] by cofactor expansion, choosing a row or column and saying why. Then state what the value tells you about solving Ax = b with this A.

6. (Singular systems) A = [1 2; 2 4]. (a) Compute det A. (b) For b = (3, 6), describe all solutions of Ax = b. (c) For b = (3, 7), describe all solutions. (d) Explain in one or two sentences why exactly one solution is impossible for this A, for any b.

7. (Inverse) A = [3 2; 1 2]. Compute A⁻¹, verify it by multiplication, and use it to solve Ax = (8, 5). Check by substitution.

8. (Transformations) A design is first reflected across the x-axis, then rotated 90° counterclockwise. (a) Write both matrices. (b) Compute the combined matrix, in the correct order, and apply it to the point (2, 3). (c) State the determinant of the combined matrix and interpret it.

9. (Eigenvalues) A = [5 2; 2 2]. Find both eigenvalues and an eigenvector direction for each. Verify one eigenpair by substitution, and check trace and determinant against your eigenvalues.

10. (Powers and stability) Using Question 9: write x₀ = (3, −1) as a combination of the two eigenvector directions. Hence find x₂ = A²x₀ without computing A², and state the long-term growth factor per step and the direction x_n aligns with.

11. (Dot product and projection) u = (5, 5), v = (3, 4). Compute u·v, the projection of u onto v, and the remainder. Verify the remainder is orthogonal to v, and verify Pythagoras for the split.

12. (Least squares) Fit y = mx to the data points (1, 3), (2, 5), (3, 6) by least squares. Show the normal equations, give m, the predictions, and the residuals. Check that the residual vector is orthogonal to the column (1, 2, 3).

## Part B — Essay

Write in your own words. Short paragraphs. Formulas may support the explanation but cannot replace it. Aim for 120–200 words per answer.

1. Determinant zero, dependent columns, no inverse, and "Ax = b never has exactly one solution" are claimed to be the same fact. Explain the chain connecting at least three of these, in your own words, with one concrete 2×2 example.

2. A colleague says matrix multiplication should be entry-by-entry, like addition, and the row-times-column rule is an arbitrary convention. Refute this: what does matrix multiplication represent, and why does that force the rule?

3. Explain what an eigenvector is to someone who knows what a transformation is but has never heard the term. Include what λ = 0, λ = −2, and λ = 0.5 each mean, and one place where eigenvectors matter outside mathematics.

4. Measured data almost never fits a model exactly. Explain how least squares chooses parameters anyway, using the projection picture: what is being projected onto what, and why must the error be orthogonal to the column space?

## Part C — Self-report (answer honestly; this adapts the next sprint)

1. Which topic felt hardest? Which felt already known?
2. Where did you get stuck longest, and what unstuck you, if anything?
3. Did you use the solutions in the topics before attempting the exercises? Be exact; there is no penalty, only calibration.
4. How many sittings did the sprint take, roughly, and how long was each?
