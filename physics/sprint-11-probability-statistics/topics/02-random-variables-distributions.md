# 2. Random Variables and Distributions

A multimeter on a battery does not read exactly 12.00 V every time. It reads 12.01, 11.99, 12.03, 11.98. The true voltage is one number; the reading is a number that varies. A **random variable** is exactly that: a rule assigning a number to each outcome of an experiment. Once outcomes are numbers, we can average them, square them, graph how often each value occurs, and eventually attach an uncertainty to a measurement. Almost all of statistics, and all of experimental physics, is manipulation of random variables.

## Discrete random variables

A **discrete** random variable takes separated values: counts of defects, number of customers, face of a die. Its **probability mass function** (pmf) lists P(X = x) for each value x. The probabilities are non-negative and sum to 1. That sum is your first check on any table someone hands you.

Example: X = number of defective fuses in a sample, with P(X=0)=0.7, P(X=1)=0.2, P(X=2)=0.08, P(X=3)=0.02. Sum: 1.00. P(X ≥ 1) = 0.3, by complement or by adding 0.2+0.08+0.02. P(X ≤ 1) = 0.9.

The **cumulative distribution function** (CDF), written F(x) = P(X ≤ x), accumulates probability from the left. For the example, F(0)=0.7, F(1)=0.9, F(2)=0.98, F(3)=1. The CDF is non-decreasing, starts at 0, ends at 1, and jumps at values X can take. Any probability of the form P(a < X ≤ b) equals F(b) − F(a). The CDF is the universal description: it works for discrete and continuous variables alike, which is why software and tables are built around it.

A fair die: X takes 1 to 6, each with probability 1/6 ≈ 0.167. F(3) = P(X ≤ 3) = 0.5. Nothing surprising, but note the die is a model: a real die is slightly biased, and the pmf is our claim about it, testable by rolling many times (Topic 8).

## Continuous random variables and density

A **continuous** random variable takes values in an interval: voltage, length, time, temperature. For continuous X, P(X = exactly 12.000000...) = 0, because there are infinitely many possible values and probability is spread over them. This is not a paradox; it means probability attaches to intervals, not points. We describe the spread with a **probability density function** (pdf) f(x), defined so that

P(a ≤ X ≤ b) = integral of f(x) from a to b.

Density is probability per unit of x. If f(12) = 2 per volt, then a small interval of width 0.01 V near 12 V has probability about 2 × 0.01 = 0.02. Density can exceed 1 — a very concentrated variable has high density — but total area under f is exactly 1. Units check: f has units of 1/(units of X), so f × width is dimensionless, as a probability must be.

The simplest continuous distribution is **uniform** on [a, b]: f(x) = 1/(b−a) inside, 0 outside. A resistor chosen at random from a batch uniformly spread between 990 Ω and 1010 Ω: density 1/20 = 0.05 per ohm. P(between 995 and 1005) = 10 × 0.05 = 0.5. P(exactly 1000) = 0, but P(within 0.1 of 1000) = 0.2 × 0.05 = 0.01. In practice "exactly" always means "within the resolution of the instrument", which is an interval. That is how continuous models meet real readings.

> **Misconception:** "The density at the peak is the probability of that value." No. Density is not probability; only area is. A normal density with standard deviation 0.1 has peak height about 4 per unit, and a probability of 4 is nonsense. Confusing height with area is the continuous version of confusing a rate (km/h) with a distance (km).

## Expectation: the long-run average

The **expected value** or **mean** of X, written E[X] or μ, is the probability-weighted average of its values:

Discrete: E[X] = Σ x × P(X = x). Continuous: E[X] = integral of x f(x) dx.

For the die: E[X] = (1+2+3+4+5+6)/6 = 21/6 = 3.5. No single roll gives 3.5; the mean is the average over many rolls, and the centre of mass of the distribution. For the defective-fuse example: E[X] = 0×0.7 + 1×0.2 + 2×0.08 + 3×0.02 = 0.2 + 0.16 + 0.06 = 0.42 defects per sample. That is a planning number: inspect 100 samples, expect about 42 defects total, give or take fluctuation (Topic 3 quantifies the give-or-take).

Expectation is linear: E[aX + b] = aE[X] + b, and E[X + Y] = E[X] + E[Y] always, even if X and Y are dependent. That second fact is unusually generous — variance does not behave so well — and it powers many engineering estimates: expected total cost is the sum of expected part costs regardless of correlations.

But expectation is not the whole story, and it can mislead. A gamble paying R$ 1,000,000 with probability 0.001 and R$ 0 otherwise has expectation R$ 1,000. So does a certain R$ 1,000. They are not equivalent decisions for someone who cannot afford to lose. Expectation is the right criterion for repeated, survivable bets (insurance pricing, inventory, production yield) and the wrong sole criterion for one-shot, ruinous ones. Keep both the mean and the spread in view; that is why Topic 3 exists.

