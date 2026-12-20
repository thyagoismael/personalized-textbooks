# 5. Chain rule

A pump fills a spherical tank. You control the pump: radius of the water sphere grows at some rate. You care about volume. Volume depends on radius, radius depends on time. Two dependencies chained together. Or: a price depends on quantity demanded, quantity depends on the month. Or in physics, constantly: position depends on angle, angle depends on time; energy depends on speed, speed depends on time. Whenever a quantity is a **composition** — a function of a function — the derivative is a product of the two rates. That is the chain rule, and it is the most used rule in applied calculus.

## 5.1 Composition and the rule

A **composite function** applies one function inside another: y = f(g(x)). The inner function g turns x into an intermediate quantity u = g(x); the outer function f turns u into y. Example: y = (x² + 1)³. Inner: u = x² + 1. Outer: y = u³.

**Chain rule:** if y = f(u) and u = g(x), then

$$ dy/dx = (dy/du) · (du/dx) $$

Equivalently, d/dx [f(g(x))] = f′(g(x)) · g′(x): derivative of the outer function, evaluated at the inner value, times derivative of the inner function. The Leibniz notation dy/dx = (dy/du)(du/dx) looks like cancelling du. It is not literally fraction cancellation — derivatives are limits, not fractions — but the notation is designed so the rule is easy to remember, and the units really do cancel: if y is in litres, u in metres, x in seconds, then dy/du is litres per metre, du/dx is metres per second, product is litres per second. Units are the fastest check that you chained the right quantities.

Why it is true, in one paragraph: a small change Δx produces Δu ≈ g′(x)Δx (tangent approximation, Topic 2). That Δu produces Δy ≈ f′(u)Δu. Substituting, Δy ≈ f′(u)g′(x)Δx, so Δy/Δx ≈ f′(u)g′(x), and the approximation becomes exact in the limit. Rates multiply because each stage scales the change it receives.

Worked example. y = (x² + 1)³. Outer derivative: 3u² = 3(x² + 1)². Inner derivative: 2x. So dy/dx = 3(x² + 1)² · 2x = **6x(x² + 1)²**. At x = 1: 6·1·4 = 24. Numerical check: y(1) = 8. y(1.01) = (2.0201)³ ≈ 8.2437. Average rate ≈ 0.2437/0.01 = 24.37, close to 24, slightly above because the rate grows over the interval. Note what did *not* happen: nobody expanded (x²+1)³ into x⁶ + 3x⁴ + 3x² + 1, though that also works here (derivative 6x⁵ + 12x³ + 6x = 6x(x⁴ + 2x² + 1) = 6x(x²+1)² — same). For (x² + 1)¹⁰⁰ expansion is absurd; the chain rule is one line. For √(x² + 1) expansion is impossible; chain rule still one line.

## 5.2 The general pattern: outer derivative, keep the inside

Most chain-rule work has the form: some outer operation applied to an inner expression. The procedure is always: differentiate the outer operation as if the inside were a single variable, leave the inside untouched, then multiply by the derivative of the inside.

| Form | Derivative |
|---|---|
| [g(x)]ⁿ | n [g(x)]ⁿ⁻¹ · g′(x) |
| √(g(x)) | g′(x) / (2√(g(x))) |
| 1/g(x) | −g′(x) / [g(x)]² |
| sin(g(x)) | cos(g(x)) · g′(x) (Topic 6) |
| e^(g(x)) | e^(g(x)) · g′(x) (Topic 6) |
| ln(g(x)) | g′(x) / g(x) (Topic 6) |

Worked example. y = √(3x² + 4). Derivative: (6x)/(2√(3x² + 4)) = 3x/√(3x² + 4). At x = 2: 6/√16 = 6/4 = 1.5. Check: y(2) = 4. y(2.01) = √(3 × 4.0401 + 4) = √16.1203 ≈ 4.01501. Average rate ≈ 1.501. Limiting case: as x → ∞, derivative → 3x/(√3 x) = √3 ≈ 1.73. Makes sense: for large x, √(3x² + 4) ≈ √3 x, a line of slope √3.

Worked example, physics. Kinetic energy E = (1/2) m v², with v depending on time. dE/dt = (1/2)m · 2v · dv/dt = m v a, where a = dv/dt is acceleration. So power delivered to a mass equals m·v·a. Also force F = m a, so dE/dt = F·v: power equals force times velocity. Two famous formulas, one chain rule. Units: kg · (m/s) · (m/s²) = kg·m²/s³ = watts.

