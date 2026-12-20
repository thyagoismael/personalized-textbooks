# 4. Centrifugal Force

A washing machine on spin cycle presses wet clothes against the drum wall and flings water out through the holes. A car rounding a curve presses you against the outer door. In the frame rotating with the drum or the car, both are explained by one outward fictitious force, the **centrifugal force**. It is the most used and most argued-about term in this sprint, so this topic is precise about what it is, when it may be used, and how to size machines with it.

## Definition and direction

From Topic 3, the centrifugal term in m**a'** = **F**_real + (fictitious) is

$$F_cf = −m Ω × (Ω × r)$$

The double cross product **Ω** × (**Ω** × **r**) points toward the rotation axis with magnitude Ω² times the perpendicular distance from the axis, call it ρ (rho). The minus sign flips it: centrifugal force points **away from the axis**, magnitude

$$F_cf = m Ω² ρ$$

Note: away from the axis, not away from the origin. On Earth at latitude φ, ρ = R cos φ and the direction is perpendicular to the axis, tilted from local vertical except at equator and poles. That tilt is part of why effective gravity does not point exactly at Earth's centre (Topic 7). For a turntable, axis vertical through the centre, away from axis and away from centre coincide, which is why the distinction is usually missed.

Centrifugal force depends on position only, not on velocity in the rotating frame. A particle at rest in S' still feels it; that is the coin on the turntable, held by inward friction balancing outward centrifugal force in S'. In S there is no balance: friction is unbalanced and provides centripetal acceleration. Both statements are complete; mixing them ("centrifugal balances centripetal so the coin moves in a circle") is the classic error, because the two terms live in different frames' equations.

## The centrifugal potential

Because the force depends only on position and points outward proportional to ρ, it derives from a potential energy

$$U_cf = −(1/2) m Ω² ρ²$$

so that **F** = −gradient of U. In the rotating frame, a particle sliding without friction conserves (1/2)m v'² + U_real + U_cf, provided **Ω** is constant. The minus sign means the rotating frame rewards moving outward with kinetic energy: a bead sliding out on a rotating rod speeds up in S' without any real force doing work along the rod. In S, the energy comes from whatever motor holds Ω constant against the bead's angular momentum increase, or from rotational kinetic energy if the rod is free. Energy bookkeeping differs by frame; total energy including the motor does not. The quantity conserved in S' is sometimes called the Jacobi integral in orbital mechanics, where the same structure governs motion near Lagrange points.

## Worked example 1: spin cycle and g-force

A washing machine drum radius 0.25 m spins at 1200 revolutions per minute. Ω = 1200 × 2π/60 ≈ 125.7 rad/s. Centrifugal acceleration at the wall: Ω²ρ = 125.7² × 0.25 ≈ 3950 m/s², about 403 times g. Engineers quote this as "403 g". Water in the clothes experiences effective gravity 403 times normal, directed outward; it flows out through holes as it would fall down under 403 g. Check by rim speed: v = Ωρ ≈ 31.4 m/s, v²/ρ = 31.4²/0.25 ≈ 3940 m/s². Consistent. Halving spin speed quarters the effect: 600 rpm gives about 101 g. That square law is why spin speed is the headline specification and why bearings and imbalance forces, also scaling as Ω², dominate the design.

## Worked example 2: bead on a rotating rod

A bead slides frictionlessly on a horizontal rod rotating at constant Ω = 2.0 rad/s, released from rest in S' at ρ₀ = 0.10 m. Find its speed in S' at ρ = 0.50 m. Energy in S': (1/2)m v'² − (1/2)mΩ²ρ² = constant = −(1/2)mΩ²ρ₀². So v'² = Ω²(ρ² − ρ₀²) = 4.0 × (0.25 − 0.01) = 0.96, v' ≈ 0.98 m/s outward. In S, the bead also has tangential speed Ωρ = 1.0 m/s at that point, total speed √(0.98² + 1.0²) ≈ 1.40 m/s. The motor maintaining Ω supplied the increase. If instead the rod were free (no motor), angular momentum conservation would slow Ω as the bead moves out, and the numbers change; stating which constraint holds — fixed Ω or fixed angular momentum — is part of stating the problem.

## Centrifuges as instruments