Worked example: a sensor reading X is uniform between 0 and 10 mV of noise. E[X] = 5 mV by symmetry; formally the integral of x×(1/10) from 0 to 10 is (1/10)(50) = 5. P(X > 8) = 2/10 = 0.2. Check: area from 8 to 10 under height 0.1 is 0.2. Good.

Worked example: two coins, X = number of heads. P(X=0)=0.25, P(X=1)=0.5, P(X=2)=0.25. E[X] = 0 + 0.5 + 0.5 = 1. Also by linearity: each coin contributes expectation 0.5, total 1. Two routes, same answer — use whichever is shorter, and use the other as a check.

## Joint behaviour, briefly

Two random variables measured together have a **joint distribution**. They are independent if knowing one tells nothing about the other: joint probabilities factor into products. Correlation, introduced properly in Topic 7, measures linear co-movement. For now, hold one fact: independence is a strong claim about the world, not a default. Temperature and resistance in the same box, load and deflection in the same beam, failures of parts from the same bad batch — all dependent. When a calculation multiplies probabilities or adds variances, ask what physical mechanism would make the variables independent. If there is no mechanism, there is no independence.

Also note the difference between a random variable and its observed values. X is the model; x₁, x₂, ..., xₙ are data. The sample average of data estimates E[X]; it is not E[X]. Confusing model quantities (μ, σ) with sample quantities (mean of data, standard deviation of data) causes half the errors in elementary statistics, and Topic 3 separates them carefully.

## Exercises

1. X takes values 0, 1, 2 with probabilities 0.5, 0.3, 0.2. Find E[X], F(1), and P(X ≥ 1).
2. A spinner gives X = 10 with probability 0.1, X = 0 with probability 0.9. Find E[X]. Is the mean a typical outcome? Comment in one line.
3. X is uniform on [0, 4]. Write f(x), find P(1 ≤ X ≤ 3), P(X > 3.5), and E[X].
4. A pdf is f(x) = 2x on [0, 1], zero elsewhere. Verify total area is 1, find P(X ≤ 0.5) and E[X].
5. Y = 3X + 2 where E[X] = 4. Find E[Y]. If also Z has E[Z] = 10, find E[X + Z] without any independence assumption.
6. Number of customers per hour: P(0)=0.1, P(1)=0.3, P(2)=0.4, P(3)=0.2. Find E[X] and P(X ≤ 1).
7. A reading is uniform between 11.9 V and 12.1 V. Find the density, P(reading within 0.02 V of 12.0), and E[reading].
8. X is 1 with probability p and 0 with probability 1−p (a Bernoulli variable). Find E[X] and F(0). What is P(X = 0.5)?

## Solutions

1. E[X] = 0 + 0.3 + 0.4 = 0.7. F(1) = 0.5 + 0.3 = 0.8. P(X ≥ 1) = 0.5.
2. E[X] = 1. No: outcomes are 0 or 10; the mean 1 never occurs. Mean ≠ typical when distribution is skewed.
3. f(x) = 1/4 = 0.25 on [0,4]. P(1 to 3) = 2 × 0.25 = 0.5. P(X > 3.5) = 0.5 × 0.25 = 0.125. E[X] = 2.
4. Integral of 2x from 0 to 1 = [x²] = 1. P(X ≤ 0.5) = 0.25. E[X] = integral of x×2x = integral of 2x² from 0 to 1 = 2/3 ≈ 0.667. Mean is right of centre because density grows with x.
5. E[Y] = 3×4 + 2 = 14. E[X+Z] = 14. Linearity needs no independence.
6. E[X] = 0.3 + 0.8 + 0.6 = 1.7 customers/hour. P(X ≤ 1) = 0.4.
7. Density = 1/0.2 = 5 per volt. Interval width 0.04 V, probability 0.04 × 5 = 0.2. E = 12.0 V by symmetry.
8. E[X] = p. F(0) = P(X ≤ 0) = 1−p. P(X = 0.5) = 0; X only takes 0 and 1.

## Essay prompts

1. Why is probability for a continuous variable attached to intervals rather than points, and how does instrument resolution rescue the idea of an "exact" reading?
2. What would break if you planned a business using only expected values, ignoring spread and ruin? Give a concrete scenario.
3. Explain to a shopkeeper what "expected 0.42 defects per sample" means when no sample can contain 0.42 of a defect.

## Summary

A random variable assigns numbers to outcomes. Discrete variables have a pmf summing to 1; continuous variables have a density whose area is probability; the CDF F(x) = P(X ≤ x) describes both. Expectation is the probability-weighted average, linear without any independence assumption, but silent about spread and risk.

What you can now do: read and check a pmf or pdf, compute CDF values and interval probabilities, compute expectations two ways, and distinguish model quantities from sample data.

Forward link: Topic 3 adds variance and standard deviation, the spread measures that turn a distribution into a measurement uncertainty; distributions return in statistical mechanics, where temperature itself is a statement about a distribution.
