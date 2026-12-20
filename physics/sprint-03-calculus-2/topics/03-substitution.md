# 3. Integration by substitution

A spring is stretched. Its force grows with stretch: F = k x. The work to stretch it from 0 to X is ∫₀ˣ k x dx = ½kX² — easy, it is in the table. But real integrands rarely sit in the table wearing a name tag. They arrive disguised: ∫2x(x² + 1)³ dx, ∫cos(3x) dx, ∫x e^(x²) dx. **Substitution** is the undisguising tool. It is the chain rule read backwards, and it is the single most-used integration technique in physics.

## 3.1 The chain rule, reversed

Recall the chain rule from PHYS-002: d/dx[G(u(x))] = G′(u(x)) · u′(x). So if an integrand has the shape "outer function of an inner function, times the derivative of the inner function", it is the derivative of the outer antiderivative composed with the inner function.

Worked example. ∫2x(x² + 1)³ dx. Inner function: u = x² + 1. Its derivative: du/dx = 2x — and there it is, sitting in the integrand. Substitute: let u = x² + 1, du = 2x dx. The integral becomes ∫u³ du = u⁴/4 + C. Substitute back: **(x² + 1)⁴/4 + C**. Verify by differentiating: (1/4)·4(x²+1)³·2x = 2x(x²+1)³. The check costs ten seconds and settles the question completely. Use it.

The procedure, always the same:
1. Choose u = the inner function (inside parentheses, inside sin/cos/exp, under a root, in a denominator).
2. Compute du = u′(x) dx. Rewrite the whole integral in u. No x may remain.
3. Integrate in u using the table.
4. Substitute back (for indefinite integrals) — or change the limits (for definite integrals, section 3.3).

## 3.2 The constant-factor adjustment

Often the derivative of the inner function is present but with the wrong constant. Constants are negotiable; variables are not.

Worked example. ∫x e^(x²) dx. u = x², du = 2x dx. We have x dx, we need 2x dx. Write x dx = du/2. Integral = ∫(1/2)eᵘ du = **(1/2)e^(x²) + C**. Verify: d/dx[(1/2)e^(x²)] = (1/2)e^(x²)·2x = x e^(x²).

Worked example. ∫cos(3x) dx. u = 3x, du = 3 dx, dx = du/3. Integral = (1/3)∫cos u du = **(1/3) sin(3x) + C**. Pattern worth memorising: ∫f(kx) dx = (1/k)·(antiderivative of f)(kx). Integrating a faster oscillation gives a smaller amplitude — physically, a rapidly alternating force accumulates little net effect. Limiting case check: as k → large, result → small.

Worked example. ∫dx/(2x + 1). u = 2x + 1, du = 2 dx. Integral = (1/2)∫du/u = **(1/2) ln|2x + 1| + C**. Verify: (1/2)·2/(2x+1) = 1/(2x+1).

> **Misconception:** "I can substitute u = x² and also just replace the leftover x with √u wherever convenient, mixing x and u freely." Mixing is where errors breed. The rule: after substitution, everything — integrand and dx — must be in u alone. If an x survives that cannot be expressed cleanly through u, the substitution choice is wrong or incomplete. One clean exception is section 3.4, where x is deliberately rewritten in terms of u.

## 3.3 Definite integrals: change the limits too

With limits, you have two legal options: substitute back before evaluating, or convert the limits to u-values and never go back. The second is cleaner and less error-prone.

Worked example. ∫₀¹ 2x/(x² + 1) dx. u = x² + 1, du = 2x dx. Limits: x = 0 → u = 1; x = 1 → u = 2. Integral = ∫₁² du/u = ln 2 − ln 1 = **ln 2 ≈ 0.693**. Size check: integrand at x = 0 is 0, at x = 1 is 1, average maybe 0.6 over width 1, so ≈ 0.6–0.7.

> **Misconception:** "Substitute u, keep the old limits." That mixes variables: limits in x attached to an integral in u. It silently computes a different integral. Either convert limits or substitute back before using them. Pick one, every time, consciously.

## 3.4 When x must be rewritten in terms of u

Sometimes the integrand has an extra x that is not part of du. Then solve u = ... for x and rewrite that x too.

Worked example. ∫x√(x + 1) dx. u = x + 1, so x = u − 1, dx = du. Integral = ∫(u − 1)√u du = ∫(u^(3/2) − u^(1/2)) du = (2/5)u^(5/2) − (2/3)u^(3/2) + C = **(2/5)(x+1)^(5/2) − (2/3)(x+1)^(3/2) + C**. Verify by differentiating (worth doing once, slowly): derivative = (2/5)(5/2)(x+1)^(3/2) − (2/3)(3/2)(x+1)^(1/2) = (x+1)^(3/2) − (x+1)^(1/2) = √(x+1)[(x+1) − 1] = x√(x+1).

