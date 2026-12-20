# 2. Gravitational Field and Acceleration Due to Gravity

A bathroom scale in an equatorial town, a dropped tool, a satellite at 400 km: all respond to the same quantity, the local acceleration due to gravity. Weighing yourself measures a force; dividing by your mass gives a property of the place, not of you. That place-property is the gravitational field. Once you can compute it at any distance, weight, free fall, and orbit speed all become arithmetic.

## Definition

The **gravitational field** g at a point is the gravitational force per unit mass placed there: g = F/m, a vector pointing toward the attracting mass. Its units are N/kg, identical to m/s² — which is why field strength and free-fall acceleration are the same number. For a spherically symmetric body of mass M, at distance r from its centre, outside the body (r ≥ R):

$$g(r) = G M / r² = μ / r², \quad \text{directed toward the centre}$$

The test mass cancels. A 1 kg bolt and a 400-tonne station at the same r fall with the same acceleration. This cancellation — gravitational mass equals inertial mass — is an empirical fact of extraordinary precision, and Einstein built general relativity on it. In Newtonian terms just use it: acceleration in free fall does not depend on the falling object's mass (air resistance aside; drag does depend on shape and mass, which is why a feather differs from a bolt in air but not in vacuum).

Constants as before: G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg, R_E = 6.37×10⁶ m, μ_E = 3.984×10¹⁴ m³/s².

## g at the surface and above it

At r = R_E: g = 3.984×10¹⁴ / (6.37×10⁶)² ≈ 9.82 m/s². Measured values run 9.78 (equator) to 9.83 (poles) because Earth bulges and rotates; 9.81 is the standard average. Our 9.82 from rounded inputs is fine.

Above the surface, write r = R_E + h for altitude h. Then g(h) = μ_E/(R_E + h)². For small h compared with R_E, a useful approximation: g decreases by about 2h/R_E as a fraction — roughly 0.03% per kilometre, or 0.003 m/s² per km. A 1% drop needs h ≈ 32 km. Airliner altitude (10 km) changes g by 0.3%; nobody's luggage gets measurably lighter.

| Altitude h | r (km) | g (m/s²) | Fraction of surface g |
|---|---|---|---|
| 0 | 6370 | 9.82 | 1.00 |
| 10 km | 6380 | 9.79 | 0.997 |
| 100 km | 6470 | 9.52 | 0.97 |
| 400 km (station) | 6770 | 8.69 | 0.89 |
| 1000 km | 7370 | 7.34 | 0.75 |
| 35,793 km (geostationary) | 42,164 | 0.224 | 0.023 |
| 384,000 km (Moon distance) | 384,000 | 0.0027 | 0.00028 |

Read the 400 km row until it sticks: gravity there is 89% of surface gravity. Orbit is not escaping gravity; it is falling under nearly full gravity while moving sideways fast enough to keep missing the ground (Topic 4). The Moon, 60 Earth radii away, still accelerates toward Earth at 0.0027 m/s² — small, but applied every second for a month it curves the Moon's path into a closed orbit.

## Inside Earth, and the shell theorem

What if r is less than R_E, down a hypothetical shaft? Only the mass inside radius r pulls net-ward; the spherical shell outside r contributes zero net force at interior points. This is the **shell theorem**, a consequence of inverse-square geometry. For a uniform-density Earth, enclosed mass scales as r³, so g(r) = μ_E r / R_E³ inside: g falls linearly to zero at the centre. At r = R_E/2, g ≈ 4.91 m/s². Real Earth is denser at the core, so real g stays near 10 m/s² deep down before falling; the uniform model is the right first picture and the wrong final number. At the centre, pulls cancel by symmetry: weightless, and also crushed by pressure — do not confuse the two.

The shell theorem also justifies Topic 1's point-mass treatment: outside a spherical body, g = μ/r² as if all mass were central, whatever the internal layering.

## Weight, mass, and apparent weight

**Mass** (kg) is inertia and gravitational charge; it does not change with location. **Weight** (N) is the gravitational force m·g and does change: 80 kg weighs 786 N on Earth, about 130 N on the Moon (g_Moon = GM_M/R_M² = 6.674×10⁻¹¹ × 7.35×10²²/(1.74×10⁶)² ≈ 1.63 m/s²), about 298 N on Mars (3.73 m/s²). A scale measures the normal force pushing up on you — **apparent weight**. In an accelerating lift, apparent weight is m(g + a) going up, m(g − a) going down; in free fall, a = g and apparent weight is zero though gravity is fully present. That is the astronaut situation exactly. Engineering consequence: structures on the Moon carry one sixth the static load for the same mass, but inertia in collisions and braking is unchanged. Designing by weight alone, forgetting mass, breaks things.

## Worked example 1: g at station altitude, two ways

h = 400 km, r = 6.77×10⁶ m. Direct: g = 3.984×10¹⁴/(6.77×10⁶)² = 3.984×10¹⁴/4.58×10¹³ ≈ 8.69 m/s². Ratio method: g/g_surface = (R_E/r)² = (6370/6770)² ≈ 0.885; 0.885 × 9.82 ≈ 8.69 m/s². The ratio method is faster and less error-prone when surface g is known. Limiting check: h → 0 gives ratio 1; h = R_E (r = 2R_E) gives 1/4, g ≈ 2.45 m/s². Both sane.

