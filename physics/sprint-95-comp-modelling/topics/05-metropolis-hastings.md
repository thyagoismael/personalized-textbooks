# Topic 5 — Metropolis–Hastings and MCMC in Practice

The Metropolis algorithm, published in 1953 for simulating a system of interacting particles, and its generalization by Hastings, turn detailed balance into a practical recipe. Propose a move, accept or reject it by a rule involving only the ratio of target densities, and repeat. The resulting chain samples any distribution known up to normalization, in any number of dimensions, provided the proposals explore the space adequately. This topic states the algorithm, proves its correctness in outline, and confronts the practical question that dominates its use: how to choose proposals.

## The algorithm

Let the target density be π(x), known up to a constant factor, so that only ratios π(y)/π(x) can be computed. Let q(y | x) be a proposal density: from state x, propose y with density q(y | x). The Metropolis–Hastings acceptance probability is

$$ A(x \to y) = \min(1, \pi(y) q(x \mid y) / (\pi(x) q(y \mid x))) $$

One step: propose y from q(· | x), draw u uniformly on [0, 1), move to y if u < A, otherwise stay at x. The stay-put outcome is essential: rejected proposals still count as a sample of the current state, and omitting them biases the distribution toward states that are easy to leave.

When the proposal is symmetric, q(y | x) = q(x | y) — a Gaussian random-walk step y = x + σ z is the standard example — the q factors cancel and the rule reduces to the original Metropolis form A = min(1, π(y)/π(x)). For a Boltzmann target π ∝ exp(−βE), this is A = min(1, exp(−β ΔE)) where ΔE = E(y) − E(x): downhill moves in energy are always accepted, uphill moves with probability exp(−β ΔE). Temperature enters exactly as it should: at low temperature uphill moves are rare and the chain hugs low-energy states; at high temperature almost every move is accepted and the chain wanders nearly freely.

Correctness follows from detailed balance. For y ≠ x, the transition density is T(x → y) = q(y | x) A(x → y). Then π(x) T(x → y) = min(π(x) q(y | x), π(y) q(x | y)), which is symmetric in x and y, hence equals π(y) T(y → x). The chain therefore has stationary distribution π, provided it is irreducible and aperiodic, which proposal design must ensure.

## A first implementation

Sampling a standard normal target π(x) ∝ exp(−x^{2}/2) with Gaussian proposals of width σ takes a few lines:

```python
import numpy as np
rng = np.random.default_rng(4)
x, sigma, N = 0.0, 2.4, 200000
samples = np.empty(N); accepted = 0
for n in range(N):
    y = x + sigma * rng.standard_normal()
    if np.log(rng.random()) < -0.5*(y*y - x*x):
        x = y; accepted += 1
    samples[n] = x
print(accepted/N, samples[1000:].mean(), samples[1000:].var())
```

Comparing logarithms avoids overflow when densities are tiny, a habit worth forming before working with energies of many particles, where exp(−βE) underflows to zero in floating point. A seeded run with σ = 2.4 gives acceptance rate about 0.44, sample mean about 0.006, and sample variance about 1.014, consistent with the target mean 0 and variance 1 given the correlation between successive samples.

## Tuning the proposal width

Proposal width controls the trade-off between acceptance and exploration. With σ = 0.2 for the standard normal target, acceptance is about 0.94, but each step moves a tiny distance, so the chain diffuses slowly and successive samples are strongly correlated: the chain needs of order (1/0.2)^{2} = 25 steps to wander one standard deviation. With σ = 5.0, acceptance falls to about 0.24 and most proposals land in the tails and are rejected, so the chain sits still for long stretches, again producing correlated samples. With σ = 2.4, acceptance about 0.44, exploration per step is near optimal for this one-dimensional target.

Theory for high-dimensional Gaussian targets suggests an optimal acceptance rate near 0.234, with proposal width scaling as 2.4/√d times the target scale in each dimension. In one dimension the optimum is higher, around 0.44. These numbers are guides, not laws: the real objective is minimizing autocorrelation time per unit of computation, and acceptance rate is a convenient proxy. A practical workflow tunes σ during burn-in to hit a target acceptance range, then fixes it for production, since adapting proposals based on the chain's history can destroy the Markov property and bias results if done carelessly.

## Correlated targets and smarter proposals

Random-walk proposals struggle when the target is strongly correlated or has very different scales in different directions: a step size small enough for the narrow direction explores the long direction at a crawl. Remedies include rescaling variables, using a proposal covariance matched to the target covariance estimated from a pilot run, and gradient-based methods such as Hamiltonian Monte Carlo, which uses derivatives of log π to propose distant points with high acceptance. The lesson generalizes: MCMC efficiency is mostly geometry. Understanding the shape of the target — its scales, correlations, and bottlenecks between modes — matters more than raw step count.

Multimodal targets are the sharpest failure. If π has two well-separated peaks with a low-density valley between, a random-walk chain may spend the entire run in one peak, reporting a confident average that ignores the other. No within-run diagnostic based on a single chain can detect a mode never visited. Running several chains from dispersed starting points, and comparing their averages, is the standard defence, supplemented where necessary by tempering methods (Topic 8).

## Burn-in and starting points

