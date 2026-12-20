# 1. Vectors in 3D and vector spaces

A small crane lifts a motor. One cable pulls up and sideways. The load also drifts forward, toward the workshop door. A 2D drawing, like the vectors in PHYS-001, cannot describe this. You need three numbers: how much east, how much north, how much up. Say the cable force is F = (300, 400, 1200) newtons. That triple is the whole force. Its size is not 300 + 400 + 1200. By Pythagoras, applied twice, |F| = √(300² + 400² + 1200²) = √(90,000 + 160,000 + 1,440,000) = √1,690,000 = 1300 N. Check the size: the vertical part dominates, so a total a little above 1200 N is plausible. 1900 N, the plain sum, is not.

This sprint generalises PHYS-001. There, vectors were arrows in a plane and systems had two equations. Now the same ideas grow: more components, many equations, and tables of numbers called matrices that act on vectors. Linear algebra is the machinery for problems where many quantities combine by adding and scaling, and nothing worse. That restriction — only adding and scaling — is what makes it solvable exactly, and it covers a surprising amount of engineering.

## 1.1 Components in three dimensions

A **vector in 3D** is an ordered triple (x, y, z). Order matters: (1, 0, 0) points east, (0, 1, 0) north, (0, 0, 1) up, if we choose those axes. The three **standard unit vectors** are î = (1, 0, 0), ĵ = (0, 1, 0), and k̂ = (0, 0, 1). Any vector is a combination: (300, 400, 1200) = 300î + 400ĵ + 1200k̂. The hat means magnitude 1; the letter names the axis.

Addition and scaling work component by component, exactly as in 2D. (1, 2, 3) + (4, −1, 0) = (5, 1, 3). Scaling by 2 doubles every component; scaling by −1 reverses all signs. Magnitude is |v| = √(x² + y² + z²). The **unit vector** in the direction of v is v/|v|, provided v is not zero. For the crane cable: (300, 400, 1200)/1300 ≈ (0.23, 0.31, 0.92). Check: 0.23² + 0.31² + 0.92² ≈ 0.053 + 0.096 + 0.846 ≈ 0.995 ≈ 1. Good — rounding explains the small gap.

Worked example. A drone flies with velocity (6, −2, 3) m/s: east 6, south 2 (negative north), climbing 3. Wind adds (−1, 2, 0) m/s. Ground velocity is (5, 0, 3) m/s. The wind exactly cancels the southward drift. Speed is √(25 + 0 + 9) = √34 ≈ 5.8 m/s. Check: the horizontal part alone is 5 m/s, climbing adds a little, so 5.8 is the right size. In 10 seconds the drone moves (50, 0, 30) metres: displacement is velocity scaled by time.

> **Misconception:** "A vector is an arrow, so a list of temperatures cannot be a vector." The arrow is one picture. The arithmetic — add component-wise, scale component-wise — is the definition that matters. A list of eight sensor temperatures can be added to a correction list and scaled. It behaves as a vector even though nobody can draw it as an arrow.

## 1.2 From arrows to lists: R^n

The set of all triples of real numbers is written R³. The set of all pairs is R², the plane of PHYS-001. In general, R^n is the set of ordered lists of n real numbers. A list of 24 hourly electricity prices is a vector in R²⁴. A grayscale image of 1000 × 1000 pixels is a vector in R¹⁰⁰⁰⁰⁰⁰, one component per pixel brightness. You cannot draw these. You can still add them, scale them, and measure distances between them. Most of linear algebra is about doing exactly that, reliably, when n is large.

A **vector space** is any set of objects where addition and scaling by real numbers behave sensibly: sums stay in the set, scaling stays in the set, there is a zero, and the usual rules (a + b = b + a, and so on) hold. R^n is the main example in this sprint. The point of the abstract definition is economy: prove something once for vector spaces, and it holds for arrows, price lists, and images at the same time.

## 1.3 Linear combinations and span

A **linear combination** of vectors v₁, …, v_k is a sum c₁v₁ + … + c_k v_k, where the numbers c are **coefficients** (scalars). Mixing paint is a linear combination: 2 parts blue, 1 part white. A recipe is a linear combination of ingredient vectors. The crane force 300î + 400ĵ + 1200k̂ is a linear combination of the three unit vectors.

The **span** of a set of vectors is the set of all their linear combinations — everything you can reach by mixing them in any proportions, including negative and fractional amounts. The span of î and ĵ is the whole ground plane R² (embedded in R³ as z = 0): any east-north displacement, no height. The span of î alone is the east-west line. The span of î, ĵ, k̂ is all of R³.

Worked example. Two ropes pull a load with directions u = (1, 1, 0) and w = (1, −1, 0), in some units. Can the ropes together produce a pure east pull (4, 0, 0)? Solve a·u + b·w = (a + b, a − b, 0) = (4, 0, 0). Then a + b = 4 and a − b = 0, so a = b = 2. Yes: equal tension in both ropes, north and south parts cancel. Can they produce an upward pull (0, 0, 5)? No. Every combination has third component 0. The target is outside the span. That is a structural fact, not a matter of pulling harder.

## 1.4 Independence, basis, dimension

