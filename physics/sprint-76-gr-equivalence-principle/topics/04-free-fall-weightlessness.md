# Topic 4 — Free Fall, Weightlessness, and Orbits

Astronauts on the International Space Station float, and the standard explanation — "there's no gravity in space" — is flatly wrong. At the station's altitude of about 400 km, Earth's gravitational acceleration is about 8.7 m/s², nearly 90 percent of its surface value. If gravity were switched off, the station would fly away tangentially in a straight line. The astronauts float because they, the station, and everything in it are falling together around Earth, in the freely falling cabin of Topic 3, extended indefinitely by orbital motion. This topic makes that picture quantitative: weightlessness as continuous free fall, orbits as falling that keeps missing the ground, and the small tidal residuals that engineers call microgravity.

## Weight is a force from floors, not from gravity

What a person feels as weight, and what a scale measures, is the normal force from the supporting surface. Standing on Earth, the floor pushes up with force mg; your body compresses slightly, otoliths in the inner ear register the push, and you call it weight. In free fall — a dropped elevator, a parabolic aircraft arc, an orbiting station — no surface pushes, internal compression vanishes, and you feel weightless, even though gravity acts on every atom of your body exactly as usual. Gravity is unusual among forces in acting uniformly on all parts of a body in proportion to mass; that is why it produces no internal stress when unopposed, and why its presence is locally undetectable in free fall. A non-gravitational force, by contrast, acts at a surface or on charges, and internal stresses announce it.

## Orbits: falling around the world

Newton's cannonball thought experiment: fire a projectile horizontally from a high mountain, faster and faster. It falls toward Earth while moving sideways; at sufficient speed, Earth's surface curves away beneath it as fast as it falls, and it circles forever. The condition for a circular orbit at radius r is that gravity supply exactly the centripetal acceleration:

$$ v²/r = GM/r², \qquad v = √(GM/r) $$

At the station's radius r = 6.37 × 10⁶ + 0.40 × 10⁶ = 6.77 × 10⁶ m, v = √(3.99 × 10¹⁴/6.77 × 10⁶) = √(5.89 × 10⁷) ≈ 7.68 × 10³ m/s, about 7.7 km/s. The period T = 2πr/v = 2π × 6.77 × 10⁶/7.68 × 10³ ≈ 5540 s ≈ 92 minutes. In each second the station falls (1/2)(8.7)(1)² ≈ 4.35 m toward Earth while travelling 7.68 km sideways; Earth's surface drops away by the same 4.35 m over that distance (the sagitta of a circle: x²/2r = (7680)²/(2 × 6.77 × 10⁶) = 4.35 m). The numbers match because that is what an orbit is.

The equivalence principle's reading: the station is an inertial frame, locally. Experiments inside it — crystal growth, fluid physics, combustion — run without gravity's usual interference, not because gravity is absent but because it has been transformed away by free fall, exactly as Einstein's cabin promised.

## Microgravity: the tidal residue