The chain starts wherever the programmer puts it, often far from typical π values. Early samples reflect the starting point, not the target, and are discarded as burn-in. How much to discard is judged by watching observables relax to a fluctuating plateau, ideally from several starting points that converge to the same plateau. Starting inside the typical set — for instance at a mode or a physically reasonable configuration — shortens burn-in but does not remove the need to check. A chain that has not equilibrated does not produce slightly worse answers; it produces answers about the starting point.

> **Misconception:** A high acceptance rate means the sampler is working well. Acceptance near 1 usually means steps are so small that the chain barely moves, and samples are nearly copies of each other. Conversely, the rejected steps are not wasted computation to be discarded from the record: staying put on rejection is exactly what makes the stationary distribution correct. Efficiency is measured by independent information per unit cost — roughly, by autocorrelation time — not by acceptance alone.

## Worked examples

**Example 1 — One Metropolis step by hand.** Target π(x) ∝ exp(−x^{2}/2), current state x = 1.0, symmetric proposal y = 2.0. The density ratio is exp(−(4 − 1)/2) = exp(−1.5) ≈ 0.223, so the move is accepted with probability 0.223. If instead y = 0.5, the ratio is exp(−(0.25 − 1)/2) = exp(0.375) ≈ 1.455, capped at 1: the move toward the mode is always accepted. The asymmetry between these cases is what concentrates samples near the mode with the correct frequencies.

**Example 2 — Boltzmann acceptance at two temperatures.** A proposed move raises the energy by ΔE = 2 units (with Boltzmann's constant absorbed into the units). At temperature T = 1 (β = 1), acceptance probability is exp(−2) ≈ 0.135. At T = 4 (β = 0.25), it is exp(−0.5) ≈ 0.607. At T = 0.25 (β = 4), it is exp(−8) ≈ 0.00034. The same proposal mechanism thus interpolates between near-frozen optimization at low temperature and near-free wandering at high temperature, with correct Boltzmann sampling at every temperature in between.

**Example 3 — Asymmetric proposals.** Suppose the target is exponential, π(x) ∝ exp(−x) for x ≥ 0, and proposals are y = x × exp(σ z) with z standard normal, a multiplicative random walk that never proposes negative values. The proposal density ratio q(x | y)/q(y | x) equals y/x, so the acceptance probability is min(1, exp(−(y − x)) × y/x). Omitting the y/x Hastings factor would bias samples toward small x. The correction is not a refinement; it is required for the stationary distribution to be the target.

## Exercises

1. Target π(x) ∝ exp(−x^{2}/2), current x = −1.5, proposal y = −0.5 with symmetric q. Compute the acceptance probability.
2. A Boltzmann system at β = 2 proposes a move with ΔE = −3, and another with ΔE = +1. Give both acceptance probabilities.
3. A chain has acceptance rate 0.98 with proposal width σ = 0.05 for a target of width 1. Estimate the number of steps to diffuse across the target, and suggest a better σ.
4. Explain, using detailed balance, why rejected proposals must be recorded as repeated samples of the current state.
5. A proposal is y = x + 0.5 always (a fixed shift), with target uniform on a circle. Is the chain aperiodic? What goes wrong with time averages if the circle is discretized to 4 sites and the shift is one site?
6. In the code above, why is the acceptance test written with logarithms? What numerical failure does it prevent when βE is of order 1000?

### Solutions

1. Ratio = exp(−(0.25 − 2.25)/2) = exp(1.0) ≈ 2.72, capped at 1: always accepted, as the move is toward higher density.
2. ΔE = −3: exp(−β ΔE) = exp(6) > 1, so acceptance is 1. ΔE = +1: acceptance exp(−2) ≈ 0.135.
3. Random-walk diffusion: displacement after n accepted steps is about σ√n, so reaching displacement 1 needs n ≈ (1/0.05)^{2} = 400 steps. Increasing σ toward about 2.4 for a one-dimensional target of width 1 would bring acceptance near 0.44 and cut the correlation time drastically.
4. Detailed balance fixes the full transition kernel, including the probability of staying: T(x → x) includes all rejected proposals. The stationary distribution is a property of that kernel. Discarding repeats replaces it with a different kernel whose stationary distribution favours states with high escape probability, biasing averages.
5. On a continuous circle with irrational shift relative to circumference, the chain is ergodic in a deterministic sense but never randomizes; with 4 sites and shift 1, the chain cycles 0 → 1 → 2 → 3 → 0 with period 4. Time averages over complete cycles are correct for the uniform target, but the distribution at step n never converges, and any observable sampled at a fixed phase is completely biased. Periodicity must be broken, typically by sometimes staying put.
6. Densities like exp(−1000) underflow to 0 in double precision (smallest normal about 10^{−308}, and exp(−1000) ≈ 10^{−434}), making ratios 0/0. Comparing log u with −β ΔE keeps all quantities of order 1000 at most, well within floating-point range.

## Essay prompts

1. Prove that Metropolis–Hastings satisfies detailed balance, and explain why only density ratios appear. Why does this make sampling possible when the normalization is unknown, and what assumptions about proposals remain?
2. Acceptance rate is a proxy, not the objective. Discuss proposal tuning through the lens of autocorrelation and geometry, including correlated and multimodal targets, and how multiple chains help diagnose failures a single chain cannot see.
