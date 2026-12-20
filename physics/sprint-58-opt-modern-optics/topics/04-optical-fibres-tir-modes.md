# Topic 4 — Optical Fibres: Total Internal Reflection and Modes

Bend a stream of water from a tap, shine a light into it, and the light follows the curve, trapped inside the water. An optical fibre is that idea made solid and precise: a hair-thin glass core surrounded by glass of slightly lower refractive index. Light entering at a shallow enough angle reflects from the boundary again and again, never escaping, for tens of kilometres. The internet between cities, and increasingly into homes in an equatorial town, travels this way.

## Structure and total internal reflection

A fibre has a **core**, index n₁, where the light travels, and a **cladding**, index n₂ < n₁, surrounding it. A plastic coating protects the glass. Typical telecom fibre: core diameter 9 µm, cladding diameter 125 µm, coating 250 µm. The glass itself is thinner than a human hair, yet a coated, cabled fibre survives being pulled through ducts.

At the core-cladding boundary, Snell's law n₁ sin θ₁ = n₂ sin θ₂ governs refraction, with angles from the normal. When θ₁ reaches the **critical angle**:

$$ sin θ_c = n₂ / n₁ $$

the refracted ray would travel along the boundary. Beyond θ_c there is no refracted ray at all: **total internal reflection** returns all the light into the core. For n₁ = 1.48 and n₂ = 1.46, sin θ_c = 0.986, so θ_c = 80.6° from the normal. Rays striking the boundary more grazing than 9.4° from the fibre axis are guided. Rays steeper than that leak into the cladding and are lost. Guiding is therefore an angular filter: only a cone of directions survives.

Outside the fibre, light must enter within the **acceptance cone**. The **numerical aperture** NA quantifies it:

$$ NA = sqrt(n₁² − n₂²) = n₀ sin θ_max $$

where n₀ is the index outside, usually air with n₀ ≈ 1, and θ_max is the largest entrance angle from the axis that still guides. For n₁ = 1.48, n₂ = 1.46: NA = sqrt(2.1904 − 2.1316) = sqrt(0.0588) = 0.242, so θ_max = 14.0° in air. A larger NA accepts light from a wider cone and couples more easily from an LED, but admits more ray paths, which spreads pulses, as shown below. Check the formula's limits: if n₂ approaches n₁, NA approaches zero and almost no light is accepted. If the index step is large, as in plastic fibre, NA can reach 0.5 and acceptance is generous.

An evanescent field extends a fraction of a wavelength into the cladding at each reflection. That is why cladding must be thick enough and why bending the fibre tightly lets light leak: the boundary geometry changes until some rays fall below the critical angle. Minimum bend radius for standard telecom fibre is of order 30 mm for long-term installation; bend-insensitive fibres tolerate 7.5 mm or less at some cost in other parameters.

## Modes: the wave picture

Rays are an approximation. The guided solutions of the wave equation in a fibre are **modes**, discrete field patterns that propagate without changing shape. The number of modes is set by the **V-number**:

$$ V = 2 π a × NA / λ $$

where a is core radius. If V < 2.405, only one mode propagates: **single-mode fibre**. Telecom fibre with a = 4.1 µm, NA = 0.14, at λ = 1.55 µm gives V = 2π × 4.1 × 0.14/1.55 = 2.33, just single-mode. The mode field extends somewhat into the cladding; its diameter, about 10.4 µm, is what connectors must align. Single-mode fibre carries signals for 80 km or more between amplifiers because there is no modal spreading.

If V is large, many modes propagate: **multimode fibre**, typically 50 µm or 62.5 µm core. With a = 25 µm, NA = 0.20, λ = 0.85 µm, V = 37, and the mode count is roughly V²/4 ≈ 340 for step-index, about half that for graded-index. Different modes travel at different axial speeds because their ray paths zigzag at different angles. A short input pulse arrives spread out. This **modal dispersion** limits multimode links to hundreds of metres at gigabit rates, fine inside a building or data centre, useless between cities.