A laboratory centrifuge is a machine for manufacturing effective gravity. At 10,000 rpm with ρ = 0.10 m: Ω ≈ 1047 rad/s, acceleration = Ω²ρ ≈ 1.10×10⁵ m/s², about 11,200 g. Particles denser than the fluid sediment outward at a rate set by this acceleration replacing g in Stokes' law; that is how blood components, cells, and precipitates are separated. Ultracentrifuges reach near 10⁶ g and can sediment proteins and viruses, and measuring sedimentation rate versus Ω²ρ yields molecular masses. The design limits are material strength: hoop stress in a rotating ring scales as density times rim speed squared, σ ≈ ρ_material v², independent of size for a given rim speed. That is why ultracentrifuge rotors are small, titanium or carbon fibre, and operated in vacuum inside armour: a rotor failure releases kinetic energy comparable to an explosive charge, all of it (1/2)IΩ² that the centrifugal description summarises as stress.

> **Misconception:** "Centrifugal force is not real, so clothes are not really pressed to the drum wall; it is just inertia." The pressing is real: the wall exerts a measurable inward normal force, and clothes exert an outward force on the wall. What is fictitious is only the outward force *on the clothes* in the rotating-frame equation; in the inertial frame no such force acts on them, and the wall's inward push is what bends their path into a circle. "Just inertia" is a slogan, not a calculation. The rotating-frame equation with mΩ²ρ predicts the wall force, the water extraction rate, and the bearing loads correctly. Use it where the frame is rotating; do not add it in the inertial frame.

## When centrifugal force is the right tool

Use the rotating frame when the geometry is fixed there: drums, rotors, turbines, centrifuges, Earth-fixed atmosphere and oceans, a vehicle in a steady turn. Use the inertial frame when trajectories are simple there: projectiles, orbits, collisions. A steady turn is instructive: car at v = 15 m/s on a curve radius 50 m. In the car frame, centrifugal acceleration v²/r = 225/50 = 4.5 m/s² outward must be balanced by friction and seat forces inward; a hanging ornament tilts outward by atan(4.5/9.81) ≈ 24.6°. In the ground frame, friction inward at 4.5 m/s² per unit mass is the centripetal acceleration. Road banking uses the car-frame picture: bank the road so the normal force tilts and supplies part of the inward force, reducing friction demand. Design speed of a banked curve, tan θ = v²/(rg), comes from setting friction demand to zero in exactly this balance.

## Exercises

1. A centrifuge rotor radius 0.080 m must produce 5000 g at the sample. Find required Ω in rad/s and rpm. Take g = 9.81 m/s².
2. A car rounds a flat curve radius 80 m. Friction coefficient μ_s = 0.60. Find the maximum speed before sliding, using the car frame, and state the ground-frame version of the same condition.
3. A banked curve radius 120 m is designed for 20 m/s with no friction needed. Find the bank angle. What happens at 10 m/s on ice (μ near 0)?
4. Bead on rotating rod, Ω = 3.0 rad/s fixed, released from rest in S' at ρ₀ = 0.20 m. Find v' at ρ = 0.60 m and the time scale qualitatively: does it reach there in finite time? Set up the integral or argue from the equation of motion ρ'' = Ω²ρ.
5. Earth: compute centrifugal acceleration at equator, at latitude 45°, and at latitude 6.4° S, as magnitude and as fraction of g. At 45°, what is the angle between centrifugal direction and local vertical?
6. A washing machine drum radius 0.30 m: what rpm gives 300 g at the wall? Compare rim speed with the 1200 rpm, 0.25 m example.
7. A rotating ring of steel, density 7800 kg/m³, rim speed 200 m/s. Estimate hoop stress σ ≈ ρ_material v² and compare with typical steel yield strength near 500 MPa. What rim speed reaches 500 MPa by this estimate?
8. A particle rests in a rotating frame at distance ρ from the axis, held by a spring anchored on the axis, spring constant k, natural length zero for simplicity. Find equilibrium ρ in terms of k, m, Ω, and the condition for equilibrium to exist. Interpret the condition physically.

## Solutions

