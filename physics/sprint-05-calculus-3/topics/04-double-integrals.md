# 4. Double integrals

Rain falls on a roof, but not evenly: wind drives more water to one side. Total water collected is not (average depth) × (area) unless you know the average. Depth is a function of position, h(x, y). To get the total volume, chop the roof into small rectangles, approximate volume over each as h × (small area), add them all, and take the limit as rectangles shrink. That limit is the double integral. It is the same idea as the single integral from Calculus II, with area elements instead of length elements.

Double integrals compute volume under a surface, mass of a plate with varying density, total charge, average values, and probabilities. If a quantity is spread over a region with density f(x, y) per unit area, the total is ∫∫ f(x, y) dA over the region.

## 4.1 Definition and iterated integrals

The **double integral** of f over a region R is written ∫∫_R f(x, y) dA. Here dA is a small area element. In Cartesian coordinates dA = dx dy (or dy dx). Computation uses **iterated integrals**: integrate with respect to one variable first, treating the other as constant — partial integration, the mirror of partial differentiation — then integrate the result over the other variable.

Worked example. ∫∫ f(x, y) dA where f(x, y) = xy over the rectangle 0 ≤ x ≤ 2, 0 ≤ y ≤ 3.

Inner integral over y: ∫₀³ xy dy = x·[y²/2]₀³ = (9/2)x. Outer integral over x: ∫₀² (9/2)x dx = (9/2)·[x²/2]₀² = (9/2) × 2 = 9.

Check by separation: when f(x, y) = g(x)·h(y) and the region is a rectangle, the double integral factors: (∫₀² x dx)(∫₀³ y dy) = (2)(9/2) = 9. Same. Also sanity-check magnitude: f ranges from 0 to 6 over area 6, average f should be 9/6 = 1.5, plausible since f is small near the axes where much of the rectangle sits.

**Fubini's theorem** says the order of integration does not matter (for continuous f on reasonable regions): ∫∫ = ∫(∫ f(x, y) dy)dx = ∫(∫ f(x, y) dx)dy. Choose the order that makes the inner integral easier. This freedom is a tool, not a formality: some integrals are hard in one order and trivial in the other.

> **Misconception:** "A double integral always gives a volume." Only if f ≥ 0 and you interpret f as height. If f is density, the integral is mass. If f changes sign, positive and negative parts cancel, exactly as in single integrals. The integral gives a signed total of f per unit area; the physical meaning comes from f's units: (units of f) × (area). Check units every time.

## 4.2 Non-rectangular regions

For a general region, the limits of the inner integral depend on the outer variable. Describe the region first, in words and inequalities, before writing any integral. Most double-integral errors are region errors, not integration errors.

Type I region: x runs from a to b; for each x, y runs from a bottom curve y = g₁(x) to a top curve y = g₂(x). Then ∫∫_R f(x, y) dA = ∫_a^b ∫_{g₁(x)}^{g₂(x)} f(x, y) dy dx.

Worked example. Area of the triangle with vertices (0, 0), (1, 0), (1, 1). As Type I: x from 0 to 1, y from 0 to x. Area = ∫₀¹ ∫₀^x 1 dy dx = ∫₀¹ x dx = 1/2. Correct for a right triangle with legs 1. Now ∫∫_R x dA = ∫₀¹ ∫₀^x x dy dx = ∫₀¹ x·x dx = ∫₀¹ x² dx = 1/3. Check plausibility: x averages more than 1/2 over this triangle because the region is wider at large x; (1/3)/(1/2) = 2/3 average x-value. Yes.

Worked example, region between curves. Area between y = x² and y = x for 0 ≤ x ≤ 1. The line is on top (at x = 0.5, x = 0.5 > x² = 0.25). Area = ∫₀¹ (x − x²) dx = [x²/2 − x³/3]₀¹ = 1/2 − 1/3 = 1/6 ≈ 0.167. This matches the single-integral area-between-curves from Calculus II, because ∫∫ 1 dA over a Type I region collapses to that formula. Consistency between sprints is a feature: new machinery must reproduce old answers.

**Swapping order.** Sometimes the given order is painful. Sketch the region from the limits, then redescribe it in the other order. Example: ∫₀¹ ∫_x¹ f(x, y) dy dx. Region: 0 ≤ x ≤ 1, x ≤ y ≤ 1 — the triangle above the diagonal. Redescribed: 0 ≤ y ≤ 1, 0 ≤ x ≤ y. So the integral equals ∫₀¹ ∫₀^y f(x, y) dx dy. With f = 1: first form gives ∫₀¹ (1 − x) dx = 1/2; second gives ∫₀¹ y dy = 1/2. Same area, as required.

> **Misconception:** "Swap the limits mechanically: ∫₀¹ ∫_x¹ becomes ∫_x¹ ∫₀¹." No. The outer limits must be constants (numbers), and the inner limits may depend on the outer variable. Swapping requires redrawing the region and writing new inequalities. Mechanical swapping produces nonsense regions and wrong answers that still look like integrals.

