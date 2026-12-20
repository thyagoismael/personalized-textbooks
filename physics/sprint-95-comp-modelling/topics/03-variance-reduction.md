# Topic 3 — Variance Reduction and Importance Sampling

The error of a Monte Carlo estimate is σ/√N. Increasing N is the blunt instrument; reducing σ is the craft. Variance-reduction techniques reshape the sampling so that effort is spent where the integrand matters, exploit known structure, and cancel fluctuations instead of merely averaging them down. A well-designed estimator can be worth orders of magnitude of raw samples, which is why this topic, not faster hardware, is where Monte Carlo practitioners earn their keep.

## Importance sampling

Write the integral I = ∫ f(x) dx as an expectation under a chosen density p(x):

$$ I = \int [f(x)/p(x)] p(x) dx = \langle f(x)/p(x) \rangle_{p} $$

Sampling x_{i} from p and averaging the weights w_{i} = f(x_{i})/p(x_{i}) estimates I. If p is chosen proportional to |f|, the weights are nearly constant and the variance nearly vanishes. The ideal p(x) = f(x)/I for positive f gives zero variance — and is useless, since it requires knowing I — but every step toward that ideal helps. The art is choosing a p that resembles f, is easy to sample, and is nonzero wherever f is nonzero. If p is too small somewhere f is appreciable, the weights there explode and variance becomes worse than uniform sampling; importance sampling done badly is worse than not doing it.

The singular integrand of the previous topic shows the ideal case. For I = ∫_{0}^{1} x^{−1/2} dx = 2, choose p(x) = (1/2) x^{−1/2}, sampled by x = u^{2} with u uniform. Every weight is f(x)/p(x) = 2 exactly: zero variance, the exact answer from a single sample. Real problems never match this perfectly, but the direction is clear — sample more densely where the integrand is large.

In statistical mechanics, importance sampling is the founding idea: configurations are sampled with probability proportional to their Boltzmann weight exp(−βE), so that thermal averages become plain averages over samples, instead of uniform samples reweighted by astronomically varying factors. The Metropolis algorithm (Topic 5) is precisely a machine for importance sampling from the Boltzmann distribution when it cannot be sampled directly.

## Antithetic variates and stratification

**Antithetic variates** pair each uniform u with its mirror 1 − u. If f is monotone, f(u) and f(1−u) are negatively correlated, so their average fluctuates less than either alone. For I = ∫_{0}^{1} exp(x) dx = e − 1 ≈ 1.71828, plain sampling has Var(exp(u)) ≈ 0.242, while the antithetic pair average (exp(u) + exp(1−u))/2 has variance about 0.0039 — a reduction by a factor of about 62, equivalent to 62 times as many plain samples, at the cost of one extra function evaluation per pair. A seeded run with 100000 pairs gives 1.71830, against a plain estimate 1.71907 from the same uniforms. The technique is nearly free and should be a default for monotone integrands over a symmetric interval, though it helps little when f is symmetric about the midpoint, since then f(u) = f(1−u) exactly.

**Stratified sampling** divides the domain into strata and samples each in proportion to its volume, guaranteeing coverage instead of hoping randomness provides it. Splitting [0, 1] into K equal strata with equal samples per stratum removes the variance contribution from random counts per stratum; for a smooth integrand the remaining variance comes only from variation within strata, which shrinks as strata narrow. Stratification is the Monte Carlo analogue of a grid, retaining randomness within cells. In high dimensions full stratification suffers the same explosion as grids, but stratifying a few important variables still pays.

## Control variates

If a function g(x) with known integral is strongly correlated with f, estimate instead the difference f − c g by Monte Carlo and add back the known integral of c g. The variance becomes Var(f − c g), minimized at c = Cov(f, g)/Var(g), giving a reduction factor 1 − ρ^{2} where ρ is the correlation coefficient. A correlation of 0.99 leaves only about 2 percent of the original variance. Control variates formalize a common-sense move: subtract off everything that can be computed analytically, and spend randomness only on the remainder. In physics simulations, a solvable reference system — an ideal gas, a harmonic solid, a mean-field model — often plays the role of g.

## Quasi-Monte Carlo, briefly

Low-discrepancy sequences (Sobol, Halton) fill space more evenly than random points, giving errors that decay faster than 1/√N for sufficiently smooth integrands in moderate dimensions, often approaching 1/N up to logarithmic factors. The cost is that classical error bars no longer apply directly; randomized variants restore error estimation by randomizing the sequence. Quasi-Monte Carlo is a reminder that "random" sampling is a means to even coverage and honest errors, not an end in itself.

## Choosing and validating a scheme

Variance reduction must be validated, not assumed. The practical test is empirical: run the plain and improved estimators, compare their sample variances and the resulting error bars at equal computational cost, and confirm that both estimates agree within errors. An estimator with a tiny error bar that disagrees with a cruder estimator is not efficient; it is biased or missing a region of the domain. Weight distributions deserve inspection in importance sampling: if a handful of samples carry most of the total weight, the effective sample size is tiny regardless of N. A common diagnostic is the effective sample size N_{eff} = (Σ w_{i})^{2} / Σ w_{i}^{2}, which equals N for equal weights and collapses toward 1 when one weight dominates.

> **Misconception:** Importance sampling is a free lunch — pick any peaked density and the error falls. The variance depends on the ratio f/p over the whole domain. A proposal that is too narrow misses tails of f and produces rare enormous weights; the sample variance then looks deceptively small until a tail event arrives and the estimate jumps. Heavy-tailed proposals, slightly broader than the target, are the safe default, and the weight distribution should always be examined.

