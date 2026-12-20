# 8. Optimisation and Taylor polynomials (introduction)

You have sheet metal and want a box of maximum volume. You have a fence budget and want maximum enclosed area. A shop wants the price that maximises profit; a factory wants the production level that minimises average cost (Topic 4 found one). All of these are the same mathematical shape: a quantity depends on a choice, and at the best choice the derivative is zero — because if the derivative were positive, choosing slightly more would improve things, and if negative, choosing slightly less would. Only at derivative zero is there no improving direction. This topic turns that observation into a method, then closes the sprint with Taylor polynomials: approximating complicated functions by polynomials built from derivatives, which is how calculators, simulations, and physics approximations actually work.

## 8.1 Critical points: where the derivative is zero or undefined

A **critical point** of f is an input where f′(x) = 0 or f′ does not exist. Local maxima and minima — peaks and valleys — occur at critical points (or at endpoints of the allowed interval). The converse is false: f(x) = x³ has f′(0) = 0 but no peak or valley at 0, just a flattening as it rises through. So the method is: find critical points, then classify each.

Two classification tests. **First derivative test:** check the sign of f′ on each side. Positive then negative: local maximum. Negative then positive: local minimum. Same sign both sides: neither. **Second derivative test:** if f′(a) = 0 and f′′(a) > 0, the curve bends upward there — local minimum. If f′′(a) < 0, bends downward — local maximum. If f′′(a) = 0, the test is silent; fall back on the sign test.

Worked example. f(x) = x³ − 6x² + 9x + 1. f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3). Critical points x = 1 and x = 3. f′′(x) = 6x − 12. f′′(1) = −6 < 0: local maximum, f(1) = 1 − 6 + 9 + 1 = 5. f′′(3) = +6 > 0: local minimum, f(3) = 27 − 54 + 27 + 1 = 1. Sign check: f′ at x = 0 is 9 > 0 (rising into the max), at x = 2 is 12 − 24 + 9 = −3 < 0 (falling), at x = 4 is 48 − 48 + 9 = 9 > 0 (rising). Consistent.

**Endpoints matter.** On a closed interval, the maximum might sit at an endpoint where the derivative is not zero — you would go further if allowed, but you are not allowed. A shop that can produce at most 500 units might maximise profit at exactly 500 with marginal profit still positive. Always evaluate endpoints alongside critical points. In physics: a projectile's maximum height is interior (derivative zero), but its maximum speed on the way up is at launch, an endpoint.

> **Misconception:** "Set the derivative to zero, that gives the maximum." It gives candidates. x³ at 0 is a candidate and is neither max nor min; a minimum also satisfies f′ = 0; and the true optimum may be at an endpoint where f′ ≠ 0. Candidates, classification, endpoints — all three steps, every time.

## 8.2 Optimisation method, with a box

Method: (1) name the choice variable and the quantity to optimise, with units and allowed range; (2) use the constraint to write the quantity as a function of one variable; (3) differentiate, find critical points; (4) classify, check endpoints; (5) answer in physical terms, with a size check.

Worked example. From a 30 cm × 30 cm sheet, cut squares of side x from the corners and fold up an open box. Base is (30 − 2x) × (30 − 2x), height x, volume V(x) = x(30 − 2x)², for 0 ≤ x ≤ 15. Expand or use product/chain: V(x) = x(900 − 120x + 4x²) = 900x − 120x² + 4x³. V′(x) = 900 − 240x + 12x² = 12(x² − 20x + 75) = 12(x − 5)(x − 15). Critical points x = 5 and x = 15. x = 15 is the endpoint (no base left, V = 0). At x = 5: V = 5 × 20² = **2000 cm³**. Endpoints: V(0) = 0, V(15) = 0. So maximum volume 2000 cm³ (2 litres) with 5 cm cuts. Size checks: x = 4 gives 4 × 22² = 1936 cm³, less. x = 6 gives 6 × 18² = 1944 cm³, less. The optimum is flat nearby — 4 or 6 cm cuts lose only about 3% — which is typical and practically useful: precision near an optimum is cheap because the derivative is near zero there. That flatness is why "approximately optimal" engineering is usually fine.

Worked example, pricing. A shop sells q units per day at price p, with demand q = 200 − 4p (p in reais). Revenue R = p·q = 200p − 4p². R′(p) = 200 − 8p = 0 at p = **R$25**, q = 100 units, R = R$2,500/day. Endpoints: p = 0 gives R = 0; p = 50 gives q = 0, R = 0. Maximum confirmed. But revenue is not profit: with unit cost R$10, profit P = (p − 10)(200 − 4p) = −4p² + 240p − 2000. P′(p) = −8p + 240 = 0 at p = **R$30**, q = 80, profit = 20 × 80 = R$1,600/day. At the revenue-maximising price R$25, profit = 15 × 100 = R$1,500. Optimising the wrong quantity costs R$100/day. Step 1 of the method — name what you are actually optimising — is where the money is.

