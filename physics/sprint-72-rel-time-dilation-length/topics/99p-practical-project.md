# Practical Project — PHYS-072 Simulating Twins, Muons, and Velocity Addition

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small simulation (Python or spreadsheet) that computes γ, time dilation, length contraction, muon survival, twin-paradox accounting, and velocity addition, then use it to explore regimes no table in the text covers.

## Physics used

γ = 1/√(1 − β²); Δt = γΔτ; L = L₀/γ; muon survival exp(−t/(γτ₀)) with τ₀ = 2.197 μs; simultaneity swing 2vL/c²; velocity addition β = (β₁ + β₂)/(1 + β₁β₂); proper time Δτ = ∫ √(1 − v(t)²/c²) dt.

## Materials

Computer/phone with Python or spreadsheet (R$ 0); notebook. Optional: a free cosmic-ray detector app or scintillator kit if already available — not required.

## Estimated cost and time

R$ 0; 1–3 hours.

## Safety limits

None beyond ordinary screen use. No high voltage, no mains work; this is a simulation project.

## Procedure

1. Tabulate γ, 1/γ, and rapidity arctanh β for β = 0.1, 0.5, 0.9, 0.99, 0.999, 0.9999. Plot γ against β and mark where γ passes 2, 10, 100.
2. Muons: for creation altitude 10 km, compute survival fraction versus γ from 1 to 50, with and without time dilation. Find the γ where survival reaches 50 percent. Repeat the calculation in the muon frame (contracted altitude) and confirm the curves coincide.
3. Twins: simulate round trips to a star 4 light-years away for β from 0.1 to 0.99. Record Earth time, traveller time, and simultaneity swing; verify traveller accounting (two legs plus swing) equals Earth time at every β.
4. Velocity addition: apply successive boosts of 0.5c, each in the new rest frame, twenty times. Record β and γ after each boost; confirm β approaches 1 while γ grows roughly exponentially. Compare with adding rapidities.
5. Proper-time integral: numerically integrate Δτ for a traveller whose β rises linearly from 0 to 0.8 over 10 years, then falls linearly back to 0 over 10 more years. Compare with the stay-at-home 20 years and with the constant-0.8c value.

## Observe and record

Where each curve bends; the γ for 50 percent muon survival; how the simultaneity swing grows with β; β and γ after 5, 10, 20 boosts; the integrated proper time versus leg-by-leg estimates.

## Expected results

Muon survival reaches 50 percent near γ ≈ 22 for 10 km (mean decay length γ × 660 m ≈ 14.4 km, survival exp(−10/14.4) ≈ 0.50). Twin accounting balances at all speeds. Twenty 0.5c boosts give rapidity 20 × 0.549 ≈ 10.99, β indistinguishable from 1 (1 − β ≈ 5.6 × 10⁻¹⁰), γ ≈ 29,500. The triangular speed profile accumulates about 17.6 years against 20 at home.

## Troubleshooting

Survival above 1 or γ below 1: sign or square-root error. Twin accounting not balancing: check the swing uses Earth-frame distance L and the legs use traveller-frame Earth-clock advance L/(γ²v) each. Boosts exceeding c: the addition denominator was dropped.

## Harder variation

Add muon energy loss: let γ decrease linearly from 40 to 20 during the 10 km descent and integrate survival numerically in both frames. Then model a constant-acceleration (1g) relativistic rocket to a star 10 light-years away, integrating proper time numerically, and compare crew time with Earth time.
