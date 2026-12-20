# Practical Project — PHYS-092 Measuring g with Honest Errors

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Measure gravitational acceleration g with a pendulum at several lengths, carrying a full uncertainty budget: random and systematic errors separated, a weighted straight-line fit of T² against L, residuals, and a chi-squared verdict.

## Physics used

For small oscillations, T = 2π√(L/g), so T² = (4π²/g)L: a straight line through the origin with slope 4π²/g. Timing many periods at once reduces reaction-time error; length calibration is the likely systematic floor.

## Materials

String, a dense small mass (a metal nut or similar), a ruler or tape measure, a support to hang the pendulum from, and a battery-powered timer or phone stopwatch. Notebook or spreadsheet.

## Estimated cost and time

Negligible cost if materials are at hand; about 1–2 hours including analysis. Battery-powered devices only; no mains equipment.

## Safety limits

Keep the swinging mass small, light, and away from faces and fragile objects. Secure the support so it cannot topple. Stop if the string frays.

## Procedure

1. Choose five lengths between about 0.3 m and 1.2 m. Measure each length to the centre of the mass; record the ruler resolution and estimate the length uncertainty, separating reading scatter from any zero or calibration offset.
2. At each length, time 20 complete oscillations, repeating at least five times. Record every timing, including any you suspect; note reasons beside suspect values rather than deleting them.
3. For each length compute the mean period, s, and the standard error of the mean. Propagate to T²: relative uncertainty in T² is twice that in T.
4. Plot T² against L with error bars in T² (and in L if comparable). Fit a straight line, first with a free intercept, then through the origin. Compare intercepts and slopes with uncertainties.
5. Compute g = 4π²/slope with its uncertainty from the slope. Plot normalised residuals. Compute χ² and degrees of freedom and state a p-value verdict.
6. Write the result as value ± random ± systematic, with significant figures set by the uncertainty, and state what you would improve first and why.

## Observe and record

Scatter of repeated timings; whether residuals show curvature or trend; whether the free intercept agrees with zero; which uncertainty term dominates the budget.

## Expected results

A slope near 4π²/9.81 = 4.02 s²/m and g within a few percent of 9.81 m/s², with an honest uncertainty that actually covers the difference. χ² per degree of freedom near 1 if uncertainties are realistic.

## Troubleshooting

χ² far above the degrees of freedom: uncertainties underestimated, lengths measured to the wrong point, or oscillations too large in amplitude. Intercept far from zero: a length offset, such as measuring to the top of the mass instead of its centre. Large timing scatter: time more periods, or start and stop at the lowest point where the mass moves fastest.

## Harder variation

Repeat with a different mass and compare g values with a pull calculation. Then deliberately introduce a known systematic, such as a 1 cm length offset, and verify that the free-intercept fit detects it while the through-origin fit is biased.
