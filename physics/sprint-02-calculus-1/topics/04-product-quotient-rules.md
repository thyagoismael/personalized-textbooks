# 4. Product and quotient rules

A shop's daily revenue is price times quantity sold: R = p × q. Both can change. If the price rises slowly while quantity falls fast, revenue's rate of change depends on both rates and both current values. You cannot just multiply the two rates together — that would have units (reais/day per unit) × (units/day), which is not reais/day. The correct rule has two terms, and each term has a plain meaning: revenue changes because price changes on the quantity you sell, plus because quantity changes at the price you charge. This topic makes that precise, and does the same for quotients: density is mass over volume, speed is distance over time, average cost is total cost over units — all ratios of two changing quantities.

## 4.1 The product rule

If f and g are both functions of x, then:

$$ d/dx [f(x)·g(x)] = f′(x)·g(x) + f(x)·g′(x) $$

In words: derivative of the first times the second, plus the first times derivative of the second. Each factor takes its turn changing while the other is held at its current value, and the contributions add.

Why it is true, briefly: the change in the product over a step h is [f(x+h)g(x+h) − f(x)g(x)]. Add and subtract f(x)g(x+h) to split it into [f(x+h) − f(x)]g(x+h) + f(x)[g(x+h) − g(x)]. Divide by h and take the limit: g(x+h) → g(x) (continuity), and the two difference quotients become f′ and g′. The result is f′g + fg′. The geometry matches: a rectangle with sides f and g grows by a strip along each side; the corner piece where both grow is order h² and vanishes in the limit — the same discarding as in Topic 3.

Worked example. f(x) = (x² + 3)(x − 1), the function from Topic 3 exercise 6. Product rule: f′ = (2x)(x − 1) + (x² + 3)(1) = 2x² − 2x + x² + 3 = 3x² − 2x + 3. Same answer as expanding, as it must be. Expanding was possible here; often it is not, or is miserable. The rule works when one factor is not a polynomial at all — Topic 6 will differentiate x·sin x and x·eˣ this way.

Worked example with units. A rectangular plot's length L(t) and width W(t) both grow as a fence line is extended: at some moment L = 40 m growing at 0.5 m/day, W = 25 m growing at 0.2 m/day. Area A = L·W = 1000 m². Rate: A′ = L′W + LW′ = (0.5)(25) + (40)(0.2) = 12.5 + 8 = **20.5 m²/day**. Units: (m/day)(m) = m²/day in each term. Size check over one day: L → 40.5, W → 25.2, area → 1020.6 m², increase 20.6 m². The derivative predicted 20.5; the extra 0.1 is the corner piece 0.5 × 0.2, the h² term. Exactly as the proof said.

> **Misconception:** "The derivative of a product is the product of the derivatives: (fg)′ = f′g′." No, and units alone convict it. If f is in reais and g in units, f′g′ has units (reais/day)·(units/day) if x is time — not reais·units per day. Test with numbers: f = g = x, product x², derivative 2x. f′g′ = 1·1 = 1. Wrong for every x except x = 0.5. The correct rule always has two terms.

## 4.2 The quotient rule

If f and g are functions of x and g(x) ≠ 0:

$$ d/dx [f(x)/g(x)] = [f′(x)·g(x) − f(x)·g′(x)] / [g(x)]² $$

Memory aid: "low d-high minus high d-low, over low squared", where low is the denominator and high the numerator. The order of subtraction matters; reversing it flips the sign.

You do not strictly need a separate rule: f/g = f·g⁻¹, and the product rule plus the chain rule (Topic 5) produce the quotient rule. But the packaged form is faster and less error-prone for explicit fractions, so learn it.

Worked example. Average cost A(q) = C(q)/q with C(q) = 1200 + 6q + 0.02q² from Topic 3. Instead of the quotient rule, note A(q) = 1200/q + 6 + 0.02q, so A′(q) = −1200/q² + 0.02. At q = 100: A′ = −0.12 + 0.02 = −0.10 R$ per unit per unit: average cost is still falling, by about 10 centavos for each extra unit. At q = 300: A′ = −1200/90,000 + 0.02 ≈ −0.0133 + 0.02 = +0.0067: average cost now rising. Minimum average cost where A′ = 0: q² = 1200/0.02 = 60,000, q ≈ 245 units. There A = 1200/245 + 6 + 0.02(245) ≈ 4.90 + 6 + 4.90 = R$15.80. Notice marginal cost at q = 245: C′ = 6 + 0.04(245) = R$15.80. Equal. That is a general theorem: average cost is minimised where marginal cost crosses it — while marginal is below average, it pulls the average down; above, it pushes it up. Same logic as a batting average.

