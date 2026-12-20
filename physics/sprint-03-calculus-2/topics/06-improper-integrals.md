# 6. Improper integrals

A capacitor discharges through a resistor. Its current decays as e^(−t/RC) and, in the ideal model, never quite reaches zero — it flows, in principle, forever. Question: how much total charge flows, over all time? Infinity is in the problem, yet the answer is finite and exact: the charge that was stored. **Improper integrals** are integrals with an infinite limit, or with an integrand that blows up inside the interval. They are defined as limits of ordinary integrals, and the central question is whether the accumulation **converges** (settles to a finite number) or **diverges** (grows without bound).

## 6.1 Infinite interval: definition

$$ ∫_a^∞ f(x) dx = lim_{b→∞} ∫_a^b f(x) dx $$

Compute the integral up to a finite b, then let b grow. If the limit exists and is finite, the improper integral **converges** to that value. If not, it **diverges** — it has no finite value, and writing a number for it is an error.

Worked example. ∫₁^∞ dx/x². Antiderivative −1/x. ∫₁ᵇ = [−1/x]₁ᵇ = 1 − 1/b. As b → ∞, 1/b → 0, so the integral **converges to 1**. Picture: area under 1/x² from 1 to infinity is exactly 1, the same as a 1×1 square. Most of it accumulates early: from 1 to 10 already gives 0.9.

Worked example. ∫₁^∞ dx/x. Antiderivative ln x. ∫₁ᵇ = ln b → ∞ as b → ∞. **Diverges.** Slowly — ln(1000) ≈ 6.9, ln(10⁶) ≈ 13.8 — but without bound. Slow divergence is still divergence. This distinction, 1/x² finite versus 1/x infinite, is one of the most consequential in applied mathematics; Topic 7 shows the same borderline for series.

Worked example (the capacitor). ∫₀^∞ e^(−x) dx = lim [−e^(−x)]₀ᵇ = lim (1 − e^(−b)) = **1**. With scaling, ∫₀^∞ e^(−2x) dx = 1/2: faster decay, half the total. In general ∫₀^∞ e^(−kx) dx = 1/k for k > 0. Units check in the physical version: current I₀e^(−t/RC) integrated over time gives I₀·RC, and since I₀ = V₀/R, total charge = V₀C — exactly the stored charge Q = CV. The mathematics conserves charge; good.

> **Misconception:** "An integral to infinity must be infinite." False, as 1/x² and e^(−x) show. Infinity in the limit is fine if the integrand decays fast enough. The question is never "is the interval infinite?" but "does the tail add up to a finite amount?" Equally wrong in reverse: "the integrand goes to zero, so it converges" — 1/x goes to zero and diverges. Decay must be fast enough, and "enough" has a precise borderline.

## 6.2 The p-test: the borderline

For ∫₁^∞ dx/xᵖ (p a constant): **converges if p > 1, diverges if p ≤ 1**. Proof sketch: antiderivative is x^(1−p)/(1−p) for p ≠ 1; as x → ∞ this tends to 0 exactly when the exponent 1 − p is negative, i.e. p > 1; p = 1 gives ln. Value when it converges: ∫₁^∞ dx/xᵖ = 1/(p − 1). Check p = 2: 1/(2−1) = 1. p = 3/2: 1/(1/2) = 2.

## 6.3 Blow-up inside the interval

The other impropriety: integrand → ∞ at an endpoint or interior point. Same treatment: limit.

Worked example. ∫₀¹ dx/√x. Antiderivative 2√x. Define as lim_{ε→0⁺} ∫_ε¹ = lim (2 − 2√ε) = **2**. Converges, despite the integrand being infinite at 0. The spike is tall but narrow; its area is finite.

Worked example. ∫₀¹ dx/x = lim_{ε→0⁺} (ln 1 − ln ε) = lim (−ln ε) = ∞. **Diverges.** Near zero, 1/x is too fat. The p-test flips at a finite blow-up: ∫₀¹ dx/xᵖ converges if p < 1, diverges if p ≥ 1. Memory hook: at infinity you need fast decay (p > 1); at a spike you need a mild spike (p < 1). The borderline p = 1 diverges in both worlds.

If the blow-up is interior, split the integral at that point and require **both** pieces to converge independently. ∫₋₁¹ dx/x does not converge "by symmetry to 0" — each half diverges, so the whole diverges. (A symmetric-limit convention, the Cauchy principal value, exists in advanced work; it is not the integral, and using it silently is a known source of engineering errors.)

> **Misconception:** "∫₋₁¹ dx/x = 0 because odd function." The odd-function shortcut from Topic 2 requires the integral to exist. Here it does not: both halves are infinite. ∞ − ∞ is not 0; it is undefined. Check convergence before applying symmetry.

## 6.4 Comparison: when you cannot integrate exactly

