# Practical Project — PHYS-011 Build a Galton Board and Test It

This project is optional and exists only for interest and embodiment: a chance to watch randomness assemble itself into a bell curve on a board you built. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Build a Galton board — a vertical board with rows of pegs that dropped beads bounce through, left or right at each peg, landing in bins below — then drop a few hundred beads and test whether the pile matches the binomial distribution theory predicts. You finish with a demonstration artifact and a statistical test of your own construction.

## Physics used

Probability at each peg, random variables (bin number as a sum of left/right choices), the binomial distribution with n rows and p = 0.5, mean and variance, the normal distribution as its large-n limit, counting uncertainty, least-squares fitting of a curve to the histogram, and hypothesis testing: is a deviation from theory real bias or ordinary fluctuation?

## Materials

- Plywood or MDF offcut, about 40 × 60 cm, from the shop or a carpentry scrap bin (R$ 0–20)
- About 120 small nails or screws as pegs (R$ 10–15; screws adjust more easily)
- 100–300 identical beads, marbles, or small ball bearings (R$ 10–20; shop nuts roll surprisingly well and cost nothing)
- Thin wood strips or cardboard for bins and side walls, wood glue or small screws
- Funnel or short tube to drop beads one at a time at the same entry point
- Ruler, pencil, phone for photographs

Alternative: a pegboard offcut already has the hole grid drilled.

## Estimated cost and time

R$ 20–50, less if the shop supplies board and fasteners. About 1.5–2.5 hours building — the peg grid rewards patience — then 30–45 minutes running beads and analysing counts.

## Safety limits

Hand tools and battery devices only; no live mains, no power tools needed. Hazards are sharp points and small parts: drive nails fully or use screws so no tips face you, sand splintered edges, and keep beads off the floor, where they are a slipping hazard and a choking risk for small children and animals.

## Steps

1. Design on paper: 10 rows of pegs, spaced about 3 cm apart, each row offset half a spacing, forming triangles. Ten rows give 11 bins.
2. Mark the grid carefully with ruler and pencil. Accuracy is the whole experiment: a peg shifted 2 mm biases every bead that meets it.
3. Fix the pegs, add side walls and 11 bins aligned with the final row. Add a transparent front cover if you have acrylic; otherwise tilt the board back slightly.
4. Level the board side to side. Even one degree of tilt is a systematic bias you will later detect statistically.
5. Drop beads one at a time through the funnel, at least 200, ideally 300 or more, in batches of 100. Photograph the bins, count each one, record the counts.
6. Compute predicted binomial counts for n = 10, p = 0.5, scaled to your total, and compare bin by bin. Fit a normal curve by least squares; compare its mean and standard deviation with theory.

## What to observe and record

Counts per bin per batch, total dropped, beads that escaped or stuck (exclude them and say so), board tilt, and anything adjusted between batches. Keep the raw counts table even if the result embarrasses the theory.

## Expected results

For 10 rows and 320 beads, theory predicts counts near 0.3, 3, 14, 37, 66, 79, 66, 37, 14, 3, 0.3 across the 11 bins: peak about 79 in the centre, almost nothing at the edges. Mean bin 5.0, standard deviation √(10 × 0.5 × 0.5) ≈ 1.58 bins. Real counts deviate by roughly the square root of each expected count, so the centre bin fluctuating by ±9 is ordinary noise, not bias. A mean within 5.0 ± 0.15 with a symmetric shape means an honest board. A mean shifted 0.4 or more, or one consistently fat flank, signals tilt or a misplaced peg.

## Troubleshooting

Beads jamming means spacing too tight for their size: widen spacing or use smaller beads. Beads bouncing off means drop height too high: lower the funnel, tilt back more, or add the cover. One strangely empty bin suggests a peg or wall misaligned by half a spacing. Results changing between batches means something moved; recheck level and loose pegs before blaming probability.

## Harder variation

Bias the board deliberately: tilt it by a measured angle, collect 300 more beads, estimate the effective p from the new mean, and find how small a bias your sample can detect. Or run the inference in reverse: two hypotheses, p = 0.5 versus p = 0.55, updating the odds with Bayes' rule batch by batch. The board becomes a machine for watching evidence accumulate, which is what statistics is for.
