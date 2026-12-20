# Practical Project — PHYS-077 Measuring Curvature on a Ball and Simulating Geodesics

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Measure intrinsic curvature directly on a spherical surface — angle excess, circumference deficit, geodesic routes — then simulate light deflection and proper-time maximisation numerically, connecting the geometry you can touch to the spacetime geometry you cannot.

## Physics used

Angle excess E = A/R² on a sphere; circumference C(r) = 2πR sin(r/R) for geodesic radius r; geodesics are great circles and extremise path length (proper time in spacetime); light deflection θ = 4GM/(bc²), falling as 1/b; Einstein-ring radius scales as √M.

## Materials

A smooth ball or globe of known radius (a football or beach ball works; measure circumference with string to get R); non-stretch string; washable marker or small stickers; protractor or printed angle gauge; ruler/tape; notebook. Optional: phone or computer with a spreadsheet or Python for the simulation part. Battery-powered devices only; no mains electricity is needed for any step.

## Estimated cost and time

R$ 0–40 if a ball must be bought; household items suffice. About 1.5–2.5 hours total, splittable into a hands-on part and a simulation part.

## Safety limits

None beyond ordinary care with markers on surfaces. No mains, no heat, no sharp tools; if cutting string, use scissors normally. Do not use a glass globe.

## Procedure

1. Measure the ball's circumference with string in three orientations; average and compute R = C/(2π). Record the spread as your measurement uncertainty.
2. Mark a "north pole" and equator. Draw a large triangle: pole plus two equator points a quarter-circumference apart, sides as taut string paths (geodesics). Measure the three angles with the protractor held tangent at each vertex. Compare the sum with 270° and compute the excess; estimate the area as one eighth of 4πR² and check E = A/R².
3. Draw a small triangle (sides about 0.2R) anywhere on the ball. Measure its angle sum. Predict the excess from its approximate area first; note how much harder the excess is to detect, and relate this to local flatness.
4. From the pole, mark points at geodesic distance r = 0.5R in many directions (string measured along the surface) and connect them. Measure that circle's circumference with string and compare with 2πR sin(0.5) ≈ 3.01R and with the flat prediction πR ≈ 3.14R.
5. Mark two points at "latitude 45°" separated by 90° of longitude. Measure the parallel route and the taut-string (great-circle) route; compare with the ratio predicted in Topic 4 (about 5.7 percent saving).
6. Simulation: tabulate solar deflection θ = 1.75 arcseconds × (R_sun/b) for b/R_sun = 1, 2, 5, 10, 100, 1750. Then tabulate proper time for out-and-back trips at 0.6c and 0.8c against the stay-at-home clock, verifying the geodesic maximises ageing.
7. Optional: vary a lens mass in θ_E ∝ √M and record ring radii for M multiplied by 1, 4, 9, 16.

## Observe and record

Angle sums versus triangle size; circumference deficit versus r/R; great-circle saving; deflection falloff with b; proper-time ordering of paths. Note measurement uncertainties, especially angle reading on a curved surface.

## Expected results

Large triangle near 270° (excess near 90°); small triangle near 180° within measurement error; circumference at r = 0.5R about 4 percent below the flat value; great circle measurably shorter than the parallel; deflection halving as b doubles; travelling clocks ageing less than the stay-at-home clock at both speeds.

## Troubleshooting

Angles summing near 180° for the large triangle: protractor not tangent at the vertex, or sides drawn as latitude lines instead of taut-string geodesics. Circumference matching the flat value: r measured as a straight chord or with stretched string — re-measure along the surface with non-stretch string. Inconsistent R: ball not spherical; use the average and treat scatter as uncertainty.

## Harder variation

Parallel-transport a direction around a closed loop on the ball: carry a small arrow (sticker) along a latitude circle, keeping it at a fixed angle to your path, and measure how much it has rotated on return. Compare with the enclosed solid angle, 2π(1 − cos θ) for colatitude θ. This rotation — holonomy — is curvature detected by transport, the same structure that makes freely falling gyroscopes precess in curved spacetime. Then simulate geodesic deviation: two nearby great circles starting parallel at the equator, and measure their convergence toward the pole against the tidal pattern of Topic 5.
