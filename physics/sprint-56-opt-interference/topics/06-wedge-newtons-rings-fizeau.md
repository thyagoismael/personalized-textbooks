# Topic 6 — Wedges, Newton's Rings, and Fringes of Equal Thickness

Press two glass plates together with a hair at one edge and shine monochromatic light on them. Straight parallel bands appear. Each band traces where the air gap has a particular thickness. This is the workshop face of interference: **fringes of equal thickness** turn invisible surface errors, nanometres tall, into a visible map. Optical shops polish lenses and flats by reading these patterns. A mechanic checking a sealing face, a technician checking a gauge block, and an astronomer checking a telescope mirror are all, directly or through instruments, reading the same physics.

## The air wedge

Two flat plates touch at one edge and separate by a small angle, forming a wedge-shaped air film of thickness t varying linearly with position. Light reflects from the bottom of the top plate and the top of the bottom plate. One reflection flips phase, glass to air versus air to glass; work the ledger: top plate bottom surface, glass to air, no flip; bottom plate top surface, air to glass, flip. Exactly one flip, like the soap film.

Dark fringes in reflection satisfy 2t = mλ for air, n ≈ 1, with m = 0 at the contact edge. Bright fringes satisfy 2t = (m + 1/2)λ. The contact line is dark, again the phase flip made visible. If the wedge angle is α in radians, thickness at distance x from contact is t = αx. Dark fringe positions: x_m = mλ ÷ (2α). Fringe spacing:

$$ Δx = λ ÷ (2α) $$

Check units: λ over dimensionless α gives length. Check magnitude: λ = 550 nm, α = 0.001 rad, about a 0.1 mm gap over 100 mm, gives Δx = 0.275 mm. Fine bands, easily seen. Smaller wedge angle, wider spacing. At α → 0, plates parallel, spacing → infinity: one uniform tint, correct.

Counting fringes measures thickness change. Moving from one dark fringe to the next changes t by λ ÷ 2, about 275 nm for green light. Ten fringes crossed means 2.75 μm thickness change. A hair, about 70 μm, under one edge of a 50 mm plate gives α ≈ 0.0014 rad and roughly 2 × 70 μm ÷ 0.55 μm ≈ 255 fringes across the plate. Count them and you have measured the hair to a fraction of a micrometre with a lamp and a ruler. The catch is keeping plates clean and counting without losing track, which is why real instruments add cameras and phase-shifting.

## Newton's rings

Place a plano-convex lens, curved side down, on a flat glass plate. The air gap is zero at contact and grows radially. Fringes are concentric circles, **Newton's rings**, named for Newton, who measured them carefully while favouring a particle theory of light. Data outlive theories.

For a lens of radius of curvature R, gap thickness at radial distance r, with r much smaller than R, is t ≈ r² ÷ (2R). Dark rings in reflection, one flip as before, satisfy 2t = mλ, so:

$$ r_m² = m λ R, m = 0, 1, 2, ... $$

Ring radii grow as √m, so rings crowd together outward. Check: m = 0 gives r = 0, dark centre. Measuring r_m² against m gives a straight line of slope λR. Know λ, get R; know R, get λ. Example scale: R = 1.0 m, λ = 550 nm, m = 10 gives r = √(10 × 550 × 10⁻⁹ × 1.0) = 2.3 mm. Millimetre rings, measurable with a travelling microscope or phone photo with scale.

In transmitted light the pattern complements: centre bright. Checking both is a quick sanity test. With white light, rings are coloured and few, coherence again. Dust at contact lifts the lens, shifting orders and spoiling the dark centre; a non-dark centre diagnoses contamination or a flattened contact spot.

## Fizeau fringes and surface testing

A **Fizeau interferometer** compares a test surface against a reference flat, forming a small wedge gap. Fringes map height difference between the surfaces. Straight, evenly spaced fringes mean the test surface is flat, merely tilted. Curved fringes mean figure error: each fringe of bend corresponds to λ ÷ 2 of height deviation. A surface flat to λ ÷ 10, about 55 nm, bends fringes by a fifth of a spacing. Optical flats for checking gauge blocks and sealing faces are specified this way.

Reading direction of error needs care. Pressing gently to reduce the gap and watching fringes move tells whether a region is high or low. Instruments automate this with **phase-shifting interferometry**: step the reference by known fractions of λ, record intensity at each pixel, solve for height at each pixel. The output is a height map with nanometre vertical resolution over centimetres of aperture. That ratio, 10⁷, is why interferometry owns precision surface metrology.

The same equal-thickness idea measures film thickness variation in semiconductor wafers, coating uniformity, and liquid meniscus shape. Wherever thickness varies smoothly and light can reflect from two boundaries, fringes draw contour lines, like a topographic map with λ ÷ 2 contour interval.

> **Misconception:** "Fringe spacing directly shows surface roughness." No. Fringes show height contours of the gap between two surfaces, smoothed by optics. Roughness on scales below the wavelength scatters light and reduces contrast rather than drawing neat contours. A rough surface looks matte; a wavy but smooth surface draws bent fringes. Different defects, different signatures.

## Counting fringes without losing count

