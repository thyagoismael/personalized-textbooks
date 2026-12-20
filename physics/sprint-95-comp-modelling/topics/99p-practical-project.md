# Practical Project — PHYS-095 Monte Carlo Integration and an Ising Simulation

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Estimate π and a smooth integral by Monte Carlo with honest error bars, test variance reduction, and simulate a small Ising model across its phase transition.

## Physics used

Mean-value estimator with error σ/√N; hit-or-miss area estimation; antithetic variates; Metropolis acceptance min(1, exp(−β ΔE)) with ΔE = 2 J s_{i} h; two-dimensional Ising critical temperature T_{c} ≈ 2.269 (J = k_{B} = 1); autocorrelation-aware errors by blocking.

## Materials

Battery-powered computer, tablet, or phone with Python or a spreadsheet; notebook. No purchase needed; no mains-powered equipment, heating, or other apparatus.

## Estimated cost and time

No cost; 2–3 hours, splittable into two sessions.

## Safety limits

Battery-powered devices only. Ordinary screen use; take breaks. No electrical, thermal, or chemical hazards are involved.

## Procedure

1. With a recorded seed, estimate π by hit-or-miss at N = 1000, 10000, 100000, and 1000000. Tabulate estimate and standard error at each N and check the 1/√N scaling.
2. Estimate ∫_{0}^{1} exp(x) dx (exact value e − 1 ≈ 1.71828) by plain sampling and by antithetic pairing at equal numbers of function evaluations. Compare sample variances and errors.
3. Implement Metropolis single-spin flips for an L = 16 Ising lattice with periodic boundaries. Equilibrate for at least 2000 sweeps, then record energy per spin and |m| every sweep for at least 10000 sweeps at T = 1.5, 2.269, and 3.5.
4. Estimate errors by blocking: divide each production run into 20 blocks, compute block means, and take the standard error from their scatter. Compare with the naive σ/√N error.
5. Repeat one temperature from an all-up start and a random start. Compare results after burn-in.

## Observe and record

Seeds used; estimates with error bars; variance ratio for antithetic pairing; e and ⟨|m|⟩ at the three temperatures; blocking versus naive errors; agreement between ordered and random starts.

## Expected results

π estimates scatter around 3.14159 within roughly two standard errors, with errors near 0.052, 0.016, 0.0052, and 0.0016 at the four sample sizes. Antithetic pairing reduces variance for exp(x) by a large factor (tens). Ising results near e ≈ −1.95, ⟨|m|⟩ ≈ 0.99 at T = 1.5; e ≈ −1.48, ⟨|m|⟩ ≈ 0.74 at T = 2.269; e ≈ −0.67, ⟨|m|⟩ ≈ 0.13 at T = 3.5, with blocking errors noticeably larger than naive errors near T_{c}.

## Troubleshooting

Estimates far outside error bars: check the seed handling, the acceptance test sign, and neighbour indexing with periodic boundaries. Magnetization averaging to zero below T_{c} over a long run is expected; record |m|. Slow interpreted loops: reduce to L = 12 or fewer sweeps, keeping burn-in and blocking intact.

## Harder variation

Scan temperature from 1.8 to 2.8 in steps of 0.1 for L = 8, 16, and 32, estimate heat capacity from energy fluctuations, and locate how the peak sharpens and shifts toward T_{c} ≈ 2.269 with increasing L. Estimate autocorrelation time at T_{c} for each size and check growth consistent with τ ∝ L^{z}, z ≈ 2.17.
