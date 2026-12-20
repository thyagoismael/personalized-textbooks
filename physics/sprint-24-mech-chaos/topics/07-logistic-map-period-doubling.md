# 7. The Logistic Map and Period Doubling

Take a population that breeds once a year: insects, annual plants, a fish stock surveyed each season. Next year's population depends on this year's — growth when sparse, crowding when dense. The simplest equation capturing both is one line long, and iterating it on a pocket calculator produces fixed points, cycles of period 2, 4, 8, and then chaos, as a single parameter increases. The **logistic map** is the cheapest laboratory in nonlinear dynamics: every phenomenon of this sprint except limit cycles appears in it, computable by hand, and its period-doubling cascade turns out to be universal across systems that share nothing else.

## The map and its fixed points

$$x_{n+1} = r x_n (1 − x_n), \quad 0 ≤ x_n ≤ 1, \quad 0 ≤ r ≤ 4$$

x is population as a fraction of a scale set by crowding; r is the growth parameter. The parabola peaks at x = 0.5 with value r/4, so r ≤ 4 keeps iterates in [0, 1]. Fixed points solve x = r x (1 − x): x* = 0 and x* = 1 − 1/r (positive only for r > 1). Stability for a map: perturbations multiply by f'(x*) each step, f'(x) = r(1 − 2x), so the fixed point is stable when |f'(x*)| < 1. At x* = 0: f' = r, stable for r < 1 (population dies out). At x* = 1 − 1/r: f' = 2 − r, stable when |2 − r| < 1, i.e. 1 < r < 3. At r = 1 the two exchange stability — the transcritical bifurcation of Topic 4, in discrete time. At r = 3, f' = −1: the fixed point loses stability by **flip (period-doubling) bifurcation**, and a cycle of period 2 is born. The multiplier passing through −1, rather than +1, is the discrete-time novelty: perturbations alternate sign while growing, settling into oscillation between two values.

## Worked iterates: see the regimes

Iterate from x₀ = 0.2. Compute a few by hand; the pattern is the lesson.

