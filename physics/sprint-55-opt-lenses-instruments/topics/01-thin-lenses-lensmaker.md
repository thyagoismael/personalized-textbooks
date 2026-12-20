# Topic 1 — Thin Lenses and the Lensmaker Equation

Hold a magnifying glass between a window and paper indoors, never aimed at the Sun. Move the paper until the window frame is sharp and upside down. That distance, roughly 10 cm to 20 cm for a common magnifier, is the single number describing the lens for most purposes. This sprint is about where that number comes from, and what you can build with it.

## What a lens does

A **lens** is a piece of transparent material, usually glass or plastic, bounded by two refracting surfaces, at least one of them curved. Light refracts at the first surface, travels through the material, and refracts again at the second. The two bends add up to a controlled change of direction that depends on how far from the centre the ray passes.

The **optical axis** is the straight line through the centres of curvature of both surfaces, perpendicular to the lens at its middle. A **converging lens** (also called positive or convex in the common case) bends rays parallel to the axis toward a point on the axis. That point is the **focal point**, F, and its distance from the lens centre is the **focal length**, f. A **diverging lens** (negative, commonly concave) bends parallel rays away from the axis, as if they came from a focal point on the incoming side. By convention in this sprint, f is positive for a converging lens and negative for a diverging lens.

A **thin lens** has thickness small compared with its focal length and object and image distances, so both refractions are treated as happening at one plane, distances measured from the lens centre. Real camera lenses are thick multi-element systems, but the model predicts their behaviour once you know the effective focal length: replace a complicated object by the few numbers governing its interface.

Why does a convex shape converge? Near the centre the surfaces are nearly parallel, like a flat slab, so rays there are barely deflected. Near the edge they meet at an angle, like a prism with its base toward the axis, and a prism bends light toward its base (PHYS-054). Edge rays bend most, centre rays least, and parallel rays funnel to one point. A concave lens reverses this: prism bases outward, rays bent away from the axis.

Common shapes: **biconvex** (both faces bulge out), **plano-convex** (one flat, one bulging), **meniscus** (one bulging, one caved, like most spectacle lenses), **biconcave**, and **plano-concave**. Shape alone does not fix the sign: a meniscus lens can converge or diverge depending on which curvature wins. What matters is the difference of the two surface powers.

## The lensmaker equation

Each spherical surface has a **radius of curvature**, R, the radius of the sphere the surface is part of. Sign convention, used consistently in this sprint: light travels left to right. R is positive if the centre of curvature is on the outgoing (right) side of the surface, negative if the centre is on the incoming (left) side. A flat surface has R infinite, so 1/R = 0.

Applying the single-surface refraction equation from PHYS-054 twice, once at each face, and taking the thin limit, gives the **lensmaker equation**:

$$ 1/f = (n − 1) × (1/R₁ − 1/R₂) $$

Here n is the lens index relative to the surrounding medium, usually air, so about 1.50 for glass, 1.49 for acrylic, up to 1.74 for high-index spectacle plastic. Read the equation as material factor (n − 1) times shape factor (1/R₁ − 1/R₂). Both must be non-zero for power: a flat slab has shape factor zero, and a lens in liquid of the same index disappears optically, a warning for underwater optics.

Check the units: 1/R has units of inverse metres if R is in metres, (n − 1) is dimensionless, so 1/f is in m⁻¹, correct. Check a limiting case: as n approaches 1, f grows without bound; no index contrast, no bending. As the surfaces flatten, R grows, f grows; a nearly flat lens is a weak lens. Both limits match intuition.

The reciprocal of focal length in metres is the **optical power**, P, measured in **dioptres**, symbol D:

$$ P = 1/f $$

with f in metres. A lens of f = 0.50 m has P = +2.0 D. A diverging lens of f = −0.25 m has P = −4.0 D. Dioptres are the working unit of opticians because powers of lenses in contact simply add (Topic 4), and because a prescription is a power, not a length. Note that P = 1/f and the lensmaker equation both say the same thing: power is what the surfaces and material produce; focal length is its reciprocal.

## Worked numbers and what changes f

Symmetric biconvex glass lens, n = 1.50, face radii 10 cm: R₁ = +0.10 m, R₂ = −0.10 m. Shape factor 20 m⁻¹, material factor 0.50, so 1/f = 10 m⁻¹, f = 0.10 m, P = +10 D, a strong magnifier, matching the opening paper-and-window lens.

Make the same shape in water instead of air. The relative index becomes 1.50/1.33 = 1.128, material factor 0.128 instead of 0.50. Power drops by a factor 0.50/0.128 ≈ 3.9, so f grows to about 39 cm. The lens still converges, weakly. This is why your eye, whose front surface works against air, loses most of its power underwater, and why a diving mask, which restores an air layer, restores vision (Topic 6).

Dispersion (PHYS-054) means n is slightly larger for violet than for red, so f is slightly shorter for violet: **chromatic aberration**, treated in Topic 4. The lensmaker equation uses one n, an approximation at one chosen colour, usually green-yellow.

> **Misconception:** "A convex lens always converges and a concave lens always diverges, whatever it is made of or immersed in." Wrong on two counts. A biconvex air bubble in water diverges light, because the relative index is below 1 and the material factor changes sign. And a meniscus lens with a convex front can still be diverging overall if the concave back curvature is stronger. Sign comes from (n − 1) times the shape factor, not from the silhouette.

## Measuring f yourself

