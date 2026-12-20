# Practical Project — PHYS-070 Simulating a Bell Test and Decoherence

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Simulate singlet correlations and a CHSH test, compare quantum predictions with a local hidden-variable model you design, and simulate decoherence decay of a density matrix.

## Physics used

Singlet E(a,b) = −cos θ; CHSH local bound |S| ≤ 2, quantum maximum 2√2 ≈ 2.828. Marginals are 1/2 regardless of distant setting: no signalling. Decoherence: off-diagonal terms decay exp(−t/τ) while populations stay.

## Materials

Computer/phone with Python or spreadsheet (R$ 0); notebook.

## Estimated cost and time

R$ 0; 1–2 hours.

## Safety limits

None beyond ordinary screen use.

## Procedure

1. For angles θ from 0 to 180 degrees, tabulate E = −cos θ and P_same = (1+E)/2.
2. Choose CHSH settings a=0°, a′=90°, b=45°, b′=−45° (sign convention per Topic 3) and compute S.
3. Invent a local model: each pair carries a shared random direction λ; each side outputs sign of cos(setting − λ) with opposite signs. Simulate 10,000 pairs, compute correlations and S. Confirm |S| ≤ 2.
4. Monte Carlo the quantum case: sample outcomes with P_same above, estimate S and its statistical error ~1/√N. How many pairs to distinguish 2.828 from 2 at 5 sigma?
5. Decoherence: plot off-diagonal magnitude exp(−t/τ) for τ = 1 μs, 1 ms, 1 s; mark 1 percent times.

## Observe and record

Where quantum and local curves separate most; S values; error scaling; decoherence times.

## Expected results

Local model saturates near |S| = 2 at best; quantum reaches 2.828. Marginals stay 1/2 in both. Coherence falls to 1 percent at t ≈ 4.6τ.

## Troubleshooting

S above 2.828: sign or angle convention error. Local model violating bound: check outputs use only local setting plus shared λ, no distant setting.

## Harder variation

Add detector inefficiency: discard pairs where either side misses, with efficiency η, and find η where fair-sampling assumption becomes load-bearing. Compare with the 2015 loophole-free experiments.