r = 2.5: x₁ = 2.5×0.2×0.8 = 0.40; x₂ = 2.5×0.4×0.6 = 0.60; x₃ = 2.5×0.6×0.4 = 0.60. Fixed point x* = 1 − 1/2.5 = 0.6 reached in two steps (this start lands exactly; generic starts converge geometrically, factor |f'| = 0.5 per step, alternating sides).

r = 3.2: x₁ = 0.512, x₂ ≈ 0.800, x₃ ≈ 0.513, x₄ ≈ 0.800, settling to the 2-cycle {0.513, 0.799}. Check: f(0.513) = 3.2×0.513×0.487 ≈ 0.799, and f(0.799) = 3.2×0.799×0.201 ≈ 0.513. The population alternates high-low forever. Exact 2-cycle values: x = [(r+1) ± √((r−3)(r+1))]/(2r); at r = 3.2, √0.84 ≈ 0.917, giving (4.2 ± 0.917)/6.4 = 0.799 and 0.513. Matches the iterates.

r = 3.5: iterates 0.2 → 0.56 → 0.862 → 0.415 → 0.850 → 0.447 → 0.865 → 0.409 … settling to a 4-cycle near {0.875, 0.383, 0.827, 0.501} (order along the cycle). The 2-cycle flipped again at r ≈ 3.449.

r = 3.9: 0.2 → 0.624 → 0.915 → 0.303 → 0.824 → 0.566 → 0.958 → 0.156 → 0.514 → 0.974 → 0.098 → … no period visible; this is chaos, λ ≈ 0.49 per iteration (Topic 6). Bounded in [0,1], deterministic, aperiodic, sensitive.

## The cascade and Feigenbaum universality

Period doublings accumulate: 2-cycle at r₁ = 3, 4-cycle at r₂ ≈ 3.4495, 8-cycle at r₃ ≈ 3.5441, 16-cycle at r₄ ≈ 3.5644, converging to r∞ ≈ 3.5699, beyond which chaotic bands appear, themselves merging in reverse cascades, interrupted by periodic windows (a stable 3-cycle window opens near r ≈ 3.83). The intervals shrink geometrically: (r₂ − r₁)/(r₃ − r₂) = 0.4495/0.0946 ≈ 4.75, approaching the **Feigenbaum constant** δ ≈ 4.669. The shock of the 1970s: this same δ governs period-doubling cascades in electronic circuits, fluid convection, lasers, and chemical reactions — any system whose return map is a smooth one-humped function. Universality means the route to chaos has quantitative laws independent of mechanism, like critical exponents in phase transitions. Practically: observe two successive doublings in an experiment and you can predict where chaos begins, r∞ ≈ r₃ + (r₃ − r₂)/(δ − 1), without a model of the system.

Check that prediction with the numbers above: r∞ ≈ 3.5441 + 0.0946/3.669 ≈ 3.5441 + 0.0258 = 3.5699. Exact to four decimals. That is not numerology; it is a renormalization-group result, and it has been verified in laboratory systems.

## Cobweb diagrams and stability of cycles

Graph y = f(x) and y = x; iterate by going vertically to the parabola, horizontally to the diagonal, repeat. The cobweb spirals into a stable fixed point, settles onto a rectangle for a 2-cycle, and fills a band chaotically. A cycle's stability: multiplier is the product of f' around the cycle; |product| < 1 stable. For the r = 3.2 two-cycle: f'(0.513) = 3.2(1 − 1.026) ≈ −0.083; f'(0.799) = 3.2(1 − 1.598) ≈ −1.914; product ≈ 0.159, |product| < 1, stable, errors shrink by factor 0.16 per two steps. Note one point has |f'| > 1 — local stretching — yet the cycle is stable overall. Averaged stretching (the Lyapunov exponent, Topic 6) is what counts, a theme chaos pushes to its limit: stretching everywhere on average, folding to stay bounded. The parabola does both: slope magnitude above 1 stretches, the hump folds the interval back onto itself. **Stretch and fold** is the geometric mechanism of chaos in every system in this sprint.

> **Misconception:** "Chaos in the logistic map means populations really do this." The map is a caricature: no age structure, no noise, no migration, generations perfectly synchronized. Its value is not literal ecology but the demonstration that deterministic chaos needs no complexity — one variable, one hump, iteration. Conversely, "simple equations must give simple behaviour" is dead: this equation is the counterexample. Judge models by which features they isolate, not by whether every detail is realistic.

A second misconception: r > 4 "more chaos." For r > 4 iterates escape [0,1] to −∞: the model breaks, not intensifies. Parameter domains are part of a model's statement.

## Exercises

1. Iterate r = 2.8 from x₀ = 0.2 for four steps. Fixed point? Is convergence alternating? Factor per step near the fixed point?
2. r = 3.2: verify the 2-cycle values from the formula, and compute the cycle multiplier and stability.
3. Find r where the nonzero fixed point is superstable (f' = 0). Iterate from x₀ = 0.2 twice at that r and comment.
4. Sensitivity: r = 4, x₀ = 0.300000 versus 0.300001. Given iterates for the first: 0.3000, 0.8400, 0.5376, 0.9943, 0.0225, 0.0879, 0.3208, 0.8716, 0.4476, 0.9890, 0.0434 — estimate when separation reaches order 0.1 using λ = ln 2, and state δ₀.
5. Using r₁ = 3, r₂ = 3.4495, r₃ = 3.5441: estimate r∞ with the Feigenbaum formula and compare with 3.5699.
6. For r = 0.8, iterate from x₀ = 0.5 three steps and state the fate and the bifurcation that already happened at r = 1 in reverse.
7. A 3-cycle window: explain in one paragraph why stable periodic windows inside the chaotic regime do not contradict "chaos beyond r∞," mentioning multipliers.
8. Cobweb in words: r = 2.5, x₀ = 0.1. Describe the first three cobweb moves and the limit. Where does the cobweb cross the diagonal?

## Solutions

1. x₁ = 2.8×0.2×0.8 = 0.448; x₂ = 2.8×0.448×0.552 ≈ 0.692; x₃ ≈ 2.8×0.692×0.308 ≈ 0.597; x₄ ≈ 2.8×0.597×0.403 ≈ 0.674. Fixed point 1 − 1/2.8 ≈ 0.643. Iterates alternate around it, error ×|2 − r| = 0.8 per step.
2. √((0.2)(4.2)) = √0.84 ≈ 0.917. Values (4.2 ± 0.917)/6.4: 0.799, 0.513. Multiplier f'(0.513)f'(0.799) ≈ (−0.083)(−1.914) ≈ 0.159. Stable.
3. f' = 2 − r = 0 at r = 2, x* = 0.5. Iterates: x₁ = 2×0.2×0.8 = 0.32; x₂ = 2×0.32×0.68 = 0.4352, approaching 0.5 very fast (quadratic convergence near superstable point, since linear term vanishes).
4. δ₀ = 10⁻⁶. δ_n ≈ 10⁻⁶ × 2ⁿ = 0.1 gives 2ⁿ = 10⁵, n ≈ 16.6. About 17 iterations to order-0.1 separation; indeed by iteration 10–11 the two sequences (compute to check) differ in the second decimal and growing.
5. r∞ ≈ r₃ + (r₃ − r₂)/(δ − 1) = 3.5441 + 0.0946/3.669 ≈ 3.5699. Matches.
6. x₁ = 0.8×0.5×0.5 = 0.20; x₂ = 0.8×0.2×0.8 = 0.128; x₃ ≈ 0.089. Decays to 0: extinction stable for r < 1; transcritical at r = 1 exchanged stability to the nonzero fixed point.
7. "Beyond r∞" describes the accumulation of the main cascade, not every parameter value. As r varies, cycles are born in saddle-node bifurcations of the iterated map f³, f⁵, …; when a cycle's multiplier satisfies |product| < 1 it is stable and attracts almost everything, giving a periodic window. Chaos and windows interleave densely; which one you are in depends on r at fine scales.
8. Vertical from (0.1, 0.1) to parabola: y = 2.5×0.1×0.9 = 0.225; horizontal to diagonal at (0.225, 0.225); vertical to y = 2.5×0.225×0.775 ≈ 0.436; horizontal to (0.436, 0.436); vertical to ≈ 0.614… Cobweb staircases/spirals into the intersection at x* = 0.6, where parabola crosses diagonal.

## Essay prompts

1. Explain to a shopkeeper how a fish population can alternate high-low years, then become unpredictable, with no randomness and no change in the rules — only faster breeding. Use r = 2.5, 3.2, 3.9 iterates as evidence.
2. Feigenbaum universality: what exactly is universal, what is not, and why would a physicist find a shared constant across circuits and fluids more impressive than a fit to one system?
3. Stretch and fold: explain how the logistic parabola does both, why both are needed for bounded chaos, and what each alone would produce.

## Summary

The logistic map x → r x(1 − x) has fixed points 0 and 1 − 1/r, transcritical exchange at r = 1, flip bifurcation at r = 3, then period-doubling cascade 3.4495, 3.5441, … accumulating at r∞ ≈ 3.5699 with Feigenbaum ratio δ ≈ 4.669, beyond which chaos with periodic windows reigns. Cycle stability is set by the product of derivatives around the cycle; chaos arises from stretch and fold.

What you can now do: iterate the map, find fixed points and 2-cycles exactly, test stability by multipliers, predict r∞ from two doublings, and explain stretch-and-fold.

Forward link: Topic 8 finds the same ingredients — stretching, folding, positive λ — in a continuous mechanical system, where Poincaré sections reduce flow to a map like this one.
