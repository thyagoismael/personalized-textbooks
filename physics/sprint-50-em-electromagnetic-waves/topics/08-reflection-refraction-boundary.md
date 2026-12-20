# Topic 8 — Reflection and Refraction: Behaviour at a Boundary

Look into a still pond: you see reflected sky and, at a steeper angle, stones on the bottom, displaced from where they are. A straw in water looks bent at the surface. A fibre-optic cable carries light around corners with almost no loss. A shop window both reflects your face and shows goods inside. One event explains all of these: an electromagnetic wave meets a boundary between materials with different refractive index, and splits into a reflected wave and a transmitted, refracted wave. This topic gives the direction laws — reflection and Snell's law — the intensity split at normal incidence, Brewster's angle, total internal reflection, and the boundary conditions underneath, at introductory level. Full Fresnel equations for arbitrary angle and polarisation are the next step beyond this sprint; the structure here is what they elaborate.

## Directions: reflection and Snell's law

Define the **normal** as the line perpendicular to the surface. All angles in this topic are measured from the normal, not from the surface. That convention is universal in optics and a frequent source of error when a problem gives angle to the surface: convert first, θ_from_normal = 90 degrees − θ_from_surface.

**Law of reflection:** angle of incidence θ_i equals angle of reflection θ_r, both from the normal, with incident ray, reflected ray, and normal in one plane, the **plane of incidence**. This holds for smooth surfaces, specular reflection. Rough surfaces scatter into many directions, diffuse reflection, each microscopic facet still obeying the law locally.

**Snell's law** gives the transmitted, refracted angle θ_t:

$$ n₁ sin θ_i = n₂ sin θ_t $$

where n₁ is the index on the incident side, n₂ on the transmitted side. Entering a higher index, n₂ greater than n₁, the ray bends toward the normal, θ_t smaller than θ_i. Entering a lower index, it bends away from the normal. Frequency is unchanged, Topic 2; wavelength and speed change by the index ratio. Snell's law follows from matching field phase along the boundary: the component of wave vector parallel to the surface must be equal on both sides, k₁ sin θ_i = k₂ sin θ_t, with k = nω/c. That phase-matching statement is the deep form; Snell's law is its usable consequence. It also explains why reflection angle equals incidence angle: same medium, same k, parallel component conserved.

> **Misconception:** "Refraction happens because light wants the fastest path, or because it slows down and therefore must bend like a car hitting mud." Fermat's principle, least time, is a valid variational summary, not a mechanism. The mechanism is boundary phase matching of the fields. The car analogy gives the right bend direction in simple cases and wrong intuition elsewhere, notably total internal reflection. Use Snell's law and phase matching; treat analogies as disposable.

## How much reflects: normal incidence

Directions alone do not say how bright the reflection is. At normal incidence, θ_i = 0, the amplitude reflection coefficient for E is:

$$ r = (n₁ − n₂)/(n₁ + n₂) $$

and reflected intensity fraction, **reflectance** R, is:

$$ R = r² = ((n₁ − n₂)/(n₁ + n₂))² $$

Transmitted intensity fraction, for non-absorbing materials, is T = 1 − R by energy conservation. Example: air n₁ = 1.00 to glass n₂ = 1.50: r = (−0.50)/(2.50) = −0.20, R = 0.040. Four percent of intensity reflects from each air-glass surface at normal incidence; about 96 percent transmits. Two surfaces of a lens, ignoring multiple reflections, transmit about 0.96² = 0.92. Anti-reflection coatings exist to recover that loss and kill ghost reflections. The minus sign in r means reflected E flips sign, a phase change of 180 degrees, when reflecting off a higher index. That phase flip matters in thin-film interference: a soap film, oil on water, and coating design all hinge on counting phase flips at each surface.

## Brewster's angle and polarised reflection

At one incidence angle, reflected light is completely linearly polarised perpendicular to the plane of incidence. That **Brewster angle** θ_B satisfies:

$$ tan θ_B = n₂/n₁ $$

