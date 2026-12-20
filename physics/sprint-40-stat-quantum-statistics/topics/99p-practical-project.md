# Practical Project — PHYS-040 Fermi, Bose, and the Classical Limit

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Build an occupancy explorer that computes Fermi-Dirac, Bose-Einstein, and Maxwell-Boltzmann occupation numbers over a grid of energies and temperatures. You will see where quantum statistics matters, where all three agree, and what the Fermi surface means numerically.

## Physics used

Mean occupation of a state with energy E is f = 1/(exp((E − μ)/(kT)) + 1) for fermions, f = 1/(exp((E − μ)/(kT)) − 1) for bosons, and approximately exp(−(E − μ)/(kT)) in the classical limit when occupation is much less than 1. Fermions obey the Pauli principle, so f never exceeds 1. Bosons can pile into one state, and f grows large as E approaches μ from above. In a metal at T = 0, states fill up to the Fermi energy EF; at room temperature only electrons within about kT of EF can respond thermally.

## Materials

A computer or phone with Python, a calculator, and paper for sketches. No purchases or laboratory equipment.

## Estimated cost and time

Cost: R$0. Time: 75 to 105 minutes, including the copper calculation and a short written comparison of the three distributions.

## Safety limits

Simulation only. LOW-VOLTAGE/BATTERY ONLY for your device, connected to nothing experimental. Absolutely NO live mains, no mains capacitors, no opening electrical equipment. No capacitor is involved, so no discharge is needed; static electricity is not used. Take screen breaks. Handle the Bose-Einstein denominator near E = μ deliberately.

## Steps

1. Sketch f against E for fermions at T = 0 and moderate T, bosons, and the classical curve. Set μ = 0, k = 1.
2. Compute all three occupations at (E − μ)/(kT) values from −5 to 5 in steps of 0.5. Tabulate them side by side. For bosons, use only positive values, since occupation must be positive.
3. Identify where the three agree to within 5 percent and where they differ wildly. Relate that boundary to f being much less than 1.
4. Fix EF = 1 as the chemical potential scale and plot Fermi-Dirac f against E from 0 to 2 at kT/EF = 0.01, 0.1, and 0.5. Mark f = 0.5 at E = μ.
5. Estimate the thermally active fraction of electrons in copper: EF ≈ 7.0 eV, while kT at 300 K ≈ 0.0259 eV. Compute kT/EF and interpret it.
6. Estimate the Fermi temperature TF = EF/k for copper and compare it with 300 K and with the melting point, about 1358 K.
7. For photons, μ = 0, compute Bose-Einstein occupation at E = kT, 2kT, and 5kT, and state why photon number is not conserved.
8. Write a short verdict: when is Maxwell-Boltzmann good enough, and what measurable metal property would be wrong if electrons were classical?

## What to observe and record

Record the occupation table, agreement boundary, copper ratios, photon occupations, and transition width versus kT. Mark where your sketches were wrong.

## Expected results

At (E − μ)/(kT) = 0, Fermi-Dirac f = 0.5 exactly, classical f = 1, and Bose-Einstein diverges as the value approaches 0 from above. At value 2, the three are about 0.119, 0.156, and 0.135 respectively: close but distinguishable. At value 5, all are near 0.0067, agreeing within about 1 percent, confirming the classical limit. The Fermi-Dirac transition spreads over a few kT around μ, not a sharp step once T is finite. For copper, kT/EF ≈ 0.0037, so only of order 0.4 percent of electrons are thermally active, and TF ≈ 81000 K, vastly above room temperature. Photon occupations at E = kT, 2kT, 5kT are about 0.582, 0.157, and 0.0068.

## Troubleshooting

If Bose-Einstein f comes out negative, you evaluated it at E below μ, which is unphysical for this setup. If Fermi-Dirac f exceeds 1, a sign is wrong in the exponent. If all three curves look identical everywhere, your energy range is only in the classical tail; include values near and below μ. If copper numbers look absurd, check electron-volt conversion: 1 eV corresponds to about 11600 K through k.

## Harder variation

Numerically integrate the Fermi-Dirac occupation times a density of states proportional to √E, and find how μ shifts with temperature at fixed particle number. Compare the shift at kT/EF = 0.1 with the approximation μ ≈ EF(1 − (π^2/12)(kT/EF)^2). Then explain why the shift is small even though the transition region visibly widens.
