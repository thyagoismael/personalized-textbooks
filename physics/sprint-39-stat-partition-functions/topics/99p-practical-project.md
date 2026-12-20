# Practical Project — PHYS-039 One Function, Every Thermodynamic Answer

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Write a small partition-function calculator that takes a list of energy levels and a temperature, then returns probabilities, average energy, heat capacity, and Helmholtz free energy. Test it on a two-level system and a quantum harmonic oscillator, and verify every result two independent ways.

## Physics used

The canonical partition function is Z = Σ exp(−E/(kT)), summed over states. Probabilities are p = exp(−E/(kT))/Z. Average energy follows from U = −∂ln Z/∂β, where β = 1/(kT), and also from U = Σ pE. Free energy is F = −kT ln Z. Heat capacity can come from C = dU/dT or from energy fluctuations, C = (⟨E^2⟩ − ⟨E⟩^2)/(kT^2). For an oscillator with levels (n + 1/2)ħω, Z has a closed form and C approaches k at high temperature, matching equipartition, while freezing out at low temperature.

## Materials

A computer or phone with Python; matplotlib optional. Paper for hand checks. No purchases. Keep one short reusable file.

## Estimated cost and time

Cost: R$0. Time: 90 minutes to two hours, mostly verification and plotting.

## Safety limits

Pure computation. LOW-VOLTAGE/BATTERY ONLY for your device, connected to nothing external. Absolutely NO live mains, no mains capacitors, no dismantling chargers. No capacitor is used, so discharge does not arise; static electricity is irrelevant. Take screen breaks. Avoid exponential overflow numerically.

## Steps

1. Define a function that accepts a list of energies, a temperature, and k, with k = 1 and energies in units where the level spacing is 1. Return Z, probabilities, U, F, and C from fluctuations.
2. Prevent overflow by subtracting the minimum energy before exponentiating, correcting Z, U, and F consistently.
3. Test on levels 0 and 1 at T = 0.25, 0.5, 1, 2, and 10. Check probabilities sum to 1 and U matches ε/(exp(ε/(kT)) + 1).
4. Verify C numerically: compute U at T + ΔT and T − ΔT with small ΔT, take the slope, and compare with the fluctuation formula at each temperature.
5. Build oscillator levels (n + 1/2) for n = 0 to, say, 200, in units ħω = 1. Compute U and C across T from 0.1 to 5.
6. Check truncation: repeat with 50 and 400 levels at the highest temperature and confirm U and C barely change. State why more levels matter more at high T.
7. Plot or tabulate C/k against T for both systems. Mark the two-level peak and the oscillator approach to 1.
8. Compute F for the two-level system and verify S = (U − F)/T approaches k ln 2 at high temperature and 0 at low temperature.

## What to observe and record

Record Z, probabilities, U, F, both C estimates and their difference, oscillator C/k values, truncation comparison, and the two-level peak temperature.

## Expected results

For the two-level system at T = 1, Z = 1 + exp(−1) ≈ 1.368, excited probability ≈ 0.269, U ≈ 0.269, and F = −ln Z ≈ −0.313 in units with k = 1. Heat capacity peaks near T ≈ 0.42, with C/k ≈ 0.44, then falls toward zero at both low and high temperature: the Schottky anomaly. Numerical slope and fluctuation formula should agree within about 1 percent with a well-chosen ΔT. For the oscillator, C/k is tiny at T = 0.2, about 0.17 at T = 0.5, about 0.72 at T = 1, and close to 0.98 at T = 5, approaching the equipartition value 1.

## Troubleshooting

If Z overflows, your energies or β are too large in magnitude; shift energies by the minimum. If C from fluctuations is negative, you have swapped ⟨E^2⟩ and ⟨E⟩^2. If the numerical slope disagrees, ΔT is probably too large for curvature or so small that rounding dominates; try ΔT near 0.001T to 0.01T. If oscillator C exceeds 1 significantly, check level spacing and whether zero-point energy was included consistently; it shifts U and F but not C.

## Harder variation

Add the grand canonical ensemble for a single site that can be empty or occupied with energy ε: states have particle numbers 0 and 1, and the grand partition function is Ξ = 1 + exp(−(ε − μ)/(kT)). Sweep chemical potential μ, compute average occupation, and connect the result to Fermi-Dirac occupation in the next sprint.
