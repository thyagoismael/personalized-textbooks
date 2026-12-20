# Practical Project — PHYS-071 Drawing Spacetime and Simulating Lorentz Transformations

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small Lorentz-transformation simulator (spreadsheet or Python) and draw calibrated spacetime diagrams by hand, verifying time dilation, length contraction, relativity of simultaneity, velocity addition, and interval invariance numerically and geometrically.

## Physics used

Lorentz transformation x′ = γ(x − vt), t′ = γ(t − vx/c²), with γ = 1/√(1 − β²). Invariant interval Δs² = c²Δt² − Δx². Velocity addition u = (u′ + v)/(1 + u′v/c²). On a spacetime diagram with equal ct and x scales, light rays lie at 45°, primed axes tilt by α = arctan β toward the light line, and the hyperbola c²t² − x² = c²τ² calibrates clock ticks.

## Materials

Computer or phone with Python or a spreadsheet (R$ 0); graph paper, ruler, and protractor for the hand-drawn diagram; notebook.

## Estimated cost and time

R$ 0; 2–3 hours.

## Safety limits

None beyond ordinary screen and desk work. No electrical construction is involved.

## Procedure

1. Write a function that takes β, t, and x (x in light-seconds, t in seconds, so c = 1) and returns t′, x′, and the interval c²t² − x². Test it on the event t = 5.0 s, x = 3.0 light-seconds at β = 0.60: expect t′ = 4.0 s, x′ = 0.
2. Tabulate γ for β = 0, 0.1, 0.5, 0.6, 0.8, 0.9, 0.99, 0.999. Plot or sketch γ against β and mark where γ = 2 and γ = 10.
3. Simultaneity: fix two events at Δt = 0, Δx = 8 light-seconds. Compute Δt′ for β from −0.9 to 0.9 in steps of 0.1. Confirm Δt′ changes sign with β and that the interval stays Δs² = −64 throughout.
4. Velocity addition: starting from rest, apply repeated boosts of 0.50c ten times using the addition formula, recording β after each step. Compare with adding rapidities: φ = atanh(0.50) = 0.549 per step.
5. Twin journey: simulate the out-and-back trip at 0.80c to a star 4.0 light-years away in steps of 0.1 laboratory years, accumulating proper time with dτ = dt√(1 − β²). Confirm totals of 10 laboratory years and 6.0 traveller years.
6. By hand on graph paper (1 square = 1 light-second vertically as ct, 1 light-second horizontally as x), draw the S axes, light lines at 45°, and the primed axes for β = 0.60 (α = 31.0°). Plot the hyperbola points (ct, x) satisfying (ct)² − x² = 16 for x = 0, 3, 4 light-seconds, and mark where the ct′ axis crosses it: that point is the S′ clock's 4.0 s tick. Measure its page distance from the origin and compare with 4.0 units on the ct axis.
7. On the same diagram, draw a rod of proper length 5.0 light-seconds at rest in S′ (band between x′ = 0 and x′ = 5.0 lines) and read its length where the band crosses t = 0. Expect 4.0 light-seconds.

## Observe and record

γ growth near β = 1; sign change of Δt′ with β at fixed interval; diminishing returns in repeated velocity addition versus linear rapidity growth; proper-time totals; measured calibration stretch on paper versus the predicted factor γ√(1 + β²) = 1.46 at β = 0.60.

## Expected results

Interval invariant to rounding in every test. Ten boosts of 0.50c give φ = 5.49, β = tanh(5.49) = 0.99997, still below 1. Twin totals 10 years versus 6.0 years. Hand-drawn tick distance about 1.46 times the ct-axis unit; rod length read off as 4.0 light-seconds, matching L₀/γ.

## Troubleshooting

Interval changing between frames: sign error in t′ (the vx/c² term subtracts) or mixing units — keep x in light-seconds with c = 1, or convert everything to SI. Diagram lengths disagreeing: check equal ct and x scales and that primed axes tilt toward the light line, both by the same angle. Velocity exceeding c after repeated boosts: the addition formula's denominator was probably omitted.

## Harder variation

Add the relativistic Doppler effect and aberration to the simulator: for a source at β = 0.80, tabulate observed wavelength factor and ray angle θ′ for emission angles θ from 0° to 180° in the source frame, and verify that half the isotropically emitted light falls inside the forward cone of half-angle arccos β = 36.9° in the laboratory frame. Then repeat the twin simulation with a smooth turnaround (β varying sinusoidally over one laboratory year) and confirm the traveller's proper time changes only slightly.