Image a distant building, never the Sun, onto paper: lens-to-paper distance at sharpest focus is f. Measure to the lens centre, and repeat flipped; a thin lens has the same f both ways. A diverging lens forms no real image, so combine it in contact with a stronger known converging lens, measure the pair, and subtract powers. That subtraction is why dioptres exist.

## Worked examples

**Example 1 — plano-convex lens.** Glass n = 1.52, flat side first, R₂ = −0.20 m. Shape factor: 0 − 1/(−0.20) = +5.0 m⁻¹. Power: 0.52 × 5.0 = 2.6 D, f = 0.385 m. Check by flipping: R₁ = +0.20 m, R₂ infinite, same shape factor, same f. A thin lens does not care which way it faces; real thick lenses and aberrations do.

**Example 2 — spectacle power to focal length.** A prescription reads −1.75 D for a short-sighted eye. Focal length f = 1/(−1.75) = −0.57 m. The negative sign says diverging: parallel rays leave as if from a point 57 cm in front of the lens. Check magnitude: mild myopia, far point near half a metre, plausible (Topic 6 makes this exact). A +3.00 D reading lens has f = +0.33 m.

**Example 3 — designing a lens.** Want f = 25 cm, P = +4.0 D, acrylic n = 1.49, symmetric biconvex. Shape factor needed: 4.0/0.49 = 8.16 m⁻¹, so 2/R = 8.16, R = 0.245 m per face. Check: gentle curves; a lens 5 cm across is only about 2.6 mm thicker at centre than edge. Long-focus lenses look almost flat for this reason.

## Calculation exercises

1. A biconvex lens, n = 1.50, has R₁ = +15 cm and R₂ = −15 cm. Find f and P.
2. A plano-concave lens, n = 1.50, curved surface radius 12 cm, is used flat side first. Assign R₁ and R₂ with signs, then find f and P.
3. Convert to dioptres: f = 20 cm, f = −40 cm, f = 2.0 m. Convert to focal lengths: P = +5.0 D, P = −0.50 D.
4. A meniscus lens has R₁ = +8.0 cm, R₂ = +10 cm, n = 1.50. Find P and f, and state converging or diverging. Explain the sign from the shape factor.
5. The lens of Exercise 1 is immersed in water, n = 1.33. Find its new focal length.
6. A symmetric biconvex lens of f = 12 cm is made of material n = 1.60. Find the radius of each face.
7. An air bubble, treated as a biconvex lens of n relative = 1.00/1.33 = 0.75, has face radii 2.0 cm. Find P and f. State what it does to parallel rays.
8. A lens has P = +2.50 D in air. Its material is n = 1.50. What is its power in a liquid of n = 1.40? In a liquid of n = 1.50?

## Essay prompts

1. Explain to a shopkeeper why a magnifying glass held underwater, or a lens dropped in oil, stops magnifying properly, using the material factor and one number.
2. What would break in spectacle prescribing if power were quoted as focal length in centimetres instead of dioptres? Give a concrete case where adding two lenses becomes awkward.
3. A lens is described only by f in the thin-lens model, yet real camera lenses have ten or more elements. Why is one number enough for image position but not for image quality? Name what the extra elements are for.

## Solutions

1. Shape factor: 1/0.15 − 1/(−0.15) = 13.3 m⁻¹. P = 0.50 × 13.3 = 6.7 D. f = 1/6.7 = 0.15 m = 15 cm. Symmetric lens, n = 1.50: f equals R, a handy check.
2. R₁ infinite; second surface centre is on the outgoing side, R₂ = +0.12 m. Shape factor −8.3 m⁻¹, P = −4.2 D, f = −0.24 m. Diverging.
3. f = 0.20 m: P = +5.0 D. f = −0.40 m: P = −2.5 D. f = 2.0 m: P = +0.50 D. P = +5.0 D: f = 0.20 m. P = −0.50 D: f = −2.0 m.
4. Shape factor: 12.5 − 10 = 2.5 m⁻¹. P = +1.25 D, f = 0.80 m, converging weakly; first surface curves more strongly, lens thicker at centre.
5. Relative n = 1.50/1.33 = 1.128, material factor 0.128. P = 0.128 × 13.3 = 1.71 D, f = 0.59 m. About four times weaker than in air.
6. P = 1/0.12 = 8.33 D. Shape factor needed: 8.33/0.60 = 13.9 m⁻¹ = 2/R, so R = 0.144 m, about 14 cm each face.
7. Shape factor: 1/0.02 − 1/(−0.02) = 100 m⁻¹. Material factor: 0.75 − 1 = −0.25. P = −25 D, f = −4.0 cm. The bubble diverges parallel rays strongly, acting as a negative lens.
8. In air the shape factor is P/(n − 1) = 2.50/0.50 = 5.0 m⁻¹. In liquid n = 1.40, relative index 1.50/1.40 = 1.071, factor 0.071, P = 0.36 D. In liquid n = 1.50, relative index 1, P = 0. The lens vanishes optically.

## Summary

A lens is two refracting surfaces; in the thin-lens model one number, focal length f, or its reciprocal, power P in dioptres, describes it. The lensmaker equation, 1/f = (n − 1)(1/R₁ − 1/R₂), separates material from shape, with R positive when the centre of curvature is on the outgoing side. Converging lenses have positive f, diverging negative. Immersion in a liquid weakens or even reverses a lens. Distant-object imaging measures f directly.

**What you can now do:** compute f and P from radii and index, convert between dioptres and focal length, predict immersion effects, and measure a magnifier's focal length with paper and a distant building.

Forward link: Topic 2 puts objects at finite distances and derives where the image forms, the equation every instrument in this sprint uses.
