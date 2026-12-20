# Practical Project — PHYS-003 Area and Volume by Slicing Real Objects

This project is optional, for interest and embodiment only: a way to feel an integral as accumulated slices of something you can hold. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Measure two quantities no ruler gives directly: the area of an irregular shape (a leaf, a hand tracing, an oddly shaped room at the shop) and the volume of a bottle whose radius changes with height. Compute both by slicing — trapezoidal and Simpson rules for area, the disk method, volume = ∫ π r(x)² dx, for the bottle — then check against independent methods: counting grid squares, and filling the bottle with water.

## Physics used

The definite integral as accumulation and area under a curve. The fundamental theorem in practical form: describe the boundary and the integral gives the total. Numerical integration and how error shrinks as slices thin. Volumes of revolution by disks, applied to a real profile. Series ideas when successive refinements converge, each halving of slice width buying a smaller correction, like terms of a series settling down.

## Materials

- Graph paper, or plain paper with a hand-drawn 1 cm grid, R$ 2–5, or a printed grid, free.
- Large leaf, your hand, or a sketch of an irregular plot.
- Clear plastic bottle or vase with a curved profile, free and recycled.
- Ruler or calipers from the shop; otherwise a paper strip wrapped around the bottle to measure circumference, R$ 0–5.
- Measuring jug or kitchen scale for the water check, usually already at home, R$ 0.
- Pencil, phone calculator, optionally Python or a spreadsheet.

## Estimated cost and time

Cost: R$ 0–10. Time: about 45 minutes for area, 45 minutes profiling the bottle and computing volume, 15 minutes for the water check.

## Safety limits

No electricity beyond phone or calculator battery; nothing connects to mains. Handle a glass vase over a table, not tile, and stop if it is chipped. Use the bottle whole rather than cutting plastic; if you must cut, keep fingers from the blade and cut away from your body. Do the water check last, away from your notebook. Wash hands after handling leaves collected outdoors, and mind midday heat.

## Steps

1. Trace the irregular shape onto graph paper. Draw a baseline along its longest direction, with stations every 1 cm.
2. At each station measure the width perpendicular to the axis. That width is your function value f(x).
3. Compute area by the trapezoidal rule: slice width times the average of neighbouring widths, summed. Recompute with Simpson's rule if you have an even number of intervals, and compare.
4. Independently count grid squares: full squares count one, partial squares by eye as halves. Compare all three numbers.
5. Mark the bottle every 1 cm from base to neck. At each height wrap the paper strip around, mark circumference C, compute radius r = C ÷ (2π).
6. Approximate volume as thin disks: each slice contributes π r² × thickness. Sum, averaging neighbouring disk areas.
7. Fill the bottle to the same top mark, pour into the jug (or weigh it: 1 g of water is 1 mL), and compare with your integral.

## What to observe and record

Every width and circumference in a table before computing anything — raw data first. Where the boundary curves most strongly, since slicing error concentrates there. How trapezoidal and Simpson answers differ, and which lands closer to the grid count and the water measurement. 

## Expected results

A leaf 18 cm long, maximum width 7 cm, might give 80–95 cm² by trapezoids, Simpson within 1–3 percent of that, grid count within about 5 percent. A 500 mL PET bottle profiled honestly should integrate to roughly 480–530 mL depending on the top mark, within 3–5 percent of the water check if circumferences are careful. Trapezoids slightly underestimate where the profile bulges outward and overestimate where it caves in, as concavity predicts. Halving slice thickness from 2 cm to 1 cm should move the answer less than the previous halving did.

## Troubleshooting

Volume far from the water check: verify r = C ÷ (2π); using diameter as radius quadruples the volume. If the strip stretches or slips, use string measured flat against the ruler. If area methods disagree by over 10 percent, add half-centimetre stations near tip and stem, where width changes fastest. If Simpson does worse than trapezoids, check for an even number of intervals and the 1-4-2-4-1 weighting.

## Harder variation

Estimate π by integrating y = √(1 − x²) from 0 to 1 numerically — the area is π/4 — with Simpson's rule at increasing slice counts, watching digits settle in Python. Then integrate the width of an asymmetric shape, such as the shop floor plan or a neighbourhood block from a map, checking against a known rectangular part. Finally, size a wrap-around bottle label with the surface-area integral.