"Zero gravity" is a misnomer twice over: gravity is present, and the residual accelerations inside the station are not zero. They are tidal. Across a 10 m module, the vertical tidal acceleration (Topic 3's gradient, now at orbital radius) is Δa ≈ 2g h/r with g = 8.7 m/s² and r = 6.77 × 10⁶ m: per metre, 2 × 8.7/6.77 × 10⁶ ≈ 2.6 × 10⁻⁶ m/s²; across 10 m, about 2.6 × 10⁻⁵ m/s², a few parts in a million of surface g — hence **microgravity**, typically 10⁻⁶ g levels near the station's centre of mass. Add atmospheric drag on the station (it must be reboosted periodically), crew movements, and machinery vibration, and the environment is quiet but not perfect. Precision experiments use drag-free satellites or drop towers to do better.

On Earth, free fall can be rented briefly: drop towers evacuate a shaft of 100 m or more, giving about 4.7 s of fall from 110 m (t = √(2 × 110/9.8) = 4.74 s), or roughly double with a catapult launch up and down. Parabolic aircraft flights give 20–30 s per arc. Sounding rockets give minutes. Each is Einstein's cabin with a time limit set by the ground's arrival.

## Free fall as the natural state

Step back. In Newtonian language, a body in free fall accelerates; standing still on the ground is the unaccelerated state. The equivalence principle inverts the intuition: the falling body is in inertial, unforced motion, following spacetime's natural path; the standing person is being accelerated upward by the floor, deviating from that path, and feels it as weight. An accelerometer makes the inversion concrete: it measures proper acceleration, the deviation from free fall. Sitting on a table it reads 9.8 m/s² upward. Dropped, it reads zero. In orbit it reads (nearly) zero. The device does not measure gravity at all — it measures pushes. That a single instrument reading zero defines inertial motion everywhere, near Earth or far from it, is the seed from which the geometric theory grows in Topic 8.

This also clarifies artificial gravity. A rotating station or an accelerating rocket produces proper acceleration, and occupants feel weight. By equivalence, no local experiment distinguishes that from a gravitational field — which is why rotating habitats are a legitimate engineering substitute, tides aside: across a habitat of radius 100 m rotating to give g at the rim, head-to-foot gravity difference is about 1.8/100 ≈ 2 percent, noticeable but tolerable.

The same reasoning explains the brief weightlessness at the top of a thrown ball's arc and the longer arcs of amusement rides: whenever the only force is gravity, occupants and vehicle share one acceleration and no pushes arise between them. It also explains why a freely falling lift is dangerous despite its occupants feeling fine — the danger is entirely in the stopping, when a non-gravitational force must remove the accumulated velocity in a short distance. Weightlessness is benign; the return of weight, suddenly and multiplied, is not. Orbital flight is simply free fall arranged so that the stopping never happens, the trajectory curving around the planet instead of intersecting it.

> **Misconception:** Astronauts float because they are beyond Earth's gravity. At 400 km altitude gravity is 8.7 m/s², 89 percent of surface value; the Moon, 60 times farther, is held firmly by the remaining gravity. Astronauts float because station and crew fall together. If the station could hover at 400 km on rocket thrust, the crew would feel nearly full weight — and need enormous fuel to do it.

## Worked examples

**Example 1 — Gravity at station altitude.** g(h) = g₀(R/(R+h))² = 9.80 × (6370/6770)² = 9.80 × 0.885 = 8.67 m/s². The station's occupants are in 0.885 g of gravitational field, transformed away by free fall.

**Example 2 — Parabolic flight.** An aircraft flies a ballistic arc with initial vertical speed 100 m/s (about 360 km/h upward component). Time to apex and back: t = 2 × 100/9.8 ≈ 20.4 s of weightlessness, reaching height v²/2g = 100²/19.6 ≈ 510 m above entry. Real parabolic flights achieve 20–30 s, matching this estimate; the aircraft engines thrust only to cancel drag, keeping the cabin in true free fall.

**Example 3 — Tidal drift inside the station.** An object released at rest 5 m "above" the station's centre of mass (farther from Earth) experiences tidal acceleration Δa ≈ 2.6 × 10⁻⁶ × 5 = 1.3 × 10⁻⁵ m/s² away from the centre. In 100 s it drifts (1/2)Δa t² = 0.5 × 1.3 × 10⁻⁵ × 10⁴ = 0.065 m, about 6.5 cm — slow, but visible, and the reason loose objects in orbit do not stay put indefinitely. (Orbital dynamics refines this estimate; the order of magnitude is right.)

## Exercises

1. Compute g at altitude 35,800 km (geostationary orbit radius 42,200 km from Earth's centre). A geostationary satellite's crew — if any — would feel what weight, and why?
2. A drop tower is 140 m tall. How long is the free-fall time from rest at the top, and what speed is reached at the bottom? Why evacuate the shaft?
3. An accelerometer in a lift reads 11.8 m/s² upward while the lift starts moving. What is the lift's acceleration, and in which direction? What does it read during cable-cut free fall?
4. A rotating habitat of radius 50 m must provide 9.8 m/s² at the rim. Find the angular velocity and rotation period. What fraction of g does a standing person's head (1.8 m inward) experience?
5. The Moon's orbit radius is 3.84 × 10⁸ m and period 27.3 days. Compute its centripetal acceleration and compare with GM/r² for Earth. Interpret in equivalence-principle language.
6. A satellite in circular orbit at 400 km altitude has period about 92 minutes. Using Kepler scaling T ∝ r^(3/2), estimate the period at 800 km altitude (r = 7170 km).

### Solutions

1. g = 9.80 × (6370/42200)² = 9.80 × 0.0228 = 0.223 m/s². The crew would feel weightless: satellite and crew are in free fall together, as in any orbit. The small g is exactly the centripetal acceleration of the orbit.
2. t = √(2 × 140/9.8) = 5.35 s; v = gt = 52 m/s. Evacuation removes air drag, which would otherwise decelerate the capsule relative to the experiment inside and spoil the free fall — drag is a non-gravitational force and cannot be transformed away.
3. Proper acceleration = g + a_lift (upward positive) when accelerating up: 11.8 = 9.8 + a, so a = 2.0 m/s² upward. In free fall it reads zero: no pushes, pure inertial motion.
4. ω = √(a/r) = √(9.8/50) = 0.443 rad/s; period = 2π/ω = 14.2 s (about 4.2 rpm). Head radius 48.2 m, acceleration ω² × 48.2 = 9.45 m/s², about 96 percent of rim value.
5. v = 2πr/T = 2π × 3.84 × 10⁸/(27.3 × 86400) = 1.02 × 10³ m/s. a = v²/r = 1.04 × 10⁶/3.84 × 10⁸ = 2.7 × 10⁻³ m/s². GM/r² = 3.99 × 10¹⁴/(3.84 × 10⁸)² = 2.7 × 10⁻³ m/s². The Moon is in continuous free fall toward Earth; an observer on the Moon is in a (tidally perturbed) inertial frame with respect to Earth's gravity, feeling only the Moon's own surface push.
6. T₂ = 92 × (7170/6770)^(3/2) = 92 × 1.090 = 100 minutes, approximately.

## Essay prompts

1. "Weightlessness is not the absence of gravity but the absence of pushes." Develop this claim using accelerometers, the space station, and the standing person, and explain what it implies about which state of motion is "natural."
2. Engineers speak of microgravity, not zero gravity. Explain the residual accelerations in an orbiting laboratory, estimate their size, and discuss why a drag-free satellite does better than a crewed station for precision physics.
