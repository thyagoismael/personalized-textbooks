# 4. Integration by parts

A delivery van's fuel use depends on speed, and speed depends on time. Some accumulations are products of two changing things: ∫x eˣ dx, ∫t sin t dt, ∫ln x dx (a product in disguise: ln x × 1). Substitution fails here — there is no inner derivative to spot. **Integration by parts** is the tool for products. It is the product rule read backwards, and its strategy is a trade: swap a hard integral for an easier one.

## 4.1 The formula

Product rule: d/dx[u·v] = u v′ + v u′. Integrate both sides and rearrange:

$$ ∫ u dv = u v − ∫ v du $$

You choose which factor is u (to be differentiated) and which is dv (to be integrated). The trade pays off if ∫v du is simpler than ∫u dv.

Worked example. ∫x eˣ dx. Choose u = x (differentiating simplifies it to 1), dv = eˣ dx (integrating is easy: v = eˣ). Then du = dx. So ∫x eˣ dx = x eˣ − ∫eˣ dx = x eˣ − eˣ + C = **(x − 1)eˣ + C**. Verify: derivative of (x−1)eˣ is eˣ + (x−1)eˣ = x eˣ.

Choose badly and it gets worse: u = eˣ, dv = x dx gives v = x²/2 and a new integral ∫(x²/2)eˣ dx — harder than the original. The choice is the skill.

## 4.2 Choosing u: the LIATE guideline

A practical priority for u (differentiate what simplifies most): **L**ogarithm, **I**nverse trig, **A**lgebraic (polynomials), **T**rig, **E**xponential. Whatever comes first in LIATE is u; the rest is dv. It is a guideline, not a law, but it is right most of the time. Logic behind it: ln x and arctan x become simple when differentiated and are miserable to integrate directly; eˣ and sin/cos survive both operations, so they make good dv.

Worked example. ∫x cos x dx. u = x (algebraic before trig), dv = cos x dx, v = sin x, du = dx. Result: x sin x − ∫sin x dx = **x sin x + cos x + C**. Verify: derivative = sin x + x cos x − sin x = x cos x.

Worked example. ∫ln x dx. Write as ∫(ln x)·1 dx. u = ln x, dv = dx, v = x, du = dx/x. Result: x ln x − ∫x·(1/x) dx = x ln x − ∫1 dx = **x ln x − x + C**. Verify: derivative = ln x + x·(1/x) − 1 = ln x. This one matters: it appears in entropy, information theory, and average-cost calculations.

Worked example. ∫arctan x dx. u = arctan x, dv = dx, v = x, du = dx/(1 + x²). Result: x arctan x − ∫x/(1+x²) dx. The remaining integral is substitution (u = 1 + x²): (1/2)ln(1 + x²). Total: **x arctan x − (1/2)ln(1 + x²) + C**. Note how parts and substitution cooperate: parts reduces, substitution finishes.

> **Misconception:** "Integration by parts is for any product." Only if the trade improves things. ∫x e^(x²) dx is a product, but substitution (Topic 3) kills it instantly, while parts makes it worse. Order of attack: table first, substitution second (look for inner derivative), parts third (product of unlike families). Choosing the wrong tool is not a moral failure; persisting with it for a page is a strategy failure.

## 4.3 Repeated parts: polynomials times exponentials

∫x² eˣ dx needs parts twice. First: u = x², dv = eˣ dx → x²eˣ − ∫2x eˣ dx. The remaining integral is the worked example of section 4.1: ∫x eˣ dx = (x−1)eˣ. So total: x²eˣ − 2(x−1)eˣ + C = **eˣ(x² − 2x + 2) + C**. Verify: derivative = eˣ(x²−2x+2) + eˣ(2x−2) = eˣx². Pattern: each application lowers the polynomial degree by one. A degree-n polynomial times eˣ needs n rounds. The same works for polynomial times sin or cos.

## 4.4 Definite integrals and the boundary term

For definite integrals, evaluate the u v term at both limits:

$$ ∫_a^b u dv = [u v]_a^b − ∫_a^b v du $$

Worked example. ∫₀¹ x e^(−x) dx. u = x, dv = e^(−x) dx, v = −e^(−x), du = dx. Then [−x e^(−x)]₀¹ − ∫₀¹ (−e^(−x)) dx = (−1/e − 0) + ∫₀¹ e^(−x) dx = −1/e + [−e^(−x)]₀¹ = −1/e + (1 − 1/e) = **1 − 2/e ≈ 0.264**. Size check: integrand rises from 0 to a peak of about 0.37 at x = 1... actually x e^(−x) increases on [0,1] to 1/e ≈ 0.368, average maybe 0.26, width 1, so ≈ 0.26. This integral shape — t times a decaying exponential — is the response of cascaded RC filters and the waiting-time distribution of two-stage processes.

