# 7. Earth as a Rotating Frame: Gravity Variation and Foucault Pendulum

You live in the rotating frame. Every scale, plumb line, and pendulum in an equatorial town already includes Earth's rotation; you have never measured pure gravitational attraction at the surface. This topic separates the pieces: true gravitation toward Earth's mass, centrifugal reduction and tilt, the equatorial bulge that rotation itself created, and the Foucault pendulum, which makes the rotation visible in a single room over a few hours.

## Effective gravity on Earth

In the Earth-fixed frame, a mass at rest feels gravitation **g**_grav (toward Earth's centre, approximately, for a spherical Earth) plus centrifugal acceleration Ω²ρ away from the axis. Their sum is **effective gravity** **g**_eff, what scales and plumb lines measure, and what "down" means locally. At the poles ρ = 0, no centrifugal term, g ≈ 9.832 m/s². At the equator, centrifugal acceleration 0.0339 m/s² points directly opposite gravitation, and the surface is farther from the centre because Earth bulges: equatorial radius 6378 km against polar radius 6357 km. Both effects reduce equatorial g to about 9.780 m/s². Total pole-to-equator difference is about 0.052 m/s², 0.53%. Roughly two thirds comes from the bulge (greater distance, redistributed mass) and one third from centrifugal acceleration directly. A person of 80 kg weighs about 4.2 N less at the equator than at the pole, near 0.43 kg on a scale display. Trade and legal metrology correct for local g when mass is inferred from force at high accuracy; a shop scale does not, and does not need to.

At intermediate latitude, centrifugal acceleration tilts **g**_eff away from the centre direction. The plumb line does not point at Earth's centre except at poles and equator; maximum deviation is near latitude 45°, about 0.1 degree... precisely, the angle between plumb line and centre direction reaches roughly 0.19° when bulge geometry is included, and the centrifugal contribution alone gives tan of angle near (Ω²R sinφ cosφ)/g, at 45° about (0.0339 × 0.5)/9.81 ≈ 0.00173 rad ≈ 0.099°. Small, but surveying, inertial navigation, and satellite geodesy live at this level. "Down" is defined by **g**_eff, and maps, levels, and building verticals all follow it, not the geometric centre direction.

Earth's figure is itself a rotating-frame equilibrium: a self-gravitating fluid planet settles so its surface is an equipotential of gravitation plus centrifugal potential −(1/2)Ω²ρ². Sea level follows that surface, the **geoid**, with lumps from internal density variations. The bulge is not a defect; it is the shape rotation demands, and a non-rotating Earth would relax toward a sphere over geological time.

## Worked example 1: g at latitude 6.4° S

Latitude φ = −6.4°. Centrifugal acceleration magnitude Ω²R cosφ ≈ 0.0339 × 0.994 ≈ 0.0337 m/s², directed away from axis, 6.4° from local vertical. Its vertical component reduces g by 0.0337 × cos6.4° ≈ 0.0335 m/s². Starting from a spherical-Earth gravitation near 9.814 m/s² at mean radius and applying standard latitude formula g(φ) ≈ 9.7803(1 + 0.0053 sin²φ) m/s²: sin²6.4° ≈ 0.0124, so g ≈ 9.7803 × 1.000066 ≈ 9.781 m/s². A town near the equator has g close to the equatorial minimum. Using 9.81 in a calculation there overstates weight by about 0.3%: for an 80 kg person, about 2.3 N. For structural work irrelevant; for calibrating a force sensor, a real correction. State your g value and where it applies; "g = 9.81" without a place is an approximation wearing a uniform.

Altitude also reduces g: free-air correction about −0.00309 m/s² per kilometre of height, from the gravitation sprint's inverse-square law. Local altitude is a few hundred metres, effect near 0.001 m/s², smaller than latitude effect. Precision gravimetry stacks these corrections: latitude, altitude, terrain, tides, instrument drift. Each is a term in the rotating-frame plus gravitation accounting.

## Foucault pendulum

A long pendulum swinging in a vertical plane: in inertial space, the plane stays fixed (gravity and tension act in the plane, no torque rotates it), while Earth turns beneath it. In the Earth frame, the plane appears to rotate. Rate of apparent rotation:

$$Ω_F = −Ω sin φ$$

in the sense: clockwise viewed from above in the northern hemisphere, counterclockwise in the southern, period T = sidereal day / |sinφ|. At Paris, φ ≈ 49° N, sinφ ≈ 0.755, period ≈ 31.8 hours, rotation about 11.3° per hour, which Foucault demonstrated in 1851 with a 67 m pendulum in the Panthéon. At the north pole the plane makes a full apparent turn per sidereal day. At the equator, sinφ = 0: no rotation of the plane, because the local vertical is perpendicular to **Ω** and the ground does not twist about the vertical there. In At φ = −6.4°, sinφ ≈ −0.111: period ≈ 23.93/0.111 ≈ 215 hours, about 9.0 days, counterclockwise viewed from above, rate near 1.7° per hour. Measurable with care, unimpressive to watch. Museums near the equator struggle with Foucault displays for exactly this reason; the physics is fine, the latitude is unkind.

Derivation sketch in the Earth frame: horizontal Coriolis acceleration on the bob, with f = 2Ω sinφ, acts perpendicular to horizontal velocity, rotating the velocity vector and hence the swing plane at rate f/2 = Ω sinφ. Factor of two again: Coriolis acceleration 2Ω sinφ times speed, turning rate is acceleration divided by speed, halved in the plane-rotation result because... precisely, solving the coupled oscillator equations x'' = −ω₀²x + f y', y'' = −ω₀²y − f x' gives normal modes whose superposition is a swing plane precessing at f/2. The equations are worth writing once; they are the same structure as charged-particle motion in a magnetic field and as inertial oscillations in oceanography (Topic 8).

Practical pendulums need length, mass, and freedom from elliptical motion: any slight ellipticity of the bob's path causes its own precession that can swamp the Foucault rate, especially at low latitude. Air currents, support anisotropy, and launch transients all fake the signal. The experiment is a lesson in small-signal measurement: the effect is exact, the apparatus is the problem.

## Worked example 2: designing a demonstration

Goal: visible plane rotation in 10 minutes. At latitude 45°, rate = 360° × sin45° / 23.93 h ≈ 10.6° per hour, so 10 minutes gives 1.8°. With a pendulum marking positions on a 1 m radius floor scale, arc movement = 1.0 × (1.8° in radians 0.031) ≈ 3.1 cm. Visible if marked. In an equatorial town: rate 1.7° per hour, 10 minutes gives 0.28°, arc 4.9 mm at 1 m. Marginal. Options: longer observation, larger floor scale, or accept a camera time-lapse over hours. Physics sets the rate; engineering chooses the readout. No motor or trick changes Ω sinφ, and any museum pendulum driven to rotate faster is theatre, not measurement.

> **Misconception:** "The Foucault pendulum proves Earth rotates because the pendulum is dragged around by Earth's rotation." Backwards. The pendulum plane is the part that does *not* rotate in inertial space; Earth and the building rotate under it. If the pendulum were dragged with Earth, there would be no relative rotation to observe. The same inversion appears in star trails: stars do not circle Earth daily; Earth turns. Keeping straight which object moves in which frame is the entire skill of this sprint in miniature.

## Other Earth-rotation signatures

Inertial oscillations: a parcel of water displaced in the ocean, freed, circles with period 2π/|f|, the pendulum period, about 17 hours at 45°... precisely 2π/1.03×10⁻⁴ ≈ 61,000 s ≈ 16.9 h. Gyrocompasses align with **Ω**'s horizontal component to find north without magnetism. Ring laser gyroscopes measure Ω directly by Sagnac effect and detect length-of-day variations. Satellite orbits precess because Earth bulges; the same bulge that changes g torques orbital planes, exploited by sun-synchronous orbits. One rotation, many instruments.

## Exercises

1. Compute g at pole and equator difference contributions: centrifugal at equator, and gravitation change from radius difference 6378 vs 6357 km using inverse-square scaling from g ≈ 9.83. Compare sum with observed 0.052 m/s² and comment.
2. Use g(φ) ≈ 9.7803(1 + 0.0053 sin²φ) to compute g at φ = 0°, 6.4°, 30°, 45°, 90°. Weight of 80 kg at each, in newtons.
3. Foucault period and rate in degrees per hour at latitudes 90° N, 49° N, 30° S, 6.4° S, 0°. State rotation sense viewed from above.
4. A Foucault pendulum at latitude 45° N: how long for the plane to rotate 90°? A museum wants a full apparent turn in 24 h: what latitude is required, approximately?
5. Plumb-line deviation from centre direction due to centrifugal effect alone at φ = 45°: compute angle using horizontal component Ω²R sinφ cosφ over g. Why is total deviation larger in reality?
6. A scale calibrated at g = 9.80665 (standard gravity) is used at latitude 6.4° S, where g ≈ 9.781. A true 50.0 kg mass is weighed. What does the scale display, and what is the percentage error? Who should care?
7. Inertial oscillation period 2π/|f| at latitudes 45°, 30°, 6.4°. Compare with Foucault period at same latitudes and explain the relation.
8. A pendulum bob swings with slight ellipticity causing spurious precession 5° per hour. At what latitude does Foucault rate equal this spurious rate? What does that imply for demonstrations at lower latitude?

## Solutions

1. Centrifugal at equator 0.0339 m/s². Gravitation scaling: g ∝ 1/R², ratio (6357/6378)² ≈ 0.9934, reduction about 0.66% of 9.83 ≈ 0.065 m/s². Naive sum 0.099 m/s² exceeds observed 0.052, because bulge mass redistribution adds gravitation at equator partially compensating greater distance; a spherical point-mass model overestimates. Full figure theory (Clairaut) gives observed values. Lesson: order-of-magnitude decomposition identifies terms; precise geodesy needs the mass distribution.
2. φ=0°: 9.780 m/s², weight 782.4 N. 6.4°: sin²=0.0124, g≈9.781, 782.5 N. 30°: sin²=0.25, g≈9.7803×1.001325≈9.793, 783.5 N. 45°: sin²=0.5, g≈9.806, 784.5 N. 90°: g≈9.832, 786.6 N. Range about 4.2 N for 80 kg.
3. Rate = 15.04°/h × sinφ (360/23.93). 90° N: 15.0°/h clockwise from above, period 23.9 h. 49° N: 11.4°/h clockwise, period 31.7 h. 30° S: 7.52°/h counterclockwise, period 47.9 h. 6.4° S: 1.68°/h counterclockwise, period 214 h. Equator: zero, infinite period.
4. Rate at 45° ≈ 10.6°/h, 90° takes about 8.5 h. Full turn in 24 h needs sinφ ≈ 23.93/24 ≈ 0.997, φ ≈ 85°, essentially polar. Museums settle for partial rotation marked on the floor.
5. Horizontal centrifugal component = Ω²R sin45 cos45 = 0.0339 × 0.5 ≈ 0.0170 m/s². Angle ≈ atan(0.0170/9.81) ≈ 0.00173 rad ≈ 0.099°. Total deviation near 0.19° because Earth's oblate mass distribution makes gravitation itself not point at the geometric centre; surface normal of the ellipsoid differs from centre direction. Both rotation effects, direct and through figure.
6. Scale measures force 50.0 × 9.781 = 489.1 N, displays force/9.80665 ≈ 49.87 kg. Error −0.26%. Irrelevant for groceries; relevant for calibration laboratories, precious-metal trade, and any force-to-mass conversion at 0.1% accuracy.
7. f values: 45° 1.03×10⁻⁴, period 2π/f ≈ 16.9 h. 30° f=7.29×10⁻⁵, period ≈ 23.9 h. 6.4° |f|=1.63×10⁻⁵, period ≈ 107 h. Foucault period is sidereal day/|sinφ|: 33.8 h, 47.9 h, 215 h respectively — exactly double inertial period, because plane precession rate is f/2 while parcel circling rate is f. Same Coriolis physics, factor two from geometry of oscillation versus circulation.
8. Foucault rate 15.04 sinφ = 5 gives sinφ = 0.332, φ ≈ 19.4°. Below about 19° latitude, that spurious precession exceeds signal; demonstrations need ellipticity control far better than 5°/h, or long averaging with reversal techniques. Latitude 6.4° needs spurious rates well under 1.7°/h. Apparatus quality, not theory, is the limit.

## Essay prompts

1. Explain to a shopkeeper why he weighs slightly less near the equator than near a pole, separating centrifugal effect from Earth's bulge, with numbers for his own mass.
2. The Foucault pendulum plane stays fixed while Earth turns. Explain why that is evidence of rotation rather than of a force twisting the pendulum, and what the Coriolis description adds.
3. "Down" does not point at Earth's centre. Explain what defines down, why builders and surveyors follow effective gravity, and one situation where the difference from centre direction matters.

## Summary

Effective gravity combines gravitation with centrifugal acceleration Ω²ρ away from Earth's axis; with the equatorial bulge it varies from 9.780 m/s² at the equator to 9.832 at the poles, about 9.781 at latitude 6.4° S. Plumb lines follow effective gravity, not the centre direction. A Foucault pendulum plane precesses at Ω sinφ, clockwise from above in the northern hemisphere, counterclockwise in the southern, vanishing at the equator, period near 9 days at latitude 6.4° S.

What you can now do: compute local g and weight corrections, predict Foucault rate and sense at any latitude, and separate direct centrifugal effects from figure effects.

Forward link: Topic 8 puts Coriolis and effective gravity to work on weather, ocean currents, and engineering systems that live in the rotating frame (mech-noninertial-frames, applied).