1. Required acceleration = 5000 × 9.81 = 49,050 m/s² = Ω² × 0.080, so Ω² = 613,000, Ω ≈ 783 rad/s. rpm = 783 × 60/(2π) ≈ 7480 rpm.
2. Car frame: centrifugal m v²/r outward balanced by friction at most μ_s mg. v² = μ_s g r = 0.60 × 9.81 × 80 = 471, v ≈ 21.7 m/s (78 km/h). Ground frame: friction inward provides centripetal acceleration v²/r, maximum μ_s g. Same equation, different narration.
3. tan θ = v²/(rg) = 400/(120 × 9.81) = 0.340, θ ≈ 18.8°. At 10 m/s on ice, required inward acceleration is only 100/120 = 0.83 m/s², but the banked normal force supplies inward component corresponding to 3.33 m/s² at design; with no friction the car slides down the bank, inward and downward. Banking helps at design speed and hurts when slow and slippery.
4. v'² = Ω²(ρ² − ρ₀²) = 9.0 × (0.36 − 0.04) = 2.88, v' ≈ 1.70 m/s. Equation ρ'' = Ω²ρ has exponential solutions, ρ = ρ₀ cosh(Ωt) for release from rest; reaching 0.60 m needs cosh(3t) = 3, 3t ≈ 1.76, t ≈ 0.59 s. Finite. Note exponential, not oscillatory: the centrifugal potential is an upside-down parabola, equilibrium at axis is unstable in S'.
5. Equator: 0.0339 m/s², 0.346% of g. Latitude 45°: ρ = R cos 45°, acceleration = Ω²ρ ≈ 0.0240 m/s², 0.245% of g, direction perpendicular to axis, 45° from local vertical (tilted equatorward). an equatorial town: cos 6.4° ≈ 0.994, acceleration ≈ 0.0337 m/s², 0.344% of g, direction 6.4° from vertical. Near the equator centrifugal force is almost pure reduction of weight.
6. 300 g = 2943 m/s² = Ω² × 0.30, Ω² = 9810, Ω ≈ 99.0 rad/s, rpm ≈ 946. Rim speed = Ωρ ≈ 29.7 m/s, close to the earlier 31.4 m/s: similar g at larger radius needs similar rim speed, since a = v²/ρ.
7. σ ≈ 7800 × 200² = 7800 × 40,000 = 3.12×10⁸ Pa = 312 MPa. Below 500 MPa but same order; safety factor under 2 by this crude estimate. Rim speed for 500 MPa: v = √(5.0×10⁸/7800) ≈ 253 m/s. Real rotor design uses geometry factors and fatigue limits; the scaling σ ∝ v² is the durable lesson.
8. In S': spring inward kρ balances centrifugal mΩ²ρ, so (k − mΩ²)ρ = 0. Nonzero equilibrium requires... with natural length zero, either ρ = 0 or k = mΩ² exactly. The interesting reading: effective stiffness is k − mΩ²; if Ω² exceeds k/m, any displacement grows exponentially and the spring cannot hold the particle — the rotating-frame instability behind governor design and rotor critical speeds. With nonzero natural length L₀, equilibrium sits at ρ = kL₀/(k − mΩ²), diverging as Ω approaches √(k/m).

## Essay prompts

1. Explain to a shopkeeper why water leaves clothes in a spin cycle, once in the drum frame and once in the ground frame, and say which explanation you would use to specify a faster machine.
2. "Centrifugal and centripetal forces balance, so a circling object has no net force." Find every error in that sentence and rewrite it correctly for both frames.
3. Rotor stress scales with rim speed squared, not with size. What does that imply for designing a centrifuge to reach higher g: bigger rotor, faster rotor, or different material? Argue with the scaling laws.

## Summary

Centrifugal force in a frame rotating at **Ω** is −m**Ω** × (**Ω** × **r**): magnitude mΩ²ρ, directed away from the axis, depending on position only, with potential −(1/2)mΩ²ρ². It balances real inward forces for objects at rest in the rotating frame and must never be added in an inertial frame. Spin cycles reach hundreds of g, laboratory centrifuges tens of thousands, all scaling as Ω².

What you can now do: size a centrifuge or spin cycle, analyse banked curves and sliding thresholds in the vehicle frame, and use the centrifugal potential for energy in rotating frames.

Forward link: Topic 5 adds velocity in the rotating frame, producing the Coriolis force; together they govern Earth-fixed motion in Topics 7–8 and rotating machinery in engineering (mech-rigid-body).