Worked example. ∫₀^π x sin x dx. u = x, dv = sin x dx, v = −cos x. [−x cos x]₀^π + ∫₀^π cos x dx = (−π·(−1) − 0) + [sin x]₀^π = π + 0 = **π ≈ 3.14**. Size check: integrand peaks near x ≈ 2 at about 1.8, average over [0, π] about 1, width π, product ≈ 3.14.

> **Misconception:** "The boundary term [u v]_a^b can be dropped if the remaining integral looks like the main event." Dropping it is just wrong arithmetic. In ∫₀^π x sin x dx the boundary term is the entire answer (π) and the remaining integral is zero. Evaluate both pieces, always.

## 4.5 The cyclic case: eˣ sin x

∫eˣ sin x dx. Parts twice brings back the original integral, and then algebra solves for it. Let I = ∫eˣ sin x dx. u = sin x, dv = eˣ dx: I = eˣ sin x − ∫eˣ cos x dx. Apply parts to the new integral, u = cos x, dv = eˣ dx: ∫eˣ cos x dx = eˣ cos x + ∫eˣ sin x dx = eˣ cos x + I. Substitute: I = eˣ sin x − eˣ cos x − I. So 2I = eˣ(sin x − cos x), and **I = (1/2)eˣ(sin x − cos x) + C**. Verify: derivative = (1/2)eˣ(sin x − cos x) + (1/2)eˣ(cos x + sin x) = eˣ sin x. This is the mathematics of damped oscillation: a decaying exponential modulating a sine, the response of every underdamped spring, suspension, and RLC circuit.

## Exercises

1. ∫x eˣ dx. State your u and dv, and verify by differentiating.
2. ∫x cos x dx.
3. ∫ln x dx. (Write it as a product with 1.)
4. Evaluate ∫₀¹ x e^(−x) dx exactly and approximately, with a size check.
5. ∫x² eˣ dx (parts twice, or reuse Exercise 1).
6. ∫arctan x dx. (Parts, then substitution.)
7. ∫eˣ sin x dx by the cyclic method.
8. Evaluate ∫₀^π x sin x dx, showing the boundary term separately.

## Solutions

1. u = x, dv = eˣ dx: x eˣ − ∫eˣ dx = **(x − 1)eˣ + C**. Derivative: eˣ + (x−1)eˣ = x eˣ.
2. u = x, dv = cos x dx, v = sin x: x sin x − ∫sin x dx = **x sin x + cos x + C**.
3. u = ln x, dv = dx, v = x: x ln x − ∫dx = **x ln x − x + C**.
4. u = x, v = −e^(−x): [−x e^(−x)]₀¹ + ∫₀¹ e^(−x) dx = −1/e + 1 − 1/e = **1 − 2/e ≈ 0.264**. Integrand 0 to 0.368, average ≈ 0.26.
5. u = x²: x²eˣ − 2∫x eˣ dx = x²eˣ − 2(x−1)eˣ = **eˣ(x² − 2x + 2) + C**.
6. u = arctan x, v = x: x arctan x − ∫x/(1+x²) dx = **x arctan x − (1/2)ln(1 + x²) + C**.
7. I = eˣ sin x − (eˣ cos x + I), so 2I = eˣ(sin x − cos x), **I = (1/2)eˣ(sin x − cos x) + C**.
8. u = x, v = −cos x: boundary [−x cos x]₀^π = π; remaining ∫₀^π cos x dx = 0. Total **π**.

## Essay prompts

1. Why does choosing u = x (rather than u = eˣ) make ∫x eˣ dx easier, in terms of what differentiation does to each factor?
2. What would break if the product rule had no second term — if (uv)′ were just u v′? Trace the consequence for integration by parts and for ∫ln x dx.
3. Explain to a shopkeeper the idea of trading a hard problem for an easier one plus a correction term, using any everyday analogy that is actually accurate about the structure.

## Summary

Integration by parts, ∫u dv = u v − ∫v du, reverses the product rule and trades one integral for another. Choose u by LIATE so differentiation simplifies it; polynomial × exponential/trig needs repeated rounds; eˣ × sin/cos cycles and is solved algebraically. Definite integrals need the boundary term evaluated. Verify by differentiating.

**What you can now do:** integrate products of unlike families, ln x and arctan x, repeated and cyclic cases, and definite integrals with boundary terms.

**Used later in:** moments of distributions, Fourier/Laplace transforms, work and energy integrals, damped oscillation (mechanics, circuits).
