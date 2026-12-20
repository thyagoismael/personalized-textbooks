# 4. Exponents and logarithms

A debt grows 2% per month. A bacteria colony doubles every hour. A capacitor charges toward its final voltage, fast at first, then slower. None of these change by adding a fixed amount. They change by multiplying by a fixed factor. Exponents are the language of repeated multiplication, and logarithms are the tool that undoes it. If Topic 3's linear functions are "add the same amount each step", this topic is "multiply by the same factor each step" — and the difference is the difference between a salary and compound interest.

## 4.1 Exponents: repeated multiplication, compressed

For a positive whole number n, aⁿ means a multiplied by itself n times. The number a is the **base**, n is the **exponent**: 2⁵ = 2 × 2 × 2 × 2 × 2 = 32.

The rules are bookkeeping for counting factors:

| Rule | Example | Why |
|---|---|---|
| aᵐ × aⁿ = aᵐ⁺ⁿ | 2³ × 2⁴ = 2⁷ | 3 factors, then 4 more |
| aᵐ / aⁿ = aᵐ⁻ⁿ | 2⁷ / 2⁴ = 2³ | 4 factors cancel |
| (aᵐ)ⁿ = aᵐⁿ | (2³)⁴ = 2¹² | 4 groups of 3 |
| (a b)ⁿ = aⁿ bⁿ | (2×5)³ = 2³ × 5³ | rearrange factors |

Two definitions extend the pattern, and they are forced, not chosen. a⁰ must equal 1, because a¹/a¹ = a⁰ by the division rule, and anything divided by itself is 1. Similarly a⁻ⁿ = 1/aⁿ, because a⁰/aⁿ = a⁻ⁿ and a⁰ = 1. So 2⁻³ = 1/8 = 0.125. A negative exponent means reciprocal. It does not mean a negative result: 2⁻³ is positive.

Fractional exponents are roots: a^(1/2) = √a, because (a^(1/2))² must equal a¹ by the power rule. Likewise a^(1/3) is the cube root. So 9^(1/2) = 3 and 27^(1/3) = 3.

> **Misconception:** "(a + b)² = a² + b²." Test with a = 3, b = 4: left side 49, right side 25. False. The correct expansion, (a + b)² = a² + 2ab + b², comes from multiplying (a + b)(a + b) term by term. Exponents distribute over multiplication, never over addition. This is probably the single most common algebra error in existence. Checking with numbers, as just done, kills it in seconds.

## 4.2 Exponential functions and doubling

An **exponential function** has the variable in the exponent: f(t) = A × rᵗ. A is the starting value. r is the factor per step. If r > 1, growth. If 0 < r < 1, decay.

Worked example. Bacteria double hourly, starting from 1,000: N(t) = 1,000 × 2ᵗ, t in hours. After 1 hour: 2,000. After 5: 32,000. After 10: about 1,024,000 — a million, from a thousand, in ten doublings. After 20: about a billion. Linear intuition expects "ten more hours, ten more thousands". Multiplication does not care about your intuition. This is why exponentials dominate long-term behaviour in finance, epidemics, and electronics.

The **doubling time** is how long multiplication by 2 takes. For growth rate p per period (as a decimal), a useful approximation is doubling time ≈ 0.70/p periods. At 2% per month, doubling takes about 0.70/0.02 = 35 months, roughly 3 years. At 7% per year, about 10 years. Check the approximation later with logarithms; it is accurate enough for decisions.

Decay is the same mathematics with r < 1. A radioactive sample with half-life 5 years: after 5 years half remains, after 10 a quarter, after 15 an eighth. **Half-life** is doubling time run in reverse.

## 4.3 Logarithms: the inverse question

Exponentiation asks: 2⁵ = ? Logarithms ask the reverse: 2 to what power gives 32? The answer, 5, is written log₂(32) = 5, read "log base 2 of 32".

Definition: log_b(y) = x means bˣ = y. The logarithm is an exponent. It answers "how many multiplications".

Two bases dominate. Base 10, written log (or log₁₀), connects to orders of magnitude: log(1,000) = 3, log(0.01) = −2. Base e ≈ 2.718, written ln (natural logarithm), appears wherever growth is continuous. You do not need to love e yet. Know that ln is log with base e, and that eˣ and ln x undo each other.

Logarithm rules mirror exponent rules, because logarithms are exponents:

| Rule | Example |
|---|---|
| log(a b) = log a + log b | log(100 × 10) = 2 + 1 = 3 |
| log(a/b) = log a − log b | log(100/10) = 2 − 1 = 1 |
| log(aⁿ) = n log a | log(10³) = 3 log 10 = 3 |
| log_b(b) = 1, log_b(1) = 0 | log₂(2) = 1, log₂(1) = 0 |

Domain warning: log of zero or a negative number does not exist in real numbers, because no power of a positive base is zero or negative. If a calculation asks for ln(−3), something upstream is wrong.

## 4.4 Solving exponential equations

To solve for a variable in an exponent, take logarithms of both sides and use log(aⁿ) = n log a to bring the exponent down.

