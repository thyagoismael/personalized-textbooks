# 3. Differentiation rules: power, sum, constant multiple

Computing every derivative from the limit definition would work, and would waste your life. The stone fell as 5t² and its velocity came out 10t. A thrown ball's height 20t − 5t² will have velocity 20 − 10t. Patterns are visible: the exponent comes down as a multiplier and drops by one. This topic turns those patterns into rules, proves the main one once, and then lets you differentiate any polynomial in seconds. The rules are not tricks. Each is the limit definition, done once in general so you never redo it.

## 3.1 The power rule

For any constant exponent n:

$$ d/dx [xⁿ] = n xⁿ⁻¹ $$

The notation d/dx [ ... ] means "the derivative with respect to x of ...". It is the same operation as the prime in f′(x), written to name the variable. In physics you will see dv/dt, dE/dx, dQ/dt constantly. Read d/dx as one symbol, an operator: feed it a function, it returns the derivative function.

Examples. d/dx [x²] = 2x. d/dx [x³] = 3x². d/dx [x⁵] = 5x⁴. d/dx [x] = 1·x⁰ = 1: the line y = x has slope 1 everywhere, correct. d/dx [1] = d/dx [x⁰] = 0: a constant does not change, derivative zero. The rule also covers fractional and negative exponents. √x is x^(1/2), so d/dx [√x] = (1/2)x^(−1/2) = 1/(2√x). And 1/x is x⁻¹, so d/dx [1/x] = −x⁻² = −1/x². Check that one physically: pressure P = k/V falls as volume grows, and falls fastest when V is small. The derivative −k/V² is negative and large in magnitude for small V. Correct behaviour.

Why the rule is true, for whole-number n: (x + h)ⁿ expands as xⁿ + n xⁿ⁻¹ h + terms with h² or higher. Subtract xⁿ, divide by h: n xⁿ⁻¹ + terms still containing h. Limit h → 0 kills the extra terms, leaving n xⁿ⁻¹. That is the whole proof idea. The h² terms are why tangent approximations have small errors: they are what the limit discards.

> **Misconception:** "d/dx [x²] = 2x, so d/dx [2ˣ] = x·2ˣ⁻¹ by the same rule." No. The power rule is for a variable base with a constant exponent. In 2ˣ the base is constant and the exponent varies — a different family, handled in Topic 6. Mixing them is one of the most common calculus errors. Ask first: what is varying, base or exponent?

## 3.2 Constant multiple and sum rules

**Constant multiple rule:** d/dx [c·f(x)] = c·f′(x). Scaling a function scales its rate by the same factor. If a tank fills twice as fast at every moment, its volume function is doubled and so is its derivative. Example: d/dx [5t²] = 5·2t = 10t — the falling stone again, now in one line.

**Sum rule:** d/dx [f(x) + g(x)] = f′(x) + g′(x). Rates add. If volume changes due to inflow and outflow separately, total rate is inflow rate plus outflow rate (with signs). Difference rule is the same with a minus sign.

Together these three rules differentiate any polynomial term by term. Worked example. Position s(t) = 2t³ − 6t² + 4t − 7 metres. Velocity v(t) = s′(t) = 6t² − 12t + 4 m/s. Acceleration a(t) = v′(t) = 12t − 12 m/s². At t = 0: position −7 m (7 m behind the chosen origin — origins are choices), velocity 4 m/s, acceleration −12 m/s². At t = 1: v = 6 − 12 + 4 = −2 m/s, moving backward; a = 0, velocity momentarily not changing. At t = 2: v = 24 − 24 + 4 = 4 m/s forward again. Checks: units descend m, m/s, m/s² as they must. Limiting case: for large t the 2t³ term dominates position and 6t² dominates velocity — consistent, since differentiating the dominant term gives the dominant rate.

