# Topic 2 — Circular Apertures, Airy Pattern, Fresnel and Fraunhofer

Point a telescope at a bright star and focus carefully. The star does not shrink to a point. It becomes a small bright disc ringed by faint circles. A camera lens stopped down to f/16 makes a photo softer, not sharper, past a point. Your eye in bright light has a pupil near 2 mm and resolves fine detail; at night the pupil opens to 6 mm or more, yet stars still look like points with structure you cannot quite see. All three are the same fact: a circular opening diffracts light into an **Airy pattern**, and that pattern, not the perfection of the glass, sets the smallest detail available.

## From slit to circle

A **circular aperture** is a round opening of diameter D. Lenses, mirrors, pupils, and camera irises are circular apertures. Adding Huygens wavelets over a disc instead of a slit gives a pattern with circular symmetry: a central bright disc, the **Airy disc**, surrounded by dark and bright rings. The mathematics involves a Bessel function, which you do not need to derive. The first dark ring sits at:

$$ sin θ₁ = 1.22 λ ÷ D $$

Compare the slit: sin θ₁ = λ ÷ a. The 1.22 is geometry, the price of two dimensions. For small angles, θ₁ ≈ 1.22 λ ÷ D radians. This θ₁ is the **Airy radius** in angle: radius to the first dark ring. The full Airy disc diameter is 2.44 λ ÷ D in angle.

About 84% of the light falls inside the Airy disc. The first bright ring peaks near 1.7% of central intensity. So a perfect lens images a point as a disc with faint rings. Two points closer than roughly one Airy radius merge. Topic 5 makes that precise as the Rayleigh criterion.

Numbers fix intuition. Pupil D = 2.0 mm, λ = 550 nm: θ₁ = 1.22 × 550 × 10^-9 ÷ 2.0 × 10^-3 = 3.36 × 10^-4 rad. Convert: 1 rad = 206265 arcseconds, so θ₁ ≈ 69 arcseconds, about 1.2 arcminutes. That matches the eye's roughly 1 arcminute resolution. The eye is close to its diffraction limit in good light. A telescope mirror D = 200 mm: θ₁ = 3.36 × 10^-6 rad ≈ 0.69 arcseconds. A hundred times wider aperture, a hundred times finer angle. Aperture is resolution. There is no way around it with better polish.

## Airy disc size on a sensor

A lens of focal length f focuses the pattern onto a sensor. The Airy disc radius on the sensor is r = f θ₁ = 1.22 λ f ÷ D. Photographers write f ÷ D as the **f-number**, N. So:

$$ r = 1.22 λ N,   disc diameter = 2.44 λ N $$

At λ = 550 nm and N = 8, diameter = 2.44 × 0.55 μm × 8 ≈ 10.7 μm. A phone sensor pixel may be 1.0 μm to 1.4 μm. The Airy disc covers many pixels. At N = 2.8, diameter ≈ 3.8 μm. At N = 16, diameter ≈ 21 μm, visibly soft on a high-resolution sensor. This is why stopping down trades depth of field against diffraction softness, and why small-sensor cameras hit diffraction limits at modest f-numbers. The lens did not get worse. Physics billed you for the small hole.

Check the scaling: disc size on sensor depends only on N and λ, not on f alone. A 24 mm lens and a 200 mm lens, both at f/8, make the same Airy disc size in micrometres. The 200 mm lens magnifies the scene more, so the same disc covers less of the scene. Resolution in angle still improves with D.

## Rectangular apertures and other shapes

A rectangular opening of sides a and b gives a pattern stretched inversely: narrow side, wide spread. A slit is the extreme case. An aperture shaped like a cross or a polygon gives spikes: the famous diffraction spikes on bright stars in telescope photos come from the cross-shaped supports holding the secondary mirror, and from polygonal camera irises. Shape of opening controls shape of pattern, by the same wavelet addition. Engineers exploit this: apodisation, deliberately shading aperture edges, suppresses rings at the cost of a wider core, useful when hunting faint planets next to bright stars.

An **obstruction** matters too. Many telescopes have a secondary mirror blocking the centre of the primary. That moves light from the Airy disc into the rings, reducing contrast on fine detail, even though θ₁ barely changes. Resolution and contrast are related but not identical. Topic 6 returns to this.

## Fresnel versus Fraunhofer: near and far

Topic 1 assumed the screen is far, or a lens focuses the pattern. **Fraunhofer diffraction** is that far-field limit: pattern shape stops changing with distance, only its size scales. **Fresnel diffraction** is the near-field regime: pattern changes shape with distance, with ripples near shadow edges.