For air to glass, tan θ_B = 1.50, θ_B = 56.3 degrees from normal. At that angle reflected and refracted rays are perpendicular. The polarisation component in the plane of incidence has zero reflectance there. Practical consequences: glare from horizontal surfaces at typical viewing geometry is strongly horizontally polarised, hence polarised sunglasses, Topic 7; laser windows are tilted at Brewster's angle to eliminate reflection loss for one polarisation; polarisers can be made from stacks of plates at Brewster's angle. Away from θ_B reflection is partially polarised; only at θ_B is it complete, for a single smooth boundary.

## Total internal reflection

Going from higher to lower index, n₁ greater than n₂, Snell's law gives θ_t greater than θ_i. At the **critical angle** θ_c, θ_t reaches 90 degrees:

$$ sin θ_c = n₂/n₁,        n₁ greater than n₂ $$

For incidence beyond θ_c, no transmitted ray exists in the geometric picture: **total internal reflection**, reflectance 100 percent, all energy reflected, with an evanescent field decaying exponentially into the lower-index medium over a wavelength scale. Glass to air: sin θ_c = 1.00/1.50 = 0.667, θ_c = 41.8 degrees. Water to air: sin θ_c = 1/1.33, θ_c = 48.8 degrees, which is why a fish or diver looking up sees the whole above-water world compressed into a cone, mirrored outside it. Diamond, n = 2.42: θ_c = 24.4 degrees, small, so light entering a cut diamond reflects internally many times before escaping, the sparkle anticipated in Topic 2.

Optical fibre is total internal reflection engineered: core index slightly above cladding guides light along the core with very low loss, the basis of telecommunications and endoscopes.

## Boundary conditions, in brief

Underneath the ray laws, Maxwell boundary conditions at an interface with no free surface charge or current state: tangential component of E is continuous; tangential component of H is continuous; normal component of D = εE is continuous; normal component of B is continuous. At a perfect conductor, tangential E vanishes at the surface, reflection is total with phase flip, and fields do not penetrate except within a skin depth in real metals. These conditions, applied to incident, reflected, and transmitted plane waves, yield Snell's law and the Fresnel coefficients. You are not required to derive Fresnel equations in this sprint. You are required to know that ray laws are consequences of field matching, not independent rules, and that polarisation dependence enters because E direction relative to the plane of incidence changes which components must match.

## Worked checks

**Check 1 — Snell, air to water.** θ_i = 45 degrees in air, n₁ = 1.00, water n₂ = 1.33. sin θ_t = sin45°/1.33 = 0.707/1.33 = 0.532, θ_t = 32.1 degrees. Bent toward normal, as expected entering higher index. Reverse the ray, water to air at 32.1 degrees, and it exits at 45 degrees: paths are reversible.

**Check 2 — apparent depth.** Looking straight down into water depth d, apparent depth is d/n, approximately, for near-normal viewing. A pool 1.33 m deep looks about 1.00 m deep. The straw bend and pool depth are Snell's law at small angles, sin θ ≈ θ. State the near-normal assumption; at steep angles the simple ratio fails.

**Check 3 — fibre acceptance, rough.** Core n₁ = 1.48, cladding n₂ = 1.46. sin θ_c = 1.46/1.48 = 0.986, θ_c = 80.6 degrees from normal, that is, rays within about 9.4 degrees of the fibre axis are guided. Small index step, narrow acceptance cone, few modes: the design trade behind single-mode fibre.

## Calculation exercises

1. Light in air hits glass, n = 1.50, at θ_i = 60 degrees from normal. Find θ_t and reflection angle.
2. Light in water, n = 1.33, hits the surface from below at θ_i = 30 degrees. Find exit angle in air. Repeat at θ_i = 50 degrees and comment.
3. Find normal-incidence reflectance for air-glass (1.00, 1.50), air-water (1.00, 1.33), and glass-diamond (1.50, 2.42). Find transmittance each time, non-absorbing assumed.
4. Find Brewster's angle for air to water and air to glass. At Brewster incidence on glass, what is the refracted angle? Verify reflected and refracted rays are perpendicular.
5. Find critical angle for glass-air, water-air, diamond-air, and fibre core-cladding (1.48, 1.46).
6. A ray in glass, n = 1.50, hits a glass-air boundary at 45 degrees from normal. Does it transmit? If not, name the phenomenon and state reflectance ideally.
7. Apparent depth: a coin at real depth 0.80 m in water, n = 1.33, viewed near normal. Find apparent depth. A spear fisher aiming by eye at the coin image: aim above or below the image? Explain briefly.
8. A lens has two air-glass surfaces, R = 4.0 percent each, absorption negligible, multiple reflections ignored. Find transmitted fraction. With anti-reflection coating reducing R to 0.25 percent per surface, find new transmitted fraction and improvement.

