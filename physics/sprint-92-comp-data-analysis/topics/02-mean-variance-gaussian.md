# Topic 2 — Mean, Variance, and the Gaussian Distribution

Repeat a measurement N times and you obtain N numbers, not one. This topic turns that list into two numbers — a best estimate and its uncertainty — and explains the probability distribution that justifies the procedure. The mathematics is elementary, but the interpretation is where most errors in data analysis are born. In particular, three different quantities are routinely confused: the spread of individual measurements, the uncertainty of their mean, and the probability that the true value lies in a stated interval. Keeping them separate is the main skill of this topic.

## The mean and the variance

Given measurements x_1, x_2, …, x_N of the same quantity, the **mean** is

$$ x̄ = (1/N) Σ_{i=1}^N x_i $$

where the sum runs over all N values. The mean is the value that minimises the sum of squared deviations Σ (x_i − a)² over choices of a, a fact that foreshadows least-squares fitting in Topic 5. It is also, for Gaussian errors, the most probable value of the quantity given the data.

The spread of the individual measurements is measured by the **sample variance**,

$$ s² = (1/(N−1)) Σ_{i=1}^N (x_i − x̄)² $$

and its square root s is the **sample standard deviation**. The denominator is N−1, not N, because the deviations are measured from the estimated mean rather than the unknown true mean; using x̄, which is fitted to the same data, makes the deviations systematically slightly too small, and dividing by N−1 exactly corrects the bias in s². For large N the distinction is negligible; for N = 5 it is a 25 percent correction to the variance and cannot be ignored.

The standard deviation s describes single measurements: roughly, a new measurement made the same way will typically fall within about s of the mean. It does not shrink as you take more data; with more data you merely know s more accurately. What shrinks is the uncertainty of the mean itself.

## The standard error of the mean

If each measurement has variance σ² and the measurements are independent, the variance of their sum is Nσ², so the variance of the mean is Nσ²/N² = σ²/N. Estimating σ by s gives the **standard error of the mean** (SEM):

$$ σ_x̄ = s/√N $$

This is the 1/√N law promised in Topic 1. It applies only to the random component and only when measurements are genuinely independent. Ten readings taken in one second from a slowly drifting instrument are not ten independent measurements; their mean does not enjoy the full √10 improvement, because the drift is common to all of them. Independence is a physical property of how the data were taken, not a gift of arithmetic.

## The Gaussian distribution

When a measurement error is the sum of many small independent contributions, the **central limit theorem** says the total is distributed according to the Gaussian (normal) distribution, whatever the individual contributions look like:

$$ P(x) = (1/(σ√(2π))) exp(−(x−μ)²/(2σ²)) $$

Here μ is the true mean and σ the standard deviation of single measurements. The curve is bell-shaped, symmetric about μ, and fully specified by those two parameters. Its key areas are worth memorising: 68.3 percent of probability lies within μ ± σ, 95.4 percent within μ ± 2σ, and 99.7 percent within μ ± 3σ. A deviation beyond 3σ should occur only about 3 times in 1000 for genuinely Gaussian errors — rare enough to prompt suspicion, common enough that in a dataset of 1000 points you expect about three such points and must not automatically delete them.

The Gaussian also explains why the mean and s are the right summaries: for Gaussian data they capture everything, and no other statistic extracts more information about μ. For heavily skewed distributions — counting experiments with few events, lifetimes, magnitudes — the mean and standard deviation can mislead, and the median or a full likelihood treatment (Topic 6) is safer. The median, the middle value when data are sorted, is robust: a single wild outlier moves the mean strongly but the median barely.

## Confidence intervals and the t distribution

Quoting x̄ ± σ_x̄ gives roughly a 68 percent interval for the true value. For a 95 percent interval with large N, multiply by 1.96 ≈ 2. With small N, s itself is uncertain, and the correct multiplier comes from Student's **t distribution**, which has heavier tails than the Gaussian. For N = 8 (7 degrees of freedom), the 95 percent multiplier is 2.36; for N = 5, it is 2.78; only beyond about N = 30 does it approach 1.96. Using 2.00 with five measurements understates the 95 percent interval by nearly 30 percent. The phrase "degrees of freedom", ν = N−1 here, counts the independent pieces of information left after estimating parameters from the data; it returns centrally in chi-squared tests in Topic 7.

Interpretation needs care. A 95 percent confidence interval is produced by a procedure that, repeated many times, brackets the true value 95 percent of the time. It is not, strictly, a 95 percent probability that this particular interval contains the truth — the truth is fixed, the interval is what was random. In practice physicists often speak loosely, but when a result is borderline, the distinction matters and the careful statement is the procedural one.

## Counting statistics

