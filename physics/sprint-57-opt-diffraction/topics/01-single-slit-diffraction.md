# Topic 1 — Single-Slit Diffraction

Shine a red laser pointer through a slit 0.10 mm wide onto a wall 2.0 m away in a dark room near the equator. Geometric optics predicts a bright stripe about 0.10 mm wide, perhaps widened slightly by the beam. You see instead a broad central band about 26 mm wide, flanked by weaker bands separated by dark lines. Narrow the slit and the pattern gets wider, not narrower. That inversion is the signature of **diffraction**: waves spread after passing an opening, and different parts of the opening interfere with each other. This sprint is about that spreading, and about the hard limits it sets on every telescope, microscope, camera, and spectrometer you will ever build or buy.

## Waves, openings, and Huygens' idea

Recall from interference: light of wavelength λ, about 400 nm to 700 nm for visible light, adds as amplitudes, not as intensities. Two waves arriving in phase reinforce. Two waves arriving half a wavelength out of phase cancel.

**Huygens' principle** says every point on a wavefront acts as a source of secondary wavelets, and the new wavefront is their envelope. For diffraction we use the stronger form, Huygens-Fresnel: the field at a screen point is the sum, with correct phases, of contributions from every point of the opening. A slit is not one source. It is a continuous row of sources.

A **slit** here is a long rectangular opening of width a, illuminated by a plane wave at normal incidence, meaning parallel rays perpendicular to the slit plane. The screen is far away, or a lens focuses parallel rays onto it. This far-field regime is **Fraunhofer diffraction**. Topic 2 states when "far" is far enough. In Fraunhofer diffraction, rays reaching one screen point at angle θ from the forward direction are effectively parallel, so path differences are simple geometry.

## Deriving the dark fringes

Divide the slit mentally into two halves. Consider rays leaving at angle θ. A ray from the top edge travels farther than a ray from the centre by (a ÷ 2) sin θ. A ray from a point in the top half and the corresponding point in the bottom half, separated by a ÷ 2, always differ in path by that same amount.

If (a ÷ 2) sin θ = λ ÷ 2, each pair cancels exactly: crest meets trough. The whole slit cancels in pairs. The screen is dark there. That condition is a sin θ = λ.

Divide instead into four quarters, six parts, and so on. The same pairing argument gives darkness whenever the total path difference across the full slit, a sin θ, is a whole number of wavelengths. The **single-slit minima** are:

$$ a sin θ = m λ,   m = ±1, ±2, ±3, ... $$

m is the **order** of the minimum. m = 0 is excluded: at θ = 0 all contributions arrive in phase and the intensity is maximum. That is the **central maximum**.

Check the scaling. Larger λ gives larger θ: red spreads more than blue. Larger a gives smaller θ: a wide opening behaves almost like geometric optics. If a is 1.0 mm and λ is 550 nm, the first minimum is at sin θ = 0.00055, θ ≈ 0.032°. At 2.0 m that is 1.1 mm from centre. You barely notice. If a = 0.010 mm, sin θ = 0.055, θ ≈ 3.2°, and the central band is about 22 cm wide at 2.0 m. Diffraction matters when a is not vastly larger than λ, or when you look carefully enough, as every precision instrument must.

## Width of the central maximum

On a screen at distance L, a point at angle θ sits at position y = L tan θ from the centre. For small angles, tan θ ≈ sin θ ≈ θ in radians. The first minima sit at y ≈ ± L λ ÷ a. The full width of the central maximum, minimum to minimum, is:

$$ W = 2 L λ ÷ a $$

This one formula does a lot of work. It says the spread angle is of order λ ÷ a, the **diffraction angle**. Any beam confined to width a spreads by roughly λ ÷ a radians, whether the confinement is a slit, a laser aperture, or a telescope mirror. Topic 5 turns this into resolution.

Side maxima lie between the minima, roughly halfway, near a sin θ ≈ (m + 1 ÷ 2) λ for m = 1, 2, ... Their intensity falls fast. The first side maximum carries only about 4.7% of the central peak intensity, the second about 1.6%. Most of the power stays in the central maximum. That is why a diffraction pattern looks like one bright band with faint companions, not a row of equal stripes as in two-slit interference.

## Intensity formula

Adding the wavelets properly, as a sum over the slit, gives the **single-slit intensity**:

$$ I(θ) = I₀ (sin β ÷ β)^2,   β = (π a sin θ) ÷ λ $$

I₀ is the central intensity. β is half the phase difference between rays from the two edges. The function (sin β ÷ β)^2 is read "sinc squared". Zeros occur at β = ±π, ±2π, ..., which is exactly a sin θ = m λ. Check the centre: as β → 0, sin β ÷ β → 1, so I → I₀. Correct. The formula also tells you how to compute intensity anywhere, not only at minima and maxima. At the point where a sin θ = λ ÷ 2, β = π ÷ 2, sin β = 1, and I = I₀ ÷ (π ÷ 2)^2 ≈ 0.41 I₀. Halfway in angle to the first dark line, intensity has already fallen to 41%.

Where does the integral hide? The sum over the slit is, in the limit, an integral over position x across the slit of a phase factor. Writing it explicitly, the amplitude is proportional to ∫_(-a÷2)^(a÷2) cos(2π x sin θ ÷ λ) dx, which evaluates to a × sin β ÷ β. You do not need to redo this integral each time. You do need to know the result is a sum of many interfering contributions, not a rule pasted on.

## White light and colour

Illuminate the slit with white light. Each wavelength makes its own pattern, scaled by λ. The centre, θ = 0, is white: all colours overlap at maximum. Moving outward, blue reaches its first minimum first, then green, then red. The edges of the central band are tinted, reddish on the outside. Side bands become rainbow smears and quickly wash out, because maxima of one colour fill minima of another. A grating, Topic 3, separates colours cleanly. A single slit mostly shows you that separation is coming.

## Sound, water, and scale

Diffraction is not special to light. Sound of 340 Hz has λ ≈ 1.0 m. A doorway 0.90 m wide is about one wavelength, so sound spreads strongly into the next room: you hear a voice around a corner. Light through the same doorway spreads by λ ÷ a ≈ 6 × 10^-7 rad, invisible. You do not see around corners. The physics is identical. Only λ ÷ a differs. This scale argument is the fastest sanity check in optics: compute λ ÷ a before believing any claim about sharp shadows or perfect beams.

> **Misconception:** "A narrower slit gives a narrower, sharper line, so keep narrowing it for precision." Wrong past a point. Geometric narrowing wins while a is large. Once λ ÷ a spreading exceeds the geometric width, narrowing the slit widens the pattern. Every slit, pinhole, and aperture has an optimum. Topic 2 finds it for a pinhole camera. The same trade-off limits laser cutting focus, lithography, and your own pupil.

## Worked examples

**Example 1 — first minimum position.** Green light, λ = 532 nm, slit a = 0.10 mm, screen L = 2.0 m. sin θ₁ = λ ÷ a = 532 × 10^-9 ÷ 1.0 × 10^-4 = 5.32 × 10^-3. θ₁ ≈ 0.305°. y₁ ≈ L θ₁ in radians = 2.0 × 5.32 × 10^-3 = 1.06 × 10^-2 m = 10.6 mm. Central width W ≈ 21 mm. Check: W = 2 L λ ÷ a gives the same 21 mm. Units: metres times dimensionless. Good.

**Example 2 — find the slit width.** Red light, λ = 650 nm. The central maximum on a screen 1.50 m away is 39 mm wide. From W = 2 L λ ÷ a, a = 2 L λ ÷ W = 2 × 1.50 × 650 × 10^-9 ÷ 0.039 = 5.0 × 10^-5 m = 0.050 mm. Check by angle: λ ÷ a = 0.013 rad, times L = 19.5 mm each side, total 39 mm. This is how you measure a hair or a slit with a ruler: measure the pattern, invert the formula. The practical project uses exactly this.

**Example 3 — missing order preview.** A slit of a = 0.020 mm is lit by λ = 550 nm. How many minima fit within θ ≤ 10°? m_max = a sin 10° ÷ λ = 2.0 × 10^-5 × 0.174 ÷ 5.50 × 10^-7 ≈ 6.3. So minima m = 1 to 6 on each side. The seventh would need sin θ = 7λ ÷ a = 0.193, θ = 11.1°, outside the range. Counting orders with the sine, not the angle, avoids error at large θ.

## Calculation exercises