**Graded-index fibre** eases modal dispersion: the core index falls gradually from centre to edge, so off-axis rays travel longer paths but through lower index, hence faster. The two effects nearly cancel, and pulse spreading drops by about a factor of fifty compared with step-index multimode. Plastic optical fibre, 1 mm core, NA about 0.5, is cheap, easy to terminate, and used for short links in cars, homes, and the practical project of this sprint. Its attenuation is far higher than glass, Topic 5, which confines it to tens of metres.

## Coupling light in and out

Getting light into a 9 µm core demands alignment to about a micrometre. Connectors use precision ceramic ferrules; splices fuse fibre ends with an electric arc. Coupling from an LED into single-mode fibre is hopeless, efficiency below one percent, because the LED emits over wide angles and area while the fibre accepts one mode. Laser diodes, with small emitting area and directed output, couple well. This single fact, étendue conservation, explains why long-haul transmitters are lasers and short plastic-fibre links can use LEDs. At the receiver, a photodiode converts light to current; its area can be larger than the core because no further guiding is needed.

> **Misconception:** "Light in a fibre reflects off the outer surface of the cable, like a mirrored tube." Wrong. Reflection happens at the internal core-cladding boundary, by total internal reflection, with no metal mirror. Scratch the coating and guiding continues; change the cladding index, for example by stripping it and immersing the core in oil of higher index, and guiding stops.

## Ray paths and the mode field

The ray and mode pictures agree where they overlap. In multimode fibre, each mode corresponds roughly to a family of rays at a particular angle to the axis; the axial mode is the straight ray, the highest modes are the steepest zigzags still inside the acceptance cone. In single-mode fibre only the fundamental mode survives, with a bell-shaped intensity profile, the **mode field**, whose diameter exceeds the core diameter because the field extends into the cladding. At 1550 nm a standard fibre's mode field diameter is about 10.4 µm against a 9 µm core. Connectors align mode fields, not cores, and splice loss comes from mode-field mismatch as much as from mechanical offset.

This also explains bend loss quantitatively in spirit: bending tilts the boundary, the mode field shifts outward, and the part of the field in the cladding radiates away. Longer wavelengths have larger mode fields, more field in the cladding, and worse bend loss, which is why bend tests are done at 1550 or 1625 nm, the most sensitive wavelengths, when monitoring live fibres without interrupting traffic.

## Worked examples

**Example 1 — NA and acceptance.** Core n₁ = 1.50, cladding n₂ = 1.44. NA = sqrt(2.25 − 2.0736) = sqrt(0.1764) = 0.42. Acceptance half-angle in air: arcsin(0.42) = 24.8°. Critical angle: arcsin(1.44/1.50) = arcsin(0.96) = 73.7° from the normal, so guided rays stay within 16.3° of the axis inside the core. Check consistency: refraction at the flat end face bends the 24.8° external ray to arcsin(sin 24.8°/1.50) = 16.2° inside. The numbers agree, as they must.

**Example 2 — single-mode check.** Fibre core radius 4.5 µm, NA = 0.12. At λ = 1.31 µm, V = 2π × 4.5 × 0.12/1.31 = 2.59, slightly multimode. At λ = 1.55 µm, V = 2.19, single-mode. The **cutoff wavelength**, where V = 2.405, lies between: λ_c = 2π × 4.5 × 0.12/2.405 = 1.41 µm. Operate above cutoff for single-mode behaviour.

**Example 3 — modal spreading.** Step-index multimode fibre, n₁ = 1.48, relative index difference Δ = (n₁ − n₂)/n₁ = 0.0135. Pulse spread per length is about n₁ Δ/c = 1.48 × 0.0135/3.00 × 10⁸ = 6.7 × 10⁻¹¹ s/m = 67 ns/km. Over 500 m, spread is 33 ns, so bits must be spaced well beyond that: data rate is limited to roughly 10 to 30 Mbit/s over that distance with step-index. Graded-index improves this by about fifty times, into the gigabit range over hundreds of metres. Single-mode removes the effect entirely.

