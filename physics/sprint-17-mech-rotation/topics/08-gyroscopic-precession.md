# 8. Gyroscopic motion and precession

Hold a spinning bicycle wheel by its axle and try to tilt it. It twists sideways instead, in a direction that feels wrong. A top leans but does not fall, circling slowly instead. Earth's axis sweeps a cone over 26,000 years. These are one phenomenon: a torque perpendicular to angular momentum rotates the direction of L without changing its size. This topic is an introduction, not the full rigid-body theory, but the vector picture it builds is the correct foundation.

## 8.1 Torque changes L: direction included

Recall τ = dL/dt. If τ is parallel to L, the spin speeds up or slows down: Topics 4 to 6. If τ is perpendicular to L, then dL is perpendicular to L, so L rotates toward τ while keeping its magnitude, exactly as a velocity vector rotates under perpendicular acceleration in circular motion. The tip of the L vector moves in the direction of τ. That one sentence predicts every gyroscopic surprise: the axis moves toward where the torque points, not where you pushed.

For a fast-spinning symmetric body, L lies nearly along the spin axis, L ≈ Iω. A perpendicular torque makes the axis **precess**: sweep around a cone at angular rate Ω (capital omega) given, for the standard cases, by Ω = τ/(L sin θ) where θ is the angle between axis and the reference direction, simplifying to Ω = τ/L when τ is perpendicular to L and geometry is clean. Faster spin means larger L, slower precession, stiffer-feeling axis. This stiffness is exploited in gyroscopic stabilisers, ship roll dampers, and spacecraft attitude systems.

> **Misconception:** "A gyroscope defies gravity / creates a force that holds it up." No force is created. Gravity still acts, the support still pushes. What changes is the response: instead of falling in the direction of the torque's naive expectation, the axis moves perpendicular, because dL/dt points along τ and L is large. Remove the spin and the same object falls normally.

## 8.2 The spinning top

A top pivots on its tip, centre of mass a distance d above the pivot along its axis, axis tilted θ from vertical. Gravity Mg at the centre of mass exerts torque about the pivot: τ = Mg d sin θ, directed horizontally, perpendicular to the plane containing axis and vertical — that is, perpendicular to L. So L rotates horizontally: the axis precesses around the vertical. With L = Iω along the axis, the precession rate is:

$$ Ω = Mg d / (Iω) $$

The sin θ cancels, a small miracle: to this approximation the precession rate does not depend on tilt angle. Faster spin, slower precession. As friction bleeds ω, Ω grows, the top wobbles wider — nutation, a nodding motion on top of precession — and eventually falls when spin is too slow for the fast-top approximation.

Worked check. A top M = 0.20 kg, d = 0.030 m, I = 4.0 × 10⁻⁵ kg·m², spinning at ω = 200 rad/s. L = 0.0080 kg·m²/s. Ω = Mg d/(Iω) = (0.20 × 9.8 × 0.030)/0.0080 = 0.0588/0.0080 ≈ 7.4 rad/s, about 1.2 precession revolutions per second. Halve the spin and precession doubles to about 15 rad/s: visibly more frantic, matching experience of a dying top.

## 8.3 The bicycle wheel in your hands

Hold a spinning wheel's axle horizontally, one hand each side. Push the left hand forward and pull the right hand back: you apply a torque about the vertical axis. The wheel responds by tilting — rotating about a horizontal axis perpendicular to its axle. Students predict yaw and get pitch. The vector rule explains it: τ vertical, L along the axle, dL vertical, so the axle tip moves vertically: tilt. Reverse the spin and the tilt reverses. This is also why a motorcycle's front wheel, steered into a turn, generates a lean torque, and why counter-steering works at speed: a brief steer away from the turn creates the gyroscopic and geometric torques that lean the bike into the turn. Geometry and tyre forces contribute too; gyroscopic effect is one actor, not the whole play. Honest mechanics says so.

Worked check. Wheel I = 0.15 kg·m² spinning at ω = 30 rad/s, so L = 4.5 kg·m²/s. You apply torque 9.0 N·m perpendicular to L. Precession rate Ω = τ/L = 2.0 rad/s. The axle direction rotates at 2.0 rad/s toward the torque direction — a brisk, unmistakable twist from a modest push. Double the spin and the same push gives 1.0 rad/s: the wheel feels twice as stubborn. That stubbornness, quantified, is all "gyroscopic stability" ever meant.

## 8.4 Earth, spacecraft, and navigation

Earth is a top. The Sun and Moon pull unevenly on Earth's equatorial bulge, exerting a torque that precesses the axis with period about 26,000 years. The pole star changes over millennia as a result; the seasons' timing relative to Earth's orbit shifts slowly. Same equation, astronomical I and τ.

