# 8. Hypothesis Thinking, Significance, and Statistical Traps

A coin tossed 100 times lands heads 60 times. Is it biased? A new process yields 52 good items per batch against the old 50. Is it better, or is that noise? A study reports an effect with p = 0.03. What, exactly, has been shown? Hypothesis testing is the formal machinery for "could noise explain this?" It is also the most misreported machinery in science and journalism. This topic teaches the logic correctly, with the traps named, because you will read claims using this language for the rest of your life.

## The logic: assume the boring explanation, measure surprise

State a **null hypothesis** H₀: the boring explanation — coin fair, process unchanged, no effect. State an **alternative** H₁: bias exists, process differs. Compute a **test statistic** summarizing the data (mean, proportion, difference). Then compute the **p-value**: the probability, assuming H₀ true, of obtaining a result at least as extreme as the one observed. Small p means the data would be surprising under H₀. If p falls below a pre-chosen **significance level** α, conventionally 0.05, the result is called **statistically significant** and H₀ is rejected. Otherwise we fail to reject H₀ — which is not proof H₀ is true, only that evidence is insufficient.

Read the definition again, because everything hinges on it: p = P(data this extreme | H₀), not P(H₀ | data). Those are different conditional probabilities, and confusing them is the base-rate error from Topic 1 in new clothes. Bayes' rule connects them, and the connection needs a prior. A p-value alone never gives the probability that a claim is true.

Worked example: 60 heads in 100 tosses. Under H₀ (p = 0.5), proportion has mean 0.5, standard deviation √(0.5×0.5/100) = 0.05. Observed 0.60 is z = (0.60−0.50)/0.05 = 2.0 standard deviations out. Two-sided p ≈ 2×0.0228 ≈ 0.046. Just below 0.05: significant, barely. With 55 heads, z = 1.0, p ≈ 0.32: no evidence of bias. Note how a handful of tosses flips the verdict at the boundary; the 0.05 line is a convention, not a cliff in nature. Report the p-value and effect size, not only the binary verdict.

Worked example: comparing two process means. Old: mean 50, new: mean 52, each n = 25, σ = 4 each (known or well estimated). Standard error of each mean: 4/5 = 0.8. Standard error of the difference: √(0.8² + 0.8²) ≈ 1.13. Observed difference 2 gives z ≈ 1.77, two-sided p ≈ 0.077. Not significant at 0.05. The improvement may be real but this experiment cannot distinguish it from noise; more data (larger n) shrinks the standard error. **Statistical power** is the probability of detecting an effect of a given size if it exists; underpowered studies produce inconclusive non-results, which are then misreported as "no effect".

> **Misconception:** "p = 0.03 means there is a 97% chance the effect is real." No. p = 0.03 means: if there were no effect, data this extreme would occur 3% of the time. The probability the effect is real also depends on how plausible it was beforehand and on power. With a low prior — testing a perpetual-motion claim — p = 0.03 should barely move you, and rightly so. Extraordinary claims require small p and replication, which is Bayes wearing work clothes.

## Errors, multiple testing, and fishing

Two error types. **Type I**: rejecting a true H₀ (false alarm), probability α by construction. **Type II**: failing to reject a false H₀ (miss), probability β; power = 1 − β. Lowering α raises β for fixed n; only more or better data improves both. Choose α by the cost of errors: a smoke alarm tolerates false alarms; a criminal conviction should not.

**Multiple testing**: run 20 independent tests at α = 0.05 on pure noise and the chance at least one is "significant" is 1 − 0.95²⁰ ≈ 0.64. Test 100 variables and about 5 will pass by chance. This is the engine of false discoveries when researchers test many outcomes and report only the significant ones (**p-hacking**, publication bias). Defences: pre-register the hypothesis and analysis, correct for multiplicity (Bonferroni: use α/m for m tests), and replicate. A single p = 0.04 from an exploratory trawl is weak evidence; the same p from a pre-registered single test is stronger. Context is part of the number.

Sample size planning runs the formulas backwards. To estimate a mean with σ = 10 to margin ±2 at 95% confidence: need 1.96×10/√n = 2, so √n = 9.8, n ≈ 96. To estimate a proportion to ±5 percentage points worst-case (p = 0.5): 1.96×0.5/√n = 0.05 gives n ≈ 384 — which is why national polls survey about 400–1000 people and why a poll of 40 friends means little. Margin of error shrinks as 1/√n; quadrupling cost halves it. Decide the precision the decision actually needs before buying data.

## Effect size, significance, and importance

Statistical significance is not practical importance. With n = 1,000,000, a mean difference of 0.01σ is highly significant and utterly irrelevant. With n = 8, a large real effect may be non-significant. Always ask: how big is the effect, in units that matter, with what interval? A drug lowering blood pressure by 0.5 mmHg at p = 0.001 is a triumph of sample size, not of medicine. Conversely "not significant" in a tiny study is absence of evidence, not evidence of absence. Confidence intervals (Topic 4) communicate both size and precision and should accompany or replace p-values.

