# Topic 5 — Spacetime Curvature and Tidal Effects

Stand in a freely falling lift and gravity vanishes — locally. Release two balls side by side inside it and they drift toward each other; release one above the other and they drift apart. No choice of frame removes this relative motion, because it is not an artefact of coordinates. It is **curvature**, measured directly. The previous sprint met these tidal effects as the limit of the equivalence principle; this topic promotes them to the definition of spacetime curvature, introduces the curvature tensor conceptually, and puts numbers on how curved spacetime actually is near familiar bodies. The headline: near Earth curvature is real but extraordinarily gentle, and that gentleness is why Newton worked for two centuries.

## Geodesic deviation: curvature you can measure

Take two nearby freely falling test bodies, separation vector ξ between them, both following geodesics. Their relative acceleration is governed by the **geodesic deviation equation**,

$$ d²ξ^{μ}/dτ² = −R^{μ}_{ναβ} U^{ν} ξ^{α} U^{β} $$

where U is the four-velocity of the reference body and R^{μ}_{ναβ} is the **Riemann curvature tensor**, built from second derivatives of the metric (and products of first derivatives). In words: relative acceleration equals curvature times separation. This is the four-dimensional version of meridians converging on a sphere, and it is the operational meaning of curvature: if initially parallel geodesics converge or diverge, spacetime is curved, and the rate measures how much.

Near a spherical mass the pattern is the familiar tidal one. Vertically separated bodies separate further, with relative acceleration (2GM/r³) ξ_vertical, because the lower body falls faster. Horizontally separated bodies converge, with relative acceleration −(GM/r³) ξ_horizontal, because their fall directions point slightly toward each other, toward the centre. The factors 2 and −1, and the trace 2 − 1 − 1 = 0, are not accidents: in vacuum the relevant contraction of the Riemann tensor vanishes, a first glimpse of the field equations of the next sprint. A freely falling cloud of particles is stretched radially and squeezed transversely, volume preserved to this order — the tidal deformation that raises ocean tides and, near compact objects, tears matter apart.

## The Riemann tensor, conceptually

In four dimensions the Riemann tensor has twenty independent components at each event. That number reflects a real physical richness: curvature can stretch in one plane while squeezing in another, and different observers moving differently slice the twenty components into "electric" (tidal) and "magnetic" parts differently, much as electric and magnetic fields mix between frames. Contractions of the Riemann tensor give the Ricci tensor and Ricci scalar, which the Einstein field equations tie directly to local energy and momentum; the remaining part, the Weyl tensor, describes tidal curvature in vacuum — the part present outside Earth, where no matter sits, yet geodesics still deviate. Gravitational waves are propagating Weyl curvature.

For this sprint, three facts suffice. First, curvature is a tensor: if all its components vanish in one coordinate system they vanish in all, so "spacetime is flat here" is a coordinate-independent statement, unlike "the metric coefficients look Minkowskian here." Second, curvature involves second derivatives of the metric, matching the equivalence-principle fact that first derivatives can always be transformed away at a point while second derivatives cannot. Third, curvature has units of inverse length squared, so its typical size defines a **curvature radius** R_curv ~ 1/√|R|; laboratories small compared with R_curv are "local" in the equivalence-principle sense, with tidal corrections of relative order (size/R_curv)².

## How curved is spacetime, in numbers?

Near Earth's surface the vertical tidal gradient is 2g/R ≈ 3.08 × 10⁻⁶ s⁻². Dividing by c² converts to curvature units: about 3.4 × 10⁻²³ m⁻², giving R_curv ≈ 1.7 × 10¹¹ m, roughly an astronomical unit. Across a 2 m human body the tidal acceleration is about 6 × 10⁻⁶ m/s², utterly imperceptible; across Earth itself it is the lunar and solar tides. At the Sun's surface the gradient is smaller, 7.9 × 10⁻⁷ s⁻², because the Sun's mass is spread over a huge radius: surface gravity is 28 times Earth's, yet spacetime there is more gently curved. Curvature tracks density and compactness, not surface gravity alone.

