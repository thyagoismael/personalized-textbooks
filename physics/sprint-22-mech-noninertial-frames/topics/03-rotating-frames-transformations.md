# 3. Rotating Frames: Position and Velocity Transformation

Sit at the centre of a merry-go-round and throw a ball straight at a friend sitting on the rim. In the ground frame the ball travels in a straight line at constant velocity, as it must. In your rotating frame its path curves sideways and it misses. Nothing touched it. The curve is the price of describing straight motion with turning axes. This topic builds the transformation rules — how position, velocity, and acceleration in a rotating frame relate to the inertial values — from which every rotating-frame fictitious force in Topics 4–6 follows by algebra, with no new physics.

## The rotating basis

Let S be inertial, with fixed unit vectors. Let S' rotate with **angular velocity** vector **Ω**: its magnitude is the rotation rate in rad/s, its direction is along the rotation axis by the right-hand rule (fingers curl with rotation, thumb gives **Ω**). Earth: **Ω** points from south pole to north pole, magnitude 7.292×10⁻⁵ rad/s. A turntable spinning counterclockwise seen from above has **Ω** pointing up.

The key fact: a unit vector **e** fixed in the rotating frame changes in S at the rate

$$de/dt = Ω × e$$

because its tip moves in a circle: speed Ω times radius factor sin of the angle between **e** and the axis, direction perpendicular to both. This one formula, applied to each basis vector, generates everything. For any vector **Q** written in rotating components, its time derivative in S is

$$(dQ/dt)_S = (dQ/dt)_S' + Ω × Q$$

where the first term differentiates only the components, as an observer in S' would, and the second accounts for the axes turning under the components. This is the **transport theorem**. Memorise its shape; the rest of the sprint is applications.

## Position and velocity

