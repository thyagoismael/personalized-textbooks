# Topic 2 — Monte Carlo Integration and Error Scaling

An integral is an average multiplied by a volume. That simple observation is the whole basis of Monte Carlo integration: sample points at random in the integration region, average the integrand there, multiply by the volume, and the result estimates the integral with an error that can itself be estimated from the samples. The method looks crude beside deterministic quadrature in one dimension, yet it becomes indispensable in high dimensions, where grids explode and random sampling does not.

## The mean-value estimator

Consider the one-dimensional integral

$$ I = \int_{a}^{b} f(x) dx $$

Draw N points x_{i} uniformly in [a, b). The expected value of f(x_{i}) is I/(b − a), so the estimator

$$ I_{N} = (b-a) \sum_{i=1}^{N} f(x_{i}) / N $$

is unbiased: its expectation over the random points equals I exactly, for every N. Its variance follows from the variance of a sample mean. If σ_{f}^{2} is the variance of f(x) for x uniform on [a, b), then

$$ \mathrm{Var}(I_{N}) = (b-a)^{2} \sigma_{f}^{2} / N $$

and the standard error is (b − a) σ_{f} / √N. In practice σ_{f} is estimated from the samples themselves, using the sample variance of the f(x_{i}) values. A Monte Carlo integral should therefore always be reported as a value plus an error bar, for example I = 0.7463 ± 0.0006, never as a bare number.

The error shrinks as 1/√N. Halving the error requires four times as many samples; gaining one decimal digit requires one hundred times as many. This slow convergence is the price of the method, and it must be weighed honestly against alternatives whenever alternatives exist.

## Hit-or-miss estimation

A special case counts points under a curve or inside a region. To estimate π, sample points uniformly in the unit square and count the fraction p falling inside the quarter circle x^{2} + y^{2} ≤ 1. The quarter circle has area π/4, so π ≈ 4p. With N = 100000 points from a seeded generator, a typical run gives p ≈ 0.7881 and hence π ≈ 3.152, with standard error 4√(p(1−p)/N) ≈ 0.0052. The true value 3.14159 lies about two standard errors below the estimate: normal luck, correctly described by the error bar. With N = 1000000 the same procedure gives about 3.1426 ± 0.0016. Hit-or-miss is pedagogically clear but statistically wasteful compared with the mean-value estimator applied to a smooth integrand, because it throws away the value of f and keeps only a yes-or-no answer.

```python
import numpy as np
rng = np.random.default_rng(1)
N = 100000
x, y = rng.random(N), rng.random(N)
p = np.mean(x**2 + y**2 <= 1.0)
print(4*p, 4*np.sqrt(p*(1-p)/N))
```

## Why dimension changes everything

Deterministic quadrature on a grid suffers the **curse of dimensionality**. A rule using n points per dimension needs n^{d} points in d dimensions: with n = 10, that is 100 points in two dimensions, 10^{6} in six dimensions, and 10^{10} in ten dimensions. Monte Carlo error, by contrast, scales as σ_{f}/√N with no explicit dependence on d. The integrand's variance may grow with dimension — often it does, sometimes severely — but there is no exponential grid factor. For integrals over the configuration space of many particles, where d is hundreds or thousands, Monte Carlo is frequently the only feasible approach.

The converse also holds. In one dimension, a smooth integrand is integrated far more accurately by Simpson's rule or Gauss quadrature with a few dozen points than by Monte Carlo with millions. Choosing Monte Carlo in low dimensions for a smooth problem, without a reason such as a complicated domain or a noisy integrand, is poor engineering. The method earns its place through dimension, irregular geometry, or an integrand defined by a simulation rather than a formula.

## Estimating the error honestly

Three checks protect against fooling oneself. First, the quoted standard error assumes independent samples; correlated samples, as produced by Markov chains, have larger true errors (Topic 6). Second, the sample variance is itself an estimate, reliable only when N is large enough that rare large values of f have been seen representatively; an integrand with a narrow tall spike may be missed entirely, giving a confident and wrong answer with a tiny error bar. Third, convergence should be verified empirically: doubling N should move the estimate by roughly the quoted error, and independent runs with different seeds should scatter consistently with the error bars.

Sample size planning follows from a pilot run: estimate σ_{f} from a few thousand points, then choose N to reach the target error before committing to a long computation. This prevents both wasteful over-sampling of easy integrals and under-powered runs whose error bars swamp the effect being measured. A useful habit is to track the running estimate as N grows. Early values wander; the estimate should settle into a band of width shrinking like 1/√N. A sudden jump late in the run signals a rare event finally sampled, and the earlier error bar was overconfident.

## Integrals as expectations

The mean-value estimator generalizes: for any density p(x), the expectation of a function g is

$$ \langle g \rangle = \int g(x) p(x) dx \approx \sum_{i=1}^{N} g(x_{i}) / N $$

with x_{i} sampled from p. Thermal averages in statistical mechanics have exactly this form, with p the Boltzmann distribution over configurations. Monte Carlo integration and statistical simulation are therefore the same idea viewed from two sides: one estimates integrals by sampling, the other estimates physical averages by sampling configurations. Everything that follows — importance sampling, Markov chains, the Ising model — is machinery for sampling from the right p when direct sampling is impossible.

