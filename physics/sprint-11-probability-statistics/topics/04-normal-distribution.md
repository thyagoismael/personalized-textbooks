# 4. The Normal Distribution

Measure the same resistor a thousand times with a decent instrument and plot a histogram. Measure the heights of a thousand adults. Add up a thousand small independent errors. The same bell shape keeps appearing. The **normal distribution** (also called Gaussian) is the distribution of sums of many small independent contributions, which is why it dominates measurement science. It is also routinely abused: applied to data that are skewed, heavy-tailed, or bounded, where its tail probabilities are wrong by orders of magnitude. This topic teaches both the use and the limits.

## Definition and the standard normal

A normal random variable X with mean μ and standard deviation σ has density

f(x) = (1/(σ√(2π))) × exp(−(x−μ)²/(2σ²)).

You will rarely integrate this by hand. Instead, standardize: the **z-score** z = (x − μ)/σ says how many standard deviations x lies from the mean. Z = (X−μ)/σ is **standard normal**: mean 0, standard deviation 1. Its CDF is written Φ(z) = P(Z ≤ z), tabulated and built into every calculator and spreadsheet. All normal probabilities reduce to Φ values.

Key values worth memorizing:

| z | Φ(z) = P(Z ≤ z) | P(Z > z) |
|---|---|---|
| 0 | 0.5000 | 0.5000 |
| 0.5 | 0.6915 | 0.3085 |
| 1.0 | 0.8413 | 0.1587 |
| 1.5 | 0.9332 | 0.0668 |
| 1.645 | 0.9500 | 0.0500 |
| 1.96 | 0.9750 | 0.0250 |
| 2.0 | 0.9772 | 0.0228 |
| 2.5 | 0.9938 | 0.0062 |
| 3.0 | 0.9987 | 0.0013 |

Symmetry gives Φ(−z) = 1 − Φ(z). The famous intervals: P(|Z| ≤ 1) ≈ 0.683, P(|Z| ≤ 2) ≈ 0.954, P(|Z| ≤ 3) ≈ 0.997. The **68–95–99.7 rule**. In quality control, "six sigma" refers to keeping specification limits six standard deviations from the mean, where normal tail probability is about 2 in a billion — a claim that is only as good as the normality assumption, which real processes violate through drift, tool wear, and occasional blunders.

Worked example: bolt lengths normal, μ = 10.00 mm, σ = 0.10 mm. Specification 9.80 to 10.20 mm is μ ± 2σ, so about 95.4% pass and 4.6% are rejected. If the process improves to σ = 0.05 mm, the same limits are ±4σ, rejection ≈ 0.0063%, about 63 per million. Halving σ did not halve rejects; it divided them by roughly 700. That nonlinearity is why process capability work obsesses over σ.

Worked example: scores normal, μ = 100, σ = 15. P(score > 115) = P(Z > 1) ≈ 0.159. P(85 < score < 115) ≈ 0.683. P(score < 70) = P(Z < −2) ≈ 0.0228. Check plausibility: 70 is two standard deviations down, a few percent, yes.

> **Misconception:** "Everything is normally distributed if you collect enough data." No. The central limit theorem (below) is about averages, not about individual values. Incomes, city sizes, earthquake energies, and component lifetimes are not normal and do not become normal with more data; the histogram just reveals their true skewed shape more clearly. Forcing a normal model onto them underestimates extreme events, sometimes catastrophically — the standard criticism of pre-2008 financial risk models.

## The central limit theorem

The **central limit theorem** (CLT): the mean of n independent variables with finite variance, whatever their individual distribution, is approximately normal for large n, with mean μ and standard deviation σ/√n. "Large" depends on skewness: n = 30 is a common rule of thumb for mild distributions; heavily skewed ones need more. Dice averages are visibly bell-shaped by n = 5 or so, even though one die is flat.

This theorem is the engine under Topic 3's SEM and Topic 8's tests. It also explains why measurement noise is so often normal: each reading sums thermal noise, quantization, vibration, contact variation — many small independent pushes. When one contribution dominates (a loose cable, a drifting zero), normality fails and the histogram shows spikes or drift. Looking at the histogram is not optional decoration; it is the check on the model.

Worked example: individual package weights have μ = 500 g, σ = 20 g, distribution unknown but not crazy. Boxes of 25 packages: total mean 12,500 g, total σ = √25 × 20 = 100 g (variances add). P(box total > 12,700 g) = P(Z > 2) ≈ 0.0228. Note we needed no assumption about single-package shape, only independence and the CLT for the sum. Check units: σ_total = 100 g, deviation 200 g, z = 2, dimensionless. Good.

## Percentiles and inverse problems

