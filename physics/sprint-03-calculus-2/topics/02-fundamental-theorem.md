# 2. The fundamental theorem of calculus

Topic 1 estimated distance from speed by slicing. That works, but it is slow and approximate. Here is the shortcut, and it is one of the great results of mathematics: if you know a function whose derivative is the speed, then distance is just that function evaluated at the end minus at the start. Accumulation and rate-of-change undo each other. This is the **fundamental theorem of calculus** (FTC). It turns integration from adding millions of slices into reversing a derivative — a skill you already have from PHYS-002.

## 2.1 Antiderivatives: derivatives in reverse

An **antiderivative** of f is a function F whose derivative is f: F′(x) = f(x). Example: f(x) = 2x. F(x) = x² works, since d/dx[x²] = 2x. So does x² + 5, and x² − 100. Adding a constant does not change the derivative. So antiderivatives come in families, written with **+ C**, the **constant of integration**:

$$ ∫ 2x dx = x² + C $$

This is the **indefinite integral**: no limits, answer is a family of functions. Compare: definite integral (Topic 1) has limits and gives a number. Same symbol, different object. The dx tells you the variable.

The constant C is not decoration. Physically it is the starting value: position at time zero, charge already on the capacitor, money already in the account. The rate alone cannot tell you where you started.

> **Misconception:** "Forgetting + C is a small slip." It is losing information: the whole family collapses to one member. When a problem gives an initial condition ("starts at 5 m"), C is exactly what that condition determines. Dropping it makes initial-condition problems unsolvable.

## 2.2 The theorem, both parts

**Part 1 (accumulation is an antiderivative).** Define A(x) = ∫_a^x f(t) dt: accumulation from a up to a moving endpoint x. Then A′(x) = f(x). Reason in one line: increasing x by a tiny Δx adds one thin slice of area ≈ f(x)·Δx, so A grows at rate f(x). The derivative of the accumulation is the rate being accumulated. Obvious once seen; that is why it is fundamental.

**Part 2 (evaluation).** If F is any antiderivative of f, then:

$$ ∫_a^b f(x) dx = F(b) − F(a) $$

The C cancels: (F(b) + C) − (F(a) + C) = F(b) − F(a). Net accumulation depends only on endpoints of any antiderivative.

Worked example. Distance for the cart of Topic 1, v = 2t from t = 0 to 4. Antiderivative of 2t is t². Distance = 4² − 0² = 16 m. Exact, in one line, matching the Riemann estimate. Check units: v in m/s, t in s, t² here carries m because the "2" carries m/s². In physics problems, coefficients carry units; the algebra does not show them, but they are there.

Worked example. ∫₀² (x² + 1) dx. Antiderivative: x³/3 + x. Evaluate: (8/3 + 2) − (0 + 0) = 14/3 ≈ 4.67. Size check: integrand runs from 1 to 5 over width 2, average maybe 2.3, area ≈ 4.6.

## 2.3 The basic antiderivative table

Reverse the derivative rules you know. Each line can be verified by differentiating the right side — do that whenever unsure. That check is free and catches most errors.

| f(x) | ∫ f(x) dx |
|---|---|
| xⁿ (n ≠ −1) | xⁿ⁺¹/(n+1) + C |
| 1/x | ln\|x\| + C |
| eˣ | eˣ + C |
| sin x | −cos x + C |
| cos x | sin x + C |
| 1/(1 + x²) | arctan x + C |
| 1/√(1 − x²) | arcsin x + C |
| k (constant) | k x + C |

The power rule deserves attention: raise the exponent by 1, divide by the new exponent. ∫x³ dx = x⁴/4 + C. ∫√x dx = ∫x^(1/2) dx = x^(3/2)/(3/2) = (2/3)x^(3/2) + C. The exception n = −1 is real: x⁻¹ integrates to ln|x|, not to x⁰/0. The logarithm exists, in a sense, to fill this hole.

Why ln|x| and not ln x: 1/x is defined for negative x too, and d/dx[ln|x|] = 1/x on both sides. The absolute value keeps the domain honest.

> **Misconception:** "∫[f(x)·g(x)] dx = (∫f(x) dx)(∫g(x) dx), like sums." False. Integration splits over addition and constant factors, never over products. Counterexample: ∫x·x dx = ∫x² dx = x³/3, but (∫x dx)² = (x²/2)² = x⁴/4. Different functions. Products need Topic 4 (integration by parts) or Topic 3 (substitution). Similarly ∫[f(x)/g(x)] dx ≠ (∫f(x) dx)/(∫g(x) dx).

## 2.4 Initial conditions: pinning down C

Worked example. A cart has velocity v(t) = 4t + 3 m/s and starts at position s(0) = 5 m. Find s(t) and s(2).

