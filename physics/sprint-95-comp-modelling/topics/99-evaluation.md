# Evaluation — PHYS-095 Statistical Modelling and Monte Carlo Methods

Sprint UUID: 795e1b4d-994d-4dff-ab1d-b8a489b15b18

Only this evaluation is fed back. Answer all, show working and assumptions, no solutions in this PDF, submit with the UUID quoted exactly. Roughly ninety minutes, without notes first.

## Calculation questions

1. Sample an exponential waiting time with rate λ = 0.25 per second from uniform u = 0.20 using x = −ln(u)/λ. Give the mean and median waiting times.
2. Box–Muller with u_{1} = 0.25, u_{2} = 0.125: compute R, θ, z_{1}, z_{2}.
3. A Monte Carlo integral estimate has standard error 0.008 at N = 62500. What N gives standard error 0.002? What error is expected at N = 1000000?
4. Hit-or-miss estimation of π uses N = 250000 points with fraction p = 0.785 inside the quarter circle. Give the estimate of π and its standard error.
5. Importance sampling weights: 900 weights equal 1 and 100 weights equal 10. Compute the effective sample size N_{eff} = (Σ w_{i})^{2} / Σ w_{i}^{2} and comment.
6. A control variate has correlation ρ = 0.90 with the integrand. What fraction of variance remains at optimal coefficient, and by what factor does the standard error shrink?
7. A two-state Markov chain has T_{AB} = 0.15 and T_{BA} = 0.35. Find the stationary distribution and the second eigenvalue.
8. Metropolis sampling of π(x) ∝ exp(−x^{2}/2): current x = 2.0, symmetric proposal y = 1.0. Acceptance probability? Repeat for x = 0.0, y = 2.0.
9. A Boltzmann move raises energy by ΔE = 3 at β = 0.5. Acceptance probability? At what β would acceptance be 0.5?
10. A simulation at T = 2 (k_{B} = 1) measures Var(E) = 180. Compute C_{V}. Separately, an observable with σ = 0.6, N = 90000 steps, τ_{int} = 45: compute effective sample size and error of the mean.
11. Ising model (J = k_{B} = 1): acceptance probability for flipping a spin with s_{i} h = 2 at T = 2.269, and with s_{i} h = 4 at T = 1.5. State T_{c} for the two-dimensional model.
12. Wolff cluster algorithm at T = 2.0 (J = 1): compute bond probability p = 1 − exp(−2βJ). Parallel tempering replicas at β_{1} = 0.6, β_{2} = 0.5 with energies E_{1} = −120, E_{2} = −110: swap acceptance probability?

## Essay questions

1. Monte Carlo error scales as 1/√N yet the method dominates high-dimensional integration. Explain both facts quantitatively, and state when deterministic quadrature is preferable.
2. Detailed balance lets a chain sample a distribution whose normalization is unknown. Prove the key step, explain the role of proposal symmetry or the Hastings correction, and discuss ergodicity in practice.
3. Autocorrelation, equilibration, and finite size are systematic concerns that longer runs alone do not fix. Explain each, how it is diagnosed, and how error bars should account for them.
4. Compare single-spin-flip Metropolis for the Ising model with cluster algorithms and parallel tempering: what failure does each address, and what new parameters or failure modes does each introduce?

## Self-report

Rate 1–5: random numbers and sampling; Monte Carlo integration; variance reduction; Markov chains; Metropolis–Hastings; statistical systems and errors; Ising simulation; advanced methods and diagnostics. One idea to re-teach differently.
