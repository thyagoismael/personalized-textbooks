# Topic 2 — Young's Double Slit

Cut two narrow parallel slits in foil, shine a red LED through a pinhole then through the slits, and a striped pattern appears on a card a metre away. One slit alone gives a broad glow. Two slits give bands. Thomas Young showed this in 1801, when light was widely treated as particles. The bands are direct evidence that light behaves as a wave with a wavelength near half a micrometre. The same geometry, scaled down, measures slit separations, wavelengths, and eventually, in electron and atom versions, tests quantum mechanics. For now it is classical wave physics and a practical ruler.

## Geometry and path difference

Two slits are separated by distance d, centre to centre. A screen sits a distance L away, with L much larger than d. Light of wavelength λ reaches the slits in phase, because one source illuminates both symmetrically. Consider a point P on the screen at angle θ from the central axis, or at position y from the centre, with y much smaller than L in most setups.

The two paths from slits to P differ. For L much greater than d, the rays are nearly parallel, and the extra distance travelled by one ray is:

$$ Δ = d sin θ $$

This is geometry, not an approximation about light. Drop a perpendicular from one slit to the other ray; the small triangle has hypotenuse d and opposite side Δ. Check limiting cases: θ = 0 gives Δ = 0, the centre is bright, as symmetry demands. Larger θ gives larger Δ, so orders increase outward.

Bright **fringes**, the bands of maximum intensity, occur where Δ = mλ:

$$ d sin θ = mλ, m = 0, ±1, ±2, ... $$

Dark fringes occur where Δ = (m + 1/2)λ. The integer m is the order, as in Topic 1. Note what is absent: slit width. In the ideal double-slit model each slit is a line source. Real slit width controls how brightness falls off with angle, Topic 3, but fringe positions are set by d and λ alone.

## Fringe spacing on the screen

For small angles, sin θ ≈ tan θ ≈ y ÷ L, with θ in radians. Bright fringe positions become:

$$ y_m = m λ L ÷ d $$

and the spacing between neighbouring bright fringes is:

$$ Δy = λ L ÷ d $$

Check units: λ and L and d are lengths, so Δy is a length. Check magnitudes with real numbers. λ = 550 nm, L = 1.0 m, d = 0.25 mm gives Δy = 550 × 10⁻⁹ × 1.0 ÷ 0.25 × 10⁻³ = 2.2 × 10⁻³ m, about 2.2 mm. That matches the bench: millimetre fringes at a metre. To get wider fringes, increase L or decrease d. To measure λ, measure Δy over many fringes, divide, and rearrange: λ = d Δy ÷ L. Measuring ten spacings and dividing by ten cuts ruler error by ten. That habit, measure many periods, recurs in every precision method in this sprint.

The small-angle approximation needs y much smaller than L. At y = 10 cm and L = 1.0 m, θ ≈ 0.10 rad and sin θ differs from θ by about 0.17%. Fine for school measurements. At large angles use d sin θ = mλ exactly. The maximum possible order is limited: sin θ cannot exceed 1, so m cannot exceed d ÷ λ. For d = 0.25 mm and λ = 550 nm, m_max ≈ 454, far beyond the screen in practice. For d close to λ, only a few orders exist. That limit becomes central for diffraction gratings in the next node.

## What the pattern tells you

Fringe spacing is inversely proportional to d. Closer slits, wider fringes. This inverse relation is general wave physics: narrow structure in the aperture gives broad structure in the pattern. It reappears in diffraction, antennas, and X-ray crystallography, where atomic spacing near 0.1 nm spreads X-ray patterns over large angles.

Colour matters. Red light, λ ≈ 650 nm, gives wider spacing than blue, λ ≈ 450 nm, by a factor 650 ÷ 450 ≈ 1.44. With white light, all colours coincide at m = 0, giving a white central fringe. At m = 1 the colours separate into a small spectrum, red outward. Higher orders overlap and wash out to near white. This is why white-light fringes are few and coloured, a fact used in Topic 6 to find zero path difference.

If the illuminating source is off-axis, the whole pattern shifts but spacing stays. If one slit is covered, fringes vanish, leaving the single-slit glow. If the slits are illuminated by two independent sources, fringes wash out, because the phase relation wanders. That is coherence, Topic 4.

A practical warning: d is centre-to-centre separation, not the gap between slit edges. Misreading this is a standard source of 20% errors in student measurements. Likewise L is slit-to-screen distance, measured along the axis.

> **Misconception:** "The dark fringes are shadows of the material between the slits." Wrong. Cover one slit and the dark bands fill in with light, although the material between the slits is still there. Shadows do not disappear when you block light elsewhere. Cancellation does.

## Alignment and what can go wrong

