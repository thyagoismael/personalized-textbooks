# Practical Project — PHYS-041 Watching a Magnet Melt in the Ising Model

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Simulate the two-dimensional Ising model with the Metropolis algorithm and locate its phase transition yourself. You will measure magnetisation and energy across temperatures, watch ordered domains dissolve into disorder, and compare your critical temperature with the exact result.

## Physics used

Each lattice site carries a spin s = +1 or −1. Neighbouring aligned spins lower the energy: E = −J times the sum over nearest-neighbour pairs of the product of the two spins, with no external field. The order parameter is magnetisation per spin, m = (sum of all spins)/N. Below the critical temperature the system spontaneously magnetises, breaking symmetry; above it, thermal fluctuations destroy long-range order. For the square lattice the exact critical temperature is kTc/J = 2/ln(1 + √2) ≈ 2.269. Near Tc, fluctuations occur on all length scales and simple averages become noisy for physical reasons.

## Materials

A computer with Python; standard libraries suffice, matplotlib optional. Use a 20 by 20 or 30 by 30 lattice with wraparound edges, plus paper. No purchases.

## Estimated cost and time

Cost: R$0. Time: two to three hours over one or two sittings.

## Safety limits

Computation only. LOW-VOLTAGE/BATTERY ONLY for the computer, connected to nothing experimental. Absolutely NO live mains, no mains capacitors, and no heating real magnets at home to find a Curie point. No capacitor is used, so no discharge applies; static electricity is not involved. Take screen breaks and cap run length.

## Steps

1. Predict the shape of |m| against T and energy per spin against T before coding. Mark where you expect the transition if J = 1 and k = 1.
2. Initialise a 24 by 24 lattice with all spins +1. Write functions for total energy, magnetisation, and the energy change from flipping one spin, using its four neighbours with wraparound.
3. Implement Metropolis: pick a random site, compute ΔE for flipping it, accept always if ΔE is zero or negative, otherwise accept with probability exp(−ΔE/(kT)).
4. Define one sweep as N attempted flips, where N is the number of sites. At each temperature, discard at least 500 sweeps for equilibration, then average |m| and energy over at least 1000 sweeps, sampling every few sweeps.
5. Sweep T from 1.0 to 3.5 in steps of 0.25, then refine between 2.0 and 2.6 in steps of 0.1. Start each temperature from the previous configuration to save equilibration time.
6. Save lattice snapshots, as text blocks of + and − or as images, at T = 1.5, 2.27, and 3.0.
7. Estimate Tc from where |m| falls most steeply, and optionally from where energy fluctuations, hence heat capacity, peak.
8. Repeat one temperature near Tc with a different random seed to see how much the average moves.

## What to observe and record

Record T, mean |m|, energy per spin, fluctuations, sweep counts, snapshots, sign flips, and run time.

## Expected results

At T = 1.5, |m| should be near 0.97 and energy per spin near −1.9J. At T = 3.0, |m| should be small, roughly 0.05 to 0.15 for this lattice size, and energy per spin around −0.9J, heading toward 0 at very high T. The steepest drop in |m| should appear near T ≈ 2.2 to 2.35, consistent with the exact 2.269 given finite-size rounding. Snapshots should show one dominant domain at low T, large interlocking clusters near Tc, and salt-and-pepper disorder at high T. Near Tc, repeated runs disagree: that is critical fluctuations, not necessarily a bug.

## Troubleshooting

If magnetisation never orders at low T, check the sign of ΔE and that aligned neighbours lower energy. If nothing ever flips at moderate T, check that the acceptance probability uses ΔE/(kT), not ΔE times T. If results depend strongly on starting configuration, equilibration is too short, especially near Tc where critical slowing down is severe. If the transition looks shifted, remember finite lattices round and shift apparent Tc; larger lattices and longer runs sharpen it.

## Harder variation

Measure magnetic susceptibility from magnetisation fluctuations and heat capacity from energy fluctuations across the sweep, then compare peak positions. Then run lattice sizes 12, 24, and 48 at a few temperatures near Tc and describe finite-size scaling qualitatively: how peaks grow and sharpen with size, foreshadowing critical exponents and universality.
