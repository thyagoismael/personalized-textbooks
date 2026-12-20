# Topic 2 — Refraction and Snell's Law

Push a straight stick into a bucket of water at an angle. The stick looks bent at the surface. The submerged part looks raised and shifted. A coin in an empty cup, hidden by the rim, becomes visible when water is poured in, though the coin has not moved. These are not tricks of the eye. The light itself changes direction at the surface. That bending is **refraction**. This topic gives the quantitative law, the quantity that controls it, and the reason the bending happens: light travels slower in water and glass than in air.

## Refractive index and speed

The **refractive index** n of a medium is defined by:

$$ n = c / v $$

where c = 2.998 × 10⁸ m/s is the speed of light in vacuum and v is the speed in the medium. The index has no units. It is a ratio of speeds. Vacuum has n = 1 exactly, by definition. Air has n ≈ 1.0003, close enough to 1.00 for almost all work in this sprint. Water has n ≈ 1.33. Common glass has n ≈ 1.50. Diamond has n ≈ 2.42. These values are for visible light near the middle of the spectrum; n depends slightly on colour, which is dispersion, Topic 5.

From n = c/v, the speed in glass is v = c/1.50 = 2.00 × 10⁸ m/s. In water, v = c/1.33 = 2.25 × 10⁸ m/s. Light really is slower there. The frequency f does not change at a boundary, because the oscillation driving the second medium has the frequency of the incoming wave. Since v = fλ, the wavelength λ shrinks in proportion: λ = λ₀/n, where λ₀ is the vacuum wavelength. Green light with λ₀ = 600 nm has λ = 400 nm in glass of n = 1.50, and λ = 451 nm in water. Its colour, set by frequency, is unchanged. A diver sees the same colours, compressed wavelengths notwithstanding.

## Snell's law

At a flat boundary, the incident ray, refracted ray, and normal lie in one plane. The angles from the normal obey **Snell's law**:

$$ n₁ sin θ₁ = n₂ sin θ₂ $$

Here n₁ and θ₁ belong to the incident side, n₂ and θ₂ to the refracted side. This one equation, plus the reflection law, is the engine of geometric optics. Memorise its form exactly, including which n multiplies which sine.

Read the direction of bending from the equation. Entering a higher index, n₂ > n₁, sin θ₂ must be smaller than sin θ₁, so θ₂ < θ₁: the ray bends **toward** the normal. Entering a lower index, n₂ < n₁, the ray bends **away** from the normal. At normal incidence, θ₁ = 0, so θ₂ = 0: no bending, only a speed change and a partial reflection. The bigger the index contrast and the bigger the incidence angle, the bigger the bend.

Snell's law is reversible. Reverse a refracted ray and it retraces the original path. This **principle of reversibility** is a powerful check on ray diagrams and a design tool: a system that images A onto B also images B onto A.

## Why it bends: wavefront picture

Picture wavefronts as rows of marching soldiers, or as the crests of water waves entering shallow water at an angle. The part of the wavefront that enters the slower medium first slows first. The wavefront pivots. The ray, perpendicular to the wavefront, pivots with it, toward the normal when entering the slower medium. This picture gives the correct direction and, with geometry, Snell's law itself: the spacing of wavefronts along the boundary must match on both sides, which forces n₁ sin θ₁ = n₂ sin θ₂. The deep reason, from Maxwell's equations in PHYS-050, is phase matching along the boundary. For this sprint, the wavefront picture plus the equation is enough. Fermat's principle in Topic 6 gives a third view of the same law.

## Partial reflection at a boundary

Refraction never takes all the light. At any boundary between different indices, part reflects and part transmits, unless total internal reflection occurs, Topic 3. At normal incidence the reflected intensity fraction is R = ((n₁ − n₂)/(n₁ + n₂))². Air to glass: R = (0.50/2.50)² = 0.040. Four percent reflects from each glass surface; 96% enters. That is why you see a faint reflection in a window while also seeing through it. At steep grazing angles the reflected fraction grows toward 100%, which is why a lake mirrors the sky when viewed at a shallow angle but shows the bottom when viewed steeply down. Full angle-dependent formulas are the Fresnel equations, beyond this sprint. The normal-incidence value and the grazing trend are enough for estimates.

## Refraction through a parallel slab

A ray through a glass plate with parallel faces, such as a window pane, bends toward the normal on entry and away by the same amount on exit. It emerges parallel to its original direction, shifted sideways. The lateral shift d for plate thickness t, incidence θ₁, refraction angle θ₂ inside, is:

$$ d = t sin(θ₁ − θ₂) / cos θ₂ $$

For t = 10 mm, θ₁ = 45°, glass n = 1.50: θ₂ = 28.1°, and d = 10 mm × sin(16.9°)/cos(28.1°) = 3.3 mm. A window shifts the view by millimetres and does not distort it. A thick aquarium wall shifts more. If the faces are not parallel, the plate is a prism and the ray deviates net, Topic 5. Optical instruments exploit the slab shift in beam displacers and must correct for it in thick windows.

> **Misconception:** "The stick looks bent because water magnifies, like a lens." Wrong. A flat surface has no magnifying power in the lens sense. The bend is Snell bending at one flat boundary: rays from the submerged part bend away from the normal on leaving the water, so the eye back-extrapolates them to a raised, shifted apparent position. Curved surfaces do form lens images, Topic 7, by applying Snell's law at a curved boundary. Flat and curved must not be confused.

## Worked examples

