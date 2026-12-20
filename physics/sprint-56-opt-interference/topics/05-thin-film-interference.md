# Topic 5 — Thin-Film Interference

A soap bubble in sunlight shows swirling colours that shift as the film drains. Oil on wet pavement in an equatorial town after rain does the same. Neither soap nor oil is coloured in bulk. The colours come from two reflections, one from the front surface of a thin layer and one from the back, interfering with a path difference of order a wavelength. **Thin-film interference** is amplitude splitting in its simplest form, and it is also industrial: anti-reflection coatings on lenses and solar panels, colour-shifting security inks, and thickness gauges for coatings all run on the equations in this topic.

## Two reflections and a phase change

Light hits a film of thickness t and refractive index n_f, surrounded by media on both sides. Part reflects from the top surface. Part enters, reflects from the bottom surface, and exits. The second beam travels extra optical path, approximately 2n_f t at normal incidence, more precisely 2n_f t cos θ_f at angle θ_f inside the film. The two beams recombine and interfere.

One extra rule decides everything. Reflection from a medium of higher refractive index adds a **phase change** of π, half a wavelength. Reflection from a lower index adds none. Think of a wave on a rope reflecting from a fixed end, inverted, versus a free end, not inverted. The analogy is imperfect but the sign rule is exact for normal incidence: entering a denser optical medium flips the field; entering a rarer one does not.

So the ledger for reflected light at near-normal incidence is: path term 2n_f t, plus λ ÷ 2 if exactly one of the two reflections is from a higher index, plus nothing if both or neither are. For a soap film in air, n_f ≈ 1.33. Top reflection, air to soap, higher index: phase change. Bottom reflection, soap to air, lower index: none. Exactly one flip. Constructive interference in reflection then requires:

$$ 2 n_f t = (m + 1/2) λ, m = 0, 1, 2, ... $$

and destructive requires 2n_f t = mλ. Note the swap relative to Topic 1, caused by the single flip. The thinnest film, t → 0, is dark in reflection. A draining soap film develops black patches at the top before it bursts. That blackness is destructive interference at near-zero thickness, direct evidence for the phase change. Without the flip, zero thickness would be bright. Observation decides.

For a film between media where both reflections flip, or neither does, the conditions swap back: constructive at 2n_f t = mλ. Always write the ledger for the actual stack. Memrising one formula without checking indices is the standard error in this topic, and in coating design it costs real money.

## Colour selection and angle

At fixed t, the constructive condition picks wavelengths. A film with n_f = 1.33 and t = 300 nm gives 2n_f t = 798 nm. Constructive reflected wavelengths: λ = 798 ÷ (m + 0.5). For m = 1, λ = 532 nm, green. For m = 2, λ = 319 nm, ultraviolet. So the film reflects green strongly and other colours weakly: it looks green. Change t and the selected colour changes. A wedge of varying thickness shows bands of colour, each band a contour of constant thickness. That is why draining films swirl: thickness contours move.

Angle matters through cos θ_f. Tilt the film and effective path 2n_f t cos θ_f shrinks, so the constructive wavelength shifts shorter: colours blue-shift at oblique viewing. Oil slicks and coated lenses show this. It also means a coating designed for normal incidence performs worse at steep angles, a real constraint in wide-angle lenses and solar panels through the day.

Transmitted light shows the complementary pattern: wavelengths removed from reflection appear in transmission, by energy conservation, ignoring absorption. A film reflecting green transmits magenta-ish white. Checking both sides is a good test that interference, not pigment, is at work.

Coherence sets the thickness limit, Topic 4. White light needs 2n_f t within about 1 μm, so t under a few hundred nanometres for vivid colours. Thicker films need narrower bandwidth. A 10 μm coating under an LED can still fringe; under sunlight it looks uniform. Order m also grows with t, and many orders overlap in white light, washing colour out even before coherence strictly fails.

## Anti-reflection and high-reflection coatings

A single **anti-reflection coating** uses destructive interference to cancel reflection from glass. Choose coating index near the square root of substrate index, and thickness a quarter wavelength in the coating:

$$ t = λ ÷ (4 n_f) $$

For λ = 550 nm and magnesium fluoride, n_f = 1.38, t = 550 ÷ (4 × 1.38) ≈ 100 nm. Both reflections flip here, air to coating and coating to glass, n_glass = 1.52, so path difference 2n_f t = λ ÷ 2 gives destructive interference. Reflectance falls from about 4% per surface to under 1% near the design wavelength. Multilayer stacks extend this across the visible spectrum and angles, reaching under 0.1%. Camera lenses, eyeglasses, and solar panel glass all use versions of this. The faint purple or green tint of a coated lens is the residual reflection away from the design wavelength, evidence the cancellation is wavelength-selective.

Stacking many quarter-wave layers of alternating high and low index gives the opposite: a **dielectric mirror** with reflectance above 99.9% in its band, absorbing almost nothing, unlike metal mirrors. Laser mirrors, notch filters, and dichroic filters that split colours in projectors are built this way. Same ledger, more layers, phasor addition doing the work.

> **Misconception:** "Thin-film colours are like rainbow dispersion in a prism." No. A prism separates colours by angle through n(λ). A film selects colours by thickness through path difference, at the same angle. Rotate a prism and colours move; change film thickness and colours change in place. Different mechanisms, different equations.

## Absorption and metal films

