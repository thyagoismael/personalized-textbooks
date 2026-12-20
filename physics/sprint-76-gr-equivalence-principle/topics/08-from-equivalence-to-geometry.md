# Topic 8 — From Equivalence to Curved Spacetime

The equivalence principle is a doorway, not the house. It tells us that locally gravity disappears in free fall, that clocks measure potential, and that light bends — but it does not tell us how much spacetime curves around a given mass, or how that curvature evolves. Einstein spent 1907 to 1915 crossing from the elevator to the full theory. This closing topic sketches that crossing: geodesics as the paths of free fall, tidal effects as curvature, the factor-of-two lesson in light deflection showing where equivalence alone runs out, and the predictions that belong to general relativity proper. It is a map of the territory the next sprints will enter.

## Geodesics: free fall as straightest path

If a freely falling cabin is an inertial frame, then falling bodies move inertially: they follow the straightest possible paths — **geodesics** — of a four-dimensional spacetime whose geometry is influenced by mass and energy. A planet orbiting the Sun is not being pulled; it is moving straight ahead through curved spacetime, and the curvature of the geometry makes its path close around the Sun. A person standing on Earth is not at rest in the natural sense; the floor accelerates them away from their geodesic, which is why they feel weight. The slogan of the theory, in John Wheeler's compression: spacetime tells matter how to move; matter tells spacetime how to curve.

The geodesic picture explains universality automatically. A geodesic is a property of geometry and initial conditions only; it cannot depend on what the falling body is made of, any more than a straight line on a map depends on the ink. WEP stops being a coincidence and becomes a tautology of the framework — which is exactly the kind of explanation Einstein wanted in 1907. It also explains why gravity cannot be shielded: you cannot block geometry.

## Tides are curvature

What cannot be transformed away is the relative acceleration of neighbouring geodesics: tidal effects. Two balls dropped side by side converge (Topic 3, Exercise 3); two balls dropped one above the other separate, because the lower falls faster. In geometric language, initially parallel geodesics converge or diverge where spacetime is curved, just as lines of longitude, parallel at the equator, converge at the poles on a sphere. The quantitative object is the curvature tensor, and tidal acceleration is its direct measurement: Δa ≈ (curvature) × (separation). Near Earth the vertical tidal gradient 2g/R ≈ 3.1 × 10⁻⁶ s⁻² corresponds to a curvature radius of order c/√(gradient) ≈ 3.00 × 10⁸/1.76 × 10⁻³ ≈ 1.7 × 10¹¹ m — spacetime near Earth is curved, but very gently, which is why Newton works so well. Near a neutron star or black hole the curvature radius shrinks to kilometres and Newton fails completely.

This gives the precise meaning of "local" in the equivalence principle: a laboratory is local if it is small compared with the curvature radius, so geodesic deviation across it is negligible at the precision of interest.

## Where equivalence runs out: light deflection

The elevator predicts light bends in a gravitational field, but how much? A naive equivalence-only calculation — treating light as falling with acceleration g while crossing, like a projectile at speed c — gives, for a ray grazing the Sun, a deflection of 2GM/(Rc²) ≈ 4.2 × 10⁻⁶ rad ≈ 0.87 arcseconds. Einstein himself published this value in 1911. The full theory of 1915 predicts exactly twice as much:

$$ θ = 4GM/(Rc²) ≈ 1.75 arcseconds for the Sun $$

The extra factor comes from curvature of space itself, not just the clock-rate (time) effects the elevator captures. In weak fields, half the deflection is attributable to time curvature (the redshift physics of Topics 5–6) and half to spatial curvature, which no elevator argument can supply because the cabin is too small to reveal how space is curved on large scales. The 1919 eclipse expeditions measured a deflection near the larger value, making Einstein famous and demonstrating that equivalence, while necessary, is not sufficient: the field equations that determine the geometry are additional, testable content.

