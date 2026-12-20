# 5. Poisson and Binomial Distributions

How many defective items in a batch of 20? How many customers arrive in the next hour? How many radioactive decays does a counter register in a minute? Counting questions split into two families. If there is a fixed number of trials, each succeeding or failing, the count is **binomial**. If events occur randomly in time or space at some average rate, with no fixed number of trials, the count is **Poisson**. Choosing the right family is most of the work; the formulas are short.

## The binomial distribution

Setup: n independent trials, each succeeds with probability p, fails with q = 1 − p. X = number of successes. Then

P(X = k) = C(n, k) p^k q^(n−k),

where C(n, k) = n!/(k!(n−k)!) counts the ways to choose which k trials succeed. The factorial n! = n×(n−1)×...×1, with 0! = 1. Mean E[X] = np. Variance Var(X) = npq, so σ = √(npq). These follow from linearity: X is a sum of n Bernoulli variables (Topic 2), each mean p, variance pq.

Worked example: 10 coin tosses, p = 0.5. P(exactly 3 heads) = C(10,3)/2¹⁰ = 120/1024 ≈ 0.117. Mean 5, σ = √2.5 ≈ 1.58. So 3 heads is (5−3)/1.58 ≈ 1.27σ below the mean: unremarkable, consistent with probability 0.117 for that exact value and about 0.17 for 3 or fewer.

Worked example: defect probability p = 0.05 per item, batch n = 20. Mean defects = 1, σ = √(20×0.05×0.95) = √0.95 ≈ 0.97. P(no defects) = 0.95²⁰ ≈ 0.358. P(at least one) ≈ 0.642. A batch averaging one defect still has a 36% chance of being clean and a substantial chance of two or more: P(X ≥ 2) = 1 − P(0) − P(1), and P(1) = 20×0.05×0.95¹⁹ ≈ 0.377, so P(X ≥ 2) ≈ 0.264. Planning that assumes "one defect per batch, exactly" will be wrong in both directions most of the time.

Worked example: a component works with probability 0.9; five in parallel, system needs at least... suppose it needs all five? P(all work) = 0.9⁵ ≈ 0.590. If it needs at least four: P(4) + P(5) = 5×0.9⁴×0.1 + 0.590 ≈ 0.328 + 0.590 = 0.919. Series systems multiply reliabilities down; redundancy with a voting rule buys them back. This arithmetic, with honest p values and independence checks, is reliability engineering in miniature.

> **Misconception:** "p = 0.05 and n = 20, so exactly one defect is guaranteed / most likely by far." The mean is 1, but P(X=1) ≈ 0.377, P(X=0) ≈ 0.358, P(X≥2) ≈ 0.264. The mean is an average over batches, not a promise per batch. The same error appears with "expected 2 customers per hour" treated as a schedule.

## The Poisson distribution

Setup: events occur independently at constant average rate λ (lambda) per interval — per hour, per metre of wire, per batch. X = number in one interval. Then

P(X = k) = e^(−λ) λ^k/k!.

Mean E[X] = λ and variance Var(X) = λ, so σ = √λ. Mean equals variance: a fingerprint of Poisson data. If counts in equal intervals have sample variance much larger than their mean, something violates the model — rate drifting, events clustering, intervals unequal. That check is used in quality control, epidemiology, and photon counting.

Worked example: customers arrive at λ = 2 per hour. P(none in an hour) = e^(−2) ≈ 0.135. P(exactly 1) = 2e^(−2) ≈ 0.271. P(exactly 2) = (4/2)e^(−2) ≈ 0.271. P(at least one) ≈ 0.865. Note P(1) = P(2): with λ = 2 the distribution peaks at both. σ = √2 ≈ 1.41, so hours with 0 or 5 customers are normal fluctuation, not necessarily a trend.

Worked example: flaws in wire, λ = 3 per 100 m. P(no flaw in 100 m) = e^(−3) ≈ 0.0498. P(at least two) = 1 − e^(−3) − 3e^(−3) = 1 − 4×0.0498 ≈ 0.801. For a 50 m piece, λ halves to 1.5: P(no flaw) = e^(−1.5) ≈ 0.223. Rate scales with interval size; that scaling is the model working as intended. Check limiting behaviour: λ → 0 gives P(0) → 1. Good.

Radioactive decay is the textbook Poisson process: each atom decays independently with tiny probability per second, enormous number of atoms. A counter averaging λ = 5 counts per minute has σ = √5 ≈ 2.24 counts; P(exactly 5) = e^(−5)5⁵/120 ≈ 0.175. Counting longer reduces relative fluctuation: in 100 minutes λ = 500, σ ≈ 22.4, relative σ/λ ≈ 4.5% instead of 45%. Relative precision improves as 1/√(total counts) — the same square-root law as Topic 3, because it is the same mathematics.

## Binomial meets Poisson, and both meet normal

When n is large, p small, and np = λ moderate, binomial ≈ Poisson. Example: n = 100, p = 0.02, λ = 2. Binomial P(0) = 0.98¹⁰⁰ ≈ 0.133; Poisson P(0) = e^(−2) ≈ 0.135. Close. This is why rare-event counts are modelled Poisson even when a trial count exists in principle.

