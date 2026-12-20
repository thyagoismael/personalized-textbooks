# Practical Project — PHYS-060 Double-Slit Statistics by Simulation

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Reproduce, by random sampling in a spreadsheet, how single localised detections accumulate into interference fringes. Generate individual arrivals from the probability law of Topic 6, histogram 100, 1000, and 10,000 of them, then switch to the which-path law, probabilities adding instead of amplitudes, and watch the fringes disappear. The output is your own histogram and visibility numbers.

## Physics used

For two equal slits, probability density is proportional to cos²(π x/Δy), x from the central maximum, Δy = λL/d (Topics 3 and 6). Maxima at x = 0, ±Δy, ±2Δy; minima, zero probability, halfway between. Each detection is one whole event sampled from that distribution. Perfect which-path information removes the interference term, leaving the flat sum of single-slit patterns, here simplified to uniform. Bin fluctuations for expected count N are about √N.

## Materials

- Computer or phone with any spreadsheet application (R$ 0)
- Paper and pencil for predictions before each run (R$ 0)
- Optional: a free wave-interference simulator, such as the PhET Quantum Wave Interference simulation, for visual comparison (R$ 0)
- Optional, for the photon-flux check in the harder variation: one LED, one 3 V coin-cell battery, one 220 Ω resistor (R$ 5–15 total)

## Estimated cost and time

R$ 0 for the simulation. About 60–90 minutes: building the sheet, three sample sizes, the which-path run, and the written comparison.

## Safety limits

The simulation itself has no hazards. If you do the optional LED check: battery power only, 3 V coin cell, never mains electricity, never open or modify any mains device. Include the 220 Ω resistor in series so the LED is not overdriven. Do not stare into the LED at close range and never use a laser pointer for this project; eye safety is not negotiable and no laser is needed. Keep the coin cell away from children and dispose of it as battery waste, not household rubbish.

## Steps

1. Set the fringe spacing Δy = 1.0 unit, so positions x run from −2.0 to +2.0, covering four fringe periods. Maxima are predicted at x = −2, −1, 0, 1, 2 and minima at −1.5, −0.5, 0.5, 1.5. Write these predictions down first.
2. In the spreadsheet, make one row per trial. Column A: a uniform random number between −2.0 and 2.0, the candidate position. Column B: the acceptance probability cos²(π × A), since Δy = 1. Column C: a second uniform random number between 0 and 1. Column D: mark the trial accepted if the column C value is less than the column B value. This rejection method samples exactly the cos² distribution.
3. Generate about 20,000 trials. Roughly half will be accepted, giving about 10,000 arrivals. Copy the accepted positions as fixed values so they stop recalculating.
4. Build a histogram with 40 bins of width 0.10, from −2.0 to 2.0, ten bins per fringe period. Record the count in every bin. This is your 10,000-arrival pattern.
5. Repeat the histogram using only the first 100 accepted arrivals, then the first 1000. Keep the same bins. Record the maximum-bin and minimum-bin counts at each sample size.
6. Compute fringe visibility V = (I_max − I_min)/(I_max + I_min) from the bins centred nearest x = 0 and x = 0.5, at each sample size.
7. Which-path run: change the acceptance probability to a constant 0.50 for every candidate position, the flat sum of two single-slit patterns. Generate the same number of trials, histogram the accepted positions in the same bins, and compute V again.
8. Optional: compare with the free simulator, particles sent one at a time, noting any envelope falloff your model omitted.

## What to observe and record

For each sample size record accepted arrivals, counts in the bins centred at x = 0 and x = 0.5, visibility, and the histogram. Record the acceptance rate, and the same quantities for the which-path run. Note at which sample size you would first honestly claim fringes rather than noise.

## Expected results

Acceptance rate near 50 percent, since cos² averages 1/2. With 10,000 accepted arrivals, the bin centred at x = 0, width 0.10, should hold about 495 counts, roughly 5.0 percent of the total, with fluctuation about √495 ≈ 22. The bin centred at the minimum x = 0.5 should hold only about 4 counts, fluctuation about 2. Visibility from these bins should be near (495 − 4)/(495 + 4) ≈ 0.98. With 1000 arrivals, expect about 50 and 0 to 1 counts, V still high but noisy. With 100 arrivals, expect about 5 counts in the central bin and 0 in the minimum bin, and the histogram will look ragged; fringes are present in the law but not yet convincing in the sample, exactly as in real one-at-a-time experiments. The which-path run should give roughly equal bins, about 250 counts per bin at 10,000 arrivals, and V near 0, within noise of about 0.03. If your numbers differ from these by more than about three fluctuation units, check the acceptance formula before doubting the physics.

## Troubleshooting

All bins equal: wrong columns compared, or cosine fed degrees instead of radians. Minima not near zero: bins too wide, or positions copied while still recalculating. Visibility far below 0.9 at 10,000 arrivals: check that accepted positions, not all trials, were histogrammed. Numbers keep changing: paste values before histogramming. Phone too slow for 20,000 rows: use 5,000 trials and scale expected counts down by four.

## Harder variation

Add the single-slit envelope: multiply the acceptance probability by a falloff factor, for example 1/(1 + (x/1.5)²), and observe outer fringes weakening while minima stay at zero. Or simulate a wave packet: sample positions from a Gaussian of width Δx, then examine how the momentum distribution, sampled from the matching Gaussian of width Δp = h/(4π Δx), widens as Δx shrinks, for Δx = 2.0, 1.0, and 0.50 nm. Finally, the LED reality check: a 1 mW LED at 500 nm emits about 2.5 × 10¹⁵ photons per second, so a battery LED is never a single-photon source. True single-photon counting needs heavy attenuation and specialised detectors. State, with that number, why your simulation, not the LED, is the honest one-at-a-time demonstration available at home.