The deciding quantity is the **Fresnel number**:

$$ N_F = a^2 ÷ (λ L) $$

Here a is a characteristic aperture half-width or radius, L is distance to screen. If N_F is much less than 1, Fraunhofer formulas apply. If N_F is near or above 1, use Fresnel thinking. Equivalently, far field needs L much greater than a^2 ÷ λ.

Test it. Slit half-width a = 0.050 mm, λ = 550 nm: a^2 ÷ λ = (5.0 × 10^-5)^2 ÷ 5.5 × 10^-7 ≈ 4.5 × 10^-3 m = 4.5 mm. A screen at 1 m is deep in Fraunhofer territory. A telescope mirror, radius a = 0.10 m: a^2 ÷ λ ≈ 0.010 ÷ 5.5 × 10^-7 ≈ 18000 m. The focal plane is not "far" by distance; the lens does the focusing that makes Fraunhofer analysis apply at the focal plane. That is the general trick: a lens maps angle to position, x = f θ, and the focal-plane pattern is the Fraunhofer pattern.

Fresnel patterns matter in shadow edges, in near-field microscopy, and in why a straight edge shows fringes on the lit side and a smooth fall into shadow. The first bright fringe near an edge can exceed the unobstructed intensity, a result geometric optics never predicts.

## The optimum pinhole

A pinhole camera has no lens. Two blurs compete. Geometric blur: the hole of diameter d projects a spot about d wide on the screen. Diffraction blur: spread angle about λ ÷ d, giving spot about L λ ÷ d at screen distance L. Total blur is minimised when the two are comparable, d ≈ L λ ÷ d, so:

$$ d_opt ≈ √(λ L) $$

For L = 0.25 m and λ = 550 nm: d_opt ≈ √(5.5 × 10^-7 × 0.25) = √(1.38 × 10^-7) ≈ 3.7 × 10^-4 m = 0.37 mm. Blur then is about 0.37 mm, poor next to a lens, which is why pinhole photos are soft and dim: the optimum hole is tiny and admits little light. Factors of order unity depend on exact definitions, Airy 1.22 included, but the square-root scaling is the engineering content. Double the box length, optimum hole grows only by √2.

> **Misconception:** "Diffraction only matters for microscopic slits, so a real camera or telescope is limited by glass quality." Wrong. A 200 mm telescope at 550 nm is diffraction-limited at 0.69 arcseconds, and the atmosphere usually blurs more than that, Topic 6. A camera at f/16 has a 21 μm Airy disc, larger than its pixels. Diffraction is not a laboratory curiosity. It is the ceiling every optical design negotiates with.

## Worked examples

**Example 1 — eye versus telescope.** Pupil 3.0 mm, λ = 550 nm: θ₁ = 1.22 × 550 × 10^-9 ÷ 3.0 × 10^-3 = 2.24 × 10^-4 rad ≈ 46 arcseconds. A 100 mm telescope: θ₁ = 6.7 × 10^-6 rad ≈ 1.4 arcseconds. Ratio: 100 ÷ 3.0 ≈ 33, and 46 ÷ 1.4 ≈ 33. Check passes: angle scales as 1 ÷ D.

**Example 2 — camera softness.** Sensor pixel pitch 3.0 μm. At what f-number does Airy diameter equal two pixels, 6.0 μm? 2.44 λ N = 6.0 μm, with λ = 0.55 μm: N = 6.0 ÷ (2.44 × 0.55) ≈ 4.5. So beyond about f/4.5, diffraction disc exceeds two pixels. That does not forbid f/8; depth of field may be worth it. It tells you the price in advance.

**Example 3 — Fresnel check.** Aperture radius a = 0.50 mm, λ = 550 nm, screen L = 0.20 m. N_F = a^2 ÷ (λ L) = (5.0 × 10^-4)^2 ÷ (5.5 × 10^-7 × 0.20) = 2.5 × 10^-7 ÷ 1.1 × 10^-7 ≈ 2.3. Near field: do not apply Fraunhofer minima formulas directly. Move screen to L = 5.0 m: N_F ≈ 0.091. Fraunhofer is now a good approximation.

## Calculation exercises