## Worked example 2: weighing Earth

From g = G M_E/R_E², solve M_E = g R_E²/G = 9.81 × (6.37×10⁶)² / 6.674×10⁻¹¹ ≈ 5.96×10²⁴ kg. This is how Earth's mass was first found once G was measured in a lab (Cavendish, 1798): measure g with a pendulum, R_E by surveying, G by torsion balance, and the planet's mass follows. Mean density: M_E/(4πR_E³/3) ≈ 5510 kg/m³, far above surface rock (~2700 kg/m³) — direct evidence for a dense iron core, obtained without digging. That is the style of inference this subject rewards: three measurable numbers, one unmeasurable conclusion.

> **Misconception:** "g = 9.81 everywhere; altitude and planet do not matter, and heavier objects fall faster." All three clauses fail. g falls as 1/r² above the surface, is 1.63 m/s² on the Moon and 3.73 on Mars, and free-fall acceleration is independent of the falling mass. What heavier objects do is experience more force and more air-drag resistance relative to... no: drag depends on area and speed, so a dense heavy object is less slowed by air. In vacuum, hammer and feather land together, as demonstrated on the Moon in 1971.

## Exercises

1. Compute g at altitude 1000 km using the ratio method. What fraction of surface g is it?
2. At what altitude is g exactly half its surface value? Give r and h in km.
3. Compute g on the Moon from M_M = 7.35×10²² kg, R_M = 1.74×10⁶ m. What does a 80 kg person weigh there?
4. A planet has twice Earth's mass and twice Earth's radius. What is its surface g? Its mean density relative to Earth?
5. Using the uniform-Earth model, compute g at depth 1000 km (r = 5370 km). State why the real value differs.
6. An 80 kg person rides a lift accelerating upward at 2.0 m/s². What does the scale read, in newtons and in "kg equivalent"? Repeat for downward acceleration 2.0 m/s², and for free fall.
7. Jupiter: M = 1.90×10²⁷ kg, R = 6.99×10⁷ m (cloud tops). Compute g there. Why is it only about 2.6 times Earth's despite 318 times the mass?
8. A satellite is at r = 3R_E from Earth's centre. Compute g there. If it were released from rest (no sideways velocity), describe its motion qualitatively.

## Solutions

1. Ratio (6370/7370)² ≈ 0.747. g ≈ 0.747 × 9.82 ≈ 7.34 m/s², about 75%.
2. (R_E/r)² = 1/2 gives r = √2 R_E ≈ 9010 km; h ≈ 9010 − 6370 ≈ 2640 km.
3. g = 6.674×10⁻¹¹ × 7.35×10²²/(1.74×10⁶)² ≈ 1.62–1.63 m/s². Weight ≈ 80 × 1.63 ≈ 130 N.
4. g ∝ M/R²: factor 2/4 = 1/2, so g ≈ 4.91 m/s². Density ∝ M/R³: factor 2/8 = 1/4 of Earth's.
5. g = 9.82 × (5370/6370) ≈ 8.28 m/s² in the uniform model. Real Earth concentrates mass in the core, so enclosed mass at that depth is a larger fraction than uniform; real g there is higher, near 10 m/s².
6. Up: m(g+a) = 80 × 11.81 ≈ 945 N, scale shows ≈ 96 kg. Down: 80 × 7.81 ≈ 625 N, ≈ 64 kg. Free fall: 0 N, scale reads zero; gravity still acts at 9.81 m/s² on person and lift alike.
7. g = 6.674×10⁻¹¹ × 1.90×10²⁷/(6.99×10⁷)² ≈ 26.0 m/s². Because g ∝ M/R² and R is about 11 times Earth's: 318/121 ≈ 2.6. Radius punishes as hard as mass rewards.
8. g = 9.82/9 ≈ 1.09 m/s² toward Earth. Released from rest it falls straight in, accelerating, reaching the surface (ignoring air) at high speed — it does not orbit. Orbit requires sideways velocity, Topic 4.

## Essay prompts

1. Explain to a shopkeeper why astronauts float even though gravity at their altitude is 89% of surface gravity. Use the falling-lift picture and one number.
2. Cavendish "weighed Earth" without leaving a laboratory. Reconstruct the chain of measurements and say which link limits the precision, and why.
3. A Moon base engineer sizes a crane by Earth weight ratings and a vehicle brake by Earth stopping tests. Which is safe, which is dangerous? Separate mass from weight in your answer.

## Summary

The gravitational field g = F/m = μ/r² outside a spherical body points to its centre and equals free-fall acceleration, independent of the falling mass. Surface g ≈ 9.82 m/s² from our constants; at 400 km it is 8.69, at geostationary radius 0.224, at the Moon's distance 0.0027 m/s². Inside a uniform sphere g falls linearly to zero at the centre (shell theorem). Weight m·g varies with place; mass and inertia do not; apparent weight is the normal force and vanishes in free fall.

What you can now do: compute g at any altitude or on any planet from M and R, convert between mass, weight, and apparent weight, and weigh a planet from surface measurements.

Forward link: Topic 3 integrates g along a path to get potential energy; the field idea returns for electric fields in electromagnetism, where charge replaces mass.