> **Misconception:** Monte Carlo error is a defect that better coding can remove, or the estimate becomes exact once N is "large enough". The 1/√N error is intrinsic to averaging random samples; no implementation trick changes the exponent, although variance-reduction techniques (Topic 3) can shrink the prefactor σ_{f} dramatically. A related error is reporting many decimal places from a single run: digits beyond the standard error are noise dressed as precision, and comparing two such numbers digit by digit is meaningless.

## Worked examples

**Example 1 — A smooth integral.** Estimate I = ∫_{0}^{1} exp(−x^{2}) dx, whose true value is 0.746824. Sampling N = 100000 uniform points and averaging exp(−x^{2}) gives, in a seeded run, 0.74627 with sample standard deviation of f about 0.201, hence standard error 0.201/√100000 ≈ 0.00064. The estimate 0.7463 ± 0.0006 agrees with the true value within one standard error. To reach a standard error of 10^{−5} would require N ≈ (0.201/10^{−5})^{2} ≈ 4 × 10^{8} samples — a vivid measure of the 1/√N cost, and a case where deterministic quadrature wins easily.

**Example 2 — How many samples for π?** The hit-or-miss estimator of π has standard error about 4√(0.785 × 0.215/N) ≈ 1.64/√N. For a standard error of 0.001, N ≈ (1.64/0.001)^{2} ≈ 2.7 × 10^{6} points. For a standard error of 10^{−6}, N ≈ 2.7 × 10^{12}, far beyond a casual computation. Monte Carlo is a poor way to compute π; it is a good way to compute integrals that no grid can reach.

**Example 3 — Volume in high dimensions.** The volume of a unit ball in d dimensions, estimated by hit-or-miss in the cube [−1, 1]^{d}, becomes hard for a different reason: the ball occupies a vanishing fraction of the cube. In d = 10 the ball volume is π^{5}/120 ≈ 2.55 while the cube volume is 2^{10} = 1024, a fraction of only 0.0025. Of N = 100000 points, about 250 fall inside, giving a relative error near 1/√250 ≈ 6 percent. The cure is not blindly more points but sampling concentrated where the integrand lives — the subject of the next topic.

## Exercises

1. An estimator has standard error 0.02 at N = 25000. What N gives a standard error of 0.005, assuming the same integrand variance?
2. Estimate I = ∫_{0}^{π} sin(x) dx by the mean-value method in expectation: what is E[f(x)] for x uniform on [0, π], and what factor multiplies the sample mean? The true integral is 2.
3. In a hit-or-miss run with N = 40000, the fraction inside a region is p = 0.30. Compute the standard error of p and of the area estimate if the sampling box has area 6.
4. A grid rule uses 20 points per dimension. How many points are needed in d = 3, 6, and 9 dimensions? Compare with Monte Carlo at fixed N = 10^{6}.
5. Two independent Monte Carlo runs give 5.10 ± 0.04 and 5.22 ± 0.04 for the same integral. Are they consistent? Compute the difference in units of the combined standard error.
6. The integrand f(x) = x^{−1/2} on (0, 1] has integral 2. Explain why uniform sampling gives an unreliable error bar even though the estimator is unbiased. Hint: consider E[f(x)^{2}].

### Solutions

1. Error scales as 1/√N, so reducing it by a factor of 4 requires 16 times the samples: N = 400000.
2. E[sin x] = I/π = 2/π ≈ 0.637. The estimator is I_{N} = π times the sample mean of sin(x_{i}).
3. Standard error of p is √(0.30 × 0.70/40000) = √(5.25 × 10^{−6}) ≈ 0.00229. The area estimate is 6p = 1.80 with standard error 6 × 0.00229 ≈ 0.0137.
4. Grid sizes: 20^{3} = 8000, 20^{6} = 6.4 × 10^{7}, 20^{9} = 5.12 × 10^{11}. Monte Carlo at N = 10^{6} has error σ_{f}/1000 regardless of d, provided σ_{f} does not itself explode.
5. The difference is 0.12. The combined standard error is √(0.04^{2} + 0.04^{2}) ≈ 0.0566. The difference is 0.12/0.0566 ≈ 2.1 combined standard errors: borderline but not damning; more samples or a check for correlated samples is warranted before claiming a discrepancy.
6. E[f(x)^{2}] = ∫_{0}^{1} x^{−1} dx diverges, so f has infinite variance under uniform sampling. The sample variance is dominated by the smallest x sampled and grows without settling; the usual standard-error formula, which assumes finite variance, does not apply, and convergence is slower and erratic. Importance sampling with a density proportional to x^{−1/2} fixes it (Topic 3).

## Essay prompts

1. Monte Carlo integration is simultaneously crude in one dimension and indispensable in a hundred. Explain the trade-off quantitatively, including the role of integrand variance, and give criteria for choosing between deterministic quadrature and Monte Carlo.
2. An error bar is part of the result. Discuss what a Monte Carlo standard error does and does not guarantee, using the narrow-spike integrand and the infinite-variance integrand as cautionary cases. How would a careful practitioner detect each failure?