Take origins coincident for now (a frame origin moving separately adds Topic 2's terms). Position is the same vector in both frames: **r** is **r**; only its components differ. Apply the transport theorem with **Q** = **r**:

$$v_S = v' + Ω × r$$

where **v'** is velocity measured in the rotating frame. The term **Ω** × **r** is the velocity of the point of the rotating frame that coincides with the particle — the "carried along" velocity. At Earth's equator, a person standing still has **v'** = 0 but **v**_S = **Ω** × **r** with magnitude 465 m/s eastward. A satellite's ground-relative velocity and its inertial velocity differ by exactly this term, which is why launch sites near the equator get a free eastward boost: the rocket starts with **Ω** × **r** already in hand.

Check with the merry-go-round: Ω = 0.50 rad/s, friend at r = 4.0 m. Their inertial speed is Ωr = 2.0 m/s tangential. You throw the ball radially outward at 6.0 m/s in your frame; its inertial velocity is 6.0 radial plus, at the rim point, the frame's tangential contribution growing as it moves out. The ball goes straight in S; your friend rotates away from the line; in S' the ball curves backward relative to rotation. The miss distance is computable, and Exercise 3 does it.

## Acceleration: where the three forces come from

Differentiate the velocity relation once more, applying the transport theorem to each term. With **Ω** possibly changing (angular acceleration **Ω**-dot, written α here as a vector):

$$a_S = a' + 2 Ω × v' + Ω × (Ω × r) + α × r$$

where α = d**Ω**/dt. Move terms: m**a'** = **F**_real − 2m **Ω** × **v'** − m **Ω** × (**Ω** × **r**) − m α × **r**. The three subtracted terms are, in order, the **Coriolis force** (Topic 5), the **centrifugal force** (Topic 4), and the **Euler force** (Topic 6). Note their dependencies: Coriolis needs velocity in the rotating frame; centrifugal needs position; Euler needs changing rotation. A particle at rest in S' feels only centrifugal (and Euler if spin changes). A particle at the origin moving in S' feels only Coriolis.

Why the factor 2 in Coriolis? One **Ω** × **v'** comes from the rotating components of **v'** turning; the other from **Ω** × **r** changing as **r** changes by **v'**. Two distinct geometric effects, equal size. Students who derive 1 instead of 2 have dropped one; now you know where to look.

## Worked example 1: velocity transformation on Earth

An aircraft at the equator flies east at 250 m/s relative to the ground. Its inertial speed is 250 + 465 = 715 m/s. Flying west at 250 m/s relative to ground, inertial speed is 465 − 250 = 215 m/s eastward still. Flying north at 250 m/s, inertial velocity is the vector sum: 465 east and 250 north, magnitude √(465² + 250²) ≈ 528 m/s. None of this affects the passengers, because air, aircraft, and ground share the rotation; it matters for inertial navigation, which integrates in S and must subtract **Ω** × **r** to report ground speed, and for orbit insertion, where inertial speed is what counts.

## Worked example 2: a point on a turntable

A turntable rotates at Ω = 1.2 rad/s about vertical. A coin sits fixed on it at r = 0.30 m. In S': **v'** = 0, **a'** = 0. In S: v = Ωr = 0.36 m/s tangential; a = Ω²r = 1.44 × 0.30 ≈ 0.43 m/s² toward the centre. The acceleration formula: **a**_S = 0 + 0 + **Ω** × (**Ω** × **r**) + 0. The double cross product points inward with magnitude Ω²r, as required. In S', friction inward (real) plus centrifugal outward mΩ²r (fictitious) sum to zero, matching **a'** = 0. If friction were absent, the coin would slide outward in S' while moving straight in S; both descriptions are the same event.

> **Misconception:** "Velocity in the rotating frame is just the inertial velocity with components relabelled." No. Components relabelling is a rotation of axes at one instant; velocity also involves how position changes, and the axes move between instants. The extra **Ω** × **r** term is exactly that motion. Forgetting it is how people conclude a GEO satellite is stationary in inertial space (it is not; it moves at 3.07 km/s) or that a person at the equator is at rest in every sense that matters for launching rockets.

## Conventions that prevent sign errors

Fix these habits now. One: **Ω** direction by right-hand rule, always, before any cross product. Two: write fictitious forces as they appear in m**a'** = **F**_real + (fictitious terms), with the minus signs shown in the derivation above; most sign errors come from memorising magnitudes and guessing directions. Three: state which velocity a number is — **v**_S or **v'** — in every line. Four: check special cases: **v'** parallel to **Ω** gives no Coriolis; **r** on the axis gives no centrifugal; constant **Ω** gives no Euler. A formula that fails a special case is wrong regardless of how it was derived.

## Exercises

1. A turntable rotates at 33 revolutions per minute. Convert to Ω in rad/s. A point at r = 0.15 m: find its inertial speed and centripetal acceleration.
2. At latitude 6.4° south (latitude 6.4° S), compute the distance to Earth's axis, the inertial speed of a person standing still, and the direction of **Ω** relative to local vertical and horizontal. Use R = 6.37×10⁶ m, Ω = 7.292×10⁻⁵ rad/s.
3. Merry-go-round, Ω = 0.50 rad/s. You at the centre throw a ball radially outward at 6.0 m/s in the rotating frame toward a friend fixed at r = 4.0 m. In the inertial frame, how long does the ball take to reach r = 4.0 m, and by what angle has the friend rotated in that time? By roughly what arc distance does the ball miss? Neglect gravity and air; treat motion as horizontal.
4. A particle moves in a rotating frame with **v'** = 10 m/s parallel to **Ω**. Compute the Coriolis acceleration magnitude for Ω = 0.20 rad/s. Repeat for **v'** perpendicular to **Ω**.
5. Using the transport theorem, show that a vector **Q** fixed in inertial space appears in the rotating frame to change at rate −**Ω** × **Q**. Give a physical example: a distant star as seen from Earth, or a gyroscope axis.
6. A drone hovers fixed above a point at the equator at altitude 100 m. What is its inertial speed? It then flies west at 465 m/s relative to ground (hypothetically): what is its inertial velocity, and what would an inertial observer say it is doing?
7. A rotating frame has Ω = 2.0 rad/s. A particle at r = 0.50 m moves in S' radially outward at v' = 1.0 m/s. Compute magnitudes of centrifugal and Coriolis accelerations, and state their directions in S'.
8. Derive the acceleration transformation starting from **v**_S = **v'** + **Ω** × **r**, showing explicitly where the factor 2 in the Coriolis term comes from. Name the two geometric effects.

## Solutions

1. 33 rev/min = 33 × 2π/60 ≈ 3.46 rad/s. v = Ωr = 3.46 × 0.15 ≈ 0.52 m/s. a = Ω²r ≈ 11.97 × 0.15 ≈ 1.80 m/s² inward.
2. Distance to axis = R cos 6.4° ≈ 6.37×10⁶ × 0.994 ≈ 6.33×10⁶ m. Speed = Ω × that ≈ 7.292×10⁻⁵ × 6.33×10⁶ ≈ 462 m/s eastward. **Ω** points toward north pole: at 6.4° S it is tilted 6.4° from local horizontal, pointing north and slightly down; equivalently 96.4° from local upward vertical. The small tilt is why Coriolis effects near the equator are mostly vertical-plane effects for horizontal motion, a point Topic 5 uses.
3. In S, radial motion: ball reaches r = 4.0 m after t = 4.0/6.0 ≈ 0.667 s, travelling straight. Friend rotates by Ωt = 0.50 × 0.667 ≈ 0.333 rad ≈ 19°. Arc miss distance ≈ r × angle = 4.0 × 0.333 ≈ 1.33 m. In S' this appears as a sideways curve; Coriolis acceleration 2Ωv' = 2 × 0.50 × 6.0 = 6.0 m/s² sideways gives displacement near (1/2)(6.0)(0.667)² ≈ 1.33 m. Same number, two frames. Note Coriolis estimate treats acceleration as constant, adequate here as a check.
4. Parallel: **Ω** × **v'** = 0, Coriolis acceleration zero. Perpendicular: 2Ωv' = 2 × 0.20 × 10 = 4.0 m/s², direction −2**Ω** × **v'**, perpendicular to both.
5. Set (d**Q**/dt)_S = 0 in the transport theorem: 0 = (d**Q**/dt)_S' + **Ω** × **Q**, so (d**Q**/dt)_S' = −**Ω** × **Q**. Example: a star's direction rotates westward across the sky once per sidereal day; a free gyroscope axis appears to precess in the Earth frame, the principle behind gyrocompasses and Foucault's pendulum (Topic 7).
6. Hovering: inertial speed = Ω(R + 100) ≈ 465 m/s eastward, essentially the ground value. Flying west at 465 m/s relative to ground cancels **Ω** × **r**: inertial velocity near zero. An inertial observer sees it hanging still while Earth rotates beneath it; it would stay over the same inertial direction as different longitudes pass below. No real aircraft sustains this, but the arithmetic shows what ground speed means.
7. Centrifugal acceleration = Ω²r = 4.0 × 0.50 = 2.0 m/s² radially outward. Coriolis acceleration magnitude = 2Ωv' = 2 × 2.0 × 1.0 = 4.0 m/s², direction −2**Ω** × **v'**: for outward **v'** and upward **Ω**, this is backward, opposite the rotation direction. The particle curves backward in S' as it moves out, conserving angular momentum in S.
8. Differentiate: **a**_S = (d**v'**/dt)_S + α × **r** + **Ω** × (d**r**/dt)_S. Transport theorem on **v'**: (d**v'**/dt)_S = **a'** + **Ω** × **v'** (components of **v'** turn with axes). And (d**r**/dt)_S = **v**_S = **v'** + **Ω** × **r**, so **Ω** × (d**r**/dt)_S = **Ω** × **v'** + **Ω** × (**Ω** × **r**) (the carried point changes as the particle moves). Sum: **a'** + 2**Ω** × **v'** + **Ω** × (**Ω** × **r**) + α × **r**. The two **Ω** × **v'** terms are the turning of **v'**'s components and the change in carried velocity, respectively.

## Essay prompts

1. Explain to a shopkeeper why a ball thrown straight across a merry-go-round misses, using the ground-frame straight line, and then why the rotating-frame description needs a sideways fictitious force.
2. A GEO satellite is "stationary" and moving at 3.07 km/s. Both statements are used by engineers without contradiction. Explain which frame each belongs to and what goes wrong if you mix them in one calculation.
3. The transport theorem says differentiation itself depends on the frame. Why is that not a paradox, and how is it related to the fact that a star appears to circle the sky daily?

## Summary

For a frame rotating at **Ω**, (d**Q**/dt)_S = (d**Q**/dt)_S' + **Ω** × **Q**. Hence **v**_S = **v'** + **Ω** × **r** and **a**_S = **a'** + 2**Ω** × **v'** + **Ω** × (**Ω** × **r**) + α × **r**. Moving terms to the force side gives Coriolis, centrifugal, and Euler fictitious forces with fixed signs. Position is frame-independent as a vector; velocity and acceleration are not.

What you can now do: convert velocities between ground and inertial frames, predict the merry-go-round miss two ways, and derive the three rotating-frame terms instead of memorising them.

Forward link: Topics 4–6 take each term in turn; the same transport theorem governs rigid-body kinematics and rotating machinery vibration (mech-rigid-body) and Earth-fixed navigation equations in engineering.
