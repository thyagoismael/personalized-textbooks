# Topic 6 — Simulating Statistical Systems: Observables and Errors

A statistical system in thermal equilibrium is a probability distribution over configurations: each configuration C of, say, N particles or spins occurs with Boltzmann probability proportional to exp(−βE(C)). Monte Carlo simulation generates configurations from this distribution and averages observables over them. This topic covers the full workflow — what averages mean, how thermodynamic quantities are extracted from fluctuations, how equilibration is judged, and, most importantly, how honest error bars are computed from correlated samples.

## Canonical averages

In the **canonical ensemble** at inverse temperature β = 1/(k_{B} T), the probability of configuration C is

$$ P(C) = \exp(-\beta E(C)) / Z, \qquad Z = \sum_{C} \exp(-\beta E(C)) $$

where the sum runs over all configurations and Z is the partition function. The thermal average of an observable O is ⟨O⟩ = Σ_{C} O(C) P(C). For any macroscopic system the number of configurations is astronomically large and Z cannot be computed by enumeration, but Metropolis sampling needs only energy differences, so averages are accessible without Z. Quantities that depend on Z itself, such as the absolute free energy F = −k_{B} T ln Z, require special techniques (thermodynamic integration, Bennett acceptance ratio) beyond plain sampling.

A two-level system illustrates the weights concretely. With energies 0 and ε, the excited-state probability is 1/(1 + exp(β ε)). For ε = 1 unit: at T = 0.5 (β = 2) the probability is 1/(1+e^{2}) ≈ 0.119; at T = 1 it is 1/(1+e) ≈ 0.269; at T = 2 it is 1/(1+e^{0.5}) ≈ 0.378, approaching 1/2 as temperature grows. A simulation of many independent two-level systems, or one system sampled over time, must reproduce these frequencies; it is a minimal test of any Boltzmann sampler.

## Fluctuations as measurements

Monte Carlo gives access not only to means but to variances, and in statistical mechanics variances are physical response functions. The heat capacity at constant volume follows from energy fluctuations:

$$ C_{V} = (\langle E^{2} \rangle - \langle E \rangle^{2}) / (k_{B} T^{2}) $$

Similarly, magnetic susceptibility follows from magnetization fluctuations, χ ∝ (⟨M^{2}⟩ − ⟨M⟩^{2})/(k_{B} T), and compressibility from particle-number fluctuations in the grand canonical ensemble. These fluctuation formulas are exact identities, and they are how simulation measures response without numerically differentiating noisy averages. They also explain why quantities like C_{V} peak at phase transitions: fluctuations themselves diverge there.

Estimating a variance from samples is noisier than estimating a mean, since it involves fourth moments of the underlying distribution. Heat capacities from short runs are correspondingly unreliable, and their error bars need the same correlated-sample treatment as any other observable, applied to the time series of E^{2} as well as E.

## Equilibration

Before production sampling, the system must forget its initial configuration. Ordered starts (all spins aligned) and disordered starts (random spins) approach equilibrium from opposite sides; agreement between the two, within errors, is strong evidence of equilibration. Watching the running average of energy settle onto a plateau is necessary but not sufficient: a system can sit on a metastable plateau for the entire run, especially near first-order transitions or in glassy systems, and a single chain cannot reveal what it never visits.

Equilibration time grows with system size and diverges near critical points, where fluctuations occur on all length scales (Topic 7). Budgeting a fixed fraction of a run for burn-in, without checking, is a common source of systematic error that no amount of production sampling repairs, because biased early samples contaminate the average in proportion to their share.

## Autocorrelation and effective sample size

Successive configurations from a Markov chain resemble each other. The **autocorrelation function** ρ(t) measures the correlation between an observable's values t steps apart; for many chains it decays roughly exponentially, ρ(t) ≈ exp(−t/τ), with correlation time τ. The variance of the sample mean over N correlated samples is inflated relative to independent sampling:

$$ \mathrm{Var}(\bar{O}) \approx \sigma_{O}^{2} (2\tau_{int}) / N $$

where τ_{int}, the integrated autocorrelation time, is about (1+ρ)/(1−ρ) for a first-order autoregressive process with lag-one correlation ρ. For ρ = 0.9, τ_{int} ≈ 19, so N = 190000 correlated samples carry the information of only about 190000/(2 × 19) ≈ 5000 independent ones. For ρ = 0.99, τ_{int} ≈ 199 and the effective count collapses by another factor of ten. Reporting σ/√N without the autocorrelation factor understates errors by √ (2 τ_{int}), easily a factor of 6 to 20 in practice. This is the single most common quantitative error in student and professional simulations alike.

Two standard remedies estimate the true error. **Blocking** (batch means): divide the run into blocks much longer than τ, treat block averages as independent, and compute the standard error from their scatter; increasing block size until the error estimate plateaus reveals τ. **Thinning**: keep every k-th sample with k of order τ, sacrificing data for approximate independence — simpler, but wasteful compared with blocking, which uses all samples. Either way, the run length that matters is N/(2 τ_{int}), the effective sample size, and simulation planning should target that number.

## Finite-size effects

