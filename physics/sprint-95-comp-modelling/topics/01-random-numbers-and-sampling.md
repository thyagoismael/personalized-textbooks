# Topic 1 — Random Numbers and Sampling

Monte Carlo methods turn a question about a distribution into an experiment performed on a computer. Instead of evaluating an integral, a partition function, or an average over configurations analytically, one generates many representative random samples and averages over them. The method is only as trustworthy as the samples. This topic therefore begins with the raw material: uniform random numbers, how computers manufacture them deterministically, and how a stream of uniform numbers is transformed into samples from exponential, normal, discrete, and other distributions that physics requires.

## Uniform random numbers and pseudo-random generators

The primitive object is a random variable U uniformly distributed on the interval [0, 1). Its probability density is p(u) = 1 for 0 ≤ u < 1 and zero elsewhere, its mean is 1/2, and its variance is 1/12 ≈ 0.0833, so its standard deviation is about 0.289. The probability that U falls in any subinterval equals the length of that subinterval. Almost every sampling algorithm is a deterministic transformation of one or more such uniforms.

A computer cannot produce truly random numbers by arithmetic alone. It produces a **pseudo-random** sequence: a deterministic recurrence started from a seed, designed so that the output passes statistical tests for uniformity and independence. The classic example is the linear congruential generator,

$$ x_{n+1} = (a x_{n} + c) \bmod m, \qquad u_{n} = x_{n} / m $$

with integers a, c, m. With a = 1103515245, c = 12345, m = 2^{31}, and seed x_{0} = 42, the first outputs u_{n} are approximately 0.582, 0.520, 0.466, 0.777, and 0.423. The sequence is completely determined by the seed: rerunning with the same seed reproduces it exactly, which is a virtue for debugging and reproducibility, not a flaw. Changing the seed gives a statistically equivalent but different stream.

Modern generators, such as the Mersenne Twister (period 2^{19937} − 1) and the PCG family, have periods so large that exhaustion is not a practical concern, and pass far more stringent tests than early congruential generators, whose points fell on a small number of parallel planes in high dimensions. Two rules follow: use a well-tested library generator, and record the seed — a result that cannot be reproduced cannot be checked.

In Python, the standard modern interface is a generator object created with an explicit seed:

```python
import numpy as np
rng = np.random.default_rng(42)
u = rng.random(5)      # five uniforms in [0, 1)
```

The same seed gives the same five numbers on every run and on every machine with the same library version.

## The inverse-transform method

Suppose a random variable X has cumulative distribution function F(x) = P(X ≤ x). If U is uniform on [0, 1), then X = F^{−1}(U) has distribution F. The proof is one line: P(F^{−1}(U) ≤ x) = P(U ≤ F(x)) = F(x), because U is uniform. This **inverse-transform method** works whenever the cumulative distribution can be inverted in closed form.

The exponential distribution is the workhorse example. With rate λ, its density is p(x) = λ exp(−λ x) for x ≥ 0, its mean is 1/λ, and its cumulative distribution is F(x) = 1 − exp(−λ x). Inverting u = 1 − exp(−λ x) gives

$$ x = -\ln(1-u) / \lambda $$

Since 1 − U is also uniform on (0, 1], the simpler form x = −ln(u)/λ is equivalent in distribution and is what most codes use. Exponential samples model waiting times: radioactive decay intervals, free paths between collisions, and photon absorption depths all follow this law when the hazard rate is constant. The median waiting time is ln 2 / λ ≈ 0.693/λ, noticeably below the mean 1/λ, because the long tail pulls the mean upward.

A uniform variable on [a, b) is x = a + (b − a) u. A discrete variable taking values with probabilities p_{1}, p_{2}, …, p_{k} is sampled by dividing [0, 1) into intervals of those lengths and returning the index of the interval containing u. This is exactly how a loaded die, a branching ratio, or a choice among reaction channels is simulated.

## Sampling the normal distribution

The normal (Gaussian) distribution with mean μ and standard deviation σ has density

$$ p(x) = \exp(-(x-\mu)^{2} / (2 \sigma^{2})) / (\sigma \sqrt{2\pi}) $$

Its cumulative distribution has no elementary inverse, so inverse transform in closed form fails. The classical remedy is the **Box–Muller transform**: from two independent uniforms u_{1} and u_{2}, form

$$ R = \sqrt{-2 \ln u_{1}}, \qquad \theta = 2\pi u_{2} $$

$$ z_{1} = R \cos\theta, \qquad z_{2} = R \sin\theta $$

Then z_{1} and z_{2} are independent standard normal variables. The geometry explains why it works: a two-dimensional isotropic Gaussian has a uniformly distributed angle and a radius whose squared value, R^{2} = −2 ln u_{1}, is exponentially distributed. A general normal sample is x = μ + σ z. Normal samples appear everywhere in physics: thermal velocities in one dimension, measurement noise, and diffusion steps over a fixed time interval.

Modern libraries use faster algorithms (the ziggurat method) internally, but Box–Muller remains valuable because it is short, exact, and easy to verify. One caution: u_{1} must never be exactly zero, since ln 0 is undefined; generators returning values in [0, 1) make 1 − u_{1} ∈ (0, 1] a safe substitute.

## Rejection sampling

When a density p(x) is known only up to a normalization constant, or cannot be inverted, **rejection sampling** offers a general method. Choose a proposal density q(x) that is easy to sample and a constant M such that p(x) ≤ M q(x) everywhere. Sample x from q, sample u uniformly, and accept x with probability p(x)/(M q(x)); otherwise discard it and repeat. Accepted points are distributed exactly according to p. The acceptance probability is 1/M when p is normalized, so efficiency demands a proposal that hugs the target closely: a loose envelope wastes most samples.

