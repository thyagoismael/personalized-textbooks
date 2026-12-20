# Practical Project — PHYS-005 Mapping a Surface: Gradient, Contours, and Volume

This project is optional, for interest and embodiment only: a way to walk on a function of two variables instead of only differentiating it. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Shape a small landscape of sand or flour on a tray, survey its height on a grid, and turn the measurements into a contour map. Estimate gradients, predict a marble's downhill path, test it, and compute volume as a double integral over grid cells. The artifact is a contour map with gradient arrows, as civil engineers use for drainage and earthworks.

## Physics used

Functions of several variables, z = f(x, y); partial derivatives as slopes in the x and y directions. The gradient vector pointing uphill, magnitude equal to steepest slope, perpendicular to contour lines. Directional derivatives along diagonal paths. Double integrals as volume under a surface, summed over grid cells. Optimisation in the small: at a peak or pit both partial derivatives vanish. 

## Materials

- Tray, baking sheet, or flattened cardboard about 40 cm × 40 cm, free from kitchen or shop.
- Sand, flour, or fine gravel, a few litres: clean dry sand free if collectable; flour about R$ 5–8 per kilogram.
- Ruler, straight stick across the tray as height reference, thin skewer or straw to probe depth, R$ 0–5.
- String or tape for the grid, graph paper, pencil, coloured pencils if available, R$ 0–8.
- Marble or small ball; cup of water for the flow test.
- Optional Python or spreadsheet.

## Estimated cost and time

Cost: R$ 0–15. Time: 30 minutes shaping and gridding, 45 minutes measuring heights, 1 hour drawing contours, estimating gradients, and computing volume. Work in shade.

## Safety limits

No electricity beyond your phone; nothing wired or plugged in. Shape sand or flour gently, do not blow on it, wash hands before eating. Keep water from outlets, mop spills, and keep the marble on the tray. 

## Steps

1. Shape the surface deliberately: one off-centre peak, a saddle or valley, a gentle slope to one corner. Photograph from above.
2. Mark a grid every 5 cm in x and y, roughly 8 × 8 points. At each point measure height z by lowering the skewer vertically to the surface and reading against the reference stick, or measuring down from a level straightedge.
3. Tabulate heights with x, y: your sampled f(x, y).
4. Draw contours on graph paper by interpolating between grid points: mark where height crosses each whole centimetre and connect marks into smooth curves. Label each contour.
5. At three points, estimate partial derivatives from neighbouring grid values, form the gradient, draw it on the map, and check it is perpendicular to the local contour.
6. Predict the downhill path from a marked start by following minus the gradient. Test with a gently released marble or thin water trickle and compare.
7. Compute volume as the sum over grid cells of average height × cell area. If the pile is roughly conical, compare with (1/3) π r² h.

## What to observe and record

The full height table, contour map, gradient estimates with directions, and the marble's actual path sketched over your prediction. Where contours crowd (steep) and spread (gentle). The saddle, if you made one: uphill one way, downhill perpendicular, gradient near zero.

## Expected results

A 40 cm × 40 cm tray, peak about 8 cm, average height near 2.5 cm, gives volume near 40 × 40 × 2.5 = 4000 cm³, about 4 litres. Gradient magnitudes on the flanks may reach 0.4–0.7 (rising 4–7 cm over 10 cm run), shrinking toward zero at the peak. The marble should run close to perpendicular to contours, deviating at bumps. Contour spacing should tighten on the steepest face by a factor of two or more versus the gentle side.

## Troubleshooting

Jagged or crossing contours mean bad interpolation or a wrong height; re-measure suspicious points — contours of different heights never cross. Marble rolling unpredictably: surface too rough or too flat at release; smooth lightly with a card and start on a clear slope. Volume far from material used: check heights are measured from the tray bottom, subtracting any base level consistently. Pile slumping: dampen sand very slightly; dry sand holds only up to its angle of repose, around 34°, .

## Harder variation

Fit a quadratic surface z = a x² + b xy + c y² + d x + e y + f to your grid in Python by least squares, differentiate analytically, and compare its gradient field and peak with your hand estimates. Then find the highest point along a straight or circular path across the tray using Lagrange multipliers, verified against the map. As a field extension, survey a real sloped yard, draw contours, and predict where rainwater pools.