The scale changes violently for compact objects. A white dwarf of solar mass and radius 5800 km has tidal gradient about 1.37 s⁻², R_curv ≈ 2.6 × 10⁸ m; across 2 m the tidal acceleration is about 2.7 m/s², noticeable in principle. A neutron star of 1.4 solar masses and radius 12 km has gradient about 2.2 × 10⁸ s⁻² and R_curv ≈ 20 km, comparable to the star itself; tidal acceleration across 2 m is about 4.3 × 10⁸ m/s². No material body survives approach; even atoms are distorted. Conversely, a supermassive black hole of four million solar masses has such a large horizon that tidal acceleration across 2 m there is only about 1.3 × 10⁻³ m/s² — crossing is locally gentle, a fact that will matter in the black-hole sprint. Curvature, not mass alone, decides violence.

## Curvature and the Newtonian limit

Newtonian gravity also has tides, computed from gradients of Φ, and in weak fields the geodesic deviation equation reduces exactly to that Newtonian tidal tensor. The geometric theory therefore does not contradict the older one where the older one worked; it reinterprets the tidal tensor as curvature and extends it to light, clocks, and strong fields, where Newtonian language has no counterpart. The dimensionless measure of "how relativistic" a situation is, GM/rc², and the curvature radius together tell the practitioner which theory a problem needs: GM/rc² ≈ 7 × 10⁻¹⁰ at Earth's surface (Newton, with clock corrections for precision work), 2.1 × 10⁻⁶ at the Sun's surface (small but measurable corrections: light bending, perihelion shift), 0.17 at a neutron star (full general relativity, no shortcuts).

One more conceptual point: curvature is not located only where matter is. The tidal field outside Earth is Weyl curvature in vacuum, sourced by the mass interior but present where no matter sits, just as an electric field exists in empty space around a charge. Asking "where is the curvature that makes the Moon orbit?" has the same status as asking where the electric field around a charge resides: throughout the surrounding region, falling off with distance, carrying energy and momentum in the gravitational-wave case.

> **Misconception:** Spacetime curvature is strong wherever gravity feels strong. The Sun's surface gravity is 274 m/s² yet its tidal gradient, hence curvature, is smaller than Earth's, because curvature scales as M/r³, roughly mean density, while surface gravity scales as M/r². A related error is that curvature exists only inside matter. The region outside a planet is vacuum with nonzero Weyl curvature; orbiting bodies respond to curvature where they are, not to matter where it is. Finally, a freely falling observer does not feel curvature directly — only extended bodies and separated test masses reveal it, through relative acceleration.

## Worked examples

**Example 1 — Tidal drift in a falling lift.** Two balls are released 1.0 m apart horizontally in a freely falling lift near Earth's surface. Their relative acceleration toward each other is (GM/R³) × 1.0 m. Since GM/R² = g, GM/R³ = g/R = 9.81/6.371 × 10⁶ ≈ 1.54 × 10⁻⁶ s⁻², so relative acceleration ≈ 1.54 × 10⁻⁶ m/s². After 10 s of fall (a tall shaft), the separation shrinks by (1/2)(1.54 × 10⁻⁶)(100) ≈ 7.7 × 10⁻⁵ m, about 0.08 mm. Real, but demanding precise measurement — curvature near Earth is gentle.

**Example 2 — Curvature radius at a neutron star.** M = 2.8 × 10³⁰ kg, r = 1.2 × 10⁴ m. Tidal gradient 2GM/r³ = 2 × 6.674 × 10⁻¹¹ × 2.8 × 10³⁰/(1.728 × 10¹²) ≈ 2.16 × 10⁸ s⁻². Curvature components are of order gradient/c² ≈ 2.16 × 10⁸/9.0 × 10¹⁶ = 2.4 × 10⁻⁹ m⁻², so R_curv = 1/√(2.4 × 10⁻⁹) ≈ 2.0 × 10⁴ m, about 20 km. A 10 m laboratory is 5 × 10⁻⁴ of the curvature radius — geometrically local, though the tidal acceleration across it, gradient × 10 m ≈ 2.2 × 10⁹ m/s², is unsurvivable. Locality and safety are different questions.

**Example 3 — Ocean tide estimate.** The Moon's tidal gradient at Earth: 2GM_moon/d³ with M_moon = 7.35 × 10²² kg, d = 3.844 × 10⁸ m gives 2 × 6.674 × 10⁻¹¹ × 7.35 × 10²²/(5.68 × 10²⁵) ≈ 1.73 × 10⁻¹³ s⁻². Across Earth's diameter, 1.27 × 10⁷ m, the differential acceleration is about 2.2 × 10⁻⁶ m/s². Tiny against g, yet applied to oceans over hours it produces metre-scale tides — small curvature, large integrated effect, the recurring theme of this sprint.