Similarly, Mercury's perihelion advances by 43 arcseconds per century beyond Newtonian perturbations — a pure general-relativity effect with no elevator derivation — and gravitational waves, ripples of curvature propagating at c, were detected directly in 2015, a century after prediction. Each belongs to the dynamics of geometry, beyond the kinematics of equivalence.

## The weak-field picture assembled

For slow motion in weak fields, everything in this sprint condenses into one line: a clock's rate, and hence proper time along a path, is governed by

$$ dτ ≈ dt (1 + Φ/c² − v²/2c²) $$

with Φ negative in a potential well. Bodies in free fall follow paths extremising the accumulated proper time ∫dτ — the geodesic principle in workable form. Check it against Newton: extremising ∫(1 + Φ/c² − v²/2c²)dt is equivalent to extremising ∫(v²/2 − Φ)dt, Hamilton's principle for a particle in potential Φ, giving acceleration −∇Φ. Newtonian gravity is recovered as the limit where clock-rate effects dominate and spatial curvature is negligible. The elevator, redshift, GPS, and orbits all sit inside this formula; the next sprints unpack the geometry behind it.

The road ahead divides naturally. One branch develops the geometry properly: metrics, geodesics, curvature, and the field equations linking curvature to energy and momentum. Another branch applies the finished theory: black holes, cosmology, gravitational waves. Both branches lean constantly on this sprint's foundation, because every calculation begins by choosing a local freely falling frame where special relativity holds, then accounting for how those frames patch together across curved spacetime. The elevator never disappears from the theory; it becomes the local patch.

> **Misconception:** General relativity says gravity is "just" curved spacetime, so the equivalence principle was merely a stepping stone that can now be discarded. The principle remains the theory's foundation and its most precisely tested component: any future theory, quantum gravity included, must reproduce universality of free fall to 10⁻¹⁵ and clock universality to 10⁻¹⁸ in the appropriate limit. Geometry was built to explain equivalence, not to replace it.

## Worked examples

**Example 1 — Solar deflection numbers.** GM_sun = 1.33 × 10²⁰ m³/s², R_sun = 6.96 × 10⁸ m. θ_GR = 4GM/(Rc²) = 4 × 1.33 × 10²⁰/(6.96 × 10⁸ × 9.0 × 10¹⁶) = 5.32 × 10²⁰/6.26 × 10²⁵ = 8.5 × 10⁻⁶ rad. Convert: 8.5 × 10⁻⁶ × 206265 arcsec/rad = 1.75 arcseconds. The equivalence-only value is half: 0.87 arcseconds. Modern radio interferometry confirms the full value to about 10⁻⁴ of itself.

**Example 2 — Curvature radius near Earth.** Vertical tidal gradient = 2g/R = 3.08 × 10⁻⁶ s⁻². Curvature components are of order gradient/c² = 3.08 × 10⁻⁶/9.0 × 10¹⁶ = 3.4 × 10⁻²³ m⁻², so curvature radius = 1/√(3.4 × 10⁻²³) ≈ 1.7 × 10¹¹ m, about one astronomical unit. A laboratory of size 10 m samples a fraction 10/1.7 × 10¹¹ ≈ 6 × 10⁻¹¹ of the curvature radius: exquisitely local, as Topic 3 required.

**Example 3 — Proper time on a GPS satellite.** Combine the formula: dτ/dt ≈ 1 + Φ/c² − v²/2c². Relative to ground, ΔΦ/c² = +5.3 × 10⁻¹⁰ and −v²/2c² = −0.83 × 10⁻¹⁰ (ground rotation contributes a far smaller term). Net fractional rate +4.5 × 10⁻¹⁰, matching Topic 6's 38.5 μs/day. One formula, both effects, no separate "GR correction" and "SR correction" in the underlying geometry.

## Exercises