Worked example needing the full rule. f(x) = (2x + 1)/(x² + 3). f′ = [2(x² + 3) − (2x + 1)(2x)]/(x² + 3)² = [2x² + 6 − 4x² − 2x]/(x² + 3)² = (−2x² − 2x + 6)/(x² + 3)². At x = 0: f′ = 6/9 = 2/3. Check numerically: f(0) = 1/3 ≈ 0.3333. f(0.01) = 1.02/3.0001 ≈ 0.33999. Average rate ≈ 0.00666/0.01 = 0.666. Limiting case: as x → ∞, f → 0 like 2/x, and f′ ≈ −2x²/x⁴ = −2/x², matching the derivative of 2/x. The formula behaves correctly at the extremes.

## 4.3 Choosing the tool

Three habits prevent most errors. First, simplify before differentiating when simplification is easy: (x² − 1)/(x − 1) is x + 1 for x ≠ 1, derivative 1; the quotient rule also works but invites algebra slips. Second, when a quotient is a polynomial divided by a single power, split it into terms: (x³ + 2x)/x = x² + 2. Third, after differentiating, check with a number: evaluate f′ at a point and compare with a small-step average rate. Thirty seconds of checking catches sign flips, which are the quotient rule's favourite failure.

| Situation | Tool |
|---|---|
| Two changing factors multiplied | Product rule: f′g + fg′ |
| Ratio of two changing quantities | Quotient rule: (f′g − fg′)/g² |
| Fraction that simplifies | Simplify first, then differentiate |
| Polynomial over a single power of x | Split into terms, power rule |
| Constant times function | Constant multiple rule (Topic 3), not product rule |

## Exercises

1. Differentiate using the product rule: (a) f(x) = (3x² + 1)(x⁴ − 2x). (b) g(x) = x²(x³ + 5). Check (b) by expanding.
2. Differentiate using the quotient rule: (a) f(x) = (x + 4)/(x − 2). (b) g(x) = x²/(x + 1). Evaluate each derivative at x = 0 and check one numerically.
3. Revenue R = p·q. At some moment price p = R$50 falling at R$2/day, quantity q = 200 units/day rising at 10 units/day per day. Find R and dR/dt. Interpret each term. Is revenue rising or falling?
4. A tank's water mass m(t) and volume V(t) both change as it is filled with salty water. Density ρ = m/V. At one moment m = 1000 kg growing at 20 kg/min, V = 1.0 m³ growing at 0.018 m³/min. Find ρ and dρ/dt with units. Is density rising or falling? Sanity-check the sign.
5. Simplify first, then differentiate: (a) f(x) = (x² − 9)/(x + 3). (b) g(x) = (2x³ + 6x)/x. State any excluded x values.
6. Average cost A(q) = (800 + 4q + 0.01q²)/q. Find A′(q) (split into terms first), the q minimising average cost, and marginal cost at that q. Confirm they match.
7. A student writes d/dx [(x²)(x³)] = (2x)(3x²) = 6x³. Give the correct derivative two ways (product rule; simplify first) and state the student's error in one sentence.
8. Power in a resistor: P = V²/R. Voltage V(t) rises while resistance R(t) also rises as the resistor heats. At one moment V = 12 V, dV/dt = 0.5 V/s, R = 6 Ω, dR/dt = 0.1 Ω/s. Find P and dP/dt. Which effect wins?

## Solutions