1. λ = 450 nm, a = 0.080 mm, L = 1.80 m. Find θ₁ in degrees and the central maximum width.
2. A slit gives a central maximum 30 mm wide at L = 2.50 m for λ = 630 nm. Find a.
3. For a = 0.15 mm and λ = 550 nm, find the angle of the third minimum and its screen position at L = 1.00 m.
4. At what angle does intensity fall to 0.41 I₀ for a = 0.10 mm, λ = 600 nm? Use the β result from the text.
5. Two colours, 450 nm and 650 nm, pass a = 0.050 mm. Find the separation of their first minima on a screen at 2.0 m.
6. A doorway is 0.90 m wide. Compare diffraction angle for sound λ = 1.0 m and light λ = 550 nm. State both in degrees.
7. A laser beam is confined to a = 1.0 mm at λ = 650 nm. Estimate its spread angle and spot radius growth over 100 m.
8. The first minimum for unknown λ with a = 0.12 mm sits at y = 8.0 mm, L = 1.60 m. Find λ and name the colour region.

## Essay prompts

1. Explain, using the pairing argument, why a sin θ = λ is dark but a sin θ = λ ÷ 2 is not. Where does the surviving light come from geometrically?
2. A student says diffraction is light "bending around edges" because edges attract it. Correct this using Huygens-Fresnel addition, and give one prediction the attraction story gets wrong.
3. Why do you hear around a corner but not see around one, given identical wave physics? Make the answer quantitative with λ ÷ a for both, and state what doorway width would make light behave like sound.

## Solutions

1. sin θ₁ = 450 × 10^-9 ÷ 8.0 × 10^-5 = 5.63 × 10^-3, θ₁ ≈ 0.322°. W = 2 L λ ÷ a = 2 × 1.80 × 450 × 10^-9 ÷ 8.0 × 10^-5 = 2.03 × 10^-2 m ≈ 20 mm.
2. a = 2 × 2.50 × 630 × 10^-9 ÷ 0.030 = 1.05 × 10^-4 m = 0.105 mm.
3. sin θ₃ = 3 × 550 × 10^-9 ÷ 1.5 × 10^-4 = 0.0110, θ₃ ≈ 0.630°. y ≈ 1.00 × 0.0110 = 11 mm.
4. a sin θ = λ ÷ 2, so sin θ = 600 × 10^-9 ÷ (2 × 1.0 × 10^-4) = 3.0 × 10^-3, θ ≈ 0.172°.
5. y_blue = L λ ÷ a = 2.0 × 450 × 10^-9 ÷ 5.0 × 10^-5 = 18 mm. y_red = 26 mm. Separation 8.0 mm.
6. Sound: λ ÷ a ≈ 1.1 rad, order 64°, strong spreading; the small-angle formula is only an estimate here. Light: 550 × 10^-9 ÷ 0.90 ≈ 6.1 × 10^-7 rad ≈ 3.5 × 10^-5 degrees. Negligible.
7. θ ≈ λ ÷ a = 650 × 10^-9 ÷ 1.0 × 10^-3 = 6.5 × 10^-4 rad. Over 100 m, radius growth ≈ 100 × 6.5 × 10^-4 = 0.065 m = 6.5 cm.
8. θ ≈ y ÷ L = 8.0 × 10^-3 ÷ 1.60 = 5.0 × 10^-3 rad. λ = a θ = 1.2 × 10^-4 × 5.0 × 10^-3 = 6.0 × 10^-7 m = 600 nm, orange.

## Summary

Diffraction is interference among contributions from across an opening. For a slit of width a in Fraunhofer conditions, minima satisfy a sin θ = m λ for nonzero integer m, the central maximum has angular half-width about λ ÷ a and screen width 2 L λ ÷ a, and intensity follows I₀ (sin β ÷ β)^2 with β = π a sin θ ÷ λ. Red spreads more than blue. Narrower openings spread light more. The ratio λ ÷ a decides whether wave effects matter at all.

**What you can now do:** predict and invert single-slit patterns, measure slit or hair width from a ruler measurement, estimate beam spread, and judge by λ ÷ a whether diffraction matters in a given setup.

Forward link: Topic 2 generalises the aperture: circles, rectangles, near field versus far field, and the optimum pinhole. The circular case gives the Airy pattern that limits every lens.