## 8.3 Taylor polynomials: functions approximated by derivatives

Topic 2 approximated a curve near a point by its tangent line: f(x) ≈ f(a) + f′(a)(x − a). That uses value and slope. Add curvature (second derivative) and the approximation improves: a parabola matching value, slope, and bending. Add third derivative, better still. The **Taylor polynomial** of degree n for f at a is:

$$ f(x) ≈ f(a) + f′(a)(x − a) + f′′(a)(x − a)²/2 + f′′′(a)(x − a)³/6 + ... $$

The denominators are factorials: 2 = 2!, 6 = 3!, 24 = 4!. They appear because differentiating (x − a)² twice gives 2, so dividing by 2 makes the second derivative of that term exactly f′′(a). Each term is engineered so the polynomial's derivatives at a match f's, one order at a time.

Worked example. eˣ at a = 0: every derivative is eˣ, value 1 at 0. So eˣ ≈ 1 + x + x²/2 + x³/6 + x⁴/24 + ... At x = 1: 1 + 1 + 0.5 + 0.1667 + 0.0417 = 2.7083, against e ≈ 2.71828. Error 0.01 with five terms. At x = 0.1: 1 + 0.1 + 0.005 + 0.000167 ≈ 1.105167, against e^0.1 ≈ 1.105171. Error in the sixth decimal. Small x, few terms, excellent accuracy — that trade-off is the whole game.

Worked example. sin x at a = 0: derivatives cycle sin, cos, −sin, −cos; values at 0: 0, 1, 0, −1. So sin x ≈ x − x³/6 + x⁵/120 − ... At x = 0.5 rad: 0.5 − 0.125/6 + 0.03125/120 = 0.5 − 0.020833 + 0.000260 = 0.479427. True sin(0.5) ≈ 0.479426. Five decimal places from three terms. Similarly cos x ≈ 1 − x²/2 + x⁴/24. For small angles, sin x ≈ x and cos x ≈ 1 − x²/2 — the **small-angle approximations** behind pendulum theory: a pendulum's equation θ′′ = −(g/L) sin θ becomes θ′′ ≈ −(g/L)θ for small θ, which is simple harmonic motion with period 2π√(L/g). At θ = 0.2 rad (about 11°), sin θ = 0.19867 versus θ = 0.2, error 0.7%. Physics runs on controlled approximations like this; Taylor polynomials are the control mechanism, telling you the error's size and how it shrinks.

> **Misconception:** "Approximations like sin x ≈ x are sloppy shortcuts real physics avoids." Opposite. Exact solutions exist for few real systems. Controlled approximation — knowing the error term and keeping it below your tolerance — is the professional skill. The sloppy move is using sin x ≈ x at x = 1 rad (error 16%) without checking. Taylor tells you exactly when you may and may not.

## 8.4 Where this sprint leaves you

Limits defined the derivative; rules made it computable; implicit differentiation handled constraints; optimisation and Taylor polynomials put it to work. The next sprint (integration) runs the film backward: given a rate, recover the accumulated quantity — area under a curve, distance from velocity, charge from current. Differentiation and integration are inverse operations, and that single fact organises most of applied mathematics.

## Exercises

1. Find and classify all critical points of f(x) = x³ − 3x² − 9x + 5. Give the local max/min values.
2. On the interval [0, 4], find the maximum and minimum of f(x) = x² − 6x + 5. Note where each occurs (critical point or endpoint).
3. A farmer has 100 m of fence for a rectangular pen against a long wall (fence needed on three sides only). What dimensions maximise area, and what is the maximum area?
4. Profit P(q) = −0.02q² + 14q − 800 reais, q units/day. Find the profit-maximising q, maximum profit, and break-even quantities (P = 0). Interpret the constant −800.
5. A projectile's height h(t) = 40t − 5t² metres. Use derivatives to find maximum height and the time it occurs. Confirm by completing the square or symmetry.
6. Write the Taylor polynomial of degree 3 for eˣ at a = 0 and use it to estimate e^0.5. Compare with the true value ≈ 1.6487. Then estimate e^(−0.5) with the same polynomial and comment on the error.
7. Using sin x ≈ x − x³/6, estimate sin(0.3). Compare with a calculator value. What is the error if you use only sin x ≈ x?
8. A manufacturer can sell at most 300 units/day. Profit P(q) = −0.01q² + 10q (reais). Find the unconstrained optimum, then the actual optimum given the cap. What is the derivative at the cap, and what does its sign tell management?