Position is an antiderivative of velocity: s(t) = 2t² + 3t + C. Initial condition: s(0) = C = 5. So s(t) = 2t² + 3t + 5, and s(2) = 8 + 6 + 5 = 19 m. Displacement over the 2 s is 19 − 5 = 14 m, which is also ∫₀² v(t) dt = [2t² + 3t]₀² = 14. Same answer both ways, as the theorem promises.

This pattern — rate given, starting value given, find the quantity — is the skeleton of half of physics: velocity from acceleration, charge from current, temperature from heating rate.

## 2.5 Average value

The **average value** of f on [a, b] is the constant height that would give the same accumulation:

$$ f_avg = (1/(b − a)) ∫_a^b f(x) dx $$

Worked example. Average of x² on [0, 3]: integral is [x³/3]₀³ = 9, width 3, average = 3. Plausible: x² runs 0 to 9 but spends more of the interval at low values, so average 3, below the midpoint value 2.25? No — above 2.25, because x² curves upward and the high end pulls hard. The check is "between min and max, pulled toward where the function is large": 3 passes.

Average power, average speed (total distance over total time — note: not the average of two speedometer readings unless time-weighted), RMS voltage in AC circuits: all are this definition.

Worked example, average value with units. A heater's power over an hour is P(t) = 2 + sin(2πt) kW, t in hours. Energy in one hour: ∫₀¹ P(t) dt = [2t − cos(2πt)/(2π)]₀¹ = 2 − 1/(2π) + 1/(2π) = **2 kWh**. Average power is 2 kW: the sinusoidal part integrates to zero over a full period, as signed areas cancel. This is why AC average power calculations separate the constant term from oscillating terms, and why a wattmeter averaging over whole cycles reads cleanly. Limiting check: if the sine amplitude were larger than 2, power would go negative part of the cycle — a heater cannot do that, so the model would be unphysical before any integral was computed. Models have domains; integrals do not rescue them.

## Exercises

1. Find ∫(3x² − 4x + 5) dx, then differentiate your answer to verify.
2. Evaluate ∫₀² (x² + 1) dx exactly, and give a size check.
3. Evaluate ∫₁⁴ √x dx.
4. Find ∫(1/x + eˣ − sin x) dx and verify by differentiation.
5. Let F(x) = ∫₀ˣ t³ dt. Find F′(x) without computing F, then compute F(2) exactly.
6. Velocity v(t) = 4t + 3 m/s, s(0) = 5 m. Find s(t), s(2), and the displacement in the first 2 s.
7. Evaluate ∫₋₁¹ x³ dx. Then find the total geometric area between the curve and the axis on [−1, 1]. Explain the difference.
8. Find the average value of x² on [0, 3], and state a plausibility check.

## Solutions

1. **x³ − 2x² + 5x + C**. Derivative: 3x² − 4x + 5.
2. [x³/3 + x]₀² = 8/3 + 2 = **14/3 ≈ 4.67**. Integrand 1 to 5, width 2, average ≈ 2.33, product ≈ 4.67.
3. [(2/3)x^(3/2)]₁⁴ = (2/3)(8 − 1) = **14/3 ≈ 4.67**.
4. **ln|x| + eˣ + cos x + C**. Derivative: 1/x + eˣ − sin x. (Note: ∫−sin x dx = +cos x.)
5. By FTC Part 1, F′(x) = **x³**. F(2) = [t⁴/4]₀² = 16/4 = **4**.
6. s(t) = **2t² + 3t + 5** m. s(2) = **19 m**. Displacement = 19 − 5 = **14 m**.
7. [x⁴/4]₋₁¹ = 1/4 − 1/4 = **0** (odd function, signed areas cancel). Geometric area: 2∫₀¹ x³ dx = 2(1/4) = **1/2**. The integral is net accumulation; area ignores sign.
8. (1/3)[x³/3]₀³ = (1/3)(9) = **3**. Between min 0 and max 9, pulled above the midpoint value 2.25 by the steep rise near x = 3.

## Essay prompts

1. Why must the constant C cancel in a definite integral, in physical terms? What does C represent, and why can net change not depend on it?
2. What would break if antiderivatives were not unique up to a constant — if two functions with the same derivative could differ by more than a constant?
3. Explain to a shopkeeper why knowing the rate at which his stock sells, plus today's stock, tells him the stock on any future day — and what extra information he needs that the rate alone does not give.

## Summary

An antiderivative reverses a derivative and carries a constant C, the starting value. FTC Part 1: the derivative of an accumulation is the rate. Part 2: ∫_a^b f(x) dx = F(b) − F(a) for any antiderivative F. The basic table reverses known derivatives; verify by differentiating. Average value is accumulation divided by width.

**What you can now do:** integrate polynomials, roots, 1/x, eˣ, sin, cos exactly; evaluate definite integrals; solve rate-plus-initial-condition problems; compute averages.

**Used later in:** all of mechanics and circuits; Topics 3–5 extend the table to harder integrands.