> **Misconception:** "d/dx [(x² + 1)³] = 3(x² + 1)², done — I used the power rule." No: that is only the outer derivative. You forgot to multiply by the derivative of the inside, 2x. Forgetting the inner derivative is *the* chain-rule error. Defence: every time you differentiate a composite, say out loud "times derivative of the inside" before writing the answer.

## 5.3 Chains of more than two, and combined rules

Chains can be longer: y = √(sin(x²)) is three layers. Differentiate outside-in, multiplying by each layer's derivative: (1/(2√(sin(x²)))) · cos(x²) · 2x. Topic 6 supplies the sine derivative; the structure is already clear. Real problems also combine rules: product of composites, quotient of composites. The discipline is to identify the *outermost* operation first. In y = x²·√(x + 1), the outermost operation is a product: use the product rule, and inside it the chain rule for the square root. In y = √(x²·(x+1)), outermost is the root: chain rule first. Naming the outermost operation before touching anything prevents most structural errors.

Worked example. y = (2x + 1)⁵(x − 3)². Outermost: product. y′ = 5(2x + 1)⁴·2·(x − 3)² + (2x + 1)⁵·2(x − 3)·1 = 10(2x + 1)⁴(x − 3)² + 2(2x + 1)⁵(x − 3). Factor 2(2x + 1)⁴(x − 3): y′ = 2(2x + 1)⁴(x − 3)[5(x − 3) + (2x + 1)] = 2(2x + 1)⁴(x − 3)(7x − 14) = 14(2x + 1)⁴(x − 3)(x − 2). Factored form is more useful than expanded: it shows y′ = 0 at x = 3 (double root of y) and x = 2, information Topic 8 will exploit. Leaving answers factored is a professional habit.

## 5.4 Rates through a chain: the physical reading

Return to the spherical tank. V = (4/3)π r³. dV/dr = 4π r² — which is the sphere's surface area, and that is not a coincidence: growing the radius by dr adds a shell of area 4π r² and thickness dr. If r = 0.5 m and dr/dt = 0.01 m/min (radius growing 1 cm per minute), then dV/dt = 4π(0.25)(0.01) = 0.01π ≈ 0.0314 m³/min, about 31 litres per minute. Units: m² × m/min = m³/min. Topic 7 (related rates) is built entirely on this move: write the geometric relation, differentiate both sides with respect to time using the chain rule, insert the known values.

The chain rule is also why units and scaling arguments work. If y scales as u² and u scales as x³, then y scales as x⁶, and relative rates add with weights: (1/y)dy/dx = 2(1/u)du/dx... The percentage version: if a quantity is a product of powers, its percentage growth rate is the weighted sum of the factors' percentage growth rates. A shopkeeper whose revenue is price × quantity: revenue grows about 5% if price grows 2% and quantity grows 3%. That is the chain and product rules wearing percentages.

## Exercises

1. Differentiate: (a) y = (3x − 2)⁴. (b) y = (x² + 5x)³. (c) y = √(x² + 9). Evaluate each at x = 0 or x = 1 as convenient and check one numerically.
2. Differentiate y = 1/(x² + 1) two ways: as (x² + 1)⁻¹ with the chain rule, and with the quotient rule. Confirm agreement.
3. A circular oil slick spreads: radius r(t) metres, area A = π r². At one moment r = 10 m and dr/dt = 0.3 m/min. Find dA/dt with units. If dr/dt stays constant, is dA/dt constant? Why?
4. Differentiate y = x³(x² + 1)⁴, leaving the answer factored. Find where y′ = 0.
5. Temperature in a rod: T(x) = 100/(x + 1) °C at distance x metres from a heater. A sensor moves away from the heater at dx/dt = 0.2 m/s, currently at x = 3 m. How fast is the sensor's temperature changing? Sign and units.
6. Differentiate y = ((x + 1)² + 2)³ (two layers of composition). Evaluate y′(0) and check numerically.
7. Energy E = (1/2) k x² stored in a spring, x = extension. The spring is being stretched, x currently 0.10 m, dx/dt = 0.02 m/s, k = 500 N/m. Find dE/dt. Then compute spring force F = k x and F·(dx/dt), and compare.
8. A student differentiates y = √(4x + 1) as y′ = 1/(2√(4x + 1)). Find the correct derivative, evaluate both at x = 2, and check numerically which is right. Name the error.