When np and nq are both large (say above 10), binomial ≈ normal with μ = np, σ = √(npq), using the continuity correction from Topic 4. Poisson with large λ is likewise approximately normal, μ = σ² = λ. The three distributions are one landscape: exact counts for small numbers, normal approximation for large. Software computes exact values easily now, but the approximations build intuition for how σ scales, and intuition is what catches software misuse.

Choosing between models, ask: fixed number of trials with two outcomes? Binomial. Events in continuous time/space at a rate, no fixed trial count? Poisson. Measurement with continuous values and many small errors? Normal. If the data's variance-to-mean ratio contradicts the model (Poisson demands ratio 1; binomial demands variance below the mean since q < 1), believe the data and rethink: clustering, heterogeneity between batches, or a changing rate are the usual culprits. In manufacturing, defect counts more variable than Poisson usually mean the process is not in control — the statistics is diagnosing the factory.

One more consequence deserves emphasis, because it surprises everyone the first time: in a Poisson process, the waiting time between events is memoryless in a precise sense. If customers arrive at λ = 2 per hour, the probability that no customer arrives in the next half hour is e^(−1) ≈ 0.368, regardless of how long you have already waited since the last customer. The process does not become "due". The same holds for radioactive decays and, approximately, for many component failures during their useful life. Gamblers believe a run of losses makes a win due; Poisson and binomial processes have no memory to be due with. What does change with waiting is only your information about λ itself: a very long gap is evidence the rate is lower than you thought, which is a Bayes update about the parameter, not the process owing you an event. Keeping those two ideas separate — no memory in the process, learning about its rate — prevents a family of expensive intuitions, from doubling bets to assuming a machine that has not failed in years is now certain to fail tomorrow (wear-out is real, but it is a changing λ, not memory).

Staffing and inventory decisions live on the tail probabilities, not the mean. If λ = 2 customers per hour and one attendant handles 4 per hour comfortably, the overload probability is P(X ≥ 5) = 1 − P(0) − P(1) − P(2) − P(3) − P(4). With e^(−2) ≈ 0.1353, the terms are 0.1353, 0.2707, 0.2707, 0.1804, 0.0902, summing to 0.9473, so overload occurs about 5.3% of hours. Whether that is acceptable is a business decision; that it is 5.3% and not zero is the statistics. Designing to the mean guarantees regular overload, because the mean is exceeded roughly half the time.

## Exercises

1. n = 5, p = 0.5. Find P(X = 5), P(X ≥ 4), mean, σ.
2. Defect p = 0.1, n = 10. Find P(no defects), P(at least one), mean.
3. λ = 4 calls per hour. Find P(0), P(2), P(at least one).
4. λ = 1 flaw per 10 m. Find P(no flaw in 10 m) and in 30 m.
5. Binomial n = 200, p = 0.01. Approximate P(0) by Poisson and compare with exact 0.99²⁰⁰.
6. Counts per day over many days: mean 9, variance 36. Is Poisson plausible? What does the discrepancy suggest?
7. A shooter hits with p = 0.8, 5 shots. Find P(all hit) and P(at least 4 hit).
8. Poisson λ = 100. Give σ and approximate P(X > 120) using the normal approximation.

## Solutions

1. P(5) = 1/32 ≈ 0.031. P(≥4) = (5+1)/32 = 0.1875. Mean 2.5, σ = √1.25 ≈ 1.12.
2. P(0) = 0.9¹⁰ ≈ 0.349. P(at least one) ≈ 0.651. Mean 1.
3. P(0) = e^(−4) ≈ 0.0183. P(2) = e^(−4)×16/2 ≈ 0.147. P(at least one) ≈ 0.982.
4. e^(−1) ≈ 0.368. For 30 m, λ = 3: e^(−3) ≈ 0.0498.
5. λ = 2: Poisson P(0) ≈ 0.135. Exact 0.99²⁰⁰ ≈ 0.134. Excellent agreement.
6. Poisson requires variance = mean = 9, σ = 3. Observed variance 36, σ = 6: overdispersed. Rate varies by day, or events cluster. Do not use Poisson tail probabilities.
7. P(all) = 0.8⁵ ≈ 0.328. P(4) = 5×0.8⁴×0.2 ≈ 0.410. P(at least 4) ≈ 0.737.
8. σ = 10. z = (120.5 − 100)/10 ≈ 2.05 with continuity correction, P ≈ 0.020. Without correction z = 2, P ≈ 0.023. Either is a fine approximation; state which you used.

## Essay prompts

1. Why do binomial variance npq and Poisson variance λ both imply relative fluctuation shrinks like 1/√(count)? Connect to the square-root law for means.
2. What would break if arrivals came in clusters (a bus unloads twenty customers at once) but you staffed the shop using a Poisson model?
3. Explain to a shopkeeper why "average one defect per batch of twenty" still means many batches have none and many have two or more.

## Summary

Binomial counts successes in n fixed independent trials: mean np, variance npq. Poisson counts rate events in an interval: mean and variance both λ. Rare-event binomials approach Poisson; large counts of either approach normal. The variance-to-mean relationship is a diagnostic: when data violate it, the process, not the arithmetic, needs attention.

What you can now do: pick the right count model, compute exact probabilities and tail probabilities via complements, scale λ with interval size, and check a model's fingerprint against data.

Forward link: Poisson statistics govern photon and particle counting in physics (shot noise), queueing, and reliability; binomial sampling underlies Topic 8's proportion tests.
