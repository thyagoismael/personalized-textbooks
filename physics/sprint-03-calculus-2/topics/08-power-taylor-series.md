# 8. Power series and Taylor series

Your calculator computes sin(0.2) instantly. Inside, there is no triangle. There is a polynomial: 0.2 − 0.2³/6 + 0.2⁵/120 − ..., a few terms of an infinite series, accurate to ten digits. A **power series** is an infinite polynomial, Σ cₙ(x − a)ⁿ. A **Taylor series** is the power series built from a function's derivatives at a point a, designed to match the function there to all orders. This is how physics approximates: small-angle pendulum, relativistic corrections, sensor linearisation — all Taylor series truncated after a few terms, with an error you can estimate. It is arguably the most practically important topic in this sprint.

## 8.1 Power series and radius of convergence

A power series Σcₙ(x − a)ⁿ converges for x near the centre a and may diverge far away. The **radius of convergence** R is the distance from a within which it converges (endpoints checked separately). Ratio test usually finds R.

Worked example. Σ(x − 2)ⁿ/3ⁿ. Ratio of successive terms: |x − 2|/3. Converges when |x − 2|/3 < 1, i.e. |x − 2| < 3: R = 3, interval (−1, 5). At endpoints x = 5 and x = −1, terms are 1 and (−1)ⁿ, which do not tend to 0: both diverge. Interval of convergence: (−1, 5).

The geometric series is the master example: 1/(1 − x) = 1 + x + x² + x³ + ... for |x| < 1. At x = 1/2: 1 + 1/2 + 1/4 + ... = 2 = 1/(1 − 1/2). At x = 2 the function equals −1 but the series 1 + 2 + 4 + ... diverges. The series represents the function only inside its radius. Outside, it is not "approximately wrong"; it is meaningless.

> **Misconception:** "If the series comes from the function, it equals the function everywhere." No: equality holds inside the radius of convergence. Using 1 + x + x² for 1/(1−x) at x = 2 gives 7 instead of −1, and more terms make it worse. Approximation has a domain. Respect it.

## 8.2 Taylor and Maclaurin series

If f has derivatives of all orders at a, its **Taylor series** at a is:

$$ f(x) = Σ f⁽ⁿ⁾(a)/n! · (x − a)ⁿ = f(a) + f′(a)(x−a) + f″(a)(x−a)²/2 + ... $$

The case a = 0 is the **Maclaurin series**. Logic: match value, slope, curvature, and every higher derivative at a; near a, the polynomial shadow tracks the function. The factorials come from differentiating (x−a)ⁿ repeatedly.

The standard Maclaurin series — derive each once, then recognise them forever:

| f(x) | Series | Valid for |
|---|---|---|
| eˣ | 1 + x + x²/2! + x³/3! + ... | all x |
| sin x | x − x³/3! + x⁵/5! − ... | all x |
| cos x | 1 − x²/2! + x⁴/4! − ... | all x |
| 1/(1 − x) | 1 + x + x² + x³ + ... | \|x\| < 1 |
| ln(1 + x) | x − x²/2 + x³/3 − ... | −1 < x ≤ 1 |
| √(1 + x) | 1 + x/2 − x²/8 + ... | \|x\| ≤ 1 (endpoints ok) |

Derivation sketch for eˣ: every derivative is eˣ, value 1 at 0, so coefficients are 1/n!. For sin x: derivatives cycle sin, cos, −sin, −cos; values at 0 give 0, 1, 0, −1, ..., hence only odd powers, alternating. ln(1+x) comes from integrating the geometric series for 1/(1+x) term by term — integration and differentiation of power series work term by term inside the radius, another reason they are so useful.

## 8.3 Approximation with error control

Worked example. sin(0.2) with two terms: 0.2 − 0.2³/6 = 0.2 − 0.001333 = 0.198667. True value 0.198669. Error ≈ 2×10⁻⁶, about the size of the first omitted term 0.2⁵/120 ≈ 2.7×10⁻⁶. For alternating series with shrinking terms, error < first omitted term (Topic 7). That bound is the professional habit: never quote an approximation without its error scale.

Worked example. e^0.1 with three terms: 1 + 0.1 + 0.1²/2 = 1.105. True: 1.10517. Error 0.00017, again near the next term 0.1³/6 ≈ 0.000167.

Worked example. ln(1.1): x = 0.1, series 0.1 − 0.005 + 0.000333 = 0.095333. True ln(1.1) = 0.095310. Error 2.3×10⁻⁵ < next term 0.1⁴/4 = 2.5×10⁻⁵.

Worked example, the physics classic. Pendulum: sin θ ≈ θ for small θ (radians). At θ = 0.2 rad (≈ 11.5°), sin θ = 0.19867 versus θ = 0.2: error 0.7%. At θ = 0.5 rad, sin = 0.479 versus 0.5: error 4%. The small-angle approximation is a truncated Taylor series, and now you can state its accuracy instead of hoping. Similarly √(1+x) ≈ 1 + x/2 for small x: √1.04 ≈ 1.02 − 0.0002 = 1.0198 (true 1.019804). And 1/(1+x) ≈ 1 − x, the workhorse of perturbation estimates: a 3% increase in a denominator cuts the result by about 3%.

