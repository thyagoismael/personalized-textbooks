# Practical Project — PHYS-037 Counting Coins Until Entropy Appears

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Build a small Python simulation, backed by a few real coin tosses, that makes multiplicity visible. You will count how many microstates belong to each macrostate of N two-state coins, find the most probable macrostate, and watch the distribution become sharply peaked as N grows from 10 to 100 to 1000.

## Physics used

A macrostate is specified by n, the number of heads, while a microstate is one exact sequence of heads and tails. The multiplicity is Ω(N, n) = N! / (n! (N − n)!). Boltzmann entropy is S = k ln Ω, with k = 1.38 × 10^-23 J/K. For large N the peak near n = N/2 dominates, its relative width shrinks roughly as 1/√N, and irreversibility appears because almost all microstates lie near equilibrium, not because reverse microstates are forbidden.

## Materials

A computer or phone with Python; matplotlib is optional. Ten coins or marked bottle caps, plus paper and pencil. Borrow shop coins only with permission and return them.

## Estimated cost and time

Cost: R$0 if you already have coins and a computer. Time: 60 to 90 minutes, including 15 minutes of coin tossing and the rest writing, running, and interpreting the simulation.

## Safety limits

Simulation and coin tossing only. LOW-VOLTAGE/BATTERY ONLY for your device, used normally and connected to nothing. Absolutely NO live mains, no mains capacitors, no improvised wiring. No capacitor is used, so no discharge procedure applies, and static electricity is not involved. Keep coins away from eyes; wash hands after handling shop coins.

## Steps

1. Predict first. For N = 10, write which n you expect most often, and guess the probability of exactly 5 heads and of 10 heads.
2. Toss 10 coins together 50 times. Record n each time in a tally table. Do not record the exact sequences yet.
3. In Python, compute Ω(10, n) for n = 0 to 10 using factorials or combinations. Convert each to a probability by dividing by 2^10 = 1024.
4. Compare tally with predicted probabilities; note whether 50 trials can judge the disagreement.
5. Repeat the calculation for N = 100 and N = 1000. For large N use logarithms, ln Ω, instead of factorials directly, so numbers do not overflow. A stable method is summing logarithms or using the built-in log-gamma function.
6. For each N, find the peak probability, the width where probability falls to half the peak, and S/k = ln Ω at the peak and at n = 0.
7. Simulate random tosses for N = 1000 many times, or sample n from the computed distribution, and record how far n typically falls from 500.
8. Plot probability against n/N for all three N on the same axes.

## What to observe and record

Record predictions, tally, exact N = 10 probabilities, and for each N the peak, half-width, ln Ω at the peak, and typical deviation from N/2. Note what surprised you.

## Expected results

For N = 10, Ω is largest at n = 5 with Ω = 252, so the probability is 252/1024 ≈ 0.246, about one trial in four. Ten heads has probability 1/1024 ≈ 0.001. In 50 trials you expect roughly 12 results with n = 5, and usually none with n = 0 or 10. For N = 100, the peak probability is about 0.080 and typical deviation is about 5 heads. For N = 1000, peak probability is about 0.025, typical deviation is about 16 heads, which is only 1.6 percent of N. ln Ω at the peak reaches about 686 for N = 1000, versus 0 at n = 0: entropy is extensive, relative fluctuations are not.

## Troubleshooting

If factorials overflow, you are computing Ω directly for large N; switch to ln Ω. If your coin tally looks biased, check for a bent coin, tossing onto a soft surface, or recording errors before claiming new physics. If the simulated peak is not at N/2, check that n runs over all values and probabilities sum to 1. If plotting fails, print asterisk rows scaled to probability.

## Harder variation

Extend the model to an Einstein solid: q indistinguishable energy units shared among N oscillators, with Ω = (q + N − 1)! / (q! (N − 1)!). Put two such solids in thermal contact with fixed total q, find the most probable split, and show how entropy maximisation predicts the direction of energy flow. Then estimate how sharp that peak becomes for N = 100.
