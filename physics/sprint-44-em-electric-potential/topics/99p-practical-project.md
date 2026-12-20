# Practical Project — PHYS-044 Mapping Equipotential Lines with a Pencil

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Map electric potential across a resistive sheet made from graphite pencil shading, powered by a small battery, and draw equipotential lines and inferred field lines.

## Physics used

Electric potential V is potential energy per unit charge, measured in volts, and only differences ΔV matter. The field is the negative gradient of potential, E = −∇V, so field lines cross equipotential lines at right angles and point toward decreasing V. For a point charge, V = kq/r. On your resistive sheet, steady current flow obeys the same Laplace equation as electrostatics in charge-free regions, so measured voltage patterns mimic potential patterns of the electrode geometry. Closely spaced equipotentials mean strong field; widely spaced ones mean weak field.

## Materials

Card, soft graphite pencil, two coins or foil discs, AA/AAA batteries or one 9 V battery, wires with clips, ruler, and a digital multimeter. Cheap meters cost R$25 to R$60; borrow from the shop first.

## Estimated cost and time

Cost: R$0 to R$15 with a borrowed meter. Time: 90 minutes, including even shading.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY: AA, AAA, or one 9 V battery; disconnect when not measuring. Absolutely NO live mains, no modified adapters, no mains capacitors, never household wiring. No capacitor is used; discharge any later capacitor through a resistor and verify near-zero volts first. Static balloons are not a substitute. Keep graphite dust from eyes; stop if anything warms up.

## Steps

1. Shade a rectangle about 15 cm by 20 cm on card with dense, even graphite strokes in two directions. Aim for uniform darkness; patchiness will distort the map.
2. Draw a light coordinate grid over or beside the shaded area, with marks every 2 cm. Place two coin electrodes about 12 cm apart, pressing firmly, and connect one to battery negative and one to positive.
3. Set the multimeter to DC volts on a range above battery voltage. Fix the black probe on the negative electrode and confirm the reading there is near 0 V, then at the positive electrode near full battery voltage.
4. Measure V at each grid point with consistent light probe pressure; record values with coordinates.
5. Repeat a few points to estimate repeatability. Note any point that jumps when probe pressure changes.
6. Plot equipotential lines by interpolating where V equals chosen values, for example every 0.5 V or every 10 percent of battery voltage. Draw smooth curves through equal values.
7. Sketch field lines crossing equipotentials at right angles, from positive to negative electrode. Estimate field magnitude at three places using E ≈ ΔV/Δx between neighbouring equipotentials.
8. Change geometry if time allows: move electrodes closer, or add a foil strip as a plate electrode, and map a few lines again to compare.

## What to observe and record

Record battery voltage, grid table, repeats, map with field lines, E estimates in V/m, and the midpoint voltage.

## Expected results

Potential should fall smoothly from full battery voltage at the positive electrode to near zero at the negative, with the midpoint near half voltage, for example about 1.5 V with a 3 V battery pair or about 4.5 V with a 9 V battery. Equipotentials should wrap around each electrode like distorted circles, flattening near the middle. Field estimates between equipotentials 1 V apart and 1 cm apart give E ≈ 100 V/m; near electrodes, spacing shrinks and E rises to several hundred V/m. Repeat readings should agree within roughly 0.05 to 0.2 V depending on contact quality. Imperfections trace graphite unevenness: a real-measurement lesson.

## Troubleshooting

If readings are all near zero or all near battery voltage, check meter range, probe contact, and that electrodes actually touch graphite rather than bare paper. If values jump wildly, shade more heavily, press electrodes with weights, and use consistent probe pressure. If the map is lopsided, graphite density is uneven; reshaded regions can be corrected, or the asymmetry can be reported as a conductivity variation. If the battery voltage sags, replace batteries and remeasure the endpoints.

## Harder variation

Model the same geometry in Python on a grid: fix electrode potentials, repeatedly replace each interior point by the average of its four neighbours, and compare the computed equipotentials with your measured map. This relaxation method solves Laplace's equation and is a transferable computational skill.