Simulations study finite systems; physics questions usually concern the thermodynamic limit. Observables depend on system size L, and extrapolation in 1/L (or the appropriate scaling variable) is part of the measurement, not an afterthought. Periodic boundary conditions — wrapping the simulation box so particles leaving one side re-enter the opposite side — remove surface effects and mimic bulk behaviour far better than hard walls at the same size, at the cost of imposing an artificial periodicity that must be checked by varying L. Near critical points, finite-size scaling turns the size dependence itself into the tool for extracting critical exponents (Topic 7).

> **Misconception:** A long run automatically means a small error. Length in steps is meaningless without the autocorrelation time: a million steps with τ_{int} = 5000 contain about a hundred independent samples. The companion error is treating the standard deviation of the samples as the error of the mean; the former is a physical fluctuation width that does not shrink with run length, while the latter shrinks as 1/√N_{eff}. Confusing the two either inflates or deflates error bars by orders of magnitude.

## Worked examples

**Example 1 — Heat capacity from fluctuations.** A simulation at T = 2 (k_{B} = 1 units) measures ⟨E⟩ = −150.0 and ⟨E^{2}⟩ = 22600 over equilibrated samples. The energy variance is 22600 − 22500 = 100, so the standard deviation of E is 10 and C_{V} = 100/(1 × 4) = 25 in units of k_{B}. Note the numerical danger: the variance is a small difference of large numbers, so ⟨E^{2}⟩ must be accumulated in double precision and, better, the variance computed from deviations about a running mean.

**Example 2 — Error inflation by autocorrelation.** An observable has sample standard deviation σ = 2.0 over N = 40000 chain steps, with integrated autocorrelation time τ_{int} = 25. The naive error σ/√N = 2/200 = 0.01. The corrected error is σ √(2 τ_{int}/N) = 2 × √(50/40000) = 2 × 0.0354 ≈ 0.071, seven times larger. The effective sample size is N/(2 τ_{int}) = 800. To halve the true error requires four times the run: 160000 steps.

**Example 3 — Blocking in miniature.** A run is divided into 20 blocks of 5000 steps each. Block averages of the energy per spin have mean −1.450 and standard deviation across blocks 0.018. The standard error of the overall mean is 0.018/√20 ≈ 0.0040, so the result is reported as −1.450 ± 0.004, provided blocks are long compared with τ_{int}; if doubling block length (10 blocks) leaves the error estimate near 0.004, that condition is satisfied.

## Exercises

1. A two-level system has ε = 2 units. Compute the excited-state probability at T = 1 and T = 4 (k_{B} = 1).
2. At T = 1.5, a simulation gives energy variance Var(E) = 90 (k_{B} = 1). Compute C_{V}. If the same variance were measured at T = 3, what C_{V} would it imply?
3. A chain of N = 100000 steps has τ_{int} = 50 for the magnetization, whose sample standard deviation is 0.30. Compute the effective sample size and the error of the mean magnetization.
4. Lag-one autocorrelation is ρ = 0.95. Estimate τ_{int} and the factor by which the naive σ/√N error understates the true error.
5. Ordered and disordered starts give energy per spin −1.62 ± 0.01 and −1.55 ± 0.01 after the planned burn-in. What do you conclude, and what do you do?
6. Why does periodic boundary conditions reduce surface effects, and what artifact does it introduce that must be checked by varying system size?

### Solutions

1. P = 1/(1 + exp(β ε)). At T = 1, β ε = 2, P = 1/(1+e^{2}) ≈ 0.119. At T = 4, β ε = 0.5, P = 1/(1+e^{0.5}) ≈ 0.378.
2. C_{V} = Var(E)/(k_{B} T^{2}) = 90/2.25 = 40 (units of k_{B}). At T = 3, C_{V} = 90/9 = 10. The T^{2} denominator means equal fluctuations imply smaller heat capacity at higher temperature.
3. N_{eff} = N/(2 τ_{int}) = 100000/100 = 1000. Error = σ/√N_{eff} = 0.30/31.6 ≈ 0.0095. The naive error 0.30/√100000 ≈ 0.00095 would understate it tenfold.
4. τ_{int} ≈ (1+0.95)/(1−0.95) = 39. Error inflation factor √(2 τ_{int}) = √78 ≈ 8.8.
5. The two estimates differ by 0.07, seven times the quoted errors: at least one chain is not equilibrated, or the errors are understated through autocorrelation, or both. Extend burn-in and production, check autocorrelation times, and only trust the result once independent starts agree within honest errors. Averaging the two numbers as they stand would manufacture a value neither chain supports.
6. With periodic boundaries every particle has a full neighbourhood of other particles; there is no surface layer with missing neighbours, whose fraction would otherwise scale as area/volume and dominate small systems. The artifact is imposed periodicity: correlations cannot exceed the box size, wavelengths longer than the box are excluded, and a particle interacts with periodic images of others. Varying L and extrapolating checks that conclusions survive the thermodynamic limit.

## Essay prompts

1. Fluctuation formulas turn variances into response functions. Explain the physics behind C_{V} from energy fluctuations, why these quantities peak at phase transitions, and what this implies for simulation effort near critical points.
2. Autocorrelation is the hidden tax on Markov chain Monte Carlo. Explain how it inflates errors, how blocking estimates the true error, and why run length in steps is a meaningless figure of merit on its own.