## Solutions

1. (a) y′ = 4(3x − 2)³·3 = **12(3x − 2)³**. (b) y′ = 3(x² + 5x)²·(2x + 5). (c) y′ = **x/√(x² + 9)**. Check (c) at x = 4: y′ = 4/5 = 0.8. y(4) = 5. y(4.01) = √(16.0801 + 9) = √25.0801 ≈ 5.00801. Average rate ≈ 0.801.
2. Chain: y = (x² + 1)⁻¹, y′ = −1·(x² + 1)⁻²·2x = **−2x/(x² + 1)²**. Quotient: [0·(x² + 1) − 1·2x]/(x² + 1)² = −2x/(x² + 1)². Identical.
3. dA/dt = 2π r · dr/dt = 2π(10)(0.3) = **6π ≈ 18.8 m²/min**. Not constant: dA/dt is proportional to r, which grows. Constant radius growth means accelerating area growth — the slick's edge is longer, so each minute adds a longer ring. Units m × m/min = m²/min.
4. Product rule with chain inside: y′ = 3x²(x² + 1)⁴ + x³·4(x² + 1)³·2x = 3x²(x² + 1)⁴ + 8x⁴(x² + 1)³ = x²(x² + 1)³[3(x² + 1) + 8x²] = **x²(x² + 1)³(11x² + 3)**. y′ = 0 only at **x = 0** (other factors never zero for real x). So y is increasing everywhere except momentarily flat at 0.
5. dT/dx = −100/(x + 1)². At x = 3: −100/16 = −6.25 °C/m. Chain: dT/dt = (dT/dx)(dx/dt) = (−6.25)(0.2) = **−1.25 °C/s**. Temperature falling as sensor moves away. Units: (°C/m)(m/s) = °C/s.
6. Outer: 3((x + 1)² + 2)². Middle derivative: 2(x + 1). Inner: 1. y′ = **6(x + 1)((x + 1)² + 2)²**. y′(0) = 6·1·(1 + 2)² = 6·9 = **54**. Check: y(0) = (1 + 2)³ = 27. y(0.01) = ((1.01)² + 2)³ = (3.0201)³ ≈ 27.546. Average rate ≈ 0.546/0.01 = 54.6 ≈ 54.
7. dE/dt = k x · dx/dt (chain: derivative of (1/2)k x² w.r.t. x is k x, times dx/dt) = 500 × 0.10 × 0.02 = **1.0 W**. Force F = 500 × 0.10 = 50 N. F·(dx/dt) = 50 × 0.02 = **1.0 W**. Equal: power in = force × speed of the point of application, as with kinetic energy in the text.
8. Correct: y′ = (1/(2√(4x + 1)))·4 = **2/√(4x + 1)**. At x = 2: correct 2/3 ≈ 0.667; student's 1/6 ≈ 0.167. Numerical: y(2) = 3. y(2.01) = √9.04 ≈ 3.00666. Average rate ≈ 0.666. The correct derivative wins. Error: forgot to multiply by the derivative of the inside (4).

## Essay prompts

1. Why do rates multiply in a chain rather than add? Use the tank or the temperature sensor, and explain in terms of small changes: what does each stage do to a change it receives?
2. Explain to a shopkeeper why revenue growth percentage is approximately price growth percentage plus quantity growth percentage, and when that approximation would mislead him.
3. The notation dy/dx = (dy/du)(du/dx) looks like cancelling fractions but derivatives are not fractions. What would break if you treated every derivative as a literal fraction — find or construct a case (hint: second derivatives) where fraction-style cancellation gives a wrong answer.

## Summary

For a composition y = f(g(x)), the derivative is f′(g(x))·g′(x): outer derivative with the inside untouched, times derivative of the inside. Rates multiply; units cancel accordingly. Identify the outermost operation first, combine with product/quotient rules as needed, and leave answers factored when the factors carry information. Forgetting the inner derivative is the standard error — say the words every time.

**What you can now do:** differentiate composites of any depth, combine chain with product/quotient rules, and compute a rate through a chain of dependencies with correct units.

**Used later in:** trig/exp/log derivatives of composites (Topic 6), implicit differentiation and related rates (Topic 7), and every physics formula where one variable depends on another through an intermediate.
