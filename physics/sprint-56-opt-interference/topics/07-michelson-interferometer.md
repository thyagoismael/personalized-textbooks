# Topic 7 — The Michelson Interferometer

Albert Michelson built an instrument that splits light into two arms, reflects each from a mirror, and recombines them. Move one mirror by a quarter wavelength and the output flips from bright to dark. That sensitivity let Michelson measure the metre in wavelengths of cadmium light, test whether Earth moves through a luminiferous ether, and found no ether drift, a null result that helped force relativity. The same layout, scaled up to 4 km arms, is LIGO. Scaled down, it sits in Fourier-transform spectrometers and optical coherence tomography scanners. One design, a century and a half of work.

## Layout and path difference

A **beamsplitter**, a half-silvered plate at 45°, divides incoming light into two beams. One travels to mirror M₁ and back. The other travels to mirror M₂ and back. They recombine at the beamsplitter and reach a screen or detector. A compensator plate, identical glass without coating, equalises glass path in the two arms when white light is used.

If arm lengths are L₁ and L₂, each beam makes a round trip, so optical path difference is:

$$ Δ = 2 (L₁ − L₂) $$

The factor 2 is the most dropped factor in this topic. Moving a mirror by distance x changes Δ by 2x. One fringe passes, bright to bright, when Δ changes by λ, that is when the mirror moves λ ÷ 2. For λ = 633 nm, one fringe per 316 nm of mirror travel. Counting fringes measures displacement in half-wavelength units. Counting 10,000 fringes means 3.16 mm of travel, measured to a fraction of a fringe if you interpolate intensity.

Fringe shape depends on mirror alignment. Perfectly perpendicular mirrors with an extended source give circular fringes, fringes of equal inclination: each ring is a direction where Δ is constant. Slight tilt gives nearly straight fringes across the field, like a wedge. Tilted fringes are easier to count and to use for alignment: fringe spacing and orientation report tilt directly. Most practical work uses slight tilt and counts fringes sweeping past a detector.

## Measuring wavelength, length, and index

Move the mirror a measured distance x while counting N fringes. Then:

$$ λ = 2x ÷ N $$

Example scale: x = 0.50 mm, N = 1580 fringes gives λ = 1.00 mm ÷ 1580 = 633 nm, helium-neon red. Reversed, with known λ, fringe counting measures x. This is how gauge blocks are calibrated against wavelength standards and how precision stages report position: an encoder that is really a small Michelson counting fringes, with direction sensing added.

Insert a transparent sample of thickness t and index n into one arm. The beam passes through twice, adding optical path 2(n − 1)t relative to air. Fringe shift N satisfies 2(n − 1)t = Nλ. Measure N and t, solve for n. A gas cell works the same way: fill or evacuate it and count fringes to get index change. Topic 1, Exercise 8, was this calculation. Sensitivity is extreme: a 10 cm cell detects index changes near 10⁻⁶ with fringe interpolation, which is how gas composition and pressure get measured optically.

White light gives a special gift: fringes only near Δ = 0, with a distinctive central fringe, because coherence length is about 1 μm. Finding white-light fringes therefore finds equal arms to within a micrometre, an absolute zero that monochromatic fringes, identical every λ, cannot give. Instruments use white light to find zero, then monochromatic light to count precisely. Remember the pairing: white for absolute, single colour for precision.

## Stability, vibration, and environment

The same sensitivity that measures nanometres also measures the building. Footsteps, traffic, air currents, and temperature drift all move fringes. A steel arm 10 cm long expands about 1.2 μm per kelvin, roughly four fringes per kelvin at 633 nm. Air index changes with pressure and temperature shift optical path too. Real interferometers live on isolated tables, in enclosures, sometimes in vacuum, with temperature control. A school Michelson on a bench shows fringes that swim when someone walks past. That is not failure; it is the instrument reporting the room.

Fringe visibility diagnoses alignment and coherence together. Poor overlap of returning beams reduces V. Path difference beyond L_c reduces V. Unequal arm intensities reduce V. Topic 3's diagnostic habit applies unchanged: measure V, change one thing, measure again.

The Michelson–Morley experiment rotated the whole apparatus and looked for fringe shifts from Earth's motion through the supposed ether. Expected shift was a fraction of a fringe; observed was far smaller, consistent with zero. The null result did not by itself create relativity, but it removed the ether wind that classical physics expected. The lesson for measurement: a well-built null experiment, with quantified sensitivity, is powerful evidence, not an absence of result.

> **Misconception:** "Moving the mirror by one wavelength shifts the pattern by one fringe." Wrong by factor two. The beam makes a round trip, so mirror motion x changes path difference by 2x. One fringe per λ ÷ 2 of mirror motion. Dropping the factor 2 doubles or halves every wavelength and length derived from counting.

## Alignment procedure

Aligning a Michelson is a skill with an order of operations. First, with one arm blocked, centre each returning beam on the detector or screen. Then unblock both and overlap the two spots exactly; fringes cannot appear where beams do not overlap. Tilt one mirror slightly to get a few broad fringes, then reduce tilt for wider spacing or adjust for circular fringes as the task needs. Equalise arm lengths roughly with a ruler before expecting white-light fringes; coherence length gives you about a micrometre of forgiveness, not a centimetre. Each adjustment moves several things, so change one screw at a time and note the effect. Students who twist everything at once learn nothing except frustration. The procedure generalises: overlap, then fringes, then count. Every interferometer in this sprint aligns in that order.