**Example 1 — air into glass.** θ₁ = 45° in air, n₁ = 1.00, glass n₂ = 1.50. sin θ₂ = (1.00/1.50) sin 45° = 0.667 × 0.707 = 0.471. θ₂ = 28.1°. Bent toward the normal by 16.9°. Check limits: θ₁ = 0 gives θ₂ = 0. θ₁ = 90°, grazing, gives sin θ₂ = 1/1.50, θ₂ = 41.8°, the largest possible angle inside glass for light entering from air. That number returns as the critical angle in Topic 3.

**Example 2 — water into air.** A ray underwater at θ₁ = 30° from the normal, n₁ = 1.33, exits to air n₂ = 1.00. sin θ₂ = 1.33 sin 30° = 1.33 × 0.500 = 0.665. θ₂ = 41.7°. Bent away from the normal. Check reversibility: air to water at 41.7° should give 30°. sin θ = sin 41.7°/1.33 = 0.665/1.33 = 0.500, θ = 30°. Correct.

**Example 3 — speed and wavelength.** Yellow light, λ₀ = 589 nm, enters glass n = 1.52. Speed: c/1.52 = 1.97 × 10⁸ m/s. Wavelength: 589/1.52 = 388 nm. Frequency: f = c/λ₀ = 5.09 × 10¹⁴ Hz, unchanged in the glass. Check: fλ = 5.09 × 10¹⁴ × 388 × 10⁻⁹ = 1.97 × 10⁸ m/s. Consistent. Units work: Hz × m = m/s.

## Calculation exercises

1. Light in air hits water, n = 1.33, at θ₁ = 45°. Find θ₂.
2. Light in air hits glass, n = 1.50, at θ₁ = 60°. Find θ₂ and the deviation, θ₁ − θ₂.
3. A ray in glass, n = 1.50, hits a glass-water boundary at 40° from the normal. Water n = 1.33. Find the angle in water.
4. Find the speed of light in diamond, n = 2.42, and in water, n = 1.33. Give both in m/s.
5. Red light λ₀ = 700 nm enters water n = 1.33. Find its wavelength and frequency in the water.
6. A glass slab 6.0 mm thick, n = 1.50, is hit at θ₁ = 45°. Find the lateral shift of the emerging ray.
7. At normal incidence, find the reflected intensity fraction for air-water and for water-glass (1.33 to 1.50).
8. A ray enters a medium from air at θ₁ = 50° and refracts to θ₂ = 32°. Find the refractive index of the medium.

## Essay prompts

1. Explain the bent stick and the coin-in-cup to a shopkeeper using only Snell's law and straight-line back-extrapolation by the eye. Say exactly which rays bend which way.
2. What would break if frequency changed at a boundary instead of wavelength? Consider colour perception underwater and energy conservation.
3. A window both reflects and transmits. Explain the 4% figure, why grazing view reflects more, and why anti-reflection coatings exist on camera lenses but not usually on house windows.

## Solutions

1. sin θ₂ = sin 45°/1.33 = 0.707/1.33 = 0.532. θ₂ = 32.1°, toward the normal.
2. sin θ₂ = sin 60°/1.50 = 0.866/1.50 = 0.577. θ₂ = 35.3°. Deviation = 60° − 35.3° = 24.7°.
3. sin θ₂ = (1.50/1.33) sin 40° = 1.128 × 0.643 = 0.725. θ₂ = 46.5° in water, away from the normal, since water has the lower index.
4. Diamond: v = 2.998 × 10⁸/2.42 = 1.24 × 10⁸ m/s. Water: v = 2.998 × 10⁸/1.33 = 2.25 × 10⁸ m/s.
5. λ = 700/1.33 = 526 nm. f = c/λ₀ = 2.998 × 10⁸/(700 × 10⁻⁹) = 4.28 × 10¹⁴ Hz, the same in water. Check: fλ = 4.28 × 10¹⁴ × 526 × 10⁻⁹ = 2.25 × 10⁸ m/s = c/1.33. Correct.
6. θ₂ = 28.1° from Example 1 geometry. d = 6.0 mm × sin(45° − 28.1°)/cos 28.1° = 6.0 × 0.291/0.882 = 2.0 mm.
7. Air-water: R = ((1.00 − 1.33)/(1.00 + 1.33))² = (0.33/2.33)² = 0.020, or 2.0%. Water-glass: R = (0.17/2.83)² = 0.0036, or 0.36%. Small index contrast means weak reflection. That is why a glass rod nearly vanishes in a liquid of matching index.
8. n₂ = n₁ sin θ₁/sin θ₂ = sin 50°/sin 32° = 0.766/0.530 = 1.45. A plausible glass or plastic. Check: n₂ > 1 and θ₂ < θ₁, consistent.

## Summary

Refractive index n = c/v measures how much a medium slows light. Frequency is fixed at a boundary; wavelength scales as λ₀/n. Snell's law, n₁ sin θ₁ = n₂ sin θ₂, angles from the normal, gives the refracted direction: toward the normal entering higher n, away entering lower n, no bend at normal incidence. Paths are reversible. Part of the light always reflects; at normal incidence R = ((n₁ − n₂)/(n₁ + n₂))², 4% for air-glass. A parallel slab shifts a ray sideways without changing its direction.

**What you can now do:** compute refraction angles in both directions, speeds and wavelengths in media, slab shifts, normal-incidence reflectance, and an unknown index from measured angles.

Forward link: Topic 3 examines the case Snell's law cannot satisfy, sin θ₂ > 1, which produces total internal reflection and makes optical fibres possible.
