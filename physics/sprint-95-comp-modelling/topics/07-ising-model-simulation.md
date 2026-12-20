# Topic 7 — Simulating the Ising Model

The two-dimensional Ising model is the hydrogen atom of statistical mechanics: simple enough to solve exactly, rich enough to exhibit a genuine phase transition, and the standard testbed for Monte Carlo methods. Simulating it exercises every idea from previous topics — Boltzmann sampling by Metropolis, equilibration, autocorrelation, fluctuation observables, finite-size effects — and adds a phenomenon of its own: critical slowing down, where the simulation becomes hardest exactly where the physics is most interesting.

## The model

Spins s_{i} = ±1 sit on a square lattice, each interacting with its four nearest neighbours. The energy (Hamiltonian) in zero external field is

$$ E = -J \sum_{\langle i,j \rangle} s_{i} s_{j} $$

where the sum runs over nearest-neighbour pairs and J > 0 favours alignment (ferromagnetism). Each aligned bond contributes −J, each anti-aligned bond +J. The ground states are all spins up and all spins down, with energy per spin −2J (two bonds per spin after sharing). At low temperature the system orders: most spins align, and the magnetization per spin m = Σ_{i} s_{i} / N is near ±1. At high temperature thermal disorder wins and m fluctuates around 0. Between the regimes lies a continuous phase transition at the Onsager critical temperature

$$ k_{B} T_{c} / J = 2 / \ln(1+\sqrt{2}) \approx 2.269 $$

an exact result against which every simulation can be validated. Units with J = 1 and k_{B} = 1 are used below, so temperature is measured in units of J/k_{B} and T_{c} ≈ 2.269.

## Metropolis single-spin flips

The standard algorithm proposes flipping one randomly chosen spin. Only its four bonds change, so the energy change depends on the neighbour sum h = s_{left} + s_{right} + s_{up} + s_{down} ∈ {−4, −2, 0, 2, 4}:

$$ \Delta E = 2 J s_{i} h $$

The flip is accepted with probability min(1, exp(−β ΔE)). A spin aligned with all neighbours (s_{i} h = 4) costs ΔE = 8J to flip; at T = 1 the acceptance probability is exp(−8) ≈ 0.00034, so ordered regions are stable. A spin opposed by all neighbours flips for free, gaining 8J. One **sweep** is N attempted flips, N being the number of spins, so each spin is attempted once on average.

```python
import numpy as np
rng = np.random.default_rng(5)
L, T = 16, 2.269
s = rng.choice([-1, 1], size=(L, L))
beta = 1.0 / T
for sweep in range(8000):
    for _ in range(L * L):
        i, j = rng.integers(L), rng.integers(L)
        h = (s[(i+1) % L, j] + s[(i-1) % L, j]
             + s[i, (j+1) % L] + s[i, (j-1) % L])
        dE = 2 * s[i, j] * h
        if dE <= 0 or rng.random() < np.exp(-beta * dE):
            s[i, j] *= -1
```

Periodic boundary conditions (the modulo arithmetic) remove surface effects. Because ΔE takes only five values, production codes precompute the acceptance probabilities; the clarity-first version above is adequate for learning and for lattices up to a few dozen sites per side in a compiled language, though interpreted loops are slow and vectorized or compiled implementations are used for serious work.

## Observables and expected behaviour

Energy per spin e = E/N and magnetization per spin m are recorded after equilibration. Because the ordered phase has two symmetry-related states, a finite system occasionally flips between m ≈ +m_{0} and m ≈ −m_{0}, so ⟨m⟩ averages toward zero even below T_{c}; the order parameter is therefore measured as ⟨|m|⟩. Heat capacity and susceptibility come from fluctuations of E and m respectively (Topic 6).

