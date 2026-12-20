# Topic 3 — Total Internal Reflection and the Critical Angle

Fill a glass with water and look at its surface from below, at a shallow angle, from inside the water. The surface acts like a perfect mirror. You cannot see through it at that angle at all. A diamond sparkles because light bounces inside it many times before escaping. A fibre-optic cable guides light around bends with almost no loss. All three are the same phenomenon: **total internal reflection**, often shortened to TIR. It is the most useful failure of Snell's law in optics, because the failure is total: ideally, 100% of the light reflects.

## Where Snell's law runs out

Recall Snell's law, n₁ sin θ₁ = n₂ sin θ₂. Going from a higher index to a lower index, n₁ > n₂, the ray bends away from the normal, θ₂ > θ₁. Increase θ₁ and θ₂ grows faster. At some incidence angle, θ₂ reaches 90°: the refracted ray would skim along the surface. That incidence angle is the **critical angle**, θc. Setting θ₂ = 90°, sin θ₂ = 1:

$$ sin θc = n₂ / n₁,        n₁ > n₂ $$

For θ₁ beyond θc, Snell's law would demand sin θ₂ > 1, which no real angle satisfies. There is no refracted ray. All the light reflects back into the first medium, obeying the reflection law. That is total internal reflection.

Two conditions are both required. First, light must travel from higher index to lower index. Second, incidence must exceed the critical angle. Air to glass can never show TIR, at any angle, because n₁ < n₂. Glass to air shows it beyond 41.8°. Memorise the direction condition. Half of all errors on this topic are applying TIR in the wrong direction.

## Critical angles for common pairs

Glass to air: sin θc = 1.00/1.50 = 0.667, θc = 41.8°. Water to air: sin θc = 1.00/1.33 = 0.752, θc = 48.8°. Diamond to air: sin θc = 1.00/2.42 = 0.413, θc = 24.4°. Glass to water: sin θc = 1.33/1.50 = 0.887, θc = 62.5°. A fibre core of n₁ = 1.48 with cladding n₂ = 1.46: sin θc = 1.46/1.48 = 0.986, θc = 80.6° from the normal, meaning rays travelling within 9.4° of the fibre axis are guided.

Read the pattern. A large index contrast gives a small critical angle, so TIR happens easily over a wide range of incidence. Diamond's small 24.4° traps light through many internal bounces; a well-cut stone returns it through the top face in bright flashes. A small index contrast, as in a fibre, gives a critical angle near 90°, so only rays nearly parallel to the axis are trapped. That narrow acceptance is a design choice, revisited in Topic 8.

## The view from underwater: Snell's window

A fish or diver looking up sees the whole above-water world compressed into a bright cone. Rays from the entire hemisphere above water refract into a cone of half-angle θc = 48.8° in the water, full cone angle about 97.5°. This bright disc is called **Snell's window**. Outside it, the surface is a mirror reflecting the underwater scene by TIR. The compression is extreme near the edge: objects near the horizon crowd into a thin ring at the cone boundary. A spear fisher and a fish both misjudge positions because of refraction, in opposite senses. The fish sees the fisher higher and compressed; the fisher sees the fish shallower, Topic 7.

## Prisms that reflect: right-angle prisms

A glass right-isosceles prism is a perfect mirror for many jobs. Send light into one short face at normal incidence. It strikes the hypotenuse face from inside at 45°. Since 45° > 41.8°, it totally internally reflects, exits the other short face, and has turned by 90°. Send light into the hypotenuse and it reflects twice and returns antiparallel, like a corner reflector. Binoculars use pairs of such prisms, Porro prisms, to fold a long optical path into a short body and to erect the image. Reflectance is essentially 100%, better than a metal mirror, and there is no silvering to tarnish. The cost is weight and the need for clean, uncoated hypotenuse faces: touch the reflecting face with a finger, or let water or oil contact it, and the local index contrast drops, TIR fails there, and you see a fingerprint of leaked light. That failure mode is called **frustrated total internal reflection** when done deliberately.

Frustrated TIR is also a tool. Bring a second prism within a fraction of a wavelength of a TIR surface and light tunnels across the gap. The evanescent field, below, makes this possible. Fingerprint scanners, some touch sensors, and optical couplers use controlled frustration of TIR.

## The evanescent field, honestly stated

Geometric optics says no light crosses the boundary in TIR. Wave optics refines this: an **evanescent field** exists in the lower-index medium, decaying exponentially away from the surface over a distance of order one wavelength, carrying no net energy away from the surface in the ideal case. It is real and measurable, and it is why frustrated TIR can couple light across a narrow gap. For ray tracing, ignore it. For understanding sensors and fibre cladding, remember it exists. Both statements are true at their level of description. Do not let the ray model's "nothing crosses" harden into a false absolute.

## Worked examples

**Example 1 — does it transmit?** A ray in glass, n = 1.50, hits a glass-air surface at 45° from the normal. Critical angle is 41.8°. Since 45° > 41.8°, no transmission: TIR, reflection at 45° from the normal. Check with Snell: sin θ₂ = 1.50 sin 45° = 1.06 > 1. Impossible, confirming TIR. At 40° instead: sin θ₂ = 1.50 × 0.643 = 0.964, θ₂ = 74.6°, transmitted and strongly bent away.

