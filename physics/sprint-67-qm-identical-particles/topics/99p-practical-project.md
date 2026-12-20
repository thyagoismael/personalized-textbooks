# Practical Project — PHYS-067 Simulating Fermi Seas, Bose Occupation, and Exchange Splitting

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a small spreadsheet or notebook simulation, on a phone or computer you already have, that does three things. First, fill a one-dimensional box with fermions and bosons and compare total energies. Second, plot Fermi-Dirac and Bose-Einstein occupation against energy at several temperatures. Third, model helium's variational energy against effective charge and find the minimum numerically.

## Physics used

Identical fermions occupy each complete state at most once, so N electrons in a box with levels E_n = n^2 E₁ fill upward two per level, while bosons all sit in n = 1. Thermal occupation follows n_F(E) = 1/(exp[(E − μ)/(k_B T)] + 1) for fermions and n_B(E) = 1/(exp[(E − μ)/(k_B T)] − 1) for bosons, differing only in the sign that exchange symmetry dictates. Helium's variational energy is E(Z_eff) = [Z_eff^2 − 2Z Z_eff + (5/8)Z_eff] × 27.2 eV with Z = 2, minimised at Z_eff = 1.6875, giving −77.5 eV against the measured −79.0 eV.

## Materials

- Phone, tablet, or computer with a spreadsheet app, or paper, pencil, and calculator (R$ 0)
- Graph paper or the spreadsheet's chart function for occupation curves (R$ 0–10 if bought)
- Printed constants from the sprint: k_B = 8.62 × 10^-5 eV/K, E₁ chosen by you, helium formula above

## Estimated cost and time

R$ 0–10. About 60 to 90 minutes: 20 minutes for box filling, 30 minutes for occupation curves, 20 minutes for the helium scan, plus notes. Paper-only version takes about twice as long and still works.

## Safety limits

Simulation and data work only. Battery-powered devices or paper; no mains wiring opened, modified, or built, and nothing connected to household electrical installations. No lasers, discharge tubes, cryogenics, or chemicals are needed or permitted for this project. If using a computer on mains power, use it as manufactured, keep liquids away, and stop if cables or chargers are damaged. Eye strain is the realistic hazard: take a break every 25 minutes.

## Steps

1. Box filling. Choose E₁ = 0.10 eV. Make a table for N = 2, 4, 6, 8, 10, 12, 20 electrons. For each N, fill levels two per level, record highest filled n, Fermi energy n^2 E₁, and total energy. In adjacent columns, record boson total energy, N × E₁, and the difference.
2. Check your table against Topic 4: N = 12 should give Fermi energy 3.6 eV and total 18.2 eV. If it does not, find the filling error before continuing. This check is the point of the exercise.
3. Occupation curves. Set μ = 5.0 eV. Tabulate E from 4.5 to 5.5 eV in steps of 0.05 eV. Compute n_F at T = 300 K, 1000 K, and 3000 K using k_B T = 0.0259, 0.0862, and 0.259 eV. Plot or sketch all three curves on one axis.
4. Bose comparison. With μ = 0 for simplicity, tabulate n_B for E/(k_B T) = 0.1, 0.5, 1, 2, 3, 5, and n_F at the same values with μ = 0. Record where the two distributions agree and where they diverge.
5. Helium scan. Tabulate E(Z_eff) for Z_eff from 1.2 to 2.2 in steps of 0.1, then refine around the minimum in steps of 0.02. Record the minimising Z_eff and minimum energy. Compare with 1.6875 and −77.5 eV, and with experiment, −79.0 eV.

## What to observe and record

Record the full box-filling table, especially how Fermi energy and total energy grow with N, and the growing gap to the boson case. Record occupation values at E = μ for each temperature, and the energy width over which n_F falls from 0.9 to 0.1 at each temperature. Record where n_B exceeds 1, 5, and 10 as E approaches μ. Record your numerical Z_eff minimum, the energy there, and the curvature: how much E rises when Z_eff moves 0.1 either side. Note disagreements with the sprint.

## Expected results

Box filling with E₁ = 0.10 eV: N = 10 fills n = 1 to 5, Fermi energy 2.5 eV, total energy 2 × 0.10 × (1 + 4 + 9 + 16 + 25) = 11.0 eV, against boson total 1.0 eV. N = 20 fills to n = 10, Fermi energy 10.0 eV, total 2 × 0.10 × 385 = 77.0 eV, against boson 2.0 eV. Exclusion cost grows faster than N. Fermi-Dirac curves all pass through n_F = 0.5 at E = 5.0 eV. The 0.9-to-0.1 width is about 4.4 k_B T: roughly 0.11 eV at 300 K, 0.38 eV at 1000 K, 1.14 eV at 3000 K. Bose occupation at E/(k_B T) = 0.1 is about 9.5, at 1 is 0.58, at 3 is 0.052, merging with Fermi-Dirac values at large argument. Helium scan minimum near Z_eff = 1.69, E near −77.5 eV, with E rising by roughly 0.3 eV when Z_eff moves 0.1 away, showing a shallow, forgiving minimum.

## Troubleshooting

Fermi-Dirac values above 1 or below 0 mean a sign error in the exponent; check (E − μ), not (μ − E). Bose values negative mean E fell below μ, outside the physical range for this table; keep E above μ. Box totals too small usually mean one electron per level instead of two, or levels starting at n = 0; the ground level is n = 1 with energy E₁. Helium minimum at the edge of your scan means the formula was typed with Z = 2 in the wrong place; the linear coefficient is −2Z + 5/8 = −3.375. Spreadsheet exponential overflow at low temperature is expected for large positive exponents; cap the exponent or accept n_F = 0 there, which is physically correct. If charts look like steps with no width at 300 K, your energy step is too coarse; use 0.01 eV steps near μ.

## Harder variation

Simulate a metal: with E_F = 7.0 eV for copper, numerically integrate Fermi-Dirac occupation weighted by density of states proportional to √E at 300 K and 1000 K, estimate electronic heat capacity, and compare with 0.15 to 0.21 J/(mol·K). Or scan helium variational energy for Z = 1 to 6 and plot percentage error: screening matters less as Z grows. Vary one parameter, watch the scaling, and reproduce each result two ways.
