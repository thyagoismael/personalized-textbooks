# Topic 1 — The Schwarzschild Radius and the Event Horizon

Compress the Earth to the size of a marble and something qualitative changes. Past a certain compactness, the geometry of spacetime itself is reorganised so that every possible future path from inside a certain surface leads further inward. Light emitted outward still moves locally at c, yet it never reaches the outside world. That surface is the **event horizon**, and the radius at which it sits for a non-rotating, uncharged mass is the **Schwarzschild radius**, found by Karl Schwarzschild in 1916, within months of Einstein publishing general relativity. This topic defines that radius, computes it for real objects, and separates what the horizon is — a causal boundary — from the popular image of a solid surface or a cosmic vacuum cleaner.

## A first estimate from escape velocity

Newtonian gravity already hints at the right scale. The escape speed from the surface of a spherical mass M of radius R is v_esc = √(2GM/R). Setting v_esc = c and solving for R gives

$$ R = 2GM/c² $$

This is exactly the Schwarzschild radius,

$$ r_s = 2GM/c² $$

The agreement is partly coincidence: Newtonian theory treats light as particles slowed by gravity, which is not how general relativity works, and the same Newtonian argument gives the wrong factor for light bending. But the combination GM/c² is the only length that can be built from G, M, and c, so any relativistic theory of gravity was bound to produce a critical radius of this order; general relativity fixes the factor of 2.

Numerically, r_s ≈ 2.95 km for one solar mass (M_sun = 1.99 × 10³⁰ kg), scaling strictly in proportion to mass: about 3 km per solar mass. A 10 M_sun black hole, typical of those born from collapsing stars, has r_s ≈ 29.5 km — a city-sized horizon containing ten Suns. The Earth would need to be squeezed to r_s ≈ 8.9 mm, roughly a marble. A 70 kg person corresponds to r_s ≈ 1.0 × 10⁻²⁵ m, ten orders of magnitude smaller than a proton; you are in no danger of being one. At the other extreme, Sagittarius A∗, the 4.3 × 10⁶ M_sun black hole at the centre of the Milky Way, has r_s ≈ 1.27 × 10⁷ km, about 0.085 AU, while M87∗, at 6.5 × 10⁹ M_sun, has r_s ≈ 1.9 × 10¹⁰ km, about 128 AU — wider than the orbit of Neptune, yet still tiny on galactic scales.

## The Schwarzschild geometry

For a spherical, non-rotating, uncharged mass, general relativity gives the Schwarzschild metric, which describes spacetime both outside a star and outside (and inside) a black hole:

$$ ds² = −(1 − r_s/r)c²dt² + dr²/(1 − r_s/r) + r²dΩ² $$

Here r is defined so that a sphere at coordinate r has area 4πr², t is the time kept by a distant observer, and dΩ² covers the angular directions. Far away, r much larger than r_s, the bracket is nearly 1 and spacetime is nearly flat, with small corrections that reproduce Newtonian gravity. As r approaches r_s, the coefficient of dt² falls to zero and the coefficient of dr² grows without bound. This looks like a breakdown of physics at r = r_s, and for years it was debated whether the horizon was a real singularity. It is not: it is a failure of these particular coordinates, like longitude at the North Pole. An infalling observer crosses r = r_s in finite proper time and, for a large black hole, notices nothing locally special. The true singularity, where curvature diverges and the theory stops making predictions, is at r = 0.

What is physically special about r = r_s is causal structure. Outside, light can move to larger or smaller r. At r = r_s, an outward light ray stays at constant r, generating the horizon. Inside, decreasing r becomes as unavoidable as moving forward in time is outside: every future-directed path — light, matter, a rocket at full thrust — goes to smaller r. That is the precise meaning of "nothing escapes": not a force overpowering engines, but no trajectory through spacetime leading out.

## Compactness: when is an object a black hole?

A useful dimensionless measure is the **compactness**, GM/(Rc²), comparing an object's actual radius R with its gravitational radius GM/c². For the Sun, GM/(Rc²) ≈ 2.1 × 10⁻⁶: gravity is a feeble correction to flat spacetime at its surface. A neutron star of 1.4 M_sun and radius 12 km has compactness about 0.17, already deeply relativistic. A black hole is the limit compactness = 1/2, reached when R = r_s. Between neutron stars and black holes there is no stable form of cold matter: above roughly 2–3 M_sun, no known pressure — not even neutron degeneracy pressure — can halt collapse, and the object must shrink through its own Schwarzschild radius.

Because r_s grows in proportion to M while volume grows as r_s³, the average density inside the horizon, M divided by (4/3)πr_s³, falls as 1/M². For a 10 M_sun black hole it is about 1.8 × 10¹⁷ kg/m³, comparable to nuclear density. For a 10⁹ M_sun black hole it is only about 18 kg/m³, less dense than air at sea level in this crude average sense. A supermassive black hole is therefore not "dense" in any everyday meaning; it is simply an enormous mass whose horizon is proportionally enormous. The density figure is only a bookkeeping device — inside the horizon there is no static volume to fill — but it correctly warns against picturing all black holes as ultra-compressed matter.

## How black holes form and grow

Stellar-mass black holes form when the core of a massive star, initially above roughly 20–25 M_sun, exhausts its fuel and collapses past the neutron-star limit, sometimes with a supernova ejecting the outer layers. Cygnus X-1, about 21 M_sun and the first widely accepted candidate in 1971, is such an object feeding from a companion star. Black holes then grow by accreting gas and merging, as gravitational-wave observations confirm. Supermassive black holes of 10⁶–10¹⁰ M_sun sit in most large galaxies; how their seeds grew so large so early is an open problem. Primordial black holes, from dense regions in the early universe, remain hypothetical. Once a horizon forms, the exterior is characterised almost entirely by mass, spin, and charge (Topic 4).