Many physics measurements count events: decays, photons, particles. For a Poisson process with mean count μ, the variance equals the mean, so the standard deviation of a count of N events is √N. Counting 100 events gives a 10 percent statistical uncertainty; 10,000 events give 1 percent. This is the same square-root law in another costume, and it sets hard limits: no analysis trick beats √N counting statistics. When counts are large, the Poisson distribution is well approximated by a Gaussian with σ = √N; when counts are below about 20, the asymmetry matters and intervals should be computed from the Poisson distribution directly.

> **Misconception:** The standard deviation and the standard error of the mean are the same thing, so error bars should show whichever is smaller. They answer different questions. s predicts the scatter of the next single measurement; s/√N states how well the mean is known. Quoting s/√N where s belongs makes data look far more consistent than they are, and quoting s where s/√N belongs throws away the benefit of repetition. Every error bar should be labelled with which quantity it shows. A related error: believing that because the SEM shrinks without limit, enough repetition defeats any uncertainty. It defeats only independent random error; systematic error and correlated noise set a floor.

## Worked examples

**Example 1 — Eight measurements of g.** Values in m/s²: 9.78, 9.84, 9.81, 9.79, 9.83, 9.80, 9.85, 9.82. The sum is 78.52, so x̄ = 9.815 m/s². The squared deviations sum to 0.0042, giving s² = 0.0042/7 = 0.00060 and s = 0.024 m/s². The standard error is 0.024/√8 = 0.0087 m/s². Report g = 9.815 ± 0.009 m/s² as a roughly 68 percent interval, or use t = 2.36 for 95 percent: 9.815 ± 0.020 m/s². Note that s = 0.024 describes single trials; the mean is known about three times better.

**Example 2 — How many counts?** A detector records 2,500 counts in a run, a 1/√2500 = 2 percent statistical uncertainty. To reach 0.5 percent requires (2/0.5)² = 16 times as many counts, that is 40,000. If the run takes 10 minutes, the improved run takes 160 minutes. Square-root laws make precision expensive, and the time is often better spent reducing systematic error once statistical error falls below it.

**Example 3 — Mean versus median.** Six timings in seconds: 4.2, 4.5, 4.4, 4.6, 4.3, 7.9. The mean is 29.9/6 = 4.98 s, dragged up by the last value, which was probably a fumbled stopwatch. The median is (4.4 + 4.5)/2 = 4.45 s, close to the bulk of the data. The honest response is to investigate the 7.9 s value — was there a recorded reason to reject it? — not to delete it silently because it is inconvenient. Topic 4 returns to outliers.

## Exercises

1. Five voltages in volts: 2.41, 2.38, 2.45, 2.40, 2.43. Compute the mean, s, and the standard error. Give a 95 percent interval using t = 2.78.
2. A quantity is measured with single-measurement σ = 0.40. How many independent measurements are needed for the mean to have σ_x̄ = 0.05? For σ_x̄ = 0.01?
3. For Gaussian errors, what fraction of measurements fall outside μ ± 2.5σ? In 2,000 measurements, about how many fall outside μ ± 3σ?
4. A count of 400 events is recorded. Estimate its standard deviation and relative uncertainty. How long must counting continue, at the same rate, to halve the relative uncertainty?
5. Explain why s² uses N−1. What goes wrong, conceptually, if N = 1?
6. A dataset of N = 100 has s = 3.0. A student quotes the mean ± 3.0 and another quotes mean ± 0.30. Which is the uncertainty of the mean, and what does the other number describe?

### Solutions

1. Sum = 12.07, mean = 2.414 V. Squared deviations sum to 0.00292; s² = 0.00292/4 = 0.00073, s = 0.027 V. SEM = 0.027/√5 = 0.012 V. The 95 percent interval is 2.414 ± 2.78 × 0.012 = 2.414 ± 0.034 V.
2. N = (0.40/0.05)² = 64. For 0.01, N = (0.40/0.01)² = 1600. Each factor of 5 in precision costs a factor of 25 in data.
3. Within 2.5σ lies 98.76 percent, so 1.24 percent fall outside. Outside 3σ lies 0.27 percent, so about 5 or 6 of 2,000 measurements.
4. σ = √400 = 20 events, a 5 percent relative uncertainty. Halving it needs four times the counts, so four times the counting duration in total.
5. Deviations are measured from x̄, estimated from the same data, which absorbs one degree of freedom and biases the sum of squared deviations downward; N−1 corrects this. With N = 1 there is no information about spread at all, and s is undefined — correctly, since one measurement cannot estimate its own random error from scatter.
6. The uncertainty of the mean is s/√N = 3.0/10 = 0.30. The value 3.0 is the standard deviation, describing the scatter of individual measurements.

## Essay prompts

1. The central limit theorem is often called the reason Gaussian errors are everywhere in physics. Explain the theorem, state its assumptions, and give two physical situations where errors are not Gaussian and the mean-plus-standard-deviation summary misleads. What should be done instead?
2. "With enough data, any quantity can be measured arbitrarily well." Attack and defend this claim using the 1/√N law, systematic floors, and correlated noise. Where does the claim fail first in a real experiment?
