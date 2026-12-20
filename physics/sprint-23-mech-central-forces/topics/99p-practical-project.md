# Practical Project — PHYS-023 Orbit Simulator and Conic-Section Drawing Board

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Write an orbital simulator integrating a planet under an inverse-square central force, verify Kepler's three laws from its output rather than trusting them, and pair it with a drawing board where a string loop around two pins traces a true ellipse. You finish with a tool answering concrete questions — what if Earth moved 10% faster, or the force were 1/r³ — and a hands-on feel for eccentricity, the number that shapes every orbit.

## Physics used

A central force conserves angular momentum, so motion stays planar and areal velocity is constant: Kepler's second law. Radial motion behaves like one-dimensional motion in an effective potential combining the attractive −k/r term with the centrifugal barrier L²/(2mr²). Bound orbits, E < 0, are ellipses with the attracting centre at one focus; E = 0 gives a parabola, E > 0 a hyperbola. Period obeys T² ∝ a³, independent of eccentricity. The string construction works because an ellipse is the set of points whose distances to two foci sum to a constant, exactly what a taut loop enforces.

## Materials

- Computer with Python and matplotlib (R$0)
- Board or thick cardboard, A3 if available, paper taped on top (R$0–8)
- Two drawing pins or small nails, non-stretch string loop about 60 cm, pencil (R$2–6)
- Ruler and calculator
- Optional: planetary semi-major axes and periods copied from a reference table

## Estimated cost and time

About R$0–15. Allow 60–90 minutes for the simulator and Kepler checks, 30 minutes drawing ellipses, and 20 minutes for the force-law variation: a screen session plus a table session.

## Safety limits

The simulation is risk-free. Push pins into cork or thick cardboard, never toward your hand, and store them in a closed container afterwards. No electricity, no live mains. If you cut a board to size, use eye protection and cut away from your body.

## Steps

1. In Python, use units with gravitational parameter μ = GM = 1. Place a planet at r = 1 with tangential velocity v, integrate acceleration a = −μr/r³ with Runge–Kutta steps small enough that energy holds to 0.1% over several orbits.
2. Run v = 1.0 and confirm a circular orbit of period 2π. Run v = 0.8 and v = 1.2, plot both, measure semi-major axis a and period T, and check T²/a³ matches across all three.
3. Verify Kepler's second law: compute areal velocity (1/2)r²θ̇ at perihelion and aphelion of the v = 0.8 orbit and compare.
4. Scan v upward through √2 ≈ 1.414, the escape value at r = 1, watching the orbit open from ellipse to parabola to hyperbola. Plot the effective potential and mark your runs' energy levels on it.
5. On the board, fix two pins 10 cm apart, loop 30 cm of string around them, and trace the ellipse with a taut pencil. Measure major axis, minor axis, and focal separation; compute e = c/a, where 2c is pin separation.
6. Repeat with pins 20 cm apart, compare drawn e with a simulated orbit of matching eccentricity, then plot log T against log a for the real planets and fit the slope.

## What to observe and record

Record v, a, T, eccentricity, and energy drift per orbit; the two areal velocities and their ratio; string length, pin separation, measured axes, and e for each drawing; and the planetary fit slope. Save the orbit plots — the family portrait from circle to hyperbola is the centrepiece.

## Expected results

With μ = 1, r = 1: v = 1.0 gives a circle, T = 6.28. v = 0.8 gives a ≈ 0.74, T ≈ 4.0; v = 1.2 gives a ≈ 1.79, T ≈ 15.0; each time T²/a³ = 4π² ≈ 39.5 within integration error. Areal velocity should match at both apsides to better than 1%. Escape occurs at v ≈ 1.414. On paper, pins 10 cm apart with a 30 cm loop give major axis near 15 cm and e ≈ 0.33; pins 20 cm apart give e ≈ 0.67, visibly flatter. The planetary log–log slope should be 1.50 ± 0.02.

## Troubleshooting

Precessing or spiralling orbits mean the step is too large near perihelion, where speed peaks; halve it before questioning the physics. Energy drift suggests the acceleration lacks r³ in the denominator with the position vector in the numerator. A wobbling drawn ellipse means stretching or slipping string; use braided fishing line and keep the pencil vertical. A wrong planetary slope usually means perihelion distances were used instead of semi-major axes.

## Harder variation

Change the force law to 1/r³ or 1/r²·⁵ and show bound orbits no longer close, producing rosettes — Bertrand's theorem made visible. Or add a second planet and watch perturbations rotate an orbit's perihelion, estimating how the effect scales with the perturber's mass.
