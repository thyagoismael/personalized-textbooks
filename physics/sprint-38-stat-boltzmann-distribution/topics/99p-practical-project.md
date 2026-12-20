# Practical Project — PHYS-038 A Two-Level System at Many Temperatures

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Simulate a system with two energy levels in contact with a heat reservoir, and watch temperature control occupation through the Boltzmann factor. You will generate samples at several temperatures, compare measured occupation fractions with theory, and see fluctuations and average energy change together.

## Physics used

In the canonical ensemble, the probability of a state with energy E is proportional to exp(−E/(kT)). For levels 0 and ε, the excited-state probability is p = exp(−ε/(kT)) / (1 + exp(−ε/(kT))), equivalently p = 1 / (exp(ε/(kT)) + 1). Average energy is U = εp. At low temperature, kT much smaller than ε, the system freezes into the ground state. At high temperature, kT much larger than ε, both states become almost equally likely and U approaches ε/2. This saturation is the seed of the Schottky heat-capacity anomaly.

## Materials

A computer or phone with Python, or a spreadsheet with a random-number function. Paper for predictions. No purchased parts are needed.

## Estimated cost and time

Cost: R$0. Time: 60 to 90 minutes, mostly choosing temperatures and interpreting the curve.

## Safety limits

Simulation only. LOW-VOLTAGE/BATTERY ONLY for your device, connected to nothing experimental. Absolutely NO live mains, no mains capacitors, no opening power supplies. No capacitor is used, so no discharge applies; static electricity plays no role. Take screen breaks for your eyes. Do not heat real materials to chase these temperatures.

## Steps

1. Choose ε = 1 in energy units, and set k = 1, so temperature is measured in units of ε/k. Write predictions for p at T = 0.1, 0.25, 0.5, 1, 2, and 10 before running anything.
2. Compute the exact p and U at each temperature from the formula above.
3. For each temperature, draw at least 20000 random samples: generate a uniform random number between 0 and 1, count the sample as excited if it falls below p, and record the measured fraction.
4. Compute the standard error of each measured fraction, approximately √(p(1 − p)/M) for M samples, and check whether measurement and theory agree within a few standard errors.
5. Extend to many independent two-level systems, say 1000 of them, and record total energy over repeated snapshots. Measure its mean and standard deviation at T = 0.25, 1, and 10.
6. Plot p and U/ε against T, preferably with a logarithmic temperature axis, and mark where kT = ε.
7. Add levels 0, ε, 2ε, normalise the weights, and repeat at T = 0.5 and 2.

## What to observe and record

Record predicted, measured, and exact p, standard error, and U at each temperature, plus mean and standard deviation of total energy. Note where occupation changes fastest.

## Expected results

Exact excited probabilities are about 0.000045 at T = 0.1, 0.018 at T = 0.25, 0.119 at T = 0.5, 0.269 at T = 1, 0.378 at T = 2, and 0.475 at T = 10, approaching 0.5 from below. With 20000 samples, measured values should usually sit within about 0.007 of theory near p = 0.27. For 1000 systems at T = 1, mean total energy is about 269ε with standard deviation near 14ε, roughly 5 percent. At T = 10 the mean is about 475ε and relative fluctuation is smaller. Temperature reweights states smoothly; high-T saturation is real, not a coding error.

## Troubleshooting

If p exceeds 0.5 for the two-level system, you have probably swapped ground and excited weights. If measured fractions disagree far beyond standard error, check the comparison direction in the sampling step and that M is really the sample count. If low-temperature results are exactly zero, increase M; at T = 0.1 you expect fewer than one excited sample in 20000. If the curve looks like a step, your temperature points are too sparse or the axis is linear over too wide a range.

## Harder variation

Use the Boltzmann factor for the atmosphere: model air molecules with potential energy mgh and estimate the scale height H = kT/(mg) at T = 300 K for nitrogen. Compare your value, roughly 8 to 9 km, with why pressure falls by about half near 5.5 km. Then discuss what breaks the model: temperature varying with altitude and weather.
