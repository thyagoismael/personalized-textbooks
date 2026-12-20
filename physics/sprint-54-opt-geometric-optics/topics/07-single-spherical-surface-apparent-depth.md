# Topic 7 — Refraction at a Single Spherical Surface and Apparent Depth

Look straight down into a swimming pool. The bottom looks closer than it is. A 1.33 m deep pool looks about 1.0 m deep. Reach for a coin under water and your hand goes to the wrong place. Now look through a glass marble or a spherical fishbowl: objects are magnified, distorted, sometimes inverted. Both effects are refraction at a surface, flat in the pool case, curved in the marble case. This topic unifies them with one equation for a single spherical refracting surface. A lens is two such surfaces in sequence, so this is the direct foundation of the next sprint.

## The single-surface equation

Consider a spherical boundary between medium 1, index n₁, where the object sits, and medium 2, index n₂, where the observer or image space is. The surface has radius of curvature R. Sign convention, consistent with Topic 4: light travels left to right. Object distance s is positive on the incoming side. Image distance s′ is positive on the outgoing side, where a real image forms. R is positive if the centre of curvature is on the outgoing side, that is, the surface is convex toward the incoming light. R is negative if the centre is on the incoming side. For paraxial rays:

$$ n₁/s + n₂/s′ = (n₂ − n₁)/R $$

Magnification, image height over object height, is:

$$ m = −(n₁ s′)/(n₂ s) $$

Compare the mirror equation, 1/s + 1/s′ = 1/f. The structure is the same, with indices weighting the terms and the surface power (n₂ − n₁)/R on the right. The quantity (n₂ − n₁)/R is the **refracting power** of the surface, in inverse metres, called dioptres when R is in metres. Eye prescriptions and lens design are built from surface powers. A surface with n₂ = n₁ has no power: no boundary, no bending, correct. A flat surface, R → ∞, has no power either, but still shifts apparent position, as shown next. Power and apparent shift are different effects; do not merge them.

Derivation sketch: apply Snell's law at the surface for a paraxial ray, using small angles, sin θ ≈ θ, and the geometry of the normal through the centre of curvature. The algebra is routine and worth doing once. The result is exact only paraxially. Wide apertures bring spherical aberration here too.

## Apparent depth: the flat surface case

Set R → ∞. The equation becomes n₁/s + n₂/s′ = 0, so s′ = −(n₂/n₁)s. The negative sign means a virtual image on the object side. Object in water, n₁ = 1.33, observer in air, n₂ = 1.00, real depth s = d. Apparent depth is |s′| = d/1.33. A coin at real depth 0.80 m appears at 0.60 m. The pool bottom at 1.33 m appears at 1.00 m. Magnification m = −(n₁ s′)/(n₂ s) = +1: same lateral size, raised position, for near-normal viewing.

State the assumptions. This ratio holds for viewing near the normal, paraxial rays. At oblique angles the apparent position shifts sideways as well as up, and the simple d/n rule fails. The bent stick of Topic 2 is the oblique case. A spear fisher must aim below the apparent fish, at the deeper real position. A fish looking up sees a fisher raised and compressed, apparent height multiplied by about 1.33 for near-normal rays: the reciprocal effect. Both errors are Snell's law, not carelessness.

Apparent depth is a measurement tool. A travelling microscope measures real depth and apparent depth of a mark under a glass block and computes n = real depth/apparent depth. It is a standard school and workshop method for index of a transparent solid or liquid, no spectrometer required.

## Worked examples

**Example 1 — convex surface, real image.** Object in air, n₁ = 1.00, s = 20 cm, before a glass surface, n₂ = 1.50, convex toward the light with R = +5.0 cm, like the front of a glass rod. Equation: 1.00/20 + 1.50/s′ = (1.50 − 1.00)/5.0 = 0.100 cm⁻¹. So 1.50/s′ = 0.100 − 0.050 = 0.050, s′ = 30 cm inside the glass side, real image space. m = −(1.00 × 30)/(1.50 × 20) = −1.0. Same size, inverted. Check power: (0.50)/(0.050 m) = 10 dioptres. Strong surface, short radius. Plausible.

**Example 2 — concave surface, virtual image.** Air to glass, n₁ = 1.00, n₂ = 1.50, s = 30 cm, surface concave toward the light, R = −10 cm. Right side: (0.50)/(−10) = −0.050 cm⁻¹. Equation: 1/30 + 1.50/s′ = −0.050. 1.50/s′ = −0.050 − 0.033 = −0.083, s′ = −18 cm. Virtual image on the object side. m = −(1.00 × (−18))/(1.50 × 30) = +0.40. Upright, reduced. A concave refracting surface into higher index diverges, like a convex mirror. Sign discipline carries the whole result; a sign error in R flips the conclusion.

**Example 3 — apparent depth and index.** A mark under a glass block of thickness 12 mm appears at 8.0 mm depth, viewed near normal. n = real/apparent = 12/8.0 = 1.50. Glass, as expected. Reverse use: a pool of apparent depth 0.90 m, water n = 1.33, has real depth 0.90 × 1.33 = 1.20 m. Diving into water judged by eye alone underestimates depth by a quarter. That is a safety-relevant number, not a textbook decoration.

## The eye as a single surface, roughly