Representative results for L = 16 (N = 256), averaged over thousands of sweeps after burn-in, illustrate the transition. At T = 1.5, deep in the ordered phase, e ≈ −1.95 and ⟨|m|⟩ ≈ 0.99: nearly the ground state, with isolated flipped spins. At T = T_{c} ≈ 2.269, e ≈ −1.48 and ⟨|m|⟩ ≈ 0.74, with large fluctuations and configurations showing aligned clusters on all scales up to the system size. At T = 3.5, in the disordered phase, e ≈ −0.67 and ⟨|m|⟩ ≈ 0.13, the residual |m| being a finite-size fluctuation of order 1/√N = 1/16 ≈ 0.06, somewhat enhanced by correlations. The exact infinite-system energy per spin at T_{c} is −√2 ≈ −1.414; the L = 16 value −1.48 shows a visible finite-size shift, a reminder that simulation numbers are properties of the simulated size until extrapolated.

## Critical slowing down

Near T_{c}, correlated clusters grow to the system size, and single-spin flips rearrange them only by slow diffusion of domain boundaries. The autocorrelation time diverges as τ ∝ L^{z} with dynamic exponent z ≈ 2.17 for Metropolis dynamics in two dimensions: doubling L multiplies the correlation time by about 2^{2.17} ≈ 4.5, on top of the fourfold increase in spins per sweep. Simulations at criticality are therefore doubly expensive, and error bars computed without autocorrelation analysis are most misleading exactly at the temperatures of greatest interest. Cluster algorithms (Topic 8) exist largely to defeat this slowing down by flipping whole correlated regions at once.

## Finite-size scaling

A finite system has no true singularity: heat-capacity peaks are rounded and shifted from T_{c}. Finite-size scaling turns this into a method. Observables obey scaling forms in the variable (T − T_{c}) L^{1/ν}, with ν the correlation-length exponent (ν = 1 for the two-dimensional Ising model). Plotting data for several L against the scaled variable collapses them onto one curve when the correct T_{c} and exponents are used, and the crossing point of dimensionless quantities such as the Binder cumulant U = 1 − ⟨m^{4}⟩/(3⟨m^{2}⟩^{2}) for different L locates T_{c} precisely. This machinery, validated on the Ising model where answers are known exactly, is then trusted on models where they are not.

> **Misconception:** The magnetization of a finite simulation below T_{c} should settle at a nonzero value, and ⟨m⟩ ≈ 0 means the system is disordered. In a finite system both ordered states are visited over a long enough run, so ⟨m⟩ → 0 by symmetry at any temperature; the order parameter is ⟨|m|⟩, or ⟨m^{2}⟩. Conversely, a short run that never flips sign has not broken symmetry in the thermodynamic sense; it has simply not sampled ergodically on the run's timescale. Spontaneous symmetry breaking is a statement about the infinite-system limit and the order in which limits are taken.

## Worked examples

**Example 1 — Flip probabilities.** At T = 2.269 (β ≈ 0.441), a spin with three neighbours aligned with it and one opposed has s_{i} h = 2, so ΔE = 4 and acceptance is exp(−0.441 × 4) = exp(−1.76) ≈ 0.172. A spin with two neighbours each way has ΔE = 0 and always flips. A spin aligned with all four neighbours has ΔE = 8 and acceptance exp(−3.53) ≈ 0.029. Even at criticality, flipping a spin inside an ordered region succeeds only about 3 percent of attempts, which is why clusters evolve slowly.

**Example 2 — Energy bookkeeping.** An L = 16 lattice in the all-up state has N = 256 spins and 2N = 512 bonds, each contributing −1, so E = −512 and e = −2. Flipping one isolated spin makes its 4 bonds anti-aligned: ΔE = 8, E = −504, e = −1.969. At T = 1.5 the measured e ≈ −1.95 corresponds to roughly (2 − 1.95) × 256/8 ≈ 1.6 isolated flipped spins on average — consistent with ⟨|m|⟩ ≈ 0.99, i.e. about 1 to 2 spins opposed to the majority.