## Exercises

1. Two balls are released 2.0 m apart vertically in free fall near Earth's surface. Find their relative acceleration and the change in separation after 3.0 s.
2. Compute the tidal gradient 2GM/r³ at the surface of the Moon (M = 7.35 × 10²² kg, r = 1.737 × 10⁶ m) and compare with Earth's 3.08 × 10⁻⁶ s⁻². Which surface has more curved spacetime?
3. A white dwarf has M = 2.0 × 10³⁰ kg, r = 5.8 × 10⁶ m. Compute GM/rc² and the tidal acceleration across a 2.0 m body at its surface.
4. Show that the vacuum tidal pattern (stretch 2, squeeze −1, −1, in units of GM/r³) preserves the volume of a small freely falling cloud to first order.
5. Estimate the curvature radius near Earth's surface from R_curv = c/√(tidal gradient), and the fractional tidal correction across a 100 m laboratory, of order (100/R_curv)².
6. A 10-solar-mass black hole has horizon radius about 29.5 km. Estimate the tidal gradient there using 2GM/r³ (M = 1.99 × 10³¹ kg) and the tidal acceleration across 2.0 m. Compare with the supermassive case in the text and explain the trend.

### Solutions

1. Relative acceleration = (2g/R) × 2.0 = 3.08 × 10⁻⁶ × 2.0 ≈ 6.2 × 10⁻⁶ m/s², separation growing. After 3.0 s: Δ = (1/2)(6.2 × 10⁻⁶)(9.0) ≈ 2.8 × 10⁻⁵ m, about 0.03 mm.
2. Gradient = 2 × 6.674 × 10⁻¹¹ × 7.35 × 10²²/(1.737 × 10⁶)³ = 9.81 × 10¹²/5.24 × 10¹⁸ ≈ 1.87 × 10⁻⁶ s⁻². Smaller than Earth's: spacetime at the Moon's surface is slightly less curved, despite the Moon being denser than the Sun, because Earth is denser still.
3. GM/rc² = 6.674 × 10⁻¹¹ × 2.0 × 10³⁰/(5.8 × 10⁶ × 9.0 × 10¹⁶) = 1.335 × 10²⁰/5.22 × 10²³ ≈ 2.6 × 10⁻⁴. Tidal gradient = 2GM/r³ ≈ 1.37 s⁻², so across 2.0 m the tidal acceleration is about 2.7 m/s².
4. Fractional length changes along the three axes after time t are (1/2)(2k)t², (1/2)(−k)t², (1/2)(−k)t² with k = GM/r³. Their sum, which gives fractional volume change to first order, is (1/2)(2k − k − k)t² = 0. Stretch in one direction is compensated by squeeze in the other two: vacuum curvature shears without compressing, to this order.
5. R_curv = 3.00 × 10⁸/√(3.08 × 10⁻⁶) = 3.00 × 10⁸/1.755 × 10⁻³ ≈ 1.7 × 10¹¹ m. Fractional correction ≈ (100/1.7 × 10¹¹)² ≈ 3.5 × 10⁻¹⁹. Local flatness is a superb approximation for laboratory mechanics; precision clocks, not rulers, detect terrestrial curvature first.
6. Gradient = 2 × 6.674 × 10⁻¹¹ × 1.99 × 10³¹/(2.95 × 10⁴)³ = 2.66 × 10²¹/2.57 × 10¹³ ≈ 1.0 × 10⁸ s⁻². Across 2.0 m: about 2.1 × 10⁸ m/s², lethal far outside the horizon. Horizon radius grows in proportion to M, so gradient at the horizon scales as M/M³ = 1/M²: bigger black holes are gentler at their horizons, hence the mild supermassive value.

## Essay prompts

1. Define spacetime curvature operationally, without pictures of bent sheets: what experiment, with what test bodies, measures it, and why can no change of frame or coordinates make the result vanish? Include the stretch–squeeze pattern and its volume property.
2. "Curvature tracks compactness, not surface gravity." Support this with the Earth, Sun, white dwarf, neutron star, and black-hole numbers of this topic, and discuss what it implies for where Newtonian gravity suffices and where it fails.