The ledger so far assumed transparent films. Absorbing films, metals and semiconductors near their band edge, add complications: refractive index becomes complex, reflection phase is no longer exactly 0 or π, and the second beam is weakened by absorption on its round trip. Colours of anodised aluminium and heat-tinted steel come from transparent oxide films on metal, so the simple ledger still works with the metal reflection treated carefully. Thin metal films themselves, tens of nanometres of gold or aluminium, are semi-transparent and show interference colours in transmission. Solar cells use textured surfaces and anti-reflection layers together: texture traps light by multiple bounces, coating cancels the first reflection. Whenever a film absorbs, check energy accounting in both reflection and transmission before trusting a colour prediction. Absorption removes wavelengths without the complementary pattern that pure interference guarantees.

## Worked examples

**Example 1 — soap film colour.** n_f = 1.33, t = 200 nm, one phase flip. 2n_f t = 532 nm. Constructive: λ = 532 ÷ (m + 0.5). m = 0 gives 1064 nm, infrared. m = 1 gives 355 nm, ultraviolet. No visible wavelength is strongly constructive; destructive visible λ = 532 ÷ m, m = 1 gives 532 nm green removed. The film looks magenta-ish, white minus green. Check method: compute both conditions, see which lands in 400 to 700 nm.

**Example 2 — minimum thickness for bright reflection.** Oil, n_f = 1.45, on water, n = 1.33, viewed in air. Top reflection air to oil: flip. Bottom oil to water: lower index, no flip. One flip. Bright for λ = 600 nm needs 2n_f t = (m + 0.5)λ. Smallest t, m = 0: t = 0.5 × 600 ÷ (2 × 1.45) = 103 nm. Check magnitude: about a sixth of the wavelength in vacuum, typical for films. Correct.

**Example 3 — coating thickness.** Design anti-reflection coating, n_f = 1.38, for λ = 500 nm. t = 500 ÷ (4 × 1.38) = 91 nm. Check round trip: 2n_f t = 251 nm ≈ λ ÷ 2, destructive with two flips. Consistent.

## Calculation exercises

1. Soap film n_f = 1.33, t = 150 nm, one flip. Find the visible wavelength most strongly reflected, if any, and most strongly removed.
2. A film n_f = 1.40 in air reflects λ = 560 nm brightly at minimum non-zero thickness. Find t.
3. Oil n_f = 1.45 on water. Find t for destructive reflection of λ = 450 nm at smallest non-zero thickness.
4. Anti-reflection coating n_f = 1.38 designed for 550 nm. Find t, then state what happens to performance at 400 nm and 700 nm qualitatively.
5. Film n_f = 1.33, t = 400 nm, one flip. List constructive reflected wavelengths between 380 and 750 nm.
6. A coating stack has both reflections flipping. Write constructive and destructive conditions and find t for bright λ = 633 nm, n_f = 1.46, smallest t.
7. Tilt a film so θ_f = 30° inside, n_f = 1.33, t = 300 nm, one flip. Find the m = 1 constructive wavelength and compare with normal incidence.
8. Why does a draining soap film turn black at the top before bursting? Answer with the ledger at t → 0.

## Essay prompts

1. The black region of a soap film is evidence for the phase change on reflection. Explain what would be seen without the phase change and why observation rules it out.
2. Compare pigment colour, prism dispersion, and thin-film colour. Give one test that distinguishes each pair.
3. A solar panel coating is designed at 600 nm and normal incidence. Discuss two reasons its benefit falls in morning and evening light.

## Solutions

1. 2n_f t = 399 nm. Constructive λ = 399 ÷ (m + 0.5): m = 0 gives 798 nm, infrared; m = 1 gives 266 nm. No strong visible reflection. Destructive λ = 399 ÷ m: m = 1 gives 399 nm violet removed. Film looks yellowish.
2. One flip assumed, film in air: 2n_f t = 0.5λ at m = 0. t = 0.5 × 560 ÷ (2 × 1.40) = 100 nm.
3. One flip. Destructive: 2n_f t = mλ. Smallest non-zero, m = 1: t = 450 ÷ (2 × 1.45) = 155 nm.
4. t = 550 ÷ (4 × 1.38) = 100 nm. At 400 and 700 nm the round trip is no longer λ ÷ 2, cancellation is partial, reflectance rises. Residual tint appears.
5. 2n_f t = 1064 nm. λ = 1064 ÷ (m + 0.5): m = 1 gives 709 nm red; m = 2 gives 426 nm violet. Both reflect; mixed colour.
6. Both flip: constructive 2n_f t = mλ, destructive 2n_f t = (m + 0.5)λ. Smallest bright t, m = 1: t = 633 ÷ (2 × 1.46) = 217 nm.
7. Path term 2n_f t cos 30° = 798 × 0.866 = 691 nm. m = 1 constructive λ = 691 ÷ 1.5 = 461 nm, blue, versus 532 nm green at normal incidence. Blue shift confirmed.
8. At t → 0, path difference → 0 but one flip remains, total phase difference π. Destructive for all visible wavelengths. Black.

## Summary

Thin-film interference recombines reflections from the two surfaces of a layer. Reflection from higher index flips phase by π. With one flip, reflected constructive interference needs 2n_f t = (m + 1/2)λ at normal incidence, and zero thickness is dark. Thickness selects colour; tilt blue-shifts it; coherence limits usable thickness. Quarter-wave coatings cancel reflection; multilayer stacks make near-perfect mirrors.

**What you can now do:** write the phase ledger for any film stack, predict reflected and removed colours, design a single anti-reflection layer, and explain soap, oil, and lens tints.

Forward link: Topic 6 uses films of varying thickness, wedges and Newton's rings, to measure thickness, flatness, and wavelength with fringe counting.