Worked example with roots and reciprocals. f(x) = 3√x − 4/x + 2x². Rewrite: 3x^(1/2) − 4x⁻¹ + 2x². Differentiate: 3·(1/2)x^(−1/2) − 4·(−1)x⁻² + 4x = 3/(2√x) + 4/x² + 4x. At x = 1: 1.5 + 4 + 4 = 9.5. Numerical check: f(1) = 3 − 4 + 2 = 1. f(1.01) = 3(1.00499) − 4/1.01 + 2(1.0201) = 3.01496 − 3.96040 + 2.0402 = 1.09476. Average rate over 0.01: 9.476, close to 9.5 and slightly below, as expected since the rate itself is changing. The rewrite step — roots and reciprocals into powers — is where most errors happen. Do it explicitly, every time, until it is automatic.

## 3.3 What these rules mean: marginal quantities

Economics and shopkeeping use derivatives under another name: **marginal** cost is the derivative of total cost with respect to quantity — the cost of one more unit, approximately, at the current production level. If total cost is C(q) = 500 + 8q + 0.01q² reais, marginal cost is C′(q) = 8 + 0.02q. At q = 100, C′ = R$10 per unit. The actual cost of the 101st unit is C(101) − C(100) = (500 + 808 + 102.01) − (500 + 800 + 100) = 1410.01 − 1400 = R$10.01. The derivative approximates the one-unit change, with error from the curvature term. For large q the approximation is excellent; that is why marginal analysis works. The constant 500 — fixed cost — vanishes under differentiation. Fixed costs do not affect the cost of one more unit. That sentence, obvious once seen, decides real pricing arguments.

Similarly, marginal revenue, marginal profit. Profit P(q) = R(q) − C(q) is maximised where P′(q) = 0, i.e. where marginal revenue equals marginal cost. Topic 8 develops this. Note the structure is identical to physics: a quantity, its rate, the rate zero at an extreme.

## 3.4 A table to keep

| f(x) | f′(x) | Note |
|---|---|---|
| c (constant) | 0 | no change |
| x | 1 | slope of y = x |
| x² | 2x | |
| x³ | 3x² | |
| xⁿ | n xⁿ⁻¹ | power rule |
| √x = x^(1/2) | 1/(2√x) | rewrite first |
| 1/x = x⁻¹ | −1/x² | rewrite first |
| c·f(x) | c·f′(x) | constant multiple |
| f(x) + g(x) | f′(x) + g′(x) | sum rule |

## Exercises

1. Differentiate: (a) f(x) = 4x³ − 2x + 9. (b) g(t) = 7t⁵ − 3t² + t. (c) h(x) = x⁴/2 − x³/3.
2. Differentiate f(x) = 6√x + 5/x − 3x². Evaluate f′(1) and check numerically with h = 0.01.
3. Position s(t) = t³ − 9t² + 24t metres. Find v(t) and a(t). When is velocity zero? What is acceleration at those times?
4. Total cost C(q) = 1200 + 6q + 0.02q². Find marginal cost at q = 50 and q = 200. Compute the exact cost of the 51st unit and compare with marginal cost at q = 50.
5. A ball's height is h(t) = 30t − 5t² metres. Find velocity and acceleration functions. When does it reach maximum height, and what is that height? When does it land, and with what velocity?
6. Differentiate f(x) = (x² + 3)(x − 1) by first expanding. Then check f′(2) numerically.
7. The volume of a cube of side x is V = x³. Find dV/dx and interpret it geometrically: if the side grows by a small amount dx, why is the volume increase approximately 3x² dx? (Hint: three faces grow.)
8. A student differentiates f(x) = 3ˣ as f′(x) = x·3ˣ⁻¹, and g(x) = x³ as g′(x) = 3x². Which is right, which is wrong, and what question distinguishes the two cases?

## Solutions