## 4.3 Average value and applications

The **average value** of f over region R is (1/Area(R)) ∫∫_R f(x, y) dA. Average temperature over a plate, average rainfall over a catchment, average pressure over a piston face. Total = average × area, by construction.

Worked example. Average of f(x, y) = x + y over the unit square 0 ≤ x, y ≤ 1. ∫∫ (x + y) dA = ∫₀¹ ∫₀¹ (x + y) dy dx. Inner: x + 1/2. Outer: ∫₀¹ (x + 1/2) dx = 1/2 + 1/2 = 1. Area is 1, so average = 1. Check by symmetry: average of x over the square is 1/2, average of y is 1/2, sum 1. Correct.

Volume under a surface: V = ∫∫_R f(x, y) dA for f ≥ 0. Example: volume under the plane z = 4 − x − y over the unit square. ∫∫ (4 − x − y) dA = 4 − 1/2 − 1/2 = 3, using the averages just computed. Check: heights range from 4 at (0, 0) to 2 at (1, 1), average height 3 over area 1 gives volume 3. Plausible.

Mass of a plate: if density (mass per unit area) is ρ(x, y), mass = ∫∫ ρ dA. Centre of mass coordinates use ∫∫ xρ dA / mass and ∫∫ yρ dA / mass. Topic 5 does the 3D version in full.

Practical note: many real double integrals have no elementary closed form. Then engineers integrate numerically — sum over a grid, exactly the definition with finite rectangles. The definition is not just theory; it is the algorithm, and grid refinement controls the error.

## Summary

A double integral totals a density over a region: chop into small areas, multiply, add, take the limit. Compute by iterated integrals, inner first, with limits describing the region. Fubini allows swapping order after redescribing the region. Average value is total divided by area. Units are (f-units) × area.

What you can now do: set up and evaluate double integrals over rectangles and Type I/II regions, swap order correctly, and compute volumes, masses, and averages.

Forward link: Topic 5 extends this to three dimensions (mass, centre of mass). Topic 6 changes coordinates inside integrals. Vector calculus (math-vector-calculus) integrates fields over surfaces and regions.

## Exercises

1. Compute ∫₀¹ ∫₀² (x + y) dy dx.
2. Compute ∫∫_R x²y dA over the rectangle 0 ≤ x ≤ 3, 0 ≤ y ≤ 2. Use factorisation and check by iterated integration in one order.
3. Over the triangle 0 ≤ x ≤ 1, 0 ≤ y ≤ x, compute ∫∫ 1 dA and ∫∫ x dA.
4. Rewrite ∫₀¹ ∫_x¹ f(x, y) dy dx with order swapped, describing the region in words. Verify with f = 1.
5. Find the average value of f(x, y) = x + y over the unit square.
6. Find the volume under z = 4 − x − y over the unit square.
7. Compute ∫∫_R e^x dA over 0 ≤ x ≤ 1, 0 ≤ y ≤ 2.
8. Find the area between y = x² and y = x on 0 ≤ x ≤ 1 using a double integral. State which curve is on top and how you know.

## Solutions

1. Inner: ∫₀² (x + y) dy = 2x + 2. Outer: ∫₀¹ (2x + 2) dx = 1 + 2 = 3.
2. Factorised: (∫₀³ x² dx)(∫₀² y dy) = (9)(2) = 18. Iterated: inner over y gives x² × 2 = 2x²; ∫₀³ 2x² dx = 2 × 9 = 18. Agrees.
3. Area = ∫₀¹ x dx = 1/2. ∫∫ x dA = ∫₀¹ x² dx = 1/3. (Worked in the text; redo it without looking.)
4. Region: triangle with vertices (0, 0), (0, 1), (1, 1), above the diagonal y = x. Swapped: ∫₀¹ ∫₀^y f(x, y) dx dy. With f = 1: original ∫₀¹ (1 − x) dx = 1/2; swapped ∫₀¹ y dy = 1/2.
5. Integral = 1 (computed in text), area = 1, average = 1.
6. 4 − 1/2 − 1/2 = 3 cubic units.
7. Factorised: (∫₀¹ e^x dx)(∫₀² dy) = (e − 1)(2) = 2e − 2 ≈ 3.44.
8. At x = 1/2, line gives 1/2, parabola gives 1/4, so y = x is on top. Area = ∫₀¹ ∫_{x²}^x dy dx = ∫₀¹ (x − x²) dx = 1/6 ≈ 0.167.

## Essay prompts

1. Why does the order of integration not matter for the value, yet matter greatly for the difficulty? What does Fubini's theorem actually guarantee, and what does it not?
2. What would break if you set up limits from the formula alone without describing the region? Give an example where the same integrand over a misread region gives a plausible-looking but wrong number.
3. Explain to a shopkeeper how average rainfall over his roof, times roof area, gives total water in his tank, and why a single rain gauge in the corner can mislead him.