Most of the eye's refracting power is at the front surface of the cornea, where index jumps from air 1.00 to corneal tissue about 1.38, radius about 7.8 mm. Power: (1.38 − 1.00)/0.0078 m = 49 dioptres. The whole eye is about 60 dioptres. The crystalline lens adds the rest and adjusts focus. Under water without goggles, the air-cornea jump vanishes, index contrast collapses, and vision blurs severely. Goggles restore an air layer and the power with it. One equation explains a common experience and a piece of equipment design. Contact lenses work by replacing the front surface power with a designed value.

> **Misconception:** "Apparent depth d/n is exact at all viewing angles, so a fish always looks exactly 25% shallower." Wrong. The ratio is a near-normal, paraxial result. At oblique viewing the image shifts laterally, distorts, and eventually total internal reflection cuts the view off entirely beyond the critical angle. Quoting d/n without its angle condition is how correct formulas produce wrong predictions.

## Calculation exercises

1. A coin at real depth 1.06 m in water, n = 1.33, viewed near normal. Find apparent depth.
2. A mark under a liquid layer 15 mm deep appears at 11 mm. Find the liquid's refractive index.
3. Object in air, s = 30 cm, glass surface n₂ = 1.50, R = +10 cm. Find s′ and m.
4. Object in water, n₁ = 1.33, s = 20 cm, flat surface to air. Find s′ and m. Interpret the signs.
5. A spherical surface, air to glass n₂ = 1.50, R = +20 cm, object at s = 60 cm. Find s′. Compare with a mirror of f = 20 cm and object at 60 cm, Topic 4.
6. Cornea model: n₁ = 1.00, n₂ = 1.38, R = 7.8 mm. Find surface power in dioptres. Repeat with water, n₁ = 1.33, in front of the cornea.
7. A glass rod end is hemispherical, R = +2.0 cm, n₂ = 1.50. An object in air at s = 6.0 cm on the axis. Find s′ and m.
8. A fisher sees a fish at apparent depth 0.45 m, near normal. Find real depth. The fish sees the fisher's hand 0.60 m above the surface. Estimate apparent height of the hand to the fish.

## Essay prompts

1. Explain to a pool owner why the bottom looks shallower and why judging depth by eye before diving is unsafe. Include the angle condition and what changes at oblique view.
2. What would break if the cornea had the same index as air? Connect surface power, goggles, and why fish eyes are built differently, with a nearly spherical lens.
3. A lens is two single surfaces. Predict, qualitatively, what a biconvex glass lens in air does to parallel rays, using surface power signs at each face. What changes if the lens is immersed in water?

## Solutions

1. Apparent depth = 1.06/1.33 = 0.80 m.
2. n = 15/11 = 1.36. A plausible oil or solution.
3. 1/30 + 1.50/s′ = 0.50/10 = 0.050. 1.50/s′ = 0.050 − 0.033 = 0.017, s′ = 90 cm. m = −(90)/(1.50 × 30) = −2.0. Real, inverted, magnified, deep in image space. Weak power, R large, so image far away. Consistent.
4. Flat surface: s′ = −(n₂/n₁)s = −(1.00/1.33) × 20 cm = −15 cm. Virtual image 15 cm from surface on object side, apparent depth 15 cm for real 20 cm. m = +1. Same size, raised.
5. 1/60 + 1.50/s′ = 0.50/20 = 0.025. 1.50/s′ = 0.025 − 0.017 = 0.0083, s′ = 180 cm. The mirror case gave s′ = 30 cm. Refraction at one surface is weaker here because only the index difference drives it and the image forms in glass. Same equation family, different numbers. Do not transfer mirror intuition unexamined.
6. In air: power = 0.38/0.0078 = 49 dioptres. In water: (1.38 − 1.33)/0.0078 = 0.05/0.0078 = 6.4 dioptres. The eye loses over 40 dioptres underwater without goggles. Blur is guaranteed. Goggles restore the air interface.
7. 1/6.0 + 1.50/s′ = 0.50/2.0 = 0.25. 1.50/s′ = 0.25 − 0.167 = 0.083, s′ = 18 cm. m = −18/(1.50 × 6.0) = −2.0. Real, inverted, magnified inside the rod material space.
8. Real depth = 0.45 × 1.33 = 0.60 m. Aim below the image. Fish view: apparent height ≈ 1.33 × 0.60 m = 0.80 m. The hand looks higher than it is. Reciprocal errors, one law.

## Summary

One spherical refracting surface obeys n₁/s + n₂/s′ = (n₂ − n₁)/R, with m = −(n₁s′)/(n₂s), paraxial rays, stated sign convention. Surface power is (n₂ − n₁)/R, in dioptres with R in metres. A flat surface gives apparent depth d/n for near-normal viewing, magnification +1, and fails at oblique angles. The cornea provides about 49 of the eye's 60 dioptres, which water destroys and goggles restore. Lenses are two such surfaces in sequence.

**What you can now do:** locate images from a single refracting surface, compute apparent depth and index from it, estimate surface power, and state the paraxial and near-normal conditions without being prompted.

Forward link: Topic 8 combines total internal reflection, index contrast, and acceptance geometry into optical fibres, then previews where geometric optics hands over to lenses and wave optics.
