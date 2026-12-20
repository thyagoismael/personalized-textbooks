# Practical Project — PHYS-063 Simulate the Ladder: Wavefunctions, Occupation, and Shot Noise

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a small simulation, spreadsheet or Python, that does three things. First, plot probability density |ψ_n|² for n = 0, 1, 2, 5, and 20 and compare with the classical distribution. Second, compute thermal occupation ⟨n⟩ and mean energy against temperature for three frequencies: a spring, a molecular mode, and a qubit mode. Third, sample photon counts from a coherent state and verify Poisson shot noise.

## Physics used

Levels E_n = (n + 1/2) h f, spacing h f. Ground wavefunction is Gaussian with σ_x = x_zp = √((h/(2π))/(2 m ω)); excited states are Hermite polynomials times the same Gaussian, n nodes, σ_x = x_zp √(2n + 1), turning point A = x_zp √(4n + 2). Classical density P_cl(x) = 1/(π √(A² − x²)) inside turning points. Thermal occupation ⟨n⟩ = 1/(exp(h f/(k_B T)) − 1), temperature scale T* = h f/k_B. Coherent state counts are Poisson with mean ⟨n⟩ = |α|² and standard deviation √⟨n⟩. Constants: h = 6.626 × 10⁻³⁴ J·s, h/(2π) = 1.055 × 10⁻³⁴ J·s, k_B = 1.381 × 10⁻²³ J/K.

## Materials

- Computer or phone with Python, or a spreadsheet with exp, sqrt, and random functions: R$ 0
- Paper notebook for predictions before running anything: R$ 0 to R$ 15 if bought new
- Optional: free plotting library already installed, or spreadsheet charts: R$ 0
- No electronics, no components, no chemicals, nothing to buy

## Estimated cost and time

R$ 0 with equipment already owned. About 90 to 150 minutes: wavefunction plots 45 minutes, occupation curves 30 minutes, shot-noise sampling 30 minutes, notes throughout. Predictions must be written before each part runs.

## Safety limits

Simulation only, on a battery-powered computer or phone, unplugged or on its normal charger as manufactured. NO live mains wiring, no opened equipment, nothing connected to household electricity, no lasers, no high voltage. Real cryostats and laser cavities stay numbers on a screen.

## Steps

1. Predict first, on paper. For n = 0, 1, 2, 5, 20, sketch expected |ψ_n|²: humps, nodes, where the envelope peaks, tails beyond turning points. Write the predicted probability beyond turning points for n = 0. Commit before plotting.
2. Set x_zp = 1 in dimensionless units, x from −8 to 8 in steps of 0.01 or finer. Implement ψ_n using Hermite polynomials: H₀ = 1, H₁ = 2ξ, H₂ = 4ξ² − 2, H₃ = 8ξ³ − 12ξ, H₄ = 16ξ⁴ − 48ξ² + 12, H₅ = 32ξ⁵ − 160ξ³ + 120ξ, with ξ = x/√2 in these units, times Gaussian exp(−ξ²/2), normalised numerically so total probability sums to 1. For n = 20 use the recurrence H_{n+1} = 2ξ H_n − 2n H_{n−1}, Normalise numerically; do not trust memory for prefactors.
3. Plot or tabulate |ψ_n|². Count nodes and humps. Numerically integrate probability beyond ±A for n = 0, 1, 2, 5. Overlay classical P_cl for n = 20, scaled to same area, and compare envelope.
4. Occupation curves. For f = 3 Hz, 1.0 × 10¹³ Hz, and 5.0 × 10⁹ Hz, compute T* for each. Tabulate ⟨n⟩ at T/T* = 0.1, 0.5, 1, 2, 10. Convert one column to real temperatures for the qubit mode and mark 300 K, 4 K, and 0.01 K.
5. Shot noise. Choose ⟨n⟩ = 100. Generate at least 1,000 Poisson samples, or simulate counting by summing random events. Compute sample mean and standard deviation. Repeat for ⟨n⟩ = 10,000 with fewer samples if needed. Compare relative fluctuation with 1/√⟨n⟩.
6. Audit one real number. Pick diamond heat capacity, HCl overtone shortfall, or qubit thermal occupation at 0.01 K from the sprint, recompute it in your simulation, and write where your number agrees or differs and why.

## What to observe and record

Record predictions beside results, not over them. Node and hump counts per n. Forbidden-region probability per n, and whether it falls as n grows. Where the n = 20 envelope peaks relative to A. ⟨n⟩ table with regime labels: frozen, transitional, classical. Sample mean, standard deviation, and relative fluctuation for both shot-noise runs. Note numerical trouble: overflow, normalisation drift, sample variation. Note grid step and range.

## Expected results

Nodes equal n, humps equal n + 1, exactly. Ground-state forbidden probability near 16%, falling slowly with n, roughly 11% at n = 1 and near 8% by n = 5, order of magnitude, approaching small values at large n. n = 20 envelope peaks near turning points A/x_zp = √(4n + 2) = √82 ≈ 9.06, so extend x range to ±11 for that plot. Envelope follows classical shape with rapid humps on top. Occupation: at T = T*, ⟨n⟩ = 1/(e − 1) ≈ 0.58 for every frequency; at T = 10 T*, ⟨n⟩ ≈ 9.5, near classical 10; at T = 0.1 T*, ⟨n⟩ ≈ 4.5 × 10⁻⁵, frozen. Qubit T* ≈ 0.24 K, so 300 K gives ⟨n⟩ near 1,250, classical noise; 0.01 K gives ⟨n⟩ near 10⁻¹⁰. Shot noise: ⟨n⟩ = 100 gives standard deviation near 10, relative 10%; ⟨n⟩ = 10,000 gives near 100, relative 1%. Sample values within a few percent of these with 1,000 samples.

## Troubleshooting

Probability does not sum to 1: grid too coarse, range too narrow, or normalisation skipped. Refine step, widen range, renormalise numerically. Hermite values explode at large ξ: the Gaussian should win; compute polynomial times Gaussian together, or restrict range, and check for overflow warnings. n = 20 looks like noise: step too coarse for 21 humps; use step 0.01 or finer. Occupation overflows at low T: exp of large number; cap the exponent and report ⟨n⟩ as effectively zero with the exponent stated. Poisson samples disagree with √⟨n⟩: too few samples, or generator parameters wrong; increase samples and check mean first. Plots disagree with predictions: find whether prediction, formula, or code is wrong.

## Harder variation

Add anharmonicity. Use Morse levels for HCl, ω̃_e = 2,991 cm⁻¹, ω̃_e x_e = 52.8 cm⁻¹, compute the first 15 level spacings, and plot spacing against n beside the harmonic constant. Then simulate a superposition (|0⟩ + |1⟩)/√2 evolving in time: compute ⟨x⟩(t) numerically from wavefunctions at several phases and verify sinusoidal motion at ω with amplitude x_zp. Finally, squeeze: plot a Gaussian with σ_x = 0.5 x_zp and compute its σ_p from uncertainty, stating what measurement improves and what worsens. Change one physics ingredient at a time.