Fringe counting sounds trivial and is where measurements quietly die. Fringes move during adjustment, reverse direction with temperature drift, and look identical, so a lost count is unrecoverable from the pattern alone. Defences are procedural. Count slowly with a tally, mark a reference fringe, photograph at intervals, and reverse the motion to check the count returns. Electronic counters use two detectors offset by a quarter fringe to sense direction, quadrature detection, the same trick as rotary encoders. White-light zero, where available, resets absolute order. In wedge work, count from the dark contact edge, which is identified, outward. In Newton's rings, count from the dark centre. Anchoring count to an identified zero is the difference between measurement and estimation. When in doubt, state the count uncertainty in fringes and propagate it into the result.

## Worked examples

**Example 1 — wedge angle from spacing.** Dark fringes spaced 0.50 mm under λ = 600 nm. α = λ ÷ (2Δx) = 600 × 10⁻⁹ ÷ (2 × 0.50 × 10⁻³) = 6.0 × 10⁻⁴ rad. Over a 40 mm plate, edge gap = α × 40 mm = 24 μm. Check: fringe count across plate 40 ÷ 0.50 = 80, thickness change 80 × λ ÷ 2 = 24 μm. Consistent.

**Example 2 — Newton's rings radius of curvature.** Tenth dark ring radius 3.0 mm, λ = 589 nm. R = r² ÷ (mλ) = (3.0 × 10⁻³)² ÷ (10 × 589 × 10⁻⁹) = 1.53 m. Check magnitude: a gentle lens curve, metres of radius, typical for a long focal length plano-convex. Plausible.

**Example 3 — flatness from fringe bend.** Fringes bend by 0.40 of a spacing across a mirror tested at λ = 550 nm. Height error = 0.40 × λ ÷ 2 = 110 nm, about λ ÷ 5. For a telescope mirror wanting λ ÷ 20, not good enough; for a sealing face, excellent. Same number, different verdict depending on job.

## Calculation exercises

1. Air wedge, λ = 500 nm, fringe spacing 0.25 mm. Find wedge angle and gap at 30 mm from contact.
2. A hair of 60 μm props a plate edge, plate length 45 mm, λ = 550 nm. Estimate fringe spacing and total fringe count.
3. Newton's rings, R = 0.80 m, λ = 633 nm. Find radii of dark rings m = 1, 4, 9 and note the pattern.
4. Fifth dark Newton ring radius is 1.8 mm at λ = 550 nm. Find R.
5. Fringes bend by 0.25 spacing at λ = 600 nm. Find height deviation in nanometres and as a fraction of λ.
6. Wedge filled with water, n = 1.33, instead of air. How does fringe spacing change at fixed angle and λ? Compute for Δx_air = 0.40 mm.
7. Counting fringes while a plate is pressed down, 35 dark fringes pass a fixed point, λ = 589 nm. How much did the gap close?
8. A film thickness varies from 200 nm to 500 nm across a wafer, n_f = 1.46, viewed at λ = 550 nm with one flip. How many bright-fringe orders does the thickness range span? Use 2n_f t = (m + 0.5)λ.

## Essay prompts

1. Explain how fringes of equal thickness act as a contour map, and how you would tell a hill from a hollow on a test surface.
2. Newton measured rings precisely yet rejected wave theory. What does that teach about data, interpretation, and checking the phase-flip ledger?
3. An optical flat is specified λ ÷ 10. Translate that into nanometres, into fringe bend, and into one practical consequence for a sealing face.

## Solutions

1. α = 500 × 10⁻⁹ ÷ (2 × 0.25 × 10⁻³) = 1.0 × 10⁻³ rad. Gap at 30 mm: 30 μm.
2. α = 60 μm ÷ 45 mm = 1.33 × 10⁻³ rad. Δx = 550 × 10⁻⁹ ÷ (2 × 1.33 × 10⁻³) = 0.21 mm. Count ≈ 45 ÷ 0.21 ≈ 218 fringes. Check: 2 × 60 μm ÷ 0.55 μm = 218. Consistent.
3. r_m = √(mλR). m = 1: √(633 × 10⁻⁹ × 0.80) = 0.71 mm. m = 4: 1.42 mm. m = 9: 2.13 mm. Radii scale as √m: doubling and tripling.
4. R = (1.8 × 10⁻³)² ÷ (5 × 550 × 10⁻⁹) = 1.18 m.
5. Height = 0.25 × 300 nm = 75 nm = λ ÷ 8.
6. Spacing scales as 1 ÷ n. Δx_water = 0.40 ÷ 1.33 = 0.30 mm.
7. Each fringe is λ ÷ 2 of gap change. 35 × 294.5 nm = 10.3 μm.
8. 2n_f t ranges 584 nm to 1460 nm. Divide by λ: 1.06 to 2.65. Bright orders need (m + 0.5) in that range: 1.5 and 2.5, so two bright contours cross the wafer. Thickness range spans about 1.6 orders.

## Summary

Fringes of equal thickness map gap contours with λ ÷ 2 height steps. An air wedge gives straight fringes, spacing λ ÷ (2α), dark at contact. Newton's rings give r_m² = mλR, crowding outward, dark at centre in reflection. Fizeau testing reads flatness from fringe straightness, with phase-shifting instruments mapping height to nanometres. Dust, roughness, and coherence each leave distinct signatures.

**What you can now do:** measure wedge angle, hair thickness, and lens radius from fringes; read flatness from fringe bend; and distinguish figure error from roughness and contamination.

Forward link: Topic 7 separates the two beams into distinct arms. The Michelson interferometer turns fringe counting into length, wavelength, and refractive-index measurement.
