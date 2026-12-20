# Topic 6 — The Schwarzschild Geometry

Within months of Einstein completing general relativity in 1915, Karl Schwarzschild found its first exact solution: the spacetime geometry outside a spherical, non-rotating mass. It describes, to excellent approximation, the exterior of Earth, the Sun, a white dwarf, and a neutron star, and exactly the exterior of a non-rotating black hole. Every quantitative result in the rest of this sprint — clock rates, radial distances, light bending, perihelion shift — is read off this one metric. Learning to read it fluently is the practical core of introductory general relativity.

## The metric

In coordinates (t, r, θ, φ) adapted to the symmetry, the Schwarzschild line element is

$$ ds² = −(1 − 2GM/rc²) c² dt² + dr²/(1 − 2GM/rc²) + r² dθ² + r² sin²θ dφ² $$

Compare term by term with flat spacetime in spherical coordinates, ds² = −c² dt² + dr² + r² dθ² + r² sin²θ dφ². The angular part is unchanged. Two coefficients change, reciprocally: the time coefficient shrinks by the factor (1 − 2GM/rc²), and the radial coefficient grows by its inverse. The combination r_s = 2GM/c², the **Schwarzschild radius**, sets the scale: about 8.87 mm for Earth, 2.95 km for the Sun, 4.16 km for a 1.4-solar-mass neutron star. Where r is much larger than r_s the metric is nearly Minkowskian; where r approaches r_s the departure is total. Note that GM/rc² = r_s/2r, so the compactness parameter of earlier topics and the metric factor are the same quantity in different dress.

The coordinate r is defined by the angular part: a sphere at coordinate r has circumference 2πr and area 4πr² exactly, which is why r is called the **areal radius**. It is not, in general, the proper radial distance from the centre, because the radial coefficient differs from 1. The coordinate t is the proper time of a stationary clock very far away, where the metric factor tends to 1. Both coordinates are chosen for symmetry and convenience; the physics is in the invariant quantities extracted from them, as Topic 3 warned.

## Clocks and redshift from g_tt

A stationary clock at radius r has dr = dθ = dφ = 0, so its proper time obeys dτ = √(1 − 2GM/rc²) dt. At Earth's surface the factor is 1 − 7.0 × 10⁻¹⁰; at the Sun's surface, 1 − 2.1 × 10⁻⁶; at a white dwarf surface (GM/rc² ≈ 2.6 × 10⁻⁴), about 0.99974; at a neutron star surface (GM/rc² ≈ 0.17), √(1 − 0.346) ≈ 0.808. A clock on a neutron star ticks at about 81 percent of the rate of a distant clock — a 19 percent effect, not a correction.

Light emitted at r and received far away is redshifted by the inverse factor: 1 + z = 1/√(1 − 2GM/rc²). For the Sun z ≈ 2.1 × 10⁻⁶, equivalent to a recession speed of about 640 m/s, measurable in solar spectral lines. For the white dwarf z ≈ 2.6 × 10⁻⁴, equivalent to about 77 km/s, and indeed white-dwarf gravitational redshifts of this size are observed and used to weigh the stars. For the neutron star z ≈ 0.237: spectral lines arrive stretched by nearly a quarter. The weak-field formula z ≈ GM/rc² of the equivalence-principle sprint is the first term of this exact expression.

## Radial distances and light travel

Proper radial distance between r_1 and r_2 at fixed t is the integral of dr/√(1 − 2GM/rc²) between those limits, with the integrand a function of r integrated with respect to r. The integrand exceeds 1, so proper distance exceeds the coordinate difference r_2 − r_1: space is, in this precise sense, stretched radially. Near the Sun the excess is small but computable: from the solar surface to twice the solar radius, the proper distance exceeds the coordinate difference by about 1.0 km out of 696,000 km. From Earth's surface to GPS altitude the excess is about 6 mm. Near a neutron star the effect is percent-level and structural: the star's proper radius, measured by rulers, exceeds its areal radius appreciably, which matters when modelling its interior.

