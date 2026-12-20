# Practical Project — PHYS-091 Simulating Collisions, Pileup, and Oscillation

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small simulation of three ideas from this sprint: pileup as a Poisson process, counting significance and the look-elsewhere effect, and neutrino oscillation probability as a function of L/E. Compare simulation with the analytic formulas and quantify statistical fluctuations.

## Physics used

Pileup μ = L σ_inel/f_cross; crossings contain Poisson-distributed numbers of inelastic collisions. Counting significance is approximately S/√B, scaling as the square root of data volume. Oscillation probability P = sin^2(2θ) sin^2(1.267 Δm^2 L/E), with Δm^2 in eV^2, L in km, E in GeV.

## Materials

Computer or phone with Python or a spreadsheet; notebook. No other materials.

## Estimated cost and time

No cost; 1–3 hours.

## Safety limits

Simulation only. Do not build or operate any high-voltage device, particle detector, vacuum system, or radiation source for this project, and do not use radioactive sources of any kind. No mains-powered apparatus is needed or permitted for this project; a battery-powered computer or phone running a simulation is the entire apparatus. Ordinary screen-use breaks apply.

## Procedure

1. Pileup: for μ = 1, 10, 50, simulate 100,000 crossings drawing Poisson counts. Record mean, variance, maximum, and fraction of empty crossings. Compare with Poisson predictions, including P(0) = e^(-μ).
2. Significance: simulate background-only counts with mean B = 1600 many times; add S = 80 signal. Estimate how often background alone reaches or exceeds B + S, and compare with the Gaussian estimate from S/√B = 2.
3. Look-elsewhere: simulate 100 independent mass windows, each background-only with mean 100 counts. Record the largest excess in units of √B per trial set, repeat many times, and find how often some window shows a local 3σ or larger excess.
4. Oscillation: plot P against L for E = 0.6, 2.0, and 4.0 GeV with Δm^2 = 2.5 × 10^-3 eV^2 and maximal mixing, marking baselines 295 km, 810 km, and 1300 km. Then plot P against E at fixed L = 810 km.
5. Optional phone-sensor extension: use a phone magnetometer app, battery power only, to map the direction of the ambient magnetic field indoors and outdoors. This measures Earth's field, roughly tens of microtesla; compare with the tesla-scale fields of accelerator dipoles and state why the phone cannot measure detector fields directly.

## Observe and record

Means and variances against predictions; empty-crossing fractions; largest-excess distribution; oscillation maxima positions in L and E; any disagreement and its statistical explanation.

## Expected results

Poisson variance equals mean; empty crossings vanish at μ = 50. Background fluctuations reach B + S at roughly the few-percent level for a 2σ signal. With 100 windows, local 3σ excesses occur commonly by chance. Oscillation maxima occur where 1.267 Δm^2 L/E = π/2, so higher energy moves the maximum to larger L.

## Troubleshooting

Variance far from mean: check the random-number routine and sample size. Oscillation period wrong by orders of magnitude: check units of L (km), E (GeV), and Δm^2 (eV^2). Significance disagreement: Poisson tails differ from Gaussian estimates at small counts; increase B or use exact Poisson probabilities.

## Harder variation

Add systematic uncertainty: let the background mean itself vary by 5 percent between trials and show how significance saturates as data volume grows. Then implement a simple ABCD background estimate on simulated two-variable data and test its bias when the variables are correlated.
