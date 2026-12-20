# 7. Sequences and series: convergence tests

A ball bounces, each bounce reaching half the height of the previous: 1 m, 0.5 m, 0.25 m, ... infinitely many bounces. Total vertical distance: finite, about 3 m. Infinitely many terms, finite sum — the same surprise as Topic 6, now discrete. A **sequence** is an ordered list of numbers a₁, a₂, a₃, ... A **series** is their sum, Σ aₙ. The central question, again: does it **converge** to a finite total, or **diverge**? Series are how computers evaluate sin, eˣ, and π; how signal processing decomposes waveforms; and how you will approximate functions in Topic 8. This topic gives the practical test kit.

## 7.1 Sequences and limits

A sequence **converges** to L if its terms approach L as n → ∞: 1/n → 0, (1/2)ⁿ → 0, n/(n+1) → 1. It **diverges** if terms grow without bound or oscillate forever ((−1)ⁿ). For series, the first test is free:

**Nth-term test.** If aₙ does not tend to 0, then Σ aₙ diverges. You cannot accumulate a finite total by adding terms that refuse to shrink. Example: Σ n/(n+1) diverges because terms → 1. But the converse is false: terms → 0 does **not** guarantee convergence. The harmonic series is the permanent counterexample.

> **Misconception:** "Terms go to zero, so the series converges." Σ 1/n: terms → 0, yet the sum diverges (section 7.3). Nth-term test only proves divergence. Convergence needs a real test. This is probably the most-tested trap in the subject.

## 7.2 Geometric series: the one you can always sum

A **geometric series** multiplies by a constant ratio r each term: a + ar + ar² + ... If |r| < 1 it converges to:

$$ Σ_{n=0}^∞ a rⁿ = a/(1 − r) $$

Worked example. Bouncing ball, heights 1, 1/2, 1/4, ... (counting each height once): sum = 1/(1 − 1/2) = 2 m of "up" (and similar down). Worked example: Σ_{n=1}^∞ (1/2)ⁿ = 1/2 + 1/4 + ... = (1/2)/(1 − 1/2) = **1**. Partial sums: 0.5, 0.75, 0.875, 0.9375 — approaching 1, never reaching, error halving each term. If |r| ≥ 1, diverges (terms do not shrink). This formula runs compound interest in reverse, present value of payments, and the total effect of repeated reflections in optics and acoustics.

Watch the starting index. Σ_{n=0}^∞ (1/2)ⁿ = 2 (includes the n = 0 term, 1). Σ_{n=1}^∞ (1/2)ⁿ = 1. Off-by-one in the first term is the standard geometric-series error; write out the first two terms explicitly before applying the formula.

## 7.3 The p-series and the harmonic borderline

Σ 1/nᵖ **converges if p > 1, diverges if p ≤ 1** — exactly the integral p-test of Topic 6, because the integral test links them: for positive decreasing terms, Σ f(n) and ∫f(x) dx converge or diverge together (rectangles versus area). So Σ1/n² converges (its exact sum, π²/6 ≈ 1.645, is a famous result), Σ1/√n diverges, and the **harmonic series** Σ1/n diverges: group terms as 1/2 + (1/3 + 1/4) + (1/5 + ... + 1/8) + ..., each group exceeding 1/2, infinitely many groups. Divergence is slow: 1,000 terms sum to about 7.5; a million terms to about 14.4. Slow is not finite.

## 7.4 Comparison and limit comparison

**Comparison:** if 0 ≤ aₙ ≤ bₙ and Σbₙ converges, then Σaₙ converges; if Σaₙ diverges with aₙ ≤ bₙ, then Σbₙ diverges. **Limit comparison:** if aₙ/bₙ → a positive finite limit, both series share the same fate. In practice: keep only the dominant powers. Σ1/(n² + 1) behaves like Σ1/n²: converges. Σ(n+1)/n² behaves like Σ1/n: diverges (limit comparison: ((n+1)/n²)/(1/n) = (n+1)/n → 1). Engineering translation: asymptotic behaviour decides; lower-order terms are decoration.

## 7.5 Ratio test: for factorials and exponentials

**Ratio test.** Compute L = lim |a_{n+1}/aₙ|. If L < 1, converges (absolutely). If L > 1, diverges. If L = 1, no information — use another test.

Worked example. Σ2ⁿ/n!: ratio = 2/(n+1) → 0 < 1: **converges**. Factorials beat exponentials; this is why eˣ series converge everywhere (Topic 8). Worked example: Σn!/10ⁿ: ratio = (n+1)/10 → ∞: **diverges**, despite 10ⁿ looking big. Factorial growth outruns any fixed exponential. For p-series the ratio → 1: ratio test is blind there; use the p-test.

## 7.6 Alternating series and absolute convergence

Σ(−1)ⁿ⁺¹/n = 1 − 1/2 + 1/3 − 1/4 + ... **converges** (to ln 2 ≈ 0.693), because terms shrink to 0 and signs alternate, so partial sums oscillate with decreasing swings around the limit. **Alternating series test:** if bₙ decreases to 0, Σ(−1)ⁿbₙ converges, and the error after N terms is less than the first omitted term — a built-in accuracy guarantee.