## 3.5 Recognising the pattern

Substitution works when you can spot "function of something, times derivative of that something". Train the eye:

| Integrand | u | Why it works |
|---|---|---|
| sin x cos x | sin x | du = cos x dx, present |
| tan x = sin x/cos x | cos x | du = −sin x dx, present |
| (ln x)/x | ln x | du = dx/x, present |
| e^(sin x) cos x | sin x | du = cos x dx, present |
| 1/(x ln x) | ln x | du = dx/x, present |

Worked example. ∫sin x cos x dx. u = sin x, du = cos x dx. Integral = ∫u du = **(1/2)sin²x + C**. (Choosing u = cos x gives −(1/2)cos²x + C. Both are correct; they differ by the constant 1/2, since sin² + cos² = 1. Antiderivatives may look different and both be right — check by differentiating, or by showing the difference is constant.)

Worked example, definite. ∫₀^(π/2) cos x √(sin x) dx. u = sin x, du = cos x dx; limits u: 0 → 1. Integral = ∫₀¹ √u du = [(2/3)u^(3/2)]₀¹ = **2/3**. Size check: integrand peaks near x where sin x ≈ 0.67... value under 0.6, width π/2 ≈ 1.57, product under ~0.94; 2/3 ≈ 0.67 plausible.

If no inner derivative is present or constructible, substitution will not save you. That is what Topic 4 (parts) and Topic 5 (partial fractions, trig identities) are for. Choosing the tool is half the skill.

One more pattern, common in physics: ∫(ln x)/x dx. u = ln x, du = dx/x, and the integral is ∫u du = **(1/2)(ln x)² + C**. Verify: derivative is (1/2)·2 ln x·(1/x) = (ln x)/x. The integrand does not look like a product of a function and a derivative until you notice that 1/x is the derivative of ln x. That noticing is the whole skill, and it improves only by practice. A useful drill: before integrating anything, name the inner function and its derivative out loud. If the derivative is present (up to a constant), substitute. If it is absent, do not force it — move to parts or partial fractions. Thirty seconds of pattern-checking saves a page of algebra going nowhere.

## Exercises

1. ∫2x(x² + 1)³ dx. Verify by differentiating.
2. ∫x e^(x²) dx.
3. ∫cos(3x) dx, and state the general pattern for ∫f(kx) dx.
4. Evaluate ∫₀¹ 2x/(x² + 1) dx, converting the limits.
5. ∫dx/(2x + 1). Verify by differentiating.
6. ∫sin x cos x dx, two ways (u = sin x and u = cos x). Show the answers differ by a constant.
7. Evaluate ∫₀^(π/2) cos x √(sin x) dx.
8. ∫x√(x + 1) dx. (Rewrite x in terms of u.)

## Solutions

1. u = x² + 1, du = 2x dx: ∫u³ du = **(x² + 1)⁴/4 + C**. Derivative: (x²+1)³·2x.
2. u = x², x dx = du/2: **(1/2)e^(x²) + C**.
3. **(1/3) sin(3x) + C**. Pattern: ∫f(kx) dx = (1/k)F(kx) + C where F′ = f.
4. u = x² + 1, limits 1 → 2: ∫₁² du/u = **ln 2 ≈ 0.693**.
5. **(1/2) ln|2x + 1| + C**. Derivative: (1/2)·2/(2x+1) = 1/(2x+1).
6. u = sin x: **(1/2)sin²x + C**. u = cos x, du = −sin x dx: **−(1/2)cos²x + C**. Difference: (1/2)(sin²x + cos²x) = 1/2, a constant.
7. u = sin x, limits 0 → 1: ∫₀¹ u^(1/2) du = **2/3**.
8. u = x + 1, x = u − 1: ∫(u^(3/2) − u^(1/2)) du = **(2/5)(x+1)^(5/2) − (2/3)(x+1)^(3/2) + C**.

## Essay prompts

1. Why is substitution exactly the chain rule in reverse, and what feature of an integrand tells you it will work before you start?
2. What would break if you could substitute any u you liked without transforming dx? Use ∫cos(3x) dx and its wrong answer sin(3x) to show the damage, and how the differentiation check exposes it.
3. Explain to a shopkeeper, using currency exchange as the analogy, why changing variables in an integral also requires changing the limits.

## Summary

Substitution reverses the chain rule: spot an inner function whose derivative is also present, set u to the inner function, rewrite everything including dx (and limits, if definite), integrate in u, substitute back. Constants can be adjusted; leftover x's must be rewritten through u or the choice is wrong. Always verify by differentiating.

**What you can now do:** integrate composite functions with their inner derivative present, handle constant-factor mismatches, convert limits correctly, and verify any antiderivative in seconds.

**Used later in:** work integrals, probability densities, differential equations (separation of variables is substitution), and every topic after this one.