## Calculation exercises

1. Core n₁ = 1.47, cladding n₂ = 1.45. Find NA, acceptance angle in air, and critical angle.
2. A plastic fibre has NA = 0.50. Find its acceptance half-angle in air and in water, n₀ = 1.33.
3. Find V for core radius 31.25 µm, NA = 0.275, λ = 0.85 µm, and estimate the step-index mode count V²/4.
4. A single-mode fibre has cutoff wavelength 1.26 µm. Is it single-mode at 1310 nm? At 850 nm? Explain using V.
5. Light travels 10 km in fibre of index 1.47. Find travel time, and compare with 10 km in vacuum.
6. Modal spread is 67 ns/km. Over what length does spread reach 1.0 ns? What bit rate does that roughly allow?
7. A fibre end face reflects light by Fresnel reflection, R = ((n₁ − n₀)/(n₁ + n₀))², with n₁ = 1.47 in air. Find R in percent and in decibels, 10 log₁₀(R).
8. Core radius is 4.1 µm and NA = 0.14. Find the shortest wavelength at which the fibre is still single-mode.

## Essay prompts

1. Why does the long-haul network use single-mode fibre and laser transmitters, while a car dashboard link can use plastic fibre and an LED? Use mode count, coupling, and attenuation.
2. A technician bends a fibre tightly around a nail and the signal drops. Explain the mechanism with critical angle and evanescent field, and why the loss is worse at 1550 nm than at 1310 nm.
3. Numerical aperture is a blessing for coupling and a curse for bandwidth. Explain both sides with one equation each.

## Solutions

1. NA = sqrt(1.47² − 1.45²) = sqrt(0.0584) = 0.242. Acceptance = arcsin(0.242) = 14.0°. Critical angle = arcsin(1.45/1.47) = 80.6°.
2. In air: arcsin(0.50) = 30°. In water: sin θ = 0.50/1.33 = 0.376, θ = 22.1°.
3. V = 2π × 31.25 × 0.275/0.85 = 63.5. Modes ≈ 63.5²/4 ≈ 1000.
4. At 1310 nm, above cutoff, V < 2.405: single-mode. At 850 nm, V is larger by factor 1260/850 = 1.48, so V ≈ 3.6: few-mode, not single-mode.
5. Time = n L/c = 1.47 × 10,000/3.00 × 10⁸ = 49 µs. Vacuum: 33 µs. Fibre delay is about 5 µs per kilometre, a number worth memorising for latency estimates.
6. Length = 1.0/67 km = 15 m. Bit spacing must exceed about 1 ns, so roughly up to a few hundred Mbit/s at most, practically less.
7. R = (0.47/2.47)² = 0.036, so 3.6%. In decibels: 10 log₁₀(0.036) = −14.4 dB. Angled connectors exist to throw this reflection out of the core.
8. λ_c = 2π a NA/2.405 = 2π × 4.1 × 0.14/2.405 = 1.50 µm. Single-mode requires λ above cutoff, so the shortest single-mode wavelength is 1.50 µm for these numbers; at 1.55 µm it is single-mode, at 1.31 µm it is not. Real telecom fibre has slightly smaller core or NA to push cutoff below 1.31 µm.

## Summary

A fibre guides light by total internal reflection at the core-cladding boundary, critical angle sin θ_c = n₂/n₁. Numerical aperture sqrt(n₁² − n₂²) sets the acceptance cone. The V-number 2π a NA/λ decides single-mode operation below 2.405; multimode fibre suffers modal dispersion of order n₁Δ/c per length, eased by graded index. Coupling into single-mode fibre needs a laser and micrometre alignment.

**What you can now do:** compute NA, acceptance and critical angles, V-numbers and mode counts, modal spreading, and fibre delay.

Forward link: Topic 5 asks how far the signal survives: attenuation in decibels, chromatic dispersion, splices, amplifiers, and the link budget.
