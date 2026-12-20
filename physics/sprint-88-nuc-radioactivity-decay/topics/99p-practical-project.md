# Practical Project — PHYS-088 Simulating Decay with Dice and Code

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Reproduce exponential decay, half-life, counting statistics, and decay-chain equilibrium using only dice, coins, or a short simulation. No radioactive material of any kind is used or needed.

## Physics used

Each nucleus has constant decay probability per unit time λ; populations follow N(t) = N₀ exp(−λt), half-life T½ = ln 2 / λ, activity A = λN. Counts obey Poisson statistics with standard deviation √M. In secular equilibrium parent and daughter activities are equal while atom numbers scale with half-lives.

## Materials

About 100 dice, or coins, or a computer or phone with a spreadsheet or Python; notebook. Battery-powered devices only if electronics are used.

## Estimated cost and time

Negligible cost if dice or a device are already available; 1–2 hours.

## Safety limits

Simulation and dice analog only. Do not obtain, handle, or seek out any radioactive source, including supposedly harmless consumer items, for this project. Nothing in the physics requires one: the randomness being studied is identical in dice. Ordinary care with small objects and screen use only.

## Procedure

1. Dice decay: start with 100 dice. Each roll, remove every die showing a chosen face, say 6, as "decayed". Record survivors after each roll until fewer than 5 remain. Repeat the whole run three times and average. The survival probability per roll is 5/6, so the predicted half-life is ln(0.5)/ln(5/6) ≈ 3.8 rolls.
2. Plot survivors against roll number, and the logarithm of survivors against roll number. Fit a straight line to the logarithmic plot; its slope gives the decay constant per roll. Compare with the predicted ln(6/5) ≈ 0.182 per roll.
3. Counting statistics: from the first roll of each run, note decays counted. Compare run-to-run spread with √M for expected count near 100/6 ≈ 17. Then simulate 10,000 nuclei in code or spreadsheet and confirm the relative fluctuation shrinks as 1/√N.
4. Chain simulation: simulate parent nuclei with decay probability 0.01 per step feeding daughter nuclei with decay probability 0.20 per step, starting with 100,000 parents and no daughters. Track both populations and both activities (probability × population) for 1,000 steps. Confirm daughter activity approaches parent activity while daughter population stays far smaller, in the ratio of half-lives.
5. Dating analog: take a simulated sample of unknown age from your chain or dice data, measure its surviving fraction, invert the exponential, and compare the inferred age with the true number of steps. Repeat with 1 percent of the initial population added back as "modern contamination" and observe the age error for an old sample.

## Observe and record

Survivor counts per roll; fitted decay constant and half-life; fluctuation size versus population; parent and daughter populations and activities versus step; inferred ages with and without contamination.

## Expected results

Survivors halve roughly every 3.8 rolls, with visible noise at small numbers. The logarithmic plot is straight within noise. Daughter activity converges to parent activity (secular equilibrium) while daughter numbers remain about twenty times smaller, matching the probability ratio. One percent contamination barely affects a young sample's inferred age but makes an old sample look far too young.

## Troubleshooting

Curved logarithmic plot: check that decayed dice are removed and survivors only are re-rolled. Half-life far from 3.8 rolls: check the chosen face count; removing two faces gives survival 2/3 and half-life about 1.7 rolls. Simulation daughter activity not converging: run more steps, since equilibrium needs several daughter half-lives.

## Harder variation

Simulate transient equilibrium with parent decay probability 0.05 and daughter 0.10 per step, and verify the daughter-to-parent activity ratio approaches λD/(λD − λP) = 2. Then model a generator: periodically remove all daughters and plot regrowth, finding the harvest interval that maximizes collected daughter activity per unit time.