> **Misconception:** A black hole is a cosmic vacuum cleaner that sucks in everything around it, and the horizon is a hard surface you would crash into. Both are wrong. Far from the horizon, a black hole's gravity is ordinary: replace the Sun with a 1 M_sun black hole and Earth's orbit would not change at all, though we would freeze in the dark. Only within a few r_s do relativistic effects dominate. And the horizon is not a material surface; it is a one-way causal boundary. A falling observer crosses it without hitting anything, and only later — inevitably, but later — meets the singularity. The danger of a black hole is not suction but the impossibility of return once inside, plus tidal forces that depend strongly on mass, as the next topic shows.

## Worked examples

**Example 1 — Horizon size of a merger remnant.** A black hole of 30 M_sun has r_s = 30 × 2.95 km ≈ 88.6 km. Its horizon area is A = 4πr_s² = 4π × (8.86 × 10⁴ m)² ≈ 9.9 × 10¹⁰ m², about 99,000 km² — the area of a small country, enclosing thirty Suns. Doubling the mass would double r_s and quadruple the area, a scaling that becomes central in black hole thermodynamics.

**Example 2 — Squeezing the Earth.** Earth's mass is 5.97 × 10²⁴ kg, so r_s = 2 × 6.67 × 10⁻¹¹ × 5.97 × 10²⁴/(3.00 × 10⁸)² ≈ 8.9 × 10⁻³ m. The required average density is M/((4/3)πr_s³) ≈ 5.97 × 10²⁴/(2.9 × 10⁻⁶) ≈ 2.0 × 10³⁰ kg/m³, some 10²⁵ times the density of water. No material process on Earth comes close; stellar collapse achieves such densities only because gravity itself does the squeezing.

**Example 3 — Compactness of a neutron star.** For M = 1.4 M_sun, r_s = 1.4 × 2.95 ≈ 4.1 km. With an actual radius of 12 km, the compactness is GM/(Rc²) = r_s/(2R) = 4.1/24 ≈ 0.17. The surface escape speed in the Newtonian estimate is √(2GM/R) = c√(r_s/R) = c√(4.1/12) ≈ 0.59c. General relativity corrects the details, but the message stands: neutron stars are already a substantial fraction of the way to being black holes, which is why they are such good laboratories for strong gravity.

## Exercises

1. Compute r_s for a black hole of 15 M_sun, and for one of 10⁸ M_sun, in km and in AU respectively (1 AU = 1.50 × 10⁸ km).
2. What mass of black hole has r_s = 1 m? Express it in kg and in Earth masses (M_earth = 5.97 × 10²⁴ kg).
3. The Moon's mass is 7.34 × 10²² kg. Compute its Schwarzschild radius and compare with the size of an atom (about 10⁻¹⁰ m).
4. A neutron star has M = 2.0 M_sun and R = 11 km. Find r_s, the compactness GM/(Rc²), and the Newtonian escape speed as a fraction of c.
5. Show that the average density inside the horizon scales as 1/M², and evaluate it for M = 10⁶ M_sun using the 10 M_sun value 1.8 × 10¹⁷ kg/m³.
6. If the Sun were replaced by a black hole of the same mass, which of these would change for Earth: orbital period, seasons, sunlight, tidal forces from the central mass? Justify each briefly.

### Solutions

1. r_s scales as 2.95 km per solar mass: 15 M_sun gives 44 km. For 10⁸ M_sun, r_s = 2.95 × 10⁸ km ≈ 2.0 AU. Even a hundred-million-solar-mass horizon is only about the size of the inner Solar System.
2. Inverting r_s = 2GM/c² gives M = r_sc²/(2G) = 1 × 9.00 × 10¹⁶/(2 × 6.67 × 10⁻¹¹) ≈ 6.7 × 10²⁶ kg, about 113 Earth masses, or roughly a third of Jupiter's mass compressed into a metre-wide horizon.
3. r_s = 2 × 6.67 × 10⁻¹¹ × 7.34 × 10²²/9.00 × 10¹⁶ ≈ 1.1 × 10⁻⁴ m, about 0.11 mm. That is a million times larger than an atom, yet still a speck: everyday masses have absurdly small Schwarzschild radii.
4. r_s = 2.0 × 2.95 = 5.9 km. Compactness = r_s/(2R) = 5.9/22 ≈ 0.27, more than half the black-hole value 0.5. Escape speed ≈ c√(r_s/R) = c√(5.9/11) ≈ 0.73c. Such a star is close to the maximum mass for neutron stars.
5. Density ≈ M/r_s³ and r_s ∝ M, so density ∝ M/M³ = 1/M². Going from 10 to 10⁶ M_sun multiplies M by 10⁵, dividing density by 10¹⁰: 1.8 × 10¹⁷/10¹⁰ = 1.8 × 10⁷ kg/m³, still dense but far below nuclear density.
6. Orbital period: unchanged, since it depends only on the central mass and distance. Seasons: the axial tilt and orbit are unchanged, so the geometry of seasons persists but with no sunlight they become meaningless temperature cycles. Sunlight: gone, apart from any faint accretion glow. Tides from the central mass: unchanged at Earth's distance, where the field is the same as the Sun's. A black hole is gravitationally unremarkable from far away.

## Essay prompts

1. The Newtonian escape-velocity argument gives the exact Schwarzschild radius yet is conceptually wrong. Explain what the correct relativistic meaning of the horizon is, why the Newtonian argument still lands on the right formula, and give one prediction where the two pictures differ.
2. "A supermassive black hole can have an average density below that of air." Explain this statement, its limitations, and what it teaches about the difference between mass, density, and compactness in deciding whether an object is a black hole.
