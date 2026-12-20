# Practical Project — PHYS-066 Perturbation Theory Against Exact Diagonalization

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a two-level quantum system in a spreadsheet or a few lines of any programming language you already have, solve it exactly by diagonalization, and watch perturbation theory succeed, strain, and fail as the coupling grows against the gap. Then repeat with a three-level system and with the degenerate case. The deliverable is judgement: a felt sense of the coupling-to-gap ratio, calibrated by numbers you produced yourself.

## Physics used

Two unperturbed levels at energies 0 and Δ, coupled by a perturbation with matrix element V and zero diagonal elements. The full Hamiltonian matrix is [[0, V], [V, Δ]]. Exact eigenvalues: Δ/2 ± √[(Δ/2)² + V²]. Perturbation theory predicts: first-order shifts zero, because diagonal elements vanish; second-order shifts −V²/Δ for the lower level and +V²/Δ for the upper, level repulsion. Mixing amplitude of the upper state in the corrected lower state: −V/Δ. Degenerate case Δ = 0: exact eigenvalues ±V, good states (|a⟩ ± |b⟩)/√2, first-order degenerate theory exact. Everything in Topics 2 to 4 is in this one matrix.

## Materials

- A computer or phone you already own, battery powered, with a spreadsheet application, or any free programming environment already installed (R$ 0)
- Paper and pencil for predictions before computing (R$ 0)
- Optional: graph paper or the spreadsheet chart function for plotting error against coupling (R$ 0)

## Estimated cost and time

R$ 0. About 60 to 90 minutes: two-level scan, degenerate case, three-level extension, plot, and notes.

## Safety limits

Battery-powered devices only. No mains wiring, no opening devices, no chargers modified or improvised; if the battery runs low, stop or use the manufacturer's charger as manufactured, away from water. This is a numerical project. Nothing is heated, cut, soldered, or connected to household electricity. Eye strain is the main hazard: take breaks, and keep the session inside the stated time.

## Steps

1. On paper first, predict: Δ = 1.0 eV, V = 0.10 eV. Second-order lower shift −V²/Δ. Exact lower eigenvalue from the square-root formula. Percentage difference. Write the prediction down before touching the spreadsheet.
2. Build a table with columns: V in eV from 0 to 1.0 in steps of 0.05, exact lower eigenvalue, perturbative lower level −V²/Δ, absolute error, percentage error relative to the exact shift, and mixing amplitude V/Δ.
3. Plot percentage error against V/Δ. Mark where error crosses 1 percent, 5 percent, and 20 percent. Compare with the ruler from Topic 3.
4. Set Δ = 0, V = 0.10 eV. Confirm exact eigenvalues ±0.10 eV. Note what nondegenerate formulas do here, division by zero, and what degenerate theory predicts. Then set Δ = 0.01 eV, V = 0.10 eV, the near-degenerate case, and compare exact splitting with 2V.
5. Three levels: energies 0, 1.0, 2.5 eV, couplings from the ground state to each excited state 0.15 and 0.10 eV, no coupling between excited states. Compute E_0² by the sum formula by hand. Then diagonalize the 3 × 3 matrix numerically, spreadsheet eigenvalue tools or a few lines of code, and compare the lowest eigenvalue with 0 + E_0².
6. Push the three-level couplings up by a factor of three and repeat. Record where the sum formula stops describing the exact answer.
7. Write three sentences in your notes: the ratio at which you would trust second order for 1 percent work, what near-degeneracy does, and what you would do instead when the ratio is near one.

## What to observe and record

Record the full table, the three error-crossing ratios, the degenerate and near-degenerate splittings, and both three-level comparisons. Note the mixing amplitude at each error crossing. Note especially that percentage error grows roughly as (V/Δ)², and that the perturbative shift always overshoots the exact shift magnitude: level repulsion in the formula is stronger than in reality, because the exact levels saturate as mixing becomes total.

## Expected results

Δ = 1.0 eV. V = 0.10 eV: exact lower level 0.5 − √0.26 = −0.00990 eV; perturbative −0.0100 eV; error about 1 percent. V = 0.30 eV: exact 0.5 − √0.34 = −0.0831 eV; perturbative −0.090 eV; error about 8 percent. V = 0.50 eV: exact 0.5 − √0.50 = −0.207 eV; perturbative −0.250 eV; error about 21 percent. V = 1.0 eV: exact 0.5 − √1.25 = −0.618 eV; perturbative −1.0 eV; error about 62 percent, useless. Error crosses 1 percent near V/Δ = 0.10, 5 percent near 0.22, 20 percent near 0.5. Degenerate case: splitting exactly 2V = 0.20 eV. Near-degenerate Δ = 0.01, V = 0.10: exact splitting about 0.200 eV, essentially 2V, mixing near maximal. Three levels, small couplings: E_0² = −0.0225/1.0 − 0.0100/2.5 = −0.0265 eV; exact lowest eigenvalue near −0.0258 eV, agreement within a few percent. Couplings tripled: E_0² = −0.2385 eV, exact near −0.19 eV, error near 25 percent. The pattern is the lesson.

## Troubleshooting

Spreadsheet square root of a negative number: check the formula is (Δ/2)² + V², plus sign, and that Δ and V are in the same units, eV throughout. Percentage error exploding at tiny V: you divided by the exact shift, which approaches zero; use V from 0.05 upward, or report absolute error there. No eigenvalue tool in your spreadsheet: the 3 × 3 case can be done by guessing an energy E and checking whether the determinant of (H − E) vanishes, scanning E in small steps; or use any free online matrix calculator on battery power, entering only the nine numbers. Results disagree with Expected results: check diagonal entries are 0, Δ, not −Δ/2, +Δ/2, a different convention that shifts both eigenvalues by a constant.

## Harder variation

Add a diagonal perturbation: matrix [[0.05, V], [V, Δ − 0.03]] eV, so first order no longer vanishes, and track first-order, second-order, and exact lower levels against V. Or simulate the Stark crossover: n = 2 manifold with fine splitting 4.53 × 10⁻⁵ eV on the diagonal and Stark coupling 3 e a_0 E off-diagonal, scan E from 10³ to 10⁶ V/m, and watch the splitting change from quadratic to linear. That curve is Topic 7 made visible, and it is the same matrix you have been diagonalizing all along.