Vectors are **linearly independent** if none of them is a combination of the others — equivalently, the only combination giving zero is the trivial one with all coefficients zero. They are **dependent** if one is redundant. î, ĵ, k̂ are independent. The set (1, 0), (0, 1), (1, 1) in R² is dependent: the third is the sum of the first two. Redundancy is not useless — three ropes can share a load — but it means the description has slack.

A **basis** of a space is an independent set whose span is the whole space: no redundancy, no gaps. The **dimension** is the number of vectors in any basis. R³ has dimension 3, whichever basis you choose. A plane through the origin inside R³ has dimension 2. Dimension counts the true number of free choices. A point on a line needs 1 number, on a plane 2, in space 3, in a list of 24 prices 24 — unless the prices are linked, which lowers the real dimension.

Worked example. Are v₁ = (1, 2, 0), v₂ = (0, 1, 1), v₃ = (1, 3, 1) independent? Notice v₁ + v₂ = (1, 3, 1) = v₃. Dependent. Their span is a plane (dimension 2), not all of R³, even though there are three vectors. Count alone does not give dimension; independence does.

> **Misconception:** "Three vectors in R³ always span R³." False, as the example shows. If they lie in one plane through the origin, every combination stays in that plane. You need three independent vectors. This failure — wanting to reach a target outside the span — returns in Topic 3 as a system with no solution, and in Topic 4 as a determinant equal to zero. Same fact, three costumes.

A **subspace** is a subset of a vector space that is itself a vector space: it contains zero and is closed under addition and scaling. Lines and planes through the origin are subspaces. A plane that misses the origin is not: scale a point on it by 0 and you leave the plane. Closure sounds abstract; it is the test for "combinations of things in here stay in here."

## Exercises

1. Add (2, −1, 5) + (−3, 4, 1). Then scale the result by −2.
2. Find the magnitude of (2, 3, 6) and the unit vector in its direction. Check the unit vector's magnitude.
3. A cable force is (0, 600, 800) N. Find its magnitude and the angle it makes with the vertical (use cos θ = vertical component / magnitude).
4. Write (5, −2, 7) as a combination of î, ĵ, k̂. Then find coefficients a, b so that a(1, 1, 0) + b(1, −1, 0) = (6, 2, 0).
5. Are (1, 0, 2), (0, 1, 1), (1, 1, 3) independent? Justify in one line.
6. A workshop records stock of 4 items as a vector in R⁴. Monday: (10, 3, 0, 25). Tuesday's change: (−2, 5, 4, −25). Find Tuesday's stock, and say in words what happened to item 4.
7. Describe the span of (1, 2, 3) alone, and the span of (1, 0, 0) and (0, 0, 1). Give the dimension of each.
8. A drone must reach displacement (10, 10, 10) using moves that are combinations of u = (1, 1, 0) and w = (0, 1, 1). Is it possible? If yes, give coefficients; if no, explain what blocks it.

## Solutions

1. Sum: (2 − 3, −1 + 4, 5 + 1) = (−1, 3, 6). Scaled by −2: (2, −6, −12).
2. Magnitude √(4 + 9 + 36) = √49 = 7. Unit vector (2/7, 3/7, 6/7) ≈ (0.29, 0.43, 0.86). Check: (4 + 9 + 36)/49 = 1. Correct.
3. Magnitude √(0 + 360,000 + 640,000) = √1,000,000 = 1000 N. cos θ = 800/1000 = 0.8, so θ ≈ 36.9°. A 3-4-5 triangle again, scaled by 200.
4. (5, −2, 7) = 5î − 2ĵ + 7k̂. For the second: a + b = 6, a − b = 2, adding gives 2a = 8, a = 4, b = 2. Check: 4(1,1,0) + 2(1,−1,0) = (6, 2, 0). Correct.
5. Dependent: (1, 0, 2) + (0, 1, 1) = (1, 1, 3). The third is the sum of the first two.
6. Tuesday: (8, 8, 4, 0). Item 4 sold out completely; item 3 arrived from zero.
7. Span of one nonzero vector: the line through the origin in direction (1, 2, 3), dimension 1. Span of (1,0,0) and (0,0,1): the xz-plane (all vectors with y = 0), dimension 2.
8. a·u + b·w = (a, a + b, b) = (10, 10, 10) requires a = 10 and b = 10, but then a + b = 20 ≠ 10. Impossible. Every reachable point satisfies y = x + z; the target does not (10 ≠ 20). It lies outside the span, which is a plane.

## Essay prompts

1. Why does dimension count "true free choices" rather than the number of vectors you happen to have written down? Give an example where the two numbers differ.
2. What would break if scaling a vector could leave the space — that is, if a set were not closed under scaling? Connect your answer to the plane that misses the origin.
3. Explain to a shopkeeper what a linear combination is, using stock or a recipe, and what "outside the span" would mean in his shop.

## Summary

Vectors in 3D are triples; addition, scaling, and magnitude extend the 2D rules component by component. R^n generalises this to lists of any length, and a vector space is any set where adding and scaling behave. Linear combinations mix vectors; the span is everything reachable by mixing. Independence means no redundancy; a basis is independent and spanning; dimension counts free choices.

**What you can now do:** compute with 3D vectors, test independence in simple cases, and decide whether a target is reachable from given directions.

**Used later in:** every topic of this sprint, then mechanics in 3D, electromagnetism, and any system described by lists of numbers (graph node math-linear-algebra).