## Worked examples

**Example 1 — Antithetic gain quantified.** For ∫_{0}^{1} exp(x) dx, plain sampling with N = 100000 has standard error √(0.242/100000) ≈ 0.00156. Antithetic pairing with 100000 pairs (200000 evaluations) has standard error √(0.0039/100000) ≈ 0.00020. Even per function evaluation, the antithetic scheme is about four times more accurate, equivalent to roughly sixteen times the plain sample count at equal cost — and the variance ratio of 62 at equal pair count shows how much cancellation the mirror pairing achieves.

**Example 2 — Importance sampling a peaked integrand.** Estimate I = ∫_{0}^{∞} exp(−x) cos^{2}(x) dx. The exact value is ∫_{0}^{∞} exp(−x) cos^{2}(x) dx = 0.5 + 0.1 = 0.6, using cos^{2}(x) = (1 + cos 2x)/2 and ∫_{0}^{∞} exp(−x) cos(2x) dx = 1/5. Sampling x from the exponential density p(x) = exp(−x) makes every weight cos^{2}(x), bounded between 0 and 1, with mean 0.6 and variance E[cos^{4}(x)] − 0.36. Expanding cos^{4}(x) = (3 + 4 cos(2x) + cos(4x))/8 and using ∫_{0}^{∞} exp(−x) cos(kx) dx = 1/(1+k^{2}) gives E[cos^{4}(x)] = (3 + 4/5 + 1/17)/8 ≈ 0.482, so the variance is about 0.122 and the standard error at N = 10000 is √(0.122/10000) ≈ 0.0035. Uniform sampling on a truncated interval would waste most points where exp(−x) is negligible and add truncation bias besides.

**Example 3 — Effective sample size.** An importance-sampling run produces weights: 999 weights of 1 and one weight of 1000, with N = 1000. Then Σ w_{i} = 1999 and Σ w_{i}^{2} = 999 + 1000000 = 1000999, so N_{eff} = 1999^{2}/1000999 ≈ 4.0. Despite a thousand samples, the estimate rests effectively on about four. The remedy is a better proposal, not more samples from the same one.

## Exercises

1. For I = ∫_{0}^{1} x^{2} dx = 1/3, plain uniform sampling has Var(x^{2}) = E[x^{4}] − (1/3)^{2} = 1/5 − 1/9. Compute it and the standard error at N = 10000.
2. Using importance density p(x) = 3x^{2} on [0, 1] for the same integral, what is every weight f(x)/p(x)? Comment on the variance and on why this choice is the ideal one.
3. A control variate has correlation ρ = 0.95 with the integrand. What fraction of the variance remains at optimal c, and what is the equivalent increase in sample size?
4. Antithetic pairing is applied to f(x) = (x − 1/2)^{2} on [0, 1]. Show that it gives no variance reduction, and compute the exact integral.
5. Stratified sampling splits [0, 1] into 10 strata for f(x) = x. Within each stratum of width 0.1, Var(f) = (0.1)^{2}/12. With 100 samples per stratum, compute the variance of the stratified estimator and compare with plain sampling at N = 1000, where Var(x) = 1/12.
6. Weights from an importance run: 500 weights of 2 and 500 weights of 0. Compute N_{eff} and interpret.

### Solutions

1. Var = 0.2 − 0.1111 = 0.0889. Standard error = √(0.0889/10000) ≈ 0.00298. So I ≈ 0.333 ± 0.003 at N = 10000.
2. Every weight is x^{2}/(3x^{2}) = 1/3, constant, so the variance is zero. The density p(x) = 3x^{2} is exactly f(x)/I, the zero-variance ideal, available here only because the integral was already known.
3. Remaining fraction 1 − ρ^{2} = 1 − 0.9025 = 0.0975, about 9.8 percent. This equals roughly a tenfold increase in sample size (1/0.0975 ≈ 10.3) at no extra sampling cost.
4. f(1−u) = (1/2 − u)^{2} = (u − 1/2)^{2} = f(u), so the pair average equals f(u) and nothing cancels. The integral is ∫_{0}^{1} (x−1/2)^{2} dx = 1/12 ≈ 0.0833.
5. The stratified estimator averages stratum means weighted by 0.1 each. Each stratum mean has variance ((0.01)/12)/100 = 8.33 × 10^{−6}; weighting by 0.1 and summing 10 independent strata gives total variance 10 × 0.01 × 8.33 × 10^{−6} = 8.33 × 10^{−7}, standard error about 0.00091. Plain sampling variance is (1/12)/1000 = 8.33 × 10^{−5}, one hundred times larger. Stratification removed the between-stratum variation, which for f(x) = x is most of the variance.
6. Σ w_{i} = 1000, Σ w_{i}^{2} = 500 × 4 = 2000, so N_{eff} = 1000^{2}/2000 = 500. Half the samples carry no weight; the effective count is the 500 nonzero ones, as intuition suggests.

## Essay prompts

1. Importance sampling with the exact density f/I has zero variance yet is useless. Explain the paradox and what it teaches about where the difficulty of an integral actually resides. Connect this to sampling Boltzmann distributions in statistical mechanics.
2. Compare antithetic variates, stratification, and control variates: what structure of the integrand does each exploit, when does each fail, and how would the failure show up in diagnostics?