1. Find θ₁ in arcseconds for D = 150 mm, λ = 550 nm. Repeat for D = 50 mm.
2. Pupil D = 6.0 mm at night, λ = 550 nm. Find θ₁ in arcseconds, and comment on why real night resolution is worse.
3. Airy disc diameter on sensor at f/2, f/5.6, and f/11 for λ = 550 nm.
4. A lens has f = 100 mm, D = 25 mm. Find N, θ₁, and Airy radius on sensor.
5. Pinhole camera L = 0.40 m, λ = 550 nm. Find d_opt and estimate blur. Repeat for L = 0.10 m.
6. Aperture radius 1.0 mm, λ = 633 nm. Find a^2 ÷ λ and state whether L = 0.50 m is Fraunhofer.
7. A rectangular aperture is 0.20 mm by 2.0 mm, λ = 550 nm. Estimate first-minimum angles in both directions.
8. Hubble mirror D = 2.4 m, λ = 550 nm. Find θ₁ in arcseconds. A ground telescope D = 10 m: find θ₁, then state why ground images are usually worse.

## Essay prompts

1. Why does stopping a camera down first sharpen, then soften, the image? Name both blur mechanisms, their scaling with N, and where the optimum sits.
2. Explain Fresnel number to a builder: what changes physically as a screen moves from near to far, and why a lens lets you use far-field formulas on a bench.
3. Diffraction spikes reveal aperture shape. Argue from wavelet addition why a cross-shaped obstruction makes cross-shaped spikes, and what apodisation trades away.

## Solutions

1. D = 150 mm: θ₁ = 1.22 × 550 × 10^-9 ÷ 0.150 = 4.47 × 10^-6 rad ≈ 0.92 arcseconds. D = 50 mm: three times larger, ≈ 2.8 arcseconds.
2. θ₁ = 1.22 × 550 × 10^-9 ÷ 6.0 × 10^-3 = 1.12 × 10^-4 rad ≈ 23 arcseconds. Real night vision is worse because rod spacing, low light, and eye aberrations dominate; diffraction is not the binding limit then.
3. Diameter = 2.44 × 0.55 × N μm = 1.34 N μm. f/2: 2.7 μm. f/5.6: 7.5 μm. f/11: 14.8 μm.
4. N = 100 ÷ 25 = 4.0. θ₁ = 1.22 × 550 × 10^-9 ÷ 0.025 = 2.68 × 10^-5 rad. Radius on sensor r = 1.22 λ N = 1.22 × 0.55 × 4.0 ≈ 2.7 μm. Check: f θ₁ = 0.100 × 2.68 × 10^-5 = 2.7 μm. Agrees.
5. d_opt ≈ √(5.5 × 10^-7 × 0.40) = √(2.2 × 10^-7) ≈ 4.7 × 10^-4 m = 0.47 mm, blur of that order. L = 0.10 m: d_opt ≈ √(5.5 × 10^-8) ≈ 0.23 mm.
6. a^2 ÷ λ = (1.0 × 10^-3)^2 ÷ 6.33 × 10^-7 ≈ 1.58 m. L = 0.50 m is less than this, N_F ≈ 3.2, so Fresnel regime, not Fraunhofer.
7. Narrow direction a = 0.20 mm: θ ≈ λ ÷ a = 5.5 × 10^-7 ÷ 2.0 × 10^-4 = 2.75 × 10^-3 rad. Wide direction: θ ≈ 5.5 × 10^-7 ÷ 2.0 × 10^-3 = 2.75 × 10^-4 rad. Pattern is ten times wider across the narrow side.
8. Hubble: θ₁ = 1.22 × 550 × 10^-9 ÷ 2.4 = 2.80 × 10^-7 rad ≈ 0.058 arcseconds. D = 10 m: θ₁ ≈ 0.014 arcseconds. Ground images are usually limited by atmospheric seeing, typically 0.5 to 2 arcseconds, unless adaptive optics corrects it.

## Summary

A circular aperture of diameter D diffracts into an Airy pattern with first dark ring at sin θ₁ = 1.22 λ ÷ D, holding about 84% of light inside. On a sensor the Airy diameter is 2.44 λ N. Rectangular and obstructed apertures shape patterns inversely to their geometry. Fresnel number N_F = a^2 ÷ (λ L) separates near-field Fresnel from far-field Fraunhofer behaviour; a lens gives the Fraunhofer pattern at its focal plane. Optimum pinhole diameter scales as √(λ L).

**What you can now do:** compute Airy angles and sensor disc sizes, judge f-number softness, check near versus far field, and size a pinhole.

Forward link: Topic 3 multiplies the slits. Many equally spaced openings sharpen maxima into a grating that sorts wavelengths with precision a single slit cannot reach.