Worked example. A debt of R$1,000 grows 2% per month: D(t) = 1,000 × 1.02ᵗ. When does it double? Solve 1.02ᵗ = 2. Take ln of both sides: t × ln(1.02) = ln 2. So t = ln 2 / ln 1.02 = 0.693/0.0198 ≈ 35.0 months. This confirms the 0.70/p approximation from section 4.2. The approximation was the shortcut; the logarithm is the exact tool.

Worked example, decay. A capacitor's voltage falls as V(t) = 12 × e^(−t/0.5), volts and seconds. When does it reach 3 V? Divide by 12: e^(−t/0.5) = 0.25. Take ln: −t/0.5 = ln 0.25 = −1.386. So t = 0.5 × 1.386 ≈ 0.69 s. Note the pattern: falling to a quarter takes twice as long as falling to a half (half would be t = 0.5 × ln 2 ≈ 0.35 s). Equal *ratios* take equal times. That is the fingerprint of exponential change.

## 4.5 Logarithmic scales: compressing the huge

When a quantity spans many orders of magnitude, physics reports its logarithm. Sound intensity level in **decibels**: each +10 dB means 10 times the intensity, +20 dB means 100 times. An increase of about 3 dB means roughly double. pH: each unit down means 10 times more acidic. Earthquake magnitude: each whole step is about 32 times the energy release.

The practical consequence: on a logarithmic scale, equal steps mean equal *multiplications*, not equal additions. Treating decibels like ordinary numbers — "80 dB plus 80 dB is 160 dB" — is wrong. Two equal 80 dB sources together give about 83 dB, because intensity doubled, and doubling is +3 dB.

## Summary

Exponents compress repeated multiplication; their rules count factors. Negative exponents are reciprocals, fractional exponents are roots, and exponents never distribute over addition. Exponential functions multiply by a fixed factor per step; doubling time and half-life measure their pace. Logarithms are exponents answering the inverse question, and they solve equations with the variable in the exponent. Logarithmic scales turn multiplication into addition.

**What you can now do:** simplify powers, recognise growth versus decay and estimate doubling time, solve exponential equations with logarithms, and read decibel-style scales without adding them like ordinary numbers.

**Used later in:** circuits (capacitor charging), thermodynamics and statistical physics (logarithms), waves and sound (decibels), calculus (derivatives of eˣ and ln x, PHYS-002).

## Calculation exercises

1. Simplify: (a) 3⁴ × 3², (b) 5⁶/5⁴, (c) (2³)², (d) 7⁰, (e) 4⁻², (f) 16^(1/2), (g) 8^(1/3).
2. Compute (3 + 4)² and 3² + 4². State the correct expansion of (a + b)².
3. A colony of 500 bacteria triples every 2 hours. Write N(t) with t in hours. How many after 6 hours?
4. Money grows 5% per year. Estimate the doubling time with 0.70/p. Then compute it exactly with logarithms.
5. Evaluate: (a) log₂(64), (b) log(10,000), (c) log(0.001), (d) ln(e³), (e) log₂(1).
6. Solve for t: 3ᵗ = 81. Then solve 2ᵗ = 100 using logarithms, to three significant figures.
7. A sample has half-life 8 days. Starting with 160 g, how much remains after 24 days? After 32 days?
8. A sound rises from 60 dB to 90 dB. By what factor did intensity multiply? Two identical 70 dB machines run together: about what level results?

## Solutions

1. (a) 3⁶ = **729**. (b) 5² = **25**. (c) 2⁶ = **64**. (d) **1**. (e) 1/16 = **0.0625**. (f) **4**. (g) **2**.
2. (3+4)² = **49**. 3² + 4² = **25**. Not equal. Correct: **(a + b)² = a² + 2ab + b²**.
3. Tripling every 2 hours means factor 3 per 2 hours: N(t) = 500 × 3^(t/2). At t = 6: 500 × 3³ = 500 × 27 = **13,500**.
4. Estimate: 0.70/0.05 = **14 years**. Exact: t = ln 2/ln 1.05 = 0.693/0.0488 ≈ **14.2 years**.
5. (a) **6**. (b) **4**. (c) **−3**. (d) **3**. (e) **0**.
6. 3⁴ = 81, so **t = 4**. t = ln 100/ln 2 = 4.605/0.693 ≈ **6.64**. Check: 2⁶ = 64, 2⁷ = 128, and 6.64 is between, closer to 7. Consistent.
7. 24 days is 3 half-lives: 160/8 = **20 g**. 32 days is 4 half-lives: 160/16 = **10 g**.
8. +30 dB means 10³ = **1,000 times** the intensity. Two equal sources double intensity: 70 + 3 ≈ **73 dB**, not 140 dB.

## Essay prompts

1. Explain why a debt growing 2% per month is more dangerous over 10 years than a fee adding a fixed R$20 per month to the same starting debt. Where does the exponential overtake, in words?
2. "Logarithms turn multiplication into addition." Explain what this buys you in practice, using either decibels or orders of magnitude. What information does a logarithmic scale throw away?
3. A student writes (x + 5)² = x² + 25 and, when corrected, says the rule "should" work that way. Explain why mathematics does not care what should work, using a numeric test and the meaning of squaring.