Rejection sampling is exact but can be catastrophically inefficient in high dimensions, where a simple proposal almost never lands where the target density is appreciable. That failure is one of the main motivations for the Markov chain methods of later topics, which explore a distribution by walking rather than by independent proposals from afar.

## Checking a sampler

A sampler should be tested against known moments and known probabilities before it is trusted inside a larger simulation. For N independent samples, the sample mean has standard error σ/√N, so agreement within two or three standard errors is expected; agreement to many more digits than that is suspicious, and disagreement beyond three standard errors usually indicates a bug rather than bad luck. Histograms compared with the target density, and counts in bins compared with expected counts and their √N fluctuations, provide stronger checks than the mean alone, because a wrong distribution can share the correct mean.

> **Misconception:** Pseudo-random numbers are somehow second-class, and a simulation would be more scientific with truly random numbers from a physical device. For Monte Carlo estimation the opposite is usually true. What matters is that the sequence is statistically indistinguishable from independent uniforms for the quantities being estimated, and that the run can be repeated exactly. A recorded seed gives reproducibility, allows bugs to be isolated, and lets two algorithms be compared on identical random streams. An unrecorded physical source destroys all three advantages while adding no statistical quality that a modern generator lacks.

## Worked examples

**Example 1 — Exponential waiting time.** A detector records events as a Poisson process with rate λ = 2.0 per second. Sample a waiting time from u = 0.30 using x = −ln(u)/λ = −ln(0.30)/2.0 = 1.204/2.0 ≈ 0.602 s. The mean waiting time is 1/λ = 0.50 s and the median is ln 2/2.0 ≈ 0.347 s, so this sample lies above both, as roughly 30 percent of samples should, since P(X > 0.602) = exp(−2.0 × 0.602) = exp(−1.204) = 0.30 by construction.

**Example 2 — Box–Muller by hand.** Take u_{1} = 0.50 and u_{2} = 0.25. Then R = √(−2 ln 0.50) = √(1.386) ≈ 1.177 and θ = 2π × 0.25 = π/2. Hence z_{1} = 1.177 cos(π/2) = 0 and z_{2} = 1.177 sin(π/2) ≈ 1.177. Interpreted as a thermal velocity component with σ = 300 m/s, the second sample is v ≈ 353 m/s. Note that z_{1}^{2} + z_{2}^{2} = R^{2} = 1.386, close to the expected value 2 for the sum of two squared standard normals.

**Example 3 — Discrete sampling and its error.** A branching process chooses channel A with probability 0.7 and channel B with probability 0.3. Drawing u and returning A when u < 0.7 simulates it. In N = 10000 trials the count of A has mean 7000 and standard deviation √(N × 0.7 × 0.3) = √2100 ≈ 45.8. An observed count of 6910 is (7000 − 6910)/45.8 ≈ 2.0 standard deviations low: mildly unlucky, not evidence of a bug. A count of 6700 would be 6.5 standard deviations low and would demand investigation.

## Exercises

1. A uniform variable U on [0, 1) is transformed to X = 3 + 4U. Find the range, mean, and standard deviation of X.
2. Using x = −ln(u)/λ with λ = 0.5 per minute and u = 0.10, compute a waiting time. What fraction of waiting times exceed this value?
3. Apply Box–Muller to u_{1} = 0.80, u_{2} = 0.50. Compute R, θ, z_{1}, and z_{2}.
4. A fair die is simulated by returning 1 + floor(6u). Which interval of u gives face 4? What is the probability of face 4 in 6000 rolls, as a count with standard deviation?
5. Rejection sampling uses a proposal with M = 4 for a normalized target. What fraction of proposals is accepted on average, and how many proposals are needed on average for 5000 accepted samples?
6. A sampler claims to produce standard normals. In N = 40000 samples the mean is 0.021. Compute the standard error of the mean and judge whether the sampler is consistent with its claim.

### Solutions

1. X ranges over [3, 7). The mean is 3 + 4 × 0.5 = 5. The variance is 16 × (1/12) = 1.333, so the standard deviation is about 1.155.
2. x = −ln(0.10)/0.5 = 2.303/0.5 ≈ 4.61 minutes. By construction P(X > x) = u = 0.10, so 10 percent of waiting times are longer. The mean is 2.0 minutes; the tail is long.
3. R = √(−2 ln 0.80) = √(0.446) ≈ 0.668. θ = 2π × 0.50 = π. So z_{1} = 0.668 cos π ≈ −0.668 and z_{2} = 0.668 sin π = 0.
4. Face 4 requires floor(6u) = 3, i.e. 0.5 ≤ u < 0.667. The expected count in 6000 rolls is 1000 with standard deviation √(6000 × (1/6) × (5/6)) = √833 ≈ 28.9.
5. The acceptance probability is 1/M = 0.25. For 5000 accepted samples, about 5000/0.25 = 20000 proposals are needed on average.
6. The standard error is σ/√N = 1/√40000 = 1/200 = 0.005. The observed mean 0.021 is 4.2 standard errors from zero, which is unlikely for a correct sampler (probability of order 3 × 10^{−5}); the sampler or its seeding should be investigated.

## Essay prompts

1. Explain why reproducibility through a recorded seed is a scientific advantage rather than a compromise, and discuss what could still go wrong if a generator's period or correlations are inadequate for the dimension of a problem.
2. Compare inverse-transform, Box–Muller, and rejection sampling: what must be known about the target distribution in each case, when is each exact, and how does efficiency scale when the target becomes concentrated in a small region of a large space?
