# 8. Systems of equations and quadratics

Two unknowns need two facts. A shop sells bread and cake. Yesterday: 100 breads and 20 cakes, R$340. Today: 80 breads and 30 cakes, R$360. What does each cost? One day's data cannot answer; infinitely many price pairs fit one equation. Two days pin it down. That is a **system of equations**: several equations, several unknowns, one solution satisfying all of them at once. Equilibrium problems (Topic 7) already gave you systems: ΣF_x = 0 and ΣF_y = 0. This topic adds the solving methods, then quadratics — equations with x² — which govern projectiles, areas, and optimisation.

## 8.1 Linear systems: substitution and elimination

A **linear equation** in x and y has the form a x + b y = c. Its graph is a straight line. Two such equations graph as two lines, and the solution is where they cross: the one point satisfying both. Three outcomes are possible. Lines cross once: one solution. Lines are parallel: no solution, the facts contradict. Lines coincide: infinitely many solutions, the second fact added nothing.

**Substitution method.** Solve one equation for one variable, substitute into the other.

Worked example, the shop. Let b = bread price, c = cake price, in reais.
100b + 20c = 340
80b + 30c = 360
Simplify by dividing: 5b + c = 17 and 8b + 3c = 36. From the first, c = 17 − 5b. Substitute: 8b + 3(17 − 5b) = 36, so 8b + 51 − 15b = 36, −7b = −15, b ≈ 2.14. Then c = 17 − 10.71 ≈ 6.29. Check in the original: 100 × 2.143 + 20 × 6.286 = 214.3 + 125.7 = 340. Correct. Prices near R$2.14 and R$6.29 are plausible; the check confirms arithmetic, plausibility confirms translation.

**Elimination method.** Add or subtract multiples of the equations to cancel a variable. For the same system: multiply 5b + c = 17 by 3: 15b + 3c = 51. Subtract 8b + 3c = 36: 7b = 15, b = 15/7 ≈ 2.14. Same answer, fewer fractions. Elimination scales better to larger systems; substitution is clearer when one variable is already isolated. Own both.

> **Misconception:** "Two equations always give an answer." Parallel lines give none; identical lines give infinitely many. In physics, "no solution" usually means your assumptions contradict each other — valuable information, not a failed calculation.

## 8.2 Quadratics: equations with x²

A **quadratic equation** has the form a x² + b x + c = 0 with a ≠ 0. Its graph is a parabola (Topic 3), and solutions are where the parabola crosses the x-axis: two crossings, one touching point, or none. So a quadratic has two, one, or zero real solutions. Expect this before computing.

**Factoring.** If x² − 5x + 6 = 0, note (x − 2)(x − 3) = x² − 5x + 6. A product is zero only if a factor is zero, so x = 2 or x = 3. Factoring is fast when the numbers are kind. They often are not.

**The quadratic formula** always works:

$$ x = [−b ± √(b² − 4ac)] / (2a) $$

The expression under the root, D = b² − 4ac, is the **discriminant**. D > 0: two real solutions. D = 0: one repeated solution. D < 0: no real solutions; the parabola misses the axis.

Worked example. A ball thrown upward: height h(t) = 20t − 5t² metres, t in seconds (approximation, g ≈ 10 m/s²). When does it hit the ground? Solve 20t − 5t² = 0. Factor: 5t(4 − t) = 0, so t = 0 or t = 4 s. t = 0 is the throw; t = 4 s is the landing. Both roots mean something; the question selects one. When is the ball at height 15 m? 20t − 5t² = 15, so 5t² − 20t + 15 = 0, divide by 5: t² − 4t + 3 = 0, factor (t − 1)(t − 3) = 0. t = 1 s going up, t = 3 s coming down. Two solutions, both physical. A quadratic's two roots are often the two times, two positions, or two configurations where a condition holds.

Worked example with the formula. Solve 2x² − 3x − 2 = 0. a = 2, b = −3, c = −2. D = 9 − 4(2)(−2) = 9 + 16 = 25. x = [3 ± 5]/4, so x = 2 or x = −0.5. Check x = 2: 8 − 6 − 2 = 0. Correct.

## 8.3 The vertex: maximum and minimum

The parabola's vertex is its extreme point. For y = a x² + b x + c, the vertex sits at x = −b/(2a). This solves optimisation problems: maximum height, maximum area, minimum cost.

Worked example. The ball h(t) = 20t − 5t². Vertex at t = −20/(2 × −5) = 2 s. Maximum height h(2) = 40 − 20 = 20 m. Note the symmetry: landing at t = 4, peak at t = 2, halfway. The vertex x-coordinate is always the midpoint of the roots. That is a check you can run mentally.

