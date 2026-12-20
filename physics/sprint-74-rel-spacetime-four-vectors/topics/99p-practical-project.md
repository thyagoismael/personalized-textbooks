# Practical Project — PHYS-074 Drawing Spacetime and Integrating Proper Time

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small simulation (or careful paper construction) that draws Minkowski diagrams for a chosen β, verifies interval invariance numerically for random events, and integrates proper time along twin-style worldlines to compare ageing.

## Physics used

Interval Δs² = c²Δt² − Δx² invariant under boosts; primed axes tilt by α = arctan β toward the 45-degree light line; calibration hyperbola c²t² − x² = constant sets tick positions, with tick stretch √((1 + β²)/(1 − β²)); proper time Δτ = ∫ √(1 − v(t)²/c²) dt along a worldline, maximised by the inertial path.

## Materials

Computer or phone with Python or a spreadsheet (R$ 0), run on battery; or graph paper, ruler, and protractor. Notebook for recording checks.

## Estimated cost and time

R$ 0; 1–2 hours.

## Safety limits

None beyond ordinary screen use. Battery-powered devices only; no wiring, no mains work.

## Procedure

1. Choose β = 0.60 (γ = 1.25). Plot or draw the lab axes, the light lines ct = ±x, and the primed axes ct = x/β (the ct′ axis, x = βct) and ct = βx (the x′ axis). Mark the tilt angle α = arctan(0.60) ≈ 31 degrees.
2. Plot the calibration hyperbolas c²t² − x² = 1 and x² − c²t² = 1 (units: light-years). Mark where they cross the four axes; measure the paper distance of each unit tick and compare the primed-to-unprimed ratio with the predicted 1.46.
3. Pick five random events. For each, compute Δs² from the origin in lab coordinates, transform (ct, x) to (ct′, x′) with the Lorentz transformation, recompute the interval, and confirm agreement to rounding.
4. Twin integration: a traveller goes to x = 4 ly at β = 0.80 and returns at β = 0.80. Numerically integrate √(1 − β(t)²) over lab time in small steps (or sum piecewise) and compare with the stay-at-home proper time of 10 years. Repeat with a smooth turnaround: let β(t) vary sinusoidally through the turn over 1 year of lab time and see how the total changes.
5. Rocket variant: integrate proper time for constant proper acceleration g using β(τ) = tanh(gτ/c) for crew times up to 5 years, and tabulate lab time t = (c/g) sinh(gτ/c) and distance x = (c²/g)(cosh(gτ/c) − 1) alongside.

## Observe and record

Tick-stretch ratio measured versus predicted; interval agreement for random events; traveller versus stay-at-home proper times; how γ and lab distance grow with crew time in the rocket table.

## Expected results

Intervals agree exactly (to rounding) in both frames. Tick ratio ≈ 1.46 at β = 0.60. Twin: traveller 6.0 years, stay-at-home 10 years; a smooth turnaround changes the traveller total only slightly. Rocket at crew time 5 years: gτ/c ≈ 5.15, γ = cosh(5.15) ≈ 86, lab time ≈ 84 years, distance ≈ 83 light-years.

## Troubleshooting

Primed ticks shorter than unprimed on paper: hyperbola branches swapped, or axes drawn with unequal ct and x scales — rescale so light lines sit at 45 degrees. Interval mismatch: sign error in the boost (ct′ = γ(ct − βx), x′ = γ(x − βct)); check β sign against the direction of frame motion. Twin total above 10 years: integrand inverted — proper time uses √(1 − β²), not γ.

## Harder variation

Add a second boost in a different direction and verify numerically that composing non-collinear boosts rotates spatial axes (Thomas precession): boost a set of axis vectors first along x then along y, and in the opposite order, and compare final orientations. Or simulate the ladder-and-barn worldsheets and list every door/end event in both frames, confirming both frames agree on the event list while disagreeing on simultaneity.