1. (a) f′(x) = **12x² − 2**. (b) g′(t) = **35t⁴ − 6t + 1**. (c) h′(x) = **2x³ − x²**. Constants vanish; each exponent comes down and drops by one.
2. Rewrite: 6x^(1/2) + 5x⁻¹ − 3x². f′(x) = 3/√x − 5/x² − 6x. f′(1) = 3 − 5 − 6 = **−8**. Check: f(1) = 6 + 5 − 3 = 8. f(1.01) = 6(1.00499) + 5/1.01 − 3(1.0201) = 6.02993 + 4.95050 − 3.0603 = 7.92013. Average rate: (7.92013 − 8)/0.01 = −7.987 ≈ −8.
3. v(t) = **3t² − 18t + 24** m/s. a(t) = **6t − 18** m/s². v = 0: divide by 3, t² − 6t + 8 = 0, (t − 2)(t − 4) = 0, **t = 2 s and t = 4 s**. a(2) = −6 m/s² (still decelerating through the stop — it will reverse). a(4) = +6 m/s². Velocity zero does not mean acceleration zero.
4. C′(q) = 6 + 0.04q. At q = 50: **R$8/unit**. At q = 200: **R$14/unit**. Exact 51st unit: C(51) − C(50) = [1200 + 306 + 52.02] − [1200 + 300 + 50] = 1558.02 − 1550 = **R$8.02**. Marginal cost R$8 approximates it; error R$0.02 from curvature.
5. v(t) = **30 − 10t** m/s. a(t) = **−10 m/s²** (gravity, constant). Maximum when v = 0: **t = 3 s**, h(3) = 90 − 45 = **45 m**. Lands when h = 0: t(30 − 5t) = 0, **t = 6 s** (ignoring t = 0). v(6) = 30 − 60 = **−30 m/s**: lands as fast as it was thrown, downward. Symmetry check.
6. Expand: (x² + 3)(x − 1) = x³ − x² + 3x − 3. f′(x) = **3x² − 2x + 3**. f′(2) = 12 − 4 + 3 = **11**. Check: f(2) = (7)(1) = 7. f(2.01) = (4.0401 + 3)(1.01) = 7.0401 × 1.01 = 7.11050. Average rate: 0.11050/0.01 = 11.05 ≈ 11. (Topic 4 gives a rule that avoids expanding.)
7. dV/dx = **3x²**. Geometrically: growing the side by dx adds a slab of thickness dx on each of three faces (length, width, height directions), each slab volume x²·dx, total ≈ 3x² dx, plus thin edge and corner pieces of order dx² and dx³ that vanish in the limit. Units: m³ per m = m², an area — correct for "volume per unit side growth".
8. g is right: x³ has variable base, constant exponent, power rule applies. f is wrong: 3ˣ has constant base, variable exponent. The distinguishing question: **what is varying — the base or the exponent?** Topic 6 gives d/dx [3ˣ] = 3ˣ ln 3.

## Essay prompts

1. Why does the fixed cost vanish when you differentiate total cost, and why is that the correct answer to "what does one more unit cost?" rather than a mathematical accident? When would fixed costs still matter for a decision?
2. Explain to a shopkeeper what marginal cost means and why it can rise as he produces more, even though his average cost per unit might be falling at the same time. Can both happen at once? Give numbers.
3. The power rule discards terms containing h² and higher. What do those terms represent physically in the tangent-line approximation, and what would break if a function's difference quotient had no such small terms — that is, if every function were exactly linear near each point?

## Summary

The power rule d/dx [xⁿ] = n xⁿ⁻¹, the constant-multiple rule, and the sum rule differentiate any polynomial, and — after rewriting roots and reciprocals as powers — much more. Each rule is the limit definition done once in general. Derivatives of cost are marginal costs; fixed costs vanish because they do not change. Always ask what varies: base or exponent.

**What you can now do:** differentiate polynomials, roots, and reciprocals term by term; get velocity and acceleration from position; compute and interpret marginal cost; check a derivative numerically.

**Used later in:** product, quotient, and chain rules (Topics 4–5), optimisation (Topic 8), and all of kinematics (PHYS-003).
