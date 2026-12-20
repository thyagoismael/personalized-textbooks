# Topic 5 — Prisms and Dispersion

Hold a triangular glass prism in sunlight. A band of colours appears on the wall: red at one end, violet at the other. Newton used this experiment to show that white light is a mixture of colours, not pure light stained by the glass. The same physics, run carefully, measures refractive index to high precision, steers laser beams, separates wavelengths in instruments, and paints rainbows. A **prism** here means a transparent block with two flat refracting faces at an angle. The angle between those faces is the **apex angle**, A. The third face, opposite the apex, is the base.

## Deviation through a prism

A ray enters the first face and bends toward the normal, since glass has higher index than air. It crosses the prism and exits the second face, bending away from that face's normal. Because the two faces are not parallel, the bends do not cancel. The ray is deviated toward the base of the prism. The total **angle of deviation**, δ, is the angle between the original direction and the final direction.

Let θ₁ be incidence at the first face, θ₂ refraction inside at the first face, θ₃ incidence inside at the second face, and θ₄ exit angle at the second face. Snell's law at each face, with prism index n in air:

$$ sin θ₁ = n sin θ₂,        n sin θ₃ = sin θ₄ $$

Geometry inside the prism gives θ₂ + θ₃ = A. The deviation is δ = (θ₁ − θ₂) + (θ₄ − θ₃) = θ₁ + θ₄ − A. These three relations solve any prism ray trace. They also show the failure mode: if θ₃ exceeds the critical angle, 41.8° for glass-air, the ray totally internally reflects at the second face and does not exit there. Prism design must keep θ₃ below θc for transmitting prisms, or deliberately above it for reflecting prisms, Topic 3.

## Minimum deviation

As incidence angle θ₁ varies, deviation δ first falls, reaches a minimum, then rises. At **minimum deviation**, δmin, the ray passes symmetrically through the prism: θ₁ = θ₄ and θ₂ = θ₃ = A/2. Symmetry is the signature. The minimum-deviation relation is:

$$ n = sin((A + δmin)/2) / sin(A/2) $$

This is a precision measurement method. Measure A and δmin with a spectrometer, compute n. It is how glass catalogues get indices quoted to five decimal places. For A = 60° and n = 1.50: sin((60° + δmin)/2) = 1.50 sin 30° = 0.750, (60° + δmin)/2 = 48.6°, δmin = 37.2°. A 60° glass prism deviates light by at least about 37°. That is a large bend from two refractions, which is why prisms fold optical paths so effectively.

Near minimum deviation, δ changes slowly with θ₁. A prism set there is forgiving of alignment. Spectrometers and many instrument prisms work near this condition for that reason.

## Thin prisms

For a prism with small apex angle A, and rays near normal incidence, deviation is approximately:

$$ δ ≈ (n − 1) A $$

with angles in the same units, degrees with degrees or radians with radians. A thin glass prism, A = 10°, n = 1.50, deviates by about 5.0°. Eye-care prism correction, beam steering wedges, and optical alignment shims live in this regime. The approximation fails for large A. Do not apply it to a 60° prism: it would predict 30°, against the true minimum of 37.2°, an error too large to ignore. State the small-angle assumption whenever the formula is used.

Two thin prisms base-to-base or apex-to-apex can cancel or double deviation. A pair of rotating wedge prisms, a Risley prism pair, steers a beam in a circle or spiral by rotating the wedges relative to each other. Laser scanners and some lidar systems use this.

## Dispersion: index depends on colour

**Dispersion** is the dependence of refractive index on wavelength, n(λ). For normal transparent materials in the visible range, n is larger for shorter wavelengths: violet refracts more than red. In crown glass, n is about 1.514 for red light and 1.532 for violet light, a difference of 0.018. Small, but a prism magnifies it into visible separation. At minimum deviation with A = 60°: red, δmin = 38.4°; violet, δmin = 40.0°. Separation about 1.6°. On a screen 2.0 m away, that is about 5.6 cm between red and violet extremes, easily seen. Check: 2.0 m × tan 1.6° = 0.056 m. Correct scale.

Dispersion is not a defect of glass alone. It is a property of how matter responds to oscillating fields at different frequencies. It causes **chromatic aberration** in simple lenses: colours focus at different points, fringing images. Lens designers combine glasses of different dispersion to cancel it, achromatic doublets. The same effect in a prism is a feature: a **spectrometer** or **spectroscope** spreads light by wavelength to identify materials by their spectral lines. Astronomy, chemistry, and industrial quality control all depend on this separation.

A rainbow is dispersion plus reflection in water droplets. Sunlight refracts into a droplet, reflects once inside, refracts out. Red deviates least, appearing on the outer edge of the primary bow at about 42° from the antisolar point; violet deviates most, inner edge near 40°. The bow is not an object at a distance. It is a cone of directions around the line from Sun through observer. Each observer sees their own rainbow, which is why it cannot be approached.

> **Misconception:** "The prism creates the colours, adding them to white light." Newton disproved this by recombining the spectrum with a second prism into white light, and by isolating one colour and showing a second prism only deviates it further without splitting it again. The colours are present in the incoming light. The prism separates them because n depends on wavelength. Creation and separation are different claims, and experiment decides between them.

## Worked examples

