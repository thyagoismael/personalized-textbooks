# 5. Partial fractions and trig integrals

A control engineer models a motor's response and gets a transfer function like 1/((s+1)(s+2)). To find the time response she splits it into simpler pieces: A/(s+1) + B/(s+2), each of which she knows how to handle. That splitting is **partial fractions**, and it is how rational functions — ratios of polynomials — get integrated. This topic covers the practical subset: distinct linear factors, one repeated/irreducible pattern, plus the trig integrals that physics actually uses (powers of sin and cos, tan, and the half-angle identities behind RMS values).

## 5.1 Partial fractions: splitting a rational function

A **rational function** is a ratio of polynomials, P(x)/Q(x). If the denominator factors into distinct linear pieces, the fraction splits into a sum of simple fractions, one per factor. Each simple piece integrates to a logarithm.

Worked example. ∫dx/(x(x + 1)). Write 1/(x(x+1)) = A/x + B/(x+1). Multiply through by x(x+1): 1 = A(x + 1) + B x. Set x = 0: 1 = A. Set x = −1: 1 = −B, so B = −1. (This "cover-up" trick — plug in the root of each factor — works whenever factors are distinct and linear.) So the integral is ∫(1/x − 1/(x+1)) dx = **ln|x| − ln|x + 1| + C = ln|x/(x+1)| + C**. Verify by differentiating: 1/x − 1/(x+1) = ((x+1) − x)/(x(x+1)) = 1/(x(x+1)).

Worked example. ∫(3x + 5)/((x + 1)(x + 2)) dx. Write (3x+5)/((x+1)(x+2)) = A/(x+1) + B/(x+2). Cover-up: x = −1 gives (3(−1)+5)/((−1+2)) = 2/1 = A = 2. x = −2 gives (3(−2)+5)/((−2+1)) = (−1)/(−1) = B = 1. Integral: **2 ln|x + 1| + ln|x + 2| + C**. Verify: 2/(x+1) + 1/(x+2) = (2(x+2) + (x+1))/((x+1)(x+2)) = (3x + 5)/((x+1)(x+2)).