## Solutions

1. f′(x) = 3x² − 6x − 9 = 3(x − 3)(x + 1). Critical points x = −1, x = 3. f′′(x) = 6x − 6. f′′(−1) = −12 < 0: local max, f(−1) = −1 − 3 + 9 + 5 = **10**. f′′(3) = 12 > 0: local min, f(3) = 27 − 27 − 27 + 5 = **−22**.
2. f′(x) = 2x − 6 = 0 at x = 3, inside [0, 4]. f(3) = 9 − 18 + 5 = **−4** (minimum, critical point). Endpoints: f(0) = **5** (maximum, endpoint), f(4) = 16 − 24 + 5 = −3. Maximum at the endpoint, derivative there f′(0) = −6 ≠ 0 — the function would rise if x could go below 0, but the interval forbids it.
3. Let x = depth (two sides), y = length along wall. Constraint 2x + y = 100, y = 100 − 2x. Area A = x(100 − 2x) = 100x − 2x². A′(x) = 100 − 4x = 0 at x = **25 m**, y = **50 m**, A = **1250 m²**. Endpoints give area 0. Note the optimum splits fence equally: 50 m in the two depth sides together, 50 m along the wall.
4. P′(q) = −0.04q + 14 = 0 at q = **350 units/day**. P(350) = −0.02(122,500) + 4900 − 800 = −2450 + 4100 = **R$1,650/day**. Break-even: 0.02q² − 14q + 800 = 0, divide 0.02: q² − 700q + 40,000 = 0. Discriminant 490,000 − 160,000 = 330,000, √ ≈ 574.5. q = (700 ± 574.5)/2, so **q ≈ 63** and **q ≈ 637**. Profitable between about 63 and 637 units/day. The −800 is fixed cost: loss of R$800/day at zero production.
5. h′(t) = 40 − 10t = 0 at t = **4 s**. h(4) = 160 − 80 = **80 m**. Symmetry: h = 0 at t = 0 and t = 8, peak midway at t = 4. Completing square: h = 80 − 5(t − 4)², maximum 80 at t = 4.
6. Polynomial: 1 + x + x²/2 + x³/6. At x = 0.5: 1 + 0.5 + 0.125 + 0.020833 = **1.6458**. True 1.6487, error about 0.003 (0.2%). At x = −0.5: 1 − 0.5 + 0.125 − 0.020833 = **0.6042**. True e^(−0.5) ≈ 0.6065, error about 0.002. Similar size; alternating signs make the negative case converge with terms partially cancelling. Both errors shrink fast with one more term (x⁴/24 ≈ 0.0026 at |x| = 0.5).
7. sin(0.3) ≈ 0.3 − 0.027/6 = 0.3 − 0.0045 = **0.2955**. Calculator: sin(0.3) ≈ 0.29552. Error about 0.00002. Using only sin x ≈ x: estimate 0.3, error 0.0045, about 1.5%. The cubic term buys two extra decimal places.
8. P′(q) = −0.02q + 10 = 0 at q = 500, beyond the cap of 300. On [0, 300] profit is still increasing throughout, so actual optimum is at the endpoint **q = 300**, P = −900 + 3000 = **R$2,100/day**. P′(300) = −6 + 10 = **+R$4 per unit**: each extra unit of capacity would add about R$4/day profit. Management reading: expanding capacity (or raising the cap) is worth up to roughly R$4 per unit per day — a price tag on the constraint itself.

## Essay prompts

1. Why is the derivative zero at an interior optimum? Argue from "if it were positive/negative, you could improve", and explain why this argument fails at endpoints and at corners.
2. Explain to a shopkeeper why optimising revenue and optimising profit give different prices, and why being near the optimum is almost as good as being exactly at it (flatness). What does flatness imply for how much effort he should spend fine-tuning price?
3. Physics constantly replaces sin θ with θ for small angles. What would break if textbooks insisted on exactness everywhere — which problems would become unsolvable, and how does the Taylor error term turn an approximation from a guess into an engineering decision?

## Summary

Interior optima occur at critical points (f′ = 0 or undefined); classify by sign change or second derivative, and always check endpoints. Optimisation method: name the quantity and range, reduce to one variable via the constraint, differentiate, classify, answer physically with a size check. Taylor polynomials approximate f near a by matching derivatives, with factorial denominators; eˣ, sin x, cos x series and the small-angle approximations are the standard examples, error controlled by the first omitted term.

**What you can now do:** find and classify critical points, solve box/fence/pricing/profit optimisations including endpoint and capacity cases, and build and error-check Taylor approximations.

**Used later in:** integration as the inverse operation (next sprint), equilibrium and stability in mechanics, and approximation methods throughout physics and engineering.