Spacecraft use the effect deliberately. A **control moment gyroscope** tilts a spinning wheel's axis with motors; the reaction torque on the craft is large and precise, letting stations like the ISS reorient without burning fuel, until the wheels saturate and thrusters must reset them. Reaction wheels (Topic 6) trade L magnitude; control moment gyros trade L direction. Gyroscopic sensors, now mostly tiny vibrating MEMS devices in phones rather than spinning wheels, measure rotation rate for navigation when GPS fails, in aircraft, submarines, and missiles. The physics is this topic; the engineering is miniaturisation.

Limits of this introduction: we assumed fast spin, L along the axis, and steady precession. Full rigid-body dynamics — Euler equations, nutation in detail, torque-free tumbling — needs the inertia tensor and belongs to a later node. What you have is the correct vector intuition and the working formulas for tops and wheels. That is enough to predict directions, estimate rates, and not be fooled by claims of anti-gravity toys.

A tabletop demonstration makes the vector rule physical. Hang a spinning wheel from a string tied to one end of its axle, with the axle horizontal. Gravity exerts torque about the support point, perpendicular to L, so instead of the free end dropping, the axle precesses horizontally around the string. Students who predicted falling watch the wheel circle, supported by one string, for as long as spin lasts. Reverse the spin and precession reverses. No new force appeared; the string tension still balances weight. The demonstration is worth doing mentally whenever gyroscopic claims sound mystical: draw L, draw τ, and let dL point where τ points. The motion follows with no further assumptions.

## Exercises — calculation

1. A gyroscope has L = 2.0 kg·m²/s. A perpendicular torque of 0.50 N·m acts. Find the precession rate Ω.
2. A top M = 0.15 kg, d = 0.025 m, I = 3.0 × 10⁻⁵ kg·m², ω = 250 rad/s. Find Ω.
3. The top in exercise 2 slows to ω = 100 rad/s. Find the new Ω and explain the visible change.
4. A wheel I = 0.20 kg·m² spins at 40 rad/s. What perpendicular torque gives precession at 1.5 rad/s?
5. Earth's axis precesses in 26,000 years. Find Ω in rad/s and degrees per year.
6. A gyroscope wheel I = 0.010 kg·m² spins at 600 rad/s. A torque of 1.2 N·m perpendicular to L acts. Find Ω. If spin drops to 300 rad/s, what happens to Ω?
7. A top must precess no faster than 2.0 rad/s. Given M = 0.30 kg, d = 0.040 m, I = 8.0 × 10⁻⁵ kg·m², find the minimum spin ω.
8. A student holds a wheel spinning with L pointing to her left. She applies torque pointing up. In which direction does the left end of the axle move? Answer with the dL rule, no calculation.

## Exercises — essay

1. Explain, using τ = dL/dt and vectors, why a tilted spinning top precesses instead of falling, and why it falls when spin decays.
2. A toy is marketed as "defying gravity with gyroscopic force". Write the correction: what is real, what is false, and what measurement would settle it?
3. Compare reaction wheels and control moment gyroscopes: what each changes, one advantage, and one limit of each.

## Solutions

1. Ω = τ/L = 0.50/2.0 = 0.25 rad/s.
2. Ω = Mg d/(Iω) = (0.15 × 9.8 × 0.025)/(3.0 × 10⁻⁵ × 250) = 0.0368/0.0075 ≈ 4.9 rad/s.
3. Ω = 0.0368/(3.0 × 10⁻⁵ × 100) = 0.0368/0.0030 ≈ 12 rad/s. Precession more than doubles; the top wobbles faster and wider as it dies.
4. L = 0.20 × 40 = 8.0. τ = ΩL = 1.5 × 8.0 = 12 N·m.
5. Ω = 2π/(26,000 × 3.16 × 10⁷ s) ≈ 7.7 × 10⁻¹² rad/s. In degrees: 360/26,000 ≈ 0.0138 degrees per year, about 50 arcseconds per year.
6. L = 0.010 × 600 = 6.0. Ω = 1.2/6.0 = 0.20 rad/s. Halving spin halves L, so Ω doubles to 0.40 rad/s.
7. Ω = Mg d/(Iω) ≤ 2.0 gives ω ≥ Mg d/(2.0 I) = (0.30 × 9.8 × 0.040)/(2.0 × 8.0 × 10⁻⁵) = 0.1176/0.00016 = 735 rad/s, about 7,000 rpm. Fast tops are a requirement, not a style.
8. dL points up, so the tip of L — the left end, since L points left — moves up. The axle tilts with left end rising. Push predictions fail; vector rule does not.

## Summary

Perpendicular torque rotates L without changing its size: precession at Ω ≈ τ/L, and for a top Ω = Mg d/(Iω). Direction follows dL along τ. Earth, tops, motorcycle wheels, and spacecraft gyros are the same vector law at different scales.

**What you can now do:** predict precession direction with the dL rule, estimate precession rates for tops and wheels, and debunk anti-gravity gyroscope claims precisely.

**Forward:** This completes mech-rotation. Next, gravitation (mech-gravitation) uses angular momentum conservation for orbits, and later rigid-body dynamics formalises the inertia tensor behind this topic.