1. (a) f′ = (6x)(x⁴ − 2x) + (3x² + 1)(4x³ − 2) = 6x⁵ − 12x² + 12x⁵ − 6x + 4x³ − 2 = **18x⁵ + 4x³ − 12x² − 6x − 2**. (b) Product rule: 2x(x³ + 5) + x²(3x²) = 2x⁴ + 10x + 3x⁴ = **5x⁴ + 10x**. Expanding: x⁵ + 5x², derivative 5x⁴ + 10x.
2. (a) f′ = [1·(x − 2) − (x + 4)·1]/(x − 2)² = **−6/(x − 2)²**. f′(0) = −6/4 = **−1.5**. Check: f(0) = −2. f(0.01) = 4.01/(−1.99) ≈ −2.01508. Average rate ≈ −0.01508/0.01 = −1.508 ≈ −1.5. (b) g′ = [2x(x + 1) − x²·1]/(x + 1)² = **(x² + 2x)/(x + 1)²**. g′(0) = **0**.
3. R = 50 × 200 = **R$10,000/day**. dR/dt = p′q + pq′ = (−2)(200) + (50)(10) = −400 + 500 = **+R$100/day per day**. Term 1: price falling costs R$400/day of revenue rate on current quantity. Term 2: quantity rising adds R$500/day at current price. Net: revenue still rising, slowly. Units: (R$/day)(units/day) and (R$)(units/day/day) — both R$·units/day², matching dR/dt where R is R$/day. (Careful bookkeeping; the structure f′g + fg′ is what matters.)
4. ρ = 1000/1.0 = **1000 kg/m³**. Quotient rule: dρ/dt = (m′V − mV′)/V² = (20 × 1.0 − 1000 × 0.018)/1.0 = 20 − 18 = **+2 kg/m³ per minute**. Density rising slowly. Sanity: inflow adds 20 kg in 0.018 m³, an inflow density of about 1111 kg/m³, saltier than the tank's 1000, so density must rise.
5. (a) (x − 3)(x + 3)/(x + 3) = x − 3 for x ≠ −3. f′ = **1** (x ≠ −3). (b) 2x² + 6 for x ≠ 0. g′ = **4x** (x ≠ 0).
6. A(q) = 800/q + 4 + 0.01q. A′(q) = −800/q² + 0.01. Zero at q² = 80,000, **q ≈ 283 units**. A(283) ≈ 800/283 + 4 + 2.83 ≈ 2.83 + 4 + 2.83 = **R$9.66**. Marginal cost C′(q) = 4 + 0.02q, at q = 283: 4 + 5.66 = **R$9.66**. Equal, as the theorem requires.
7. Product rule: 2x·x³ + x²·3x² = 2x⁴ + 3x⁴ = **5x⁴**. Simplify: x²·x³ = x⁵, derivative **5x⁴**. The student multiplied the derivatives instead of letting each factor change in turn and adding the contributions.
8. P = 144/6 = **24 W**. Write P = V²·R⁻¹ or use quotient rule on V²/R: dP/dt = [2V·V′·R − V²·R′]/R² = [2(12)(0.5)(6) − 144(0.1)]/36 = [72 − 14.4]/36 = 57.6/36 = **1.6 W/s**. Power rising: the voltage effect (+72 in the numerator) beats the heating-resistance effect (−14.4). Units W/s.

## Essay prompts

1. Why does the product rule have two terms instead of one? Explain using the growing rectangle, and say what the discarded corner piece represents and why the limit is allowed to discard it.
2. Explain to a shopkeeper why average cost falls while marginal cost is below it and rises once marginal cost is above it, using a batting-average or grade-average analogy. Why is the cheapest average cost exactly where the two are equal?
3. What would break if the quotient rule's subtraction were reversed — that is, if everyone used (fg′ − f′g)/g²? Construct a physical example (density, average cost, speed) where the wrong sign would tell you the opposite of the truth, and show the contradiction.

## Summary

Products differentiate as f′g + fg′: each factor changes in turn, contributions add. Quotients differentiate as (f′g − fg′)/g², order matters. Simplify before differentiating when you can, and check with a numeric small-step rate. Average cost is minimised where marginal cost crosses it. Units convict the false rule (fg)′ = f′g′ immediately.

**What you can now do:** differentiate products and quotients, interpret each term physically, compute rates for revenue, density, and power from component rates, and find minimum average cost.

**Used later in:** chain rule combinations (Topic 5), trig/exp/log products (Topic 6), related rates (Topic 7), and momentum/energy rates in dynamics.