Often the antiderivative is unavailable (∫e^(−x²) dx has no elementary form — it defines the error function used in statistics). Then compare with a known integral. **Comparison test:** if 0 ≤ f(x) ≤ g(x) for large x and ∫g(x) dx converges, then ∫f(x) dx converges. If f ≥ g ≥ 0 and ∫g(x) dx diverges, then ∫f(x) dx diverges. A smaller accumulation than a finite one is finite; a bigger one than an infinite one is infinite.

Worked example. Does ∫₂^∞ dx/(x² + 1) converge? For x ≥ 2, x² + 1 > x², so 1/(x²+1) < 1/x², and ∫₂^∞ dx/x² converges (p = 2). So yes, converges, and its value is less than ∫₂^∞ dx/x² = 1/2. (Exact value: [arctan x]₂^∞ = π/2 − arctan 2 ≈ 0.464, indeed under 0.5.) Similarly ∫₁^∞ e^(−x²) dx converges because e^(−x²) ≤ e^(−x) for x ≥ 1 — no antiderivative needed to know the total is finite. In physics this is the everyday move: bound the tail, prove the total exists, compute numerically if needed.

Worked example with a physical tail. A leaking tank's outflow rate decays as q(t) = 10e^(−t/2) litres per minute, t in minutes. Total volume that will ever leak: ∫₀^∞ 10e^(−t/2) dt = 10 · [−2e^(−t/2)]₀^∞ = 10 · 2 = **20 litres**. After 6 minutes, leaked volume is 20(1 − e^(−3)) ≈ 20 × 0.950 = 19.0 litres: 95% of the total, with the remaining litre spread over infinite time. This is the practical face of convergence — not just "finite", but "how much is left in the tail after a finite time". Engineers truncate improper integrals at a finite point and bound the neglected tail; the bound, not the infinity, is what enters the design. Whenever you meet an improper integral in applied work, ask both questions: does it converge, and how fast does the tail shrink?

## Exercises

1. Evaluate ∫₁^∞ dx/x² as a limit, showing the b-step.
2. Show ∫₁^∞ dx/x diverges, and compute ∫₁¹⁰⁰⁰ dx/x to show how slow it is.
3. Evaluate ∫₀^∞ e^(−2x) dx. Interpret: why half of ∫₀^∞ e^(−x) dx?
4. Evaluate ∫₁^∞ dx/x^(3/2) using the p-test value formula, then verify by direct limit.
5. Evaluate ∫₀¹ dx/√x as a limit from ε.
6. Show ∫₀¹ dx/x diverges. State the p-test at a finite blow-up.
7. Does ∫₂^∞ dx/(x² + 1) converge? Bound its value. (Exact value optional.)
8. Evaluate ∫₀^∞ dx/(1 + x²). Hint: antiderivative arctan x; what is arctan x as x → ∞?

## Solutions

1. ∫₁ᵇ dx/x² = 1 − 1/b → **1** as b → ∞. Converges.
2. ∫₁ᵇ dx/x = ln b → ∞: **diverges**. ∫₁¹⁰⁰⁰ = ln 1000 ≈ **6.91** — finite at every finite b, unbounded overall.
3. [−(1/2)e^(−2x)]₀^∞ = **1/2**. Decay twice as fast, same starting height, half the area.
4. p = 3/2 > 1: value 1/(p−1) = **2**. Direct: [−2/√x]₁ᵇ = 2 − 2/√b → 2.
5. lim_{ε→0⁺} [2√x]_ε¹ = lim (2 − 2√ε) = **2**. Converges.
6. lim_{ε→0⁺} (−ln ε) = ∞: **diverges**. At a blow-up, ∫₀¹ dx/xᵖ converges iff p < 1.
7. 1/(x²+1) < 1/x² for x ≥ 2, and ∫₂^∞ dx/x² = 1/2 converges, so **converges, value < 1/2** (exactly π/2 − arctan 2 ≈ 0.464).
8. [arctan x]₀^∞ = π/2 − 0 = **π/2 ≈ 1.571**.

## Essay prompts

1. Why can an infinite interval enclose finite area, and what property of the integrand decides it? Use 1/x versus 1/x².
2. What would break physically if ∫₀^∞ e^(−t/RC) dt diverged? Connect to charge conservation in a discharging capacitor.
3. Explain to a shopkeeper, with a leaking tap that drips slower and slower, the difference between "leaks forever" and "leaks an infinite total amount".

## Summary

Improper integrals are limits: infinite endpoint or blow-up point. Convergence means the limit is finite. ∫₁^∞ dx/xᵖ converges iff p > 1 (value 1/(p−1)); ∫₀¹ dx/xᵖ converges iff p < 1; p = 1 diverges both ways. Exponential decay always converges. Comparison with a known integral settles cases with no antiderivative. Split at interior blow-ups; both halves must converge.

**What you can now do:** evaluate improper integrals as limits, apply both p-tests, use comparison bounds, and refuse ∞ − ∞ shortcuts.

**Used later in:** probability densities and expected values, Laplace transforms, escape velocity and gravitational potential energy, Topic 7 series.