But Σ|(−1)ⁿ⁺¹/n| = Σ1/n diverges. So this series is **conditionally convergent**: convergence depends on cancellation. **Absolutely convergent** (Σ|aₙ| converges) is the robust kind: rearrangement cannot change the sum. Conditional convergence is fragile — rearranging terms can change the total, a fact that matters in numerical summation and signal processing. Know which kind you have.

Worked example, telescoping. Σ_{n=1}^∞ 1/(n(n+1)). Note 1/(n(n+1)) = 1/n − 1/(n+1). Partial sum to N: (1 − 1/2) + (1/2 − 1/3) + ... + (1/N − 1/(N+1)) = 1 − 1/(N+1) → **1**. Telescoping is partial fractions (Topic 5) doing series work.

| Test | Use when | Conclusion |
|---|---|---|
| Nth-term | aₙ ↛ 0 | Diverges (only) |
| Geometric | ratio r constant | Sum a/(1−r) if \|r\| < 1 |
| p-series | Σ1/nᵖ | Converges iff p > 1 |
| Comparison / limit | dominant powers | Same fate as benchmark |
| Ratio | factorials, exponentials | L < 1 conv., L > 1 div. |
| Alternating | (−1)ⁿbₙ, bₙ ↓ 0 | Converges, error < next term |

Worked example, choosing the test. Σ_{n=1}^∞ (2n + 1)/(n³ + n). Dominant powers: numerator ~2n, denominator ~n³, terms ~2/n². Limit comparison with Σ1/n²: ratio ((2n+1)/(n³+n))/(1/n²) = n²(2n+1)/(n³+n) → 2, positive and finite. Benchmark converges (p = 2), so the series **converges**. Notice what did not happen: no exact sum was found, and none was needed. Most series in applications are classified and then summed numerically with an error bound, not summed exactly. The tests are triage: they tell you whether numerical summation is even meaningful, and comparison with a p-series tail also bounds the truncation error. A divergent series summed numerically gives a number that grows with effort — a trap that has caught real projects when a model's series was summed without a convergence check.

## Exercises

1. Sum Σ_{n=0}^∞ 3(1/2)ⁿ. Then sum Σ_{n=1}^∞ (1/2)ⁿ, writing the first two terms first.
2. Classify Σ1/n², Σ1/√n, Σ1/n: converge or diverge, naming the test.
3. Show Σ n/(n+1) diverges in one line. Which test, and what does it not prove in reverse?
4. Ratio test: Σ2ⁿ/n! and Σn!/10ⁿ. Show the ratio computation.
5. Σ(−1)ⁿ⁺¹/n: converges or not? Absolutely or conditionally? Bound the error after 10 terms.
6. Sum Σ_{n=1}^∞ 1/(n(n+1)) by telescoping.
7. Classify Σ1/(n² + 1) by comparison, stating the benchmark.
8. Classify Σ(n+1)/n² by limit comparison, showing the limit.

## Solutions

1. a = 3, r = 1/2: 3/(1 − 1/2) = **6**. Second: first terms 1/2 + 1/4 + ..., a = 1/2: (1/2)/(1/2) = **1**.
2. Σ1/n² **converges** (p = 2 > 1). Σ1/√n **diverges** (p = 1/2). Σ1/n **diverges** (p = 1, harmonic). All p-test.
3. Terms → 1 ≠ 0, so **diverges** by nth-term test. Reverse is false: terms → 0 does not imply convergence (harmonic series).
4. Σ2ⁿ/n!: ratio 2/(n+1) → 0 < 1, **converges**. Σn!/10ⁿ: ratio (n+1)/10 → ∞ > 1, **diverges**.
5. **Converges** by alternating series test (1/n ↓ 0), to ln 2. **Conditionally**: Σ1/n diverges. Error after 10 terms < 11th term = **1/11 ≈ 0.091**.
6. 1/(n(n+1)) = 1/n − 1/(n+1); partial sum 1 − 1/(N+1) → **1**.
7. 1/(n²+1) < 1/n², benchmark Σ1/n² converges, so **converges** by comparison.
8. ((n+1)/n²)/(1/n) = (n+1)/n → 1, benchmark Σ1/n diverges, so **diverges** by limit comparison.

## Essay prompts

1. Why does the harmonic series diverge even though its terms shrink to zero? Explain with the grouping argument, in words a non-mathematician could follow.
2. What would break in numerical computing if conditionally convergent series behaved like absolutely convergent ones — or if engineers assumed they did?
3. Explain to a shopkeeper how infinitely many payments can total a finite amount, using a debt paid half-remaining each month. When would the total instead be infinite?

## Summary

A series converges if its partial sums approach a finite limit. Geometric series sum to a/(1−r) for |r| < 1; p-series converge iff p > 1, harmonic diverges; comparison and limit comparison reduce to benchmarks; ratio test handles factorials/exponentials; alternating series converge with error below the first omitted term. Terms → 0 is necessary, never sufficient. Absolute convergence is robust; conditional relies on cancellation.

**What you can now do:** classify series with the standard tests, sum geometric and telescoping series exactly, and bound alternating-series error.

**Used later in:** Topic 8 power series, Fourier series, probability, numerical methods, signal processing.