**Example 1 — ray trace.** A 60° prism, n = 1.50, incidence θ₁ = 50°. First face: sin θ₂ = sin 50°/1.50 = 0.766/1.50 = 0.511, θ₂ = 30.7°. Inside: θ₃ = A − θ₂ = 29.3°, below θc = 41.8°, so the ray exits. Second face: sin θ₄ = 1.50 sin 29.3° = 1.50 × 0.489 = 0.734, θ₄ = 47.2°. Deviation δ = θ₁ + θ₄ − A = 50° + 47.2° − 60° = 37.2°. Near minimum, as expected since incidence is near the symmetric value of 48.6°. Check reversibility: entering at 47.2° on the other face should exit at 50° with the same deviation.

**Example 2 — measuring index.** A prism with A = 60° shows δmin = 38.0° for a certain colour. n = sin((60° + 38°)/2)/sin 30° = sin 49°/0.500 = 0.755/0.500 = 1.51. A crown-glass-like index. Sensitivity check: an error of 0.1° in δmin changes n by about 0.001. Angle measurement precision is the whole game.

**Example 3 — thin wedge steering.** A wedge prism, A = 4.0°, n = 1.52, steers a laser. δ ≈ (1.52 − 1) × 4.0° = 2.08°. At a target 10 m away, displacement is 10 m × tan 2.08° = 0.36 m. Small wedge, large lever arm. Units and scale check out: degrees in, degrees out, metres at the target.

## Calculation exercises

1. A 60° prism, n = 1.50. Find δmin. At minimum deviation, find θ₁ and θ₂.
2. A prism A = 60° has δmin = 40.0° for violet light. Find n for violet.
3. A thin prism A = 8.0°, n = 1.50. Estimate deviation. A second identical prism is placed to add deviation. Estimate total.
4. A 60° prism, n = 1.50, incidence θ₁ = 40°. Trace the ray: find θ₂, θ₃, θ₄, and δ. Confirm θ₃ is below critical.
5. Crown glass n = 1.514 red, 1.532 violet, A = 60°. Find δmin for each colour and the angular separation.
6. The spectrum from Exercise 5 falls on a screen 1.5 m from the prism. Estimate red-violet separation on the screen.
7. A wedge must deviate a beam by 1.0°. Glass n = 1.50. Find the required apex angle, thin-prism approximation.
8. A 60° prism, n = 1.50, is hit at θ₁ = 20°. Find θ₂ and θ₃. Does the ray exit the second face? Explain.

## Essay prompts

1. Describe Newton's two-prism experiments and state exactly which claim each one refutes. Why was recombination necessary, not just separation?
2. Dispersion is a defect in a camera lens and a feature in a spectrometer. Explain both, and how an achromatic doublet uses two dispersions against each other.
3. Explain a rainbow's colours, order, and 42° radius to a shopkeeper. Include why two people side by side see slightly different rainbows and why nobody reaches the end of one.

## Solutions

1. sin((60° + δmin)/2) = 1.50 sin 30° = 0.750. (60° + δmin)/2 = 48.6°, δmin = 37.2°. At minimum, θ₁ = 48.6°, θ₂ = A/2 = 30°.
2. n = sin((60° + 40°)/2)/sin 30° = sin 50°/0.500 = 0.766/0.500 = 1.53.
3. δ ≈ 0.50 × 8.0° = 4.0°. Two in series, adding: about 8.0°. Opposed, they would cancel.
4. sin θ₂ = sin 40°/1.50 = 0.643/1.50 = 0.429, θ₂ = 25.4°. θ₃ = 60° − 25.4° = 34.6°, below 41.8°, exits. sin θ₄ = 1.50 sin 34.6° = 1.50 × 0.568 = 0.852, θ₄ = 58.5°. δ = 40° + 58.5° − 60° = 38.5°, above the 37.2° minimum, as it must be off-symmetry.
5. Red: sin((60° + δ)/2) = 1.514 × 0.500 = 0.757, (60° + δ)/2 = 49.2°, δ = 38.4°. Violet: 1.532 × 0.500 = 0.766, half-angle 50.0°, δ = 40.0°. Separation 1.6°, violet deviated more.
6. Separation ≈ 1.5 m × tan 1.6° = 1.5 × 0.0279 = 0.042 m, about 4.2 cm.
7. δ ≈ (n − 1)A gives A ≈ 1.0°/0.50 = 2.0°.
8. sin θ₂ = sin 20°/1.50 = 0.342/1.50 = 0.228, θ₂ = 13.2°. θ₃ = 60° − 13.2° = 46.8°, above θc = 41.8°. The ray totally internally reflects at the second face and does not exit there. Steep prisms at shallow incidence trap light, a design limit or a feature depending on intent.

## Summary

A prism deviates light toward its base by δ = θ₁ + θ₄ − A, with Snell's law at both faces and θ₂ + θ₃ = A. Minimum deviation is symmetric, θ₂ = θ₃ = A/2, and gives n = sin((A + δmin)/2)/sin(A/2), a precision index measurement. Thin prisms deviate by δ ≈ (n − 1)A. Dispersion, n larger for violet than red, separates colours: about 1.6° across the visible spectrum for a 60° crown prism. It causes chromatic aberration in lenses, enables spectrometers, and makes rainbows.

**What you can now do:** trace a ray through a prism, check for internal trapping, measure n from minimum deviation, estimate thin-wedge steering, and compute colour separation.

Forward link: Topic 6 steps back and asks why reflection and Snell's law hold at all, using Fermat's principle of least time. It unifies Topics 1 to 5 under one variational rule.