Light paths follow from ds² = 0. For radial light, c dt = ±dr/(1 − 2GM/rc²), so the coordinate speed dr/dt = ±c(1 − 2GM/rc²) is less than c in these coordinates, while every local observer still measures light at c with their own clocks and rulers — the coordinate speed is bookkeeping, the local speed is physics. The extra coordinate travel time for light passing near a mass is the **Shapiro delay**, measured with radar and spacecraft ranging and used in Topic 8 as a precision test. For tangential light at fixed r, r dφ/dt = c√(1 − 2GM/rc²), again a coordinate statement.

## Domain, limits, and what the metric does not say

The Schwarzschild metric describes the vacuum exterior of a spherical mass: it applies outside the body, r greater than the body's radius, and inside a hollow spherical shell the geometry is flat, a relativistic echo of Newton's shell theorem. It does not describe the interior of a star, where pressure and density source a different metric, nor rotating masses, which need the Kerr metric with its dt dφ cross term. Its spherical symmetry and staticity are idealisations that real bodies approximate well: Earth's rotation and oblateness are small corrections, handled by satellite geodesy as perturbations.

As r approaches r_s the time coefficient tends to zero and the radial coefficient diverges. For ordinary bodies this radius lies deep inside the matter, where the exterior metric no longer applies, so nothing dramatic happens: Earth's r_s of 8.87 mm is not a physical surface. Only if mass is compressed within its Schwarzschild radius does the surface r = r_s become a horizon, the subject of the black-hole sprint. The metric also passes its sanity checks: as M tends to zero, or r tends to infinity, it becomes Minkowski space in spherical coordinates; expanded for small GM/rc² it returns the weak-field metric of Topic 3, with g_00 ≈ −(1 + 2Φ/c²) for Φ = −GM/r, connecting geometry to Newtonian potential.

> **Misconception:** The coordinate r in the Schwarzschild metric is the distance from the centre measured by rulers, and t is the time on everyone's clock. Both are labels chosen for symmetry: r is defined so spheres have area 4πr², while proper radial distance is larger than coordinate differences; t is distant-clock time, while local stationary clocks tick slower by √(1 − r_s/r). Confusing coordinates with measurements manufactures paradoxes — for instance, claiming light "really" slows near the Sun because dr/dt < c, when every local measurement gives c. Invariant quantities first, coordinates second.

## Worked examples

**Example 1 — Clock rate and redshift at a white dwarf.** M = 2.0 × 10³⁰ kg, r = 5.8 × 10⁶ m. Compactness GM/rc² = 6.674 × 10⁻¹¹ × 2.0 × 10³⁰/(5.8 × 10⁶ × 9.0 × 10¹⁶) ≈ 2.56 × 10⁻⁴. Clock factor √(1 − 5.12 × 10⁻⁴) ≈ 0.999744. Over one distant year, the surface clock records about 0.000256 years less, roughly 2.2 hours less. Redshift z ≈ 2.56 × 10⁻⁴, an equivalent Doppler speed zc ≈ 77 km/s.

**Example 2 — Proper radial distance near the Sun.** Estimate the excess proper distance from r = R to r = 2R, R = 6.96 × 10⁸ m, r_s = 2.95 × 10³ m. For r much larger than r_s, 1/√(1 − r_s/r) ≈ 1 + r_s/2r, so the excess is ∫ (r_s/2r) dr from R to 2R, the integrand being a function of r: (r_s/2) ln 2 = 1477 × 0.693 ≈ 1024 m. Proper distance exceeds coordinate difference by about 1.0 km, a fraction 1.5 × 10⁻⁶. Small, and exactly the spatial-curvature contribution that doubles light deflection in Topic 7.