Real double-slit patterns fail in recognisable ways. Slits not parallel give fringes that are slanted or curved, because d varies along the slit length. Illumination off-centre shifts the pattern and can make one slit brighter, greying the minima. A screen not perpendicular to the axis stretches spacing on one side, corrupting Δy measurements; check by measuring spacing left and right of centre and comparing. Vibration during a photograph smears fringes toward grey, while the eye, faster, still sees them. Each defect has a signature, so diagnose from the pattern before touching the apparatus. Also record which fringe is central. With monochromatic light all bright fringes look alike, and miscounting order is easy. White light, or blocking one slit briefly to see the envelope centre, identifies m = 0. Order bookkeeping matters whenever a single fringe position, rather than spacing, is used.

## Worked examples

**Example 1 — spacing.** λ = 633 nm, d = 0.20 mm, L = 1.50 m. Δy = 633 × 10⁻⁹ × 1.50 ÷ 0.20 × 10⁻³ = 4.7 mm. Check: red light, slits a fifth of a millimetre apart, screen at arm's length plus. Millimetre fringes, easy to measure with a ruler. Correct scale.

**Example 2 — measuring wavelength.** Fringes from unknown light span 18.0 mm over 10 spacings, with d = 0.30 mm and L = 1.20 m. Δy = 1.80 mm. λ = d Δy ÷ L = 0.30 × 10⁻³ × 1.80 × 10⁻³ ÷ 1.20 = 450 nm. Blue light. Check by reversing: 450 nm should give Δy = 450 × 10⁻⁹ × 1.20 ÷ 0.30 × 10⁻³ = 1.80 mm. Consistent.

**Example 3 — angle of an order.** d = 0.10 mm, λ = 550 nm. Third order: sin θ = 3λ ÷ d = 3 × 550 × 10⁻⁹ ÷ 1.0 × 10⁻⁴ = 0.0165, so θ ≈ 0.95°. On a screen at L = 2.0 m, y ≈ Lθ = 33 mm. Check small-angle validity: θ = 0.0165 rad, approximation excellent.

## Calculation exercises

1. λ = 532 nm, d = 0.25 mm, L = 1.00 m. Find fringe spacing and position of the fifth bright fringe.
2. Fringe spacing is 3.0 mm at L = 1.00 m with d = 0.20 mm. Find λ and name the colour region.
3. How must d change to double the fringe spacing, other things fixed? Give a numerical example starting from d = 0.40 mm.
4. d = 0.15 mm, λ = 650 nm. Find sin θ and θ for m = 4, and y at L = 1.50 m.
5. Red 650 nm and blue 450 nm share a setup, d = 0.25 mm, L = 1.00 m. Find both spacings and the separation between red and blue first-order fringes.
6. What slit separation gives Δy = 1.0 mm for λ = 550 nm at L = 0.80 m?
7. The tenth bright fringe sits 22 mm from centre, L = 1.10 m, d = 0.28 mm. Find λ.
8. Estimate m_max for d = 2.0 μm and λ = 500 nm. What does that say about the pattern?

## Essay prompts

1. Young argued light is a wave. State what the double-slit pattern proves, what it does not prove, and why one slit alone is not enough evidence.
2. A student measures d as the gap between slit inner edges. Predict the error direction in their computed λ and explain how to avoid it.
3. Explain why white light gives a white centre, coloured low orders, and washed-out high orders, using y_m = mλL ÷ d.

## Solutions

1. Δy = 532 × 10⁻⁹ × 1.00 ÷ 0.25 × 10⁻³ = 2.13 mm. Fifth fringe at 5 × 2.13 = 10.6 mm.
2. λ = dΔy ÷ L = 0.20 × 10⁻³ × 3.0 × 10⁻³ ÷ 1.00 = 600 nm, orange.
3. Halve d, since Δy ∝ 1 ÷ d. From 0.40 mm to 0.20 mm.
4. sin θ = 4 × 650 × 10⁻⁹ ÷ 0.15 × 10⁻³ = 0.0173, θ ≈ 0.99°. y ≈ 1.50 × 0.0173 = 26 mm.
5. Red Δy = 2.6 mm, blue Δy = 1.8 mm. First-order separation 0.8 mm, red farther out.
6. d = λL ÷ Δy = 550 × 10⁻⁹ × 0.80 ÷ 1.0 × 10⁻³ = 0.44 mm.
7. Δy = 2.2 mm. λ = 0.28 × 10⁻³ × 2.2 × 10⁻³ ÷ 1.10 = 560 nm.
8. m_max = d ÷ λ = 4. Only orders 0 to ±4 exist, widely spread. Few, broad fringes.

## Summary

Two slits separated by d produce bright fringes where d sin θ = mλ and dark fringes halfway between. On a distant screen, spacing is Δy = λL ÷ d, millimetres for visible light at a metre. Spacing grows with λ and L and shrinks with d. White light coincides only at zero order. Covering one slit destroys the fringes, proving cancellation rather than shadow.

**What you can now do:** predict fringe positions and spacing, measure wavelength from a pattern, choose d and L for a target spacing, and explain colour separation in white light.

Forward link: Topic 3 adds intensity in detail: how bright each fringe is, what finite slit width does, and how fringe visibility is quantified.