Often the question runs backwards: what value cuts off the top 5%? Find z with Φ(z) = 0.95, namely z ≈ 1.645, then x = μ + 1.645σ. Top 2.5%: z = 1.96. This is how thresholds are set: a sensor alarm at μ + 3σ false-alarms about 0.13% of the time under normality; if it alarms daily, either the process moved or the model is wrong, and both possibilities deserve investigation rather than a wider threshold set by habit.

Confidence intervals are the same machinery pointed at μ. If x̄ is the mean of n measurements with known σ, then x̄ ± 1.96σ/√n is a **95% confidence interval** for μ: the procedure captures the true μ in 95% of repeated experiments. It does not mean "95% probability μ is in this particular interval" in the strict frequentist sense — μ is fixed, the interval is random — though with a flat prior the Bayesian credible interval gives nearly the same numbers. Topic 8 revisits the interpretation trap. For engineering use: report x̄, the interval, n, and how σ was obtained.

## When normal is the wrong model

Three warning signs. First, hard bounds: a normal model for a quantity that cannot be negative (concentration, lifetime) with μ comparable to σ assigns probability to impossible values; use a lognormal or similar instead. Second, heavy tails: if 4σ events happen monthly, the tails are not normal, and tail calculations from Φ are fiction. Third, mixtures: data from two machines with different means produce a two-humped or fat distribution; pooling them and quoting one σ hides the actual problem, which is that one machine is off. Stratify before you summarize.

The normal distribution also appears as an approximation to binomial and Poisson counts when counts are large (Topic 5), with a continuity correction: P(X ≤ k) for integer X approximates Φ((k + 0.5 − μ)/σ). The half-unit shift respects that integers occupy intervals of width 1.

## Exercises

1. X normal, μ = 50, σ = 4. Find P(X > 58), P(X < 42), P(46 < X < 54).
2. Find z-scores: x = 115 with μ = 100, σ = 15; x = 9.7 with μ = 10, σ = 0.1; x = 0 with μ = 5, σ = 2.
3. A process has μ = 200, σ = 10. What value is exceeded only 5% of the time? Only 2.5%?
4. n = 36 measurements, σ = 12 known, x̄ = 80. Give the 95% confidence interval for μ.
5. Single items: μ = 10, σ = 3. Mean of 9 items: find its standard deviation and P(mean > 12).
6. P(Z ≤ 1.5) = 0.9332. Find P(Z > 1.5), P(Z ≤ −1.5), P(−1.5 < Z < 1.5).
7. Specification μ ± 3σ rejects what fraction under normality? μ ± 1σ?
8. Lifetimes have μ = 100 h, σ = 80 h. A normal model gives P(lifetime < 0) = ? Why is the model unsuitable, and what would you check in data?

## Solutions

1. z = (58−50)/4 = 2: P ≈ 0.0228. By symmetry P(X < 42) ≈ 0.0228. 46 to 54 is μ ± 1σ: ≈ 0.683.
2. z = 1; z = −3; z = −2.5.
3. 200 + 1.645×10 ≈ 216.5. 200 + 1.96×10 = 219.6.
4. SEM = 12/6 = 2. Interval 80 ± 1.96×2 = 80 ± 3.92, i.e. about (76.1, 83.9).
5. σ_mean = 3/3 = 1. z = (12−10)/1 = 2, P ≈ 0.0228.
6. P(Z > 1.5) = 0.0668. P(Z ≤ −1.5) = 0.0668. Middle: 0.9332 − 0.0668 = 0.8664.
7. Outside ±3σ: about 0.27%. Outside ±1σ: about 31.7%.
8. z = (0−100)/80 = −1.25, Φ(−1.25) ≈ 0.1056. The model claims 10.6% negative lifetimes: impossible. Check histogram for skew; consider lognormal or Weibull (standard for lifetimes).

## Essay prompts

1. Why does the central limit theorem make averages normal even when individual values are not, and why does that not license calling the individual values normal?
2. What would break if a safety calculation used normal tails for a process with occasional blunders (wrong part, skipped step)? Which probability is underestimated, and by what mechanism?
3. Explain to a shopkeeper what "within two standard deviations about 95% of the time" promises and what it does not promise about tomorrow's delivery.

## Summary

The normal distribution is fixed by μ and σ; standardizing to z-scores reduces every question to Φ. The 68–95–99.7 rule, percentiles via inverse z, and confidence intervals x̄ ± 1.96σ/√n are the working tools. The central limit theorem justifies normality for averages, not for raw skewed data, and tail probabilities deserve suspicion whenever bounds, heavy tails, or mixtures are present.

What you can now do: convert between x and z, read tail and interval probabilities, set thresholds and confidence intervals, and state when the normal model should not be trusted.

Forward link: Topic 5 covers count distributions (binomial, Poisson) that the normal approximates for large counts; normal noise is the default error model in least-squares fitting (Topic 7) and in signal processing.