Worked example, area. A farmer has 40 m of fence for a rectangular pen against a wall, so fence covers three sides: width x (two sides) and length L, with 2x + L = 40. Area A = x L = x(40 − 2x) = 40x − 2x². Vertex at x = −40/(2 × −2) = 10 m. Then L = 20 m and maximum area = 200 m². Try x = 5: area = 5 × 30 = 150 m². Try x = 15: 15 × 10 = 150 m². The vertex wins, and symmetric guesses tie. Optimisation by vertex is exact, not trial and error.

## 8.4 Polynomials, briefly

A **polynomial** is a sum of terms like a xⁿ with whole-number exponents: 3x³ − 2x + 7 is degree 3. Quadratics are degree 2, lines degree 1. Higher-degree equations appear in physics, but the strategy generalises: factor if possible, graph to see roots, and remember a degree-n polynomial has at most n real roots. Calculus (PHYS-002) will differentiate polynomials with ease; they are the friendly functions.

## Summary

Two unknowns need two independent equations. Solve linear systems by substitution or elimination, and interpret no-solution and infinite-solution cases geometrically. Quadratics a x² + b x + c = 0 yield two, one, or zero real solutions, decided by the discriminant; solve by factoring or the quadratic formula. The vertex x = −b/(2a) gives maxima and minima exactly. Both roots often carry physical meaning.

**What you can now do:** solve two-equation linear systems, solve quadratics and interpret their roots, and find exact optima of quadratic quantities.

**Used later in:** projectile motion, equilibrium with unknowns, optimisation in calculus (PHYS-002), circuits with multiple loops.

## Calculation exercises

1. Solve the system: x + y = 10, x − y = 4.
2. Solve: 2x + 3y = 12, x − y = 1.
3. Two numbers sum to 30 and differ by 6. Find them, writing the system first.
4. Tickets: adults R$20, children R$12. A group of 10 people pays R$168. How many adults and children?
5. Solve by factoring: (a) x² − 7x + 10 = 0, (b) x² + 5x + 6 = 0, (c) 3x² − 12x = 0.
6. Solve with the quadratic formula: 2x² + 5x − 3 = 0. Compute the discriminant first and state how many real solutions to expect.
7. A projectile has height h(t) = 30t − 5t². When does it land? What is its maximum height and when? At what times is it at 40 m?
8. A rectangle's length is 3 m more than its width. Its area is 40 m². Find its dimensions. (Set up a quadratic; discard the meaningless root and say why.)

## Solutions

1. Add equations: 2x = 14, **x = 7**, then **y = 3**.
2. From the second, x = y + 1. Substitute: 2(y + 1) + 3y = 12, 5y = 10, **y = 2**, **x = 3**.
3. x + y = 30, x − y = 6. Adding: 2x = 36, **x = 18**, **y = 12**.
4. Let a = adults, c = children. a + c = 10; 20a + 12c = 168. Substitute c = 10 − a: 20a + 120 − 12a = 168, 8a = 48, **a = 6 adults**, **c = 4 children**. Check: 120 + 48 = 168. Correct.
5. (a) (x − 2)(x − 5) = 0: **x = 2 or 5**. (b) (x + 2)(x + 3) = 0: **x = −2 or −3**. (c) 3x(x − 4) = 0: **x = 0 or 4**.
6. D = 25 − 4(2)(−3) = 25 + 24 = 49 > 0: **two real solutions**. x = [−5 ± 7]/4: **x = 0.5 or x = −3**.
7. Land: 5t(6 − t) = 0, **t = 6 s** (t = 0 is launch). Vertex t = 30/10 = **3 s**, h(3) = 90 − 45 = **45 m**. h = 40: 5t² − 30t + 40 = 0, t² − 6t + 8 = 0, (t − 2)(t − 4) = 0: **t = 2 s and t = 4 s**.
8. Width w, length w + 3: w(w + 3) = 40, w² + 3w − 40 = 0, (w + 8)(w − 5) = 0. w = 5 or w = −8. Negative width is meaningless: **width 5 m, length 8 m**. Check: 5 × 8 = 40. Correct.

## Essay prompts

1. Explain why one equation with two unknowns has infinitely many solutions, using the shop prices. What kind of second fact actually helps, and what kind adds nothing?
2. A quadratic model of a thrown ball gives two times for the same height. Explain physically why there are two, and describe a height question with exactly one answer and one with none. What does the discriminant have to do with it?
3. The fence problem's optimum was not a square, even though "squares maximise area" is a common claim. Explain what constraint changed the answer, and state the claim correctly.