## Reading fringe motion

When the mirror moves steadily, fringes sweep across the field like stripes on a barber pole. Direction of sweep reverses with direction of motion, and sweep speed reports mirror speed in fringes per second: at λ = 633 nm, one fringe per second means mirror speed 316 nm per second. A detector at a fixed point sees intensity oscillating as cos², bright-dark-bright per fringe. Counting zero crossings or peaks electronically gives displacement; adding a second detector offset by a quarter fringe gives direction, quadrature again. If fringes instead expand or contract as rings, arm length difference is changing with mirrors still parallel. If fringes rotate, tilt is changing. The pattern is a live diagnostic display, and learning to read motion type from fringe motion saves hours of blind adjustment.

## Worked examples

**Example 1 — wavelength from counting.** Mirror moves 0.316 mm while 1000 fringes pass. λ = 2 × 0.316 mm ÷ 1000 = 632 nm. Red laser light. Check: 1000 fringes × λ ÷ 2 = 1000 × 316 nm = 0.316 mm. Consistent.

**Example 2 — glass index.** A plate t = 1.00 mm inserted in one arm shifts pattern by N = 1580 fringes at λ = 633 nm. 2(n − 1)t = Nλ, so n − 1 = 1580 × 633 × 10⁻⁹ ÷ (2 × 1.00 × 10⁻³) = 0.500. n = 1.50. Check magnitude: ordinary glass. The method needs t known independently; fringe count alone gives (n − 1)t, not n separately.

**Example 3 — thermal drift.** Arm structure 15 cm of aluminium, expansion coefficient 23 × 10⁻⁶ per kelvin, warms by 0.50 K. Length change = 0.15 × 23 × 10⁻⁶ × 0.50 = 1.7 μm. Fringes drift = 2 × 1.7 μm ÷ 0.633 μm ≈ 5.4 fringes. Half a degree ruins a naive nanometre measurement. Check direction: warming lengthens arm, Δ changes, fringes move. Correct.

## Calculation exercises

1. Mirror moves 25 μm at λ = 550 nm. How many fringes pass?
2. Counting 2400 fringes while mirror moves 0.72 mm, find λ.
3. A gas cell 20 cm long, double pass, shifts 120 fringes at λ = 589 nm when filled. Find index change.
4. Plate t = 0.50 mm, n = 1.52, λ = 633 nm. Find fringe shift on insertion.
5. How far must the mirror move to go from bright to dark at λ = 532 nm?
6. Arm mismatch is 3.0 mm. Which sources from Topic 4 show fringes: white light, red LED L_c = 16 μm, filtered line L_c = 3.6 mm, laser? Remember Δ = 2 × mismatch.
7. A stage moves 12.0 μm, counted as 38 fringes. Find λ and identify the likely source colour.
8. Temperature rises 2.0 K; a 10 cm steel arm, coefficient 12 × 10⁻⁶ per kelvin, expands. Find fringe drift at λ = 633 nm, assuming one arm only.

## Essay prompts

1. Explain the factor 2 in Δ = 2(L₁ − L₂) to a technician, with one numerical error that follows from dropping it in a calibration.
2. White light finds zero, monochromatic light counts. Explain why each alone is insufficient for absolute length measurement.
3. Michelson–Morley found nothing, carefully. Describe what makes a null result strong evidence rather than a failed experiment.

## Solutions

1. N = 2x ÷ λ = 50 μm ÷ 0.55 μm = 91 fringes.
2. λ = 2 × 0.72 mm ÷ 2400 = 600 nm.
3. 2 × Δn × 0.20 m = 120 × 589 nm. Δn = 120 × 589 × 10⁻⁹ ÷ 0.40 = 1.77 × 10⁻⁴.
4. N = 2(n − 1)t ÷ λ = 2 × 0.52 × 0.50 mm ÷ 633 nm = 0.52 mm ÷ 633 nm ≈ 822 fringes.
5. Bright to dark needs Δ change λ ÷ 2, so mirror moves λ ÷ 4 = 133 nm.
6. Δ = 6.0 mm. White and LED, no. Filtered line L_c = 3.6 mm, marginal to no. Laser, yes.
7. λ = 24.0 μm ÷ 38 = 632 nm, red, consistent with helium-neon or red diode.
8. Expansion = 0.10 × 12 × 10⁻⁶ × 2.0 = 2.4 μm. Drift = 2 × 2.4 ÷ 0.633 = 7.6 fringes.

## Summary

The Michelson interferometer splits amplitude into two arms; path difference is twice arm-length difference. One fringe passes per λ ÷ 2 of mirror motion. Counting fringes measures wavelength, displacement, and refractive index, with white light providing absolute zero near equal arms. Sensitivity to vibration and temperature is the price, managed by isolation and enclosures. The layout scales from bench instruments to LIGO.

**What you can now do:** compute fringe counts for mirror motion, measure λ and n by counting, choose sources by coherence against arm mismatch, and estimate thermal drift.

Forward link: Topic 8 surveys measurement applications built on interference: precision length, spectroscopy, surface and strain sensing, and imaging inside tissue.