> **Misconception:** "More terms always means better, wherever you are." Inside the radius, yes, eventually. Outside, more terms diverge harder. Near the boundary, convergence can be so slow that many terms barely help (ln(2) from the alternating harmonic series needs ~1000 terms for 3 decimal places). Choose the centre near your x, check the radius, estimate the error. That trio is the method.

## 8.4 Taylor around a nonzero centre

Worked example. f(x) = x³ around a = 1. f(1) = 1, f′(x) = 3x² so f′(1) = 3, f″(x) = 6x so f″(1) = 6, f‴ = 6. Series: 1 + 3(x−1) + (6/2)(x−1)² + (6/6)(x−1)³ = 1 + 3(x−1) + 3(x−1)² + (x−1)³. Expand to verify: it gives x³ exactly — a polynomial's Taylor series terminates and reproduces it. Centring matters when x is far from 0: approximating ln x near x = 10 uses a Taylor series at a = 10, not the Maclaurin series (which diverges there, since |x| must be... ln(1+x) needs x ≤ 1). In engineering: linearise around the operating point, not around zero. Control theory's small-signal models are exactly first-order Taylor series at an operating point.

## Exercises

1. Write the Maclaurin series for eˣ to four terms and approximate e^0.1. Compare with 1.10517 and estimate the error.
2. Approximate sin(0.2) with two terms. True value 0.198669. Bound the error by the first omitted term.
3. For 1/(1 − x) = 1 + x + x² + ..., state the radius, verify at x = 1/2, and explain x = 2.
4. Approximate ln(1.1) with three terms of ln(1 + x). True value 0.095310. Check the error bound.
5. Approximate cos(0.3) with three terms. True value 0.955336.
6. Find the Taylor series of x³ around a = 1 and verify by expanding.
7. Find radius and interval of convergence of Σ(x − 2)ⁿ/3ⁿ, checking endpoints.
8. Use √(1 + x) ≈ 1 + x/2 − x²/8 to approximate √1.04. True value 1.019804.

## Solutions

1. 1 + x + x²/2 + x³/6; at 0.1: 1 + 0.1 + 0.005 + 0.000167 = **1.105167** (three terms gave 1.105). Error vs 1.10517 is ~3×10⁻⁶ with four terms; next term 0.1⁴/24 ≈ 4×10⁻⁶ bounds it.
2. 0.2 − 0.008/6 = **0.198667**. Error ≈ 2×10⁻⁶ < first omitted term 0.2⁵/120 ≈ 2.7×10⁻⁶.
3. Radius **1** (|x| < 1). x = 1/2: geometric sum 1/(1 − 1/2) = **2**. x = 2: series 1 + 2 + 4 + ... diverges; function value −1 is not represented outside the radius.
4. 0.1 − 0.005 + 0.000333 = **0.095333**. Error 2.3×10⁻⁵ < next term 0.000025.
5. 1 − 0.09/2 + 0.0081/24 = 1 − 0.045 + 0.0003375 = **0.9553375**. Error ~1.5×10⁻⁶.
6. **1 + 3(x−1) + 3(x−1)² + (x−1)³**. Expanding: 1 + 3x − 3 + 3x² − 6x + 3 + x³ − 3x² + 3x − 1 = x³.
7. Ratio |x−2|/3 < 1: radius **3**, centre 2. Endpoints x = 5 (terms 1) and x = −1 (terms (−1)ⁿ) diverge by nth-term test. Interval **(−1, 5)**.
8. x = 0.04: 1 + 0.02 − 0.0016/8 = 1.02 − 0.0002 = **1.0198**. Error ~4×10⁻⁶.

## Essay prompts

1. Why do Taylor polynomials track a function near the centre but fail far away, even with many terms? Answer using radius of convergence and one example.
2. What would break in physics if small-angle and similar approximations had no error estimates — where would silent error enter an engineering decision?
3. Explain to a shopkeeper how a calculator "knows" sin of an angle without drawing a triangle, and why it only needs a few terms for small angles.

## Summary

A power series Σcₙ(x−a)ⁿ converges within a radius R of its centre; outside, it does not represent the function. Taylor series match all derivatives at the centre: eˣ, sin, cos everywhere; 1/(1−x) and ln(1+x) within |x| < 1 (ln allows x = 1). Truncate for approximation and bound the error by the first omitted term when terms shrink. Linearisation at an operating point is first-order Taylor.

**What you can now do:** write and use the standard Maclaurin series, find radius and interval of convergence, approximate with controlled error, and centre a Taylor series where you need it.

**Used later in:** oscillations and small-angle physics, relativity corrections, numerical methods, control linearisation, every approximation in the physics sprints ahead.