## A field guide to traps

**Base-rate neglect** (Topic 1): a positive test for a rare condition is usually a false alarm. **Regression to the mean**: extreme measurements tend to be followed by less extreme ones, because part of the extremity was luck. The worst-performing machine this month improves next month with no intervention; crediting the intervention is the trap. **Survivorship bias**: studying only surviving companies, aircraft, or funds overstates success; the missing failures carried the information. **Confounding**: ice-cream sales and drowning correlate through summer heat; association without a mechanism or controlled comparison is not causation. **Cherry-picked axes and windows**: graphs starting axes above zero, time windows chosen after seeing data. **Averages hiding distribution**: mean income rising while median falls. **Simpson's paradox**: a trend within every subgroup reversing in pooled data, when subgroup sizes differ. Each trap has the same antidote: ask what the data-generating process was, what was excluded, what the comparison group is, and what noise alone would produce.

None of this makes statistics untrustworthy. It makes unexamined statistics untrustworthy. The machinery in this sprint — distributions, standard errors, propagation, fitting, tests — is how honest measurement distinguishes signal from noise. Used with priors stated, effects sized, multiplicity counted, and residuals inspected, it is the strongest tool available for deciding what is real.

## Exercises

1. 45 heads in 100 tosses of a supposedly fair coin. Compute z and approximate two-sided p. Significant at 0.05?
2. A mean of n = 49 measurements, σ = 14, gives x̄ = 103 against H₀: μ = 100. Compute z and p (two-sided). 
3. Two groups, n = 100 each, σ = 10 each, means differ by 3. Standard error of difference? z? Significant?
4. How many measurements (σ = 10) for a 95% margin of ±1 on the mean?
5. Twenty tests at α = 0.05, all nulls true. Expected number of false positives? P(at least one)?
6. A poll of n = 100 estimates a proportion near 0.5. Approximate 95% margin of error. For n = 400?
7. Effect: difference 0.5 units, σ = 10, n = 10,000 per group. Is it significant? Is it important? Compute z first.
8. Screening test from Topic 1: prevalence 0.1%, sensitivity 99%, false-alarm 1%. A positive result: probability of disease? Why does a "significant" association not settle the individual case?

## Solutions

1. Proportion 0.45, SE 0.05, z = −1.0, p ≈ 0.32. Not significant.
2. SEM = 14/7 = 2. z = 3/2 = 1.5, p ≈ 2×0.0668 ≈ 0.134. Not significant at 0.05.
3. SE_diff = √(100/100 + 100/100) = √2 ≈ 1.41. z = 3/1.41 ≈ 2.12, p ≈ 0.034. Significant, effect size 3 units = 0.3σ.
4. 1.96×10/√n = 1 gives √n = 19.6, n ≈ 384. Halving the margin from Exercise-style ±2 (n ≈ 96) quadrupled n.
5. Expected false positives 20×0.05 = 1. P(at least one) = 1 − 0.95²⁰ ≈ 0.64.
6. Margin ≈ 1.96×0.5/10 ≈ 0.098, about ±10 points. n = 400: ±4.9 points.
7. SE_diff = √(100/10000 + 100/10000) = √0.02 ≈ 0.141. z = 0.5/0.141 ≈ 3.54, p ≈ 0.0004: highly significant. Yet the effect is 0.5/10 = 0.05σ, practically negligible for most purposes. Significance tracks n; importance tracks effect size.
8. About 9% (Topic 1 calculation). The test is strongly associated with disease in populations, but for an individual with low prior probability, most positives are false alarms. Individual probability needs Bayes and the base rate, not only a p-value.

## Essay prompts

1. Why is P(data | H₀) not P(H₀ | data), and what extra ingredient converts one to the other?
2. What would break in a factory that tested 50 process tweaks, adopted the one with p < 0.05, and repeated this monthly?
3. Explain to a shopkeeper why the worst sales month is usually followed by a better one even if he changes nothing.

## Summary

Hypothesis testing asks how surprising data are under a null hypothesis; the p-value is P(extreme data | H₀), never directly the probability a claim is true. Significance at α = 0.05 is a convention balancing false alarms against misses, with power set by effect size and n. Multiple testing manufactures false positives; huge samples make trivial effects significant; base rates, regression to the mean, survivorship, and confounding are standing traps.

What you can now do: compute z and approximate p for proportions, means, and differences; plan sample size for a target margin; separate significance from importance; interrogate a statistical claim for multiplicity, base rate, and comparison group.

Forward link: this completes the probability and statistics node (math-probability-statistics). Its tools — distributions, uncertainty, fitting, significance — are assumed in every experimental sprint that follows, from mechanics labs to statistical mechanics.