1. Compute the light-deflection angle for a ray grazing Earth (use θ = 4GM/Rc², GM = 3.99 × 10¹⁴ m³/s², R = 6.37 × 10⁶ m) in radians and arcseconds. Why is this not measured directly?
2. Two geodesics near Earth: balls dropped 1 m apart vertically. Estimate their relative acceleration and separation change after 2 s of fall (ignore the ground).
3. Show from dτ ≈ dt(1 + Φ/c² − v²/2c²) that a clock at rest at Earth's surface ticks slow relative to a distant clock by 7.0 × 10⁻¹⁰, and a clock moving at 7.7 km/s in low orbit has an additional kinematic term. Compute that term.
4. Why can gravity not be shielded, in the geodesic picture? Contrast with electrostatic shielding.
5. Mercury's anomalous perihelion advance is 43 arcseconds per century; Mercury's orbital period is 88 days. How many orbits per century, and what is the advance per orbit in arcseconds and radians?
6. A neutron star has GM/Rc² = 0.17. Estimate its curvature radius order of magnitude from R/√(GM/Rc²) or similar reasoning, and comment on whether a 10 m laboratory on its surface is "local."

### Solutions

1. θ = 4 × 3.99 × 10¹⁴/(6.37 × 10⁶ × 9.0 × 10¹⁶) = 1.60 × 10¹⁵/5.73 × 10²³ = 2.8 × 10⁻⁹ rad = 5.7 × 10⁻⁴ arcseconds. Far too small for direct optical measurement against atmospheric and instrumental effects; satellite geodesy and radio links measure related effects instead.
2. Relative acceleration = tidal gradient × separation = 3.1 × 10⁻⁶ × 1 = 3.1 × 10⁻⁶ m/s², lower ball pulling away. After 2 s, Δseparation = (1/2)(3.1 × 10⁻⁶)(4) = 6.2 × 10⁻⁶ m, about 6 μm.
3. Φ/c² = −GM/Rc² = −7.0 × 10⁻¹⁰ (Topic 6), so dτ/dt = 1 − 7.0 × 10⁻¹⁰ at rest. Kinematic term v²/2c² = (7.7 × 10³)²/(1.8 × 10¹⁷) = 3.3 × 10⁻¹⁰. In low orbit the potential term is slightly less negative than at the surface while the kinematic term adds slowing; the net is a small loss relative to ground clocks, opposite in sign to GPS — a known result for low-orbit clocks.
4. Free fall follows geodesics of the geometry; there is no gravitational "charge" to cancel with an opposite charge, because mass-energy is always positive and geometry is not a field in space that a conductor can terminate. Electrostatic shielding works because charges of both signs exist and rearrange to cancel fields inside a conductor. No negative mass-energy reservoir exists to do the analogous job.
5. Orbits per century = 100 × 365.25/88 ≈ 415. Advance per orbit = 43/415 ≈ 0.104 arcseconds = 0.104/206265 ≈ 5.0 × 10⁻⁷ rad per orbit. Tiny per orbit, cumulative and precisely measured over centuries.
6. Curvature radius ~ R/√(0.17) ≈ 12 km/0.41 ≈ 29 km, order tens of kilometres. A 10 m laboratory is 10/29000 ≈ 3 × 10⁻⁴ of the curvature radius: local for most purposes, though tidal acceleration across it, gradient ~ 2g/R with g ≈ GM/R² enormous, would be physically violent — locality is about geometry, survivability is another matter. (Surface g for the neutron star: GM/R² = 0.17c²/R = 0.17 × 9.0 × 10¹⁶/1.2 × 10⁴ ≈ 1.3 × 10¹² m/s².)

## Essay prompts

1. "Spacetime tells matter how to move; matter tells spacetime how to curve." Unpack both halves, identifying which half the equivalence principle supplies and which half required the field equations, with light deflection as your example.
2. Trace one thread through the whole sprint: from m_g = m_i, through the elevator, to geodesics. At each step, state what was explained that the previous step left as coincidence.