**Example 3 — Susceptibility from fluctuations.** At some temperature a simulation measures ⟨m^{2}⟩ = 0.040 and ⟨|m|⟩ = 0.18 for N = 256 at T = 2.269. Using χ = N(⟨m^{2}⟩ − ⟨m⟩^{2})/(k_{B} T) with ⟨m⟩ ≈ 0 by symmetry gives χ ≈ 256 × 0.040/2.269 ≈ 4.51 in units where the magnetic moment per spin is 1. The factor N is essential: m is an intensive average, its variance shrinks as 1/N away from criticality, and multiplying by N yields the intensive susceptibility. Near T_{c} the variance decays more slowly with N, which is precisely the divergence of χ in the infinite system.

## Exercises

1. Compute the acceptance probability for flipping a spin with s_{i} h = 4 at T = 1.0 and at T = 4.0 (J = k_{B} = 1).
2. An L = 32 lattice has how many spins and bonds (periodic boundaries)? What is e in the ground state, and after flipping 10 isolated, non-adjacent spins?
3. At T = 3.5, ⟨|m|⟩ ≈ 0.13 for L = 16. Estimate the expected ⟨|m|⟩ from pure finite-size fluctuation, 1/√N, and explain why the measured value is larger.
4. A simulation at T_{c} has τ_{int} = 200 sweeps for the energy, with σ_{e} = 0.05. Production runs 200000 sweeps. Compute the error of the mean energy per spin, with and without the autocorrelation correction.
5. Using z ≈ 2.17, by what factor does τ grow when L increases from 16 to 64 at T_{c}? Including the cost per sweep, by what factor does the total cost of fixed statistical quality grow?
6. Explain why the Binder cumulant crossing locates T_{c}: what is U deep in the ordered phase, deep in the disordered phase (Gaussian m), and why is U at T_{c} nearly independent of L?

### Solutions

1. ΔE = 8. At T = 1: exp(−8) ≈ 0.00034. At T = 4: exp(−2) ≈ 0.135. Ordered regions are frozen at low temperature and melt readily at high temperature.
2. N = 1024 spins, bonds = 2N = 2048. Ground state e = −2. Each isolated flip costs ΔE = 8, so 10 flips give E = −2048 + 80 = −1968 and e = −1968/1024 ≈ −1.922.
3. 1/√256 = 0.0625. The measured 0.13 is about twice that because spins are not independent even above T_{c}: ferromagnetic correlations make clusters flip together, enhancing magnetization fluctuations beyond the independent-spin estimate. The enhancement grows as T approaches T_{c} from above.
4. Naive error: 0.05/√200000 ≈ 0.00011. Corrected: 0.05 × √(2 × 200/200000) = 0.05 × √0.002 ≈ 0.00224, twenty times larger. Effective sample size is 200000/400 = 500.
5. τ grows by (64/16)^{2.17} = 4^{2.17} ≈ 20. Cost per sweep grows by (64/16)^{2} = 16. Total cost at fixed quality grows by about 20 × 16 = 320. Critical simulations are expensive, motivating cluster algorithms.
6. Deep in the ordered phase m takes values ±m_{0} with small fluctuations, so ⟨m^{4}⟩ ≈ ⟨m^{2}⟩^{2} and U ≈ 1 − 1/3 = 2/3. Deep in the disordered phase m is Gaussian, ⟨m^{4}⟩ = 3⟨m^{2}⟩^{2}, so U ≈ 0. At T_{c}, scaling theory says U depends only on (T − T_{c}) L^{1/ν}, hence at T = T_{c} it takes a universal value independent of L (about 0.61 in two dimensions). Curves of U(T) for different L therefore cross at T_{c}.

## Essay prompts

1. The Ising model is exactly solvable, yet simulating it remains scientifically valuable. Explain what simulation adds — method validation, finite-size scaling, dynamics — and how exact results discipline the interpretation of Monte Carlo data.
2. Critical slowing down makes simulation hardest where physics is most interesting. Explain its origin in growing correlation length, quantify the cost scaling, and discuss what properties an algorithm needs to defeat it.