**Example 2 — designing a reflecting prism.** A plastic of n = 1.40 is proposed for a 45° TIR prism in air. Critical angle: sin θc = 1/1.40 = 0.714, θc = 45.6°. The internal incidence is 45°, which is less than 45.6°. TIR fails; light leaks out of the hypotenuse. The plastic is unsuitable. Minimum index for a 45° prism: n > 1/sin 45° = 1.414. Glass at 1.50 passes with margin. This is a real materials-selection calculation: a few hundredths in index decide whether the device works at all.

**Example 3 — Snell's window size.** A diver at depth 2.0 m looks up. The bright cone half-angle in water is 48.8°. The radius of the bright disc at the surface above the diver: r = 2.0 m × tan 48.8° = 2.0 × 1.14 = 2.3 m. All of the sky is visible through a disc about 4.6 m across. Check the limit: as n approaches 1, θc approaches 90°, the window opens to the full hemisphere, as it should with no refraction.

> **Misconception:** "Total internal reflection is just very strong ordinary reflection, so a little light still leaks through." In the ideal ray model, no: reflectance is exactly 100% beyond the critical angle, unlike the few percent of ordinary partial reflection. The evanescent field carries no net energy across a clean, isolated boundary. Leakage happens only when something frustrates the TIR, such as contact, contamination, or a nearby surface within a wavelength. "Total" is the correct word, with that stated condition.

## Calculation exercises

1. Find the critical angle for water-air, glass-air, and diamond-air. Rank them and relate the ranking to index.
2. A ray in water, n = 1.33, hits the surface from below at 50° from the normal. Transmit or reflect? Justify with numbers.
3. A ray in glass, n = 1.50, hits a glass-water boundary at 55° from the normal. Does TIR occur? Water n = 1.33.
4. What minimum refractive index must a 45° reflecting prism material have in air? Would acrylic, n = 1.49, work?
5. A fibre core has n₁ = 1.50, cladding n₂ = 1.46. Find θc at the core-cladding boundary and the largest angle to the fibre axis that is guided.
6. A diver 3.0 m deep looks up. Find the radius of Snell's window at the surface.
7. Light in a liquid hits a liquid-air surface. TIR begins at 47°. Find the refractive index of the liquid.
8. A right-angle glass prism, n = 1.50, is immersed in water, n = 1.33, instead of air. Internal incidence on the hypotenuse is 45°. Does it still totally reflect? Explain the practical consequence.

## Essay prompts

1. Explain to a jeweller why diamond sparkles more than glass cut in the same shape, using critical angle and number of internal bounces. State what a bad cut wastes.
2. What would break in binoculars and fibre cables if TIR reflected only 96%, like an ordinary glass surface? Estimate the loss after ten bounces.
3. A fingerprint on a prism's reflecting face becomes visible from inside. Explain frustrated TIR, the evanescent field, and why the same effect is useful in a fingerprint scanner.

## Solutions

1. Water-air: arcsin(1/1.33) = 48.8°. Glass-air: arcsin(1/1.50) = 41.8°. Diamond-air: arcsin(1/2.42) = 24.4°. Higher index, smaller critical angle, TIR over a wider range.
2. Critical angle for water-air is 48.8°. Incidence 50° exceeds it: TIR, no transmitted ray. Snell check: sin θ₂ = 1.33 sin 50° = 1.019 > 1. Impossible.
3. Critical angle glass-water: arcsin(1.33/1.50) = 62.5°. Incidence 55° is below it: the ray transmits into water. sin θ₂ = (1.50/1.33) sin 55° = 0.924, θ₂ = 67.5°.
4. Need θc < 45°, so 1/n < sin 45° = 0.707, n > 1.414. Acrylic at 1.49 works: θc = arcsin(1/1.49) = 42.2° < 45°.
5. sin θc = 1.46/1.50 = 0.973, θc = 76.7° from the normal. Angle to the axis is 90° − 76.7° = 13.3°. Rays within 13.3° of the axis are guided.
6. r = 3.0 m × tan 48.8° = 3.0 × 1.14 = 3.4 m radius, about 6.9 m diameter.
7. sin 47° = 1/n, so n = 1/0.731 = 1.37. A plausible oil or concentrated solution.
8. Critical angle glass-water is 62.5°, greater than the 45° incidence. TIR fails; light leaks through the hypotenuse into the water. Consequence: TIR prisms must keep their reflecting faces in air, sealed and clean. Immersion or contamination destroys the mirror.

## Summary

Going from higher to lower index, refraction away from the normal reaches 90° at the critical angle, sin θc = n₂/n₁. Beyond it, Snell's law has no solution and all light reflects: total internal reflection, ideally 100%. Glass-air θc = 41.8°, water-air 48.8°, diamond-air 24.4°. Snell's window compresses the sky into a 97.5° cone for an underwater viewer. Right-angle prisms, binoculars, and fibres are engineered TIR. An evanescent field reaches about a wavelength beyond the surface and enables frustrated TIR in sensors.

**What you can now do:** compute critical angles, decide transmit-versus-reflect with numbers, select prism materials by index, and size Snell's window.

Forward link: Topic 4 returns to reflection, but from curved surfaces, where the normal direction varies across the mirror and images can be magnified, reduced, real, or virtual.