## Essay prompts

1. Derive the bend direction from Snell's law for both index orderings, then explain total internal reflection and why it requires going from higher to lower index. Include the evanescent field and one use.
2. "A window reflects because it is shiny and transmits because it is clear; two unrelated properties." Replace this with index-contrast reflectance, angle dependence, and phase flip. Why does a window reflect more at grazing view?
3. Explain polarised glare and Brewster's angle together: why sunglasses work, why laser Brewster windows work, and what polarisation the reflected beam has in each case.

## Solutions

1. Reflection angle 60 degrees. sin θ_t = sin60°/1.50 = 0.866/1.50 = 0.577, θ_t = 35.3 degrees.
2. sin θ_t = 1.33 sin30° = 0.665, θ_t = 41.7 degrees in air, bent away from normal. At θ_i = 50 degrees, sin θ_t = 1.33 × 0.766 = 1.019, greater than 1: no transmitted ray. Incidence exceeds critical angle 48.8 degrees; total internal reflection.
3. Air-glass: R = (0.50/2.50)² = 4.0 percent, T = 96 percent. Air-water: r = 0.33/2.33 = 0.142, R = 2.0 percent, T = 98 percent. Glass-diamond: r = 0.92/3.92 = 0.235, R = 5.5 percent, T = 94.5 percent. Sign of r depends on direction; R does not.
4. Air-water: tan θ_B = 1.33, θ_B = 53.1 degrees. Air-glass: θ_B = 56.3 degrees. Refracted angle: sin θ_t = sin56.3°/1.50 = 0.555, θ_t = 33.7 degrees. Sum θ_B + θ_t = 90.0 degrees, so reflected ray, at 56.3 degrees on the other side of normal, is perpendicular to refracted ray.
5. Glass-air: arcsin(1/1.50) = 41.8 degrees. Water-air: arcsin(1/1.33) = 48.8 degrees. Diamond-air: arcsin(1/2.42) = 24.4 degrees. Fibre: arcsin(1.46/1.48) = 80.6 degrees from normal.
6. Critical angle is 41.8 degrees; 45 degrees exceeds it. No transmitted ray: total internal reflection, ideal reflectance 100 percent, evanescent field in air.
7. Apparent depth = 0.80/1.33 = 0.60 m. Coin appears shallower, raised toward surface. Aim below the image, at the real position deeper than it looks. Light bends away from normal leaving water, so back-extrapolation places image higher.
8. Uncoated: T = 0.96² = 0.922, 92.2 percent. Coated: T = 0.9975² = 0.995, 99.5 percent. Improvement about 7.3 percentage points, and ghost reflections greatly reduced. In multi-element camera lenses the gain compounds.

## Summary

At a boundary, reflection angle equals incidence angle, and Snell's law n₁ sin θ_i = n₂ sin θ_t gives refraction direction, angles from the normal. Normal-incidence reflectance is ((n₁ − n₂)/(n₁ + n₂))², with phase flip off higher index. Brewster's angle tan θ_B = n₂/n₁ gives completely polarised reflection. From higher to lower index beyond critical angle sin θ_c = n₂/n₁, total internal reflection guides fibres and sparkles diamonds. Boundary conditions on tangential E and H and normal D and B underlie all of it. You can now compute directions, normal-incidence intensity split, Brewster and critical angles, and judge when transmission is impossible. Forward: optics, antennas, and photonics build on these laws; the next graph nodes take fields into matter and devices.