**Example 3 — Escape speed and compactness.** Newtonian escape speed at radius r is v_esc = √(2GM/r), so v_esc/c = √(r_s/r). At Earth's surface: √(8.87 × 10⁻³/6.371 × 10⁶) = √(1.39 × 10⁻⁹) ≈ 3.7 × 10⁻⁵, giving 11.2 km/s. At the neutron star surface: √(4.16/12) ≈ 0.59, escape at 0.59c in Newtonian language. The formula is not exact in general relativity, but v_esc/c approaching 1 as r approaches r_s signals where Newtonian intuition ends and horizon physics begins.

## Exercises

1. Compute the Schwarzschild radius of Jupiter (M = 1.898 × 10²⁷ kg) and GM/rc² at its surface (r = 6.991 × 10⁷ m).
2. A stationary clock sits at r = 4r_s from a compact mass. By what factor does it tick slow relative to a distant clock? What redshift z does its light show far away?
3. At what radius (in units of r_s) does a stationary clock tick at exactly half the distant rate?
4. Estimate the excess proper radial distance from Earth's surface to r = 2R_earth, using excess ≈ (r_s/2) ln 2 with r_s = 8.87 mm.
5. Radial light travel: using c dt = dr/(1 − r_s/r) ≈ (1 + r_s/r) dr, estimate the extra coordinate time for light to travel from the Sun's surface to Earth (distance 1.496 × 10¹¹ m, r_s = 2.95 km) compared with flat space. The integral is ∫ (r_s/r) dr/c with integrand a function of r. Comment on the size.
6. Inside a hollow spherical shell of mass M and radius R, the metric is flat but with a constant time rescaling: clocks inside tick at √(1 − 2GM/Rc²) relative to distant clocks. Explain why there is no tidal field inside yet clocks still differ, and give the factor for a shell with GM/Rc² = 0.010.

### Solutions

1. r_s = 2GM/c² = 2 × 6.674 × 10⁻¹¹ × 1.898 × 10²⁷/9.0 × 10¹⁶ ≈ 2.82 m. GM/rc² = r_s/2r = 2.82/(2 × 6.991 × 10⁷) ≈ 2.0 × 10⁻⁸.
2. Factor √(1 − 1/4) = √0.75 ≈ 0.866. Redshift 1 + z = 1/0.866 ≈ 1.155, so z ≈ 0.155.
3. √(1 − r_s/r) = 1/2 gives 1 − r_s/r = 1/4, so r_s/r = 3/4 and r = (4/3)r_s ≈ 1.33 r_s.
4. Excess ≈ (8.87 × 10⁻³/2) × 0.693 ≈ 3.1 × 10⁻³ m, about 3 mm over a coordinate distance of 6371 km.
5. Extra time = (r_s/c) ln(r_earth/R_sun) = (2950/3.00 × 10⁸) × ln(1.496 × 10¹¹/6.96 × 10⁸) = 9.83 × 10⁻⁶ × ln(215) = 9.83 × 10⁻⁶ × 5.37 ≈ 5.3 × 10⁻⁵ s, about 53 μs. Small against the 499 s travel time, but radar ranging measures far smaller delays; grazing paths give the full Shapiro effect of Topic 8.
6. Curvature (tidal field) inside the shell vanishes because the interior geometry is flat — geodesics there do not deviate. But the flat interior metric's time coefficient is a constant less than 1 when matched to exterior coordinates, so interior clocks tick uniformly slower than distant ones. Geometry can be flat yet clock rates offset: curvature measures variation, not overall rate. Factor √(1 − 0.020) ≈ 0.990.

## Essay prompts

1. Read the Schwarzschild metric as a physical document: for each coefficient, state what measurement it controls, what happens as M → 0 and as r → r_s, and which statements are coordinate artefacts versus invariants. Include the areal meaning of r.
2. The same metric describes Earth, the Sun, a white dwarf, and a neutron star, differing only in GM/rc². Trace clock rates, redshifts, and radial-distance excess across these four cases, and identify where weak-field approximations stop being adequate and why.