Worked example. ∫dx/(x² − 4). Factor: (x − 2)(x + 2). Cover-up: A = 1/(−2 + ... careful: for A/(x−2), set x = 2 in 1/(x+2): A = 1/4. For B/(x+2), set x = −2 in 1/(x−2): B = −1/4. Integral: **(1/4)ln|x − 2| − (1/4)ln|x + 2| + C = (1/4) ln|(x−2)/(x+2)| + C**.

Two rules before splitting. First, if the numerator's degree is greater than or equal to the denominator's, do polynomial division first; partial fractions require a **proper** fraction (numerator degree smaller). Second, an irreducible quadratic factor like x² + 9 does not split over the reals; it leads to arctan: ∫dx/(x² + 9) = (1/3)arctan(x/3) + C, from the table pattern ∫dx/(x² + a²) = (1/a)arctan(x/a) + C (substitution x = a·u reduces it to the table entry). Verify: d/dx[(1/3)arctan(x/3)] = (1/3)·(1/(1 + x²/9))·(1/3) = 1/(9 + x²).

> **Misconception:** "∫dx/(x² − 4) = ln|x² − 4| + C, by substitution with u = x² − 4." Substitution needs du = 2x dx in the integrand; there is no x factor here. Differentiate the claim: d/dx[ln|x²−4|] = 2x/(x²−4) ≠ 1/(x²−4). The differentiation check kills this in one line. Denominator alone, no numerator derivative: think partial fractions or arctan, not substitution.

## 5.2 Powers of sin and cos: odd powers

∫cos³x dx: peel off one cos, convert the rest with sin² + cos² = 1. cos³x = cos x · cos²x = cos x (1 − sin²x). Now u = sin x, du = cos x dx: ∫(1 − u²) du = u − u³/3 = **sin x − (1/3)sin³x + C**. Verify: cos x − sin²x cos x = cos x(1 − sin²x) = cos³x. Same trick for any odd power of sin or cos: peel one, convert the even remainder, substitute.

## 5.3 Even powers: half-angle identities

∫sin²x dx has no factor to peel. Use the identity sin²x = (1 − cos 2x)/2 (from cos 2x = 1 − 2sin²x, PHYS-001 Topic 6). Then ∫sin²x dx = ∫(1/2 − (1/2)cos 2x) dx = **x/2 − (1/4)sin 2x + C**. Verify: 1/2 − (1/4)(2cos 2x) = (1 − cos 2x)/2 = sin²x. Similarly cos²x = (1 + cos 2x)/2, giving ∫cos²x dx = x/2 + (1/4)sin 2x + C.

Worked example with numbers. ∫₀^(π/2) sin²x dx = [x/2 − (1/4)sin 2x]₀^(π/2) = π/4 − (1/4)sin π = **π/4 ≈ 0.785**. Size check: sin² averages exactly 1/2 over a quarter period (by symmetry with cos², and sin² + cos² = 1), width π/2, product π/4. This average-of-1/2 is why RMS voltage is V_max/√2: mean of sin² over a cycle is 1/2, square root gives 1/√2 ≈ 0.707. The 220 V at a Brazilian socket peaks at 220√2 ≈ 311 V. Topic 6 of PHYS-001 promised this; now you can derive it.

## 5.4 tan and friends

∫tan x dx = ∫sin x/cos x dx. Substitution u = cos x, du = −sin x dx: ∫−du/u = **−ln|cos x| + C = ln|sec x| + C**. Verify: d/dx[−ln|cos x|] = −(−sin x)/cos x = tan x. Similarly ∫cot x dx = ln|sin x| + C. These appear in optics, antenna patterns, and any integral of a ratio where the numerator is (minus) the derivative of the denominator — the general pattern ∫f′(x)/f(x) dx = ln|f(x)| + C, which is also what made ∫2x/(x²+1) dx = ln(x²+1) work in Topic 3.

> **Misconception:** "Trig integrals need memorising dozens of formulas." The practical set is small: odd power → peel and substitute; even power → half-angle; tan/cot → ln; sin·cos → substitution. Products like sin(3x)cos(2x) use product-to-sum identities from PHYS-001 if ever needed. Strategy beats memorisation.

Worked example combining the pieces. Evaluate ∫₀¹ dx/(x² + 1) and ∫₁² dx/(x(x+1)). First: arctan form, [arctan x]₀¹ = π/4 − 0 = **π/4 ≈ 0.785**. Size check: integrand falls from 1 to 1/2, average about 0.78 over width 1. Second: partial fractions gives ln|x/(x+1)|, evaluated 1 to 2: ln(2/3) − ln(1/2) = ln(4/3) ≈ **0.288**. Size check: integrand at x = 1 is 1/2, at x = 2 is 1/6 ≈ 0.167, average roughly 0.29 over width 1. Notice the habit: exact answer first, then a one-line average-value sanity check. If the two disagree wildly, the algebra is wrong somewhere, and you find out immediately instead of at the end of a long problem.

A final recognition cue. Denominator factors into linears and numerator is simpler: partial fractions. Denominator is x² + a²: arctan. Numerator is the derivative of the denominator: logarithm. Trig powers: odd peels, even half-angles. Four cues cover most of what physics throws at you at this level.

## Exercises

1. ∫dx/(x(x + 1)) by partial fractions. Verify by differentiating.
2. ∫(3x + 5)/((x + 1)(x + 2)) dx.
3. ∫dx/(x² − 4).
4. ∫sin²x dx using the half-angle identity. Verify.
5. ∫cos³x dx by peeling one factor.
6. ∫tan x dx.
7. ∫dx/(x² + 9). Verify by differentiating.
8. Evaluate ∫₀^(π/2) sin²x dx and explain the average-value shortcut.

## Solutions

1. 1/(x(x+1)) = 1/x − 1/(x+1), integral **ln|x/(x+1)| + C**. Derivative: 1/x − 1/(x+1) = 1/(x(x+1)).
2. A = 2, B = 1 (cover-up): **2 ln|x + 1| + ln|x + 2| + C**.
3. (1/4)/(x−2) − (1/4)/(x+2): **(1/4) ln|(x−2)/(x+2)| + C**.
4. sin²x = (1 − cos 2x)/2: **x/2 − (1/4)sin 2x + C**. Derivative: 1/2 − (1/2)cos 2x = sin²x.
5. cos³x = cos x(1 − sin²x), u = sin x: **sin x − (1/3)sin³x + C**.
6. u = cos x: **−ln|cos x| + C**.
7. **(1/3)arctan(x/3) + C**. Derivative: (1/9)/(1 + x²/9) = 1/(x² + 9).
8. [x/2 − (1/4)sin 2x]₀^(π/2) = **π/4**. Shortcut: average of sin² over the interval is 1/2 (symmetry with cos²), times width π/2.

## Essay prompts

1. Why does partial fractions work at all — why can one fraction be rewritten as a sum of simpler ones, and what makes the cover-up trick valid?
2. What would break in AC power engineering if the average of sin² over a cycle were not 1/2? Connect RMS voltage, insulation ratings, and the 311 V peak.
3. Explain to a shopkeeper why splitting a complicated bill into simple parts (partial fractions) is the same strategy as splitting a complicated fraction, and where the analogy stops working.

## Summary

Rational functions with distinct linear factors split by partial fractions (cover-up finds the constants) into pieces that integrate to logarithms; irreducible quadratics give arctan. Trig: odd powers peel-and-substitute, even powers use half-angle identities, tan gives −ln|cos x|. The pattern ∫f′(x)/f(x) dx = ln|f(x)| recurs everywhere. Verify by differentiating.

**What you can now do:** integrate proper rational functions with distinct linear factors, x² + a² denominators, sin/cos powers, and tan; derive the RMS factor 1/√2.

**Used later in:** Laplace transforms and control systems, AC circuits, probability (rational densities), differential equations.
