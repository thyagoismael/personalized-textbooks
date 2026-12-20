# 4. Rotational kinetic energy and the angular momentum vector

A figure skater, a gyroscope, and a tumbling satellite all obey two bookkeeping rules: angular momentum changes only by external torque, and rotational energy is a quadratic function of the spin. In three dimensions both statements need vectors and the inertia tensor, and the geometry — L pointing away from ω, energy surfaces that are ellipsoids — explains motions that look like magic. This topic builds that geometry. It is the last piece of statics-like machinery before Euler's equations make it move.

## 4.1 Energy in tensor form: K = (1/2) ω · L

Start from particles: K_rot = (1/2) Σ m |ω × r|², positions from the CM. Expanding the cross product and collecting terms in the components of ω gives, after algebra worth doing once on paper,

K_rot = (1/2) Σᵢⱼ Iᵢⱼ ωᵢ ωⱼ = (1/2) ω · (I ω) = (1/2) ω · L.

In principal axes this is the clean form

K_rot = (1/2)(I₁ω₁² + I₂ω₂² + I₃ω₃²),   L = (I₁ω₁, I₂ω₂, I₃ω₃).

Two consequences follow immediately. First, K depends on the direction of ω, not only its size: spinning a brick fast about its smallest-moment axis costs less energy than the same ω about its largest. Second, L is generally not parallel to ω, because each component is scaled by a different moment. L is pulled toward the axis with the largest moment among those ω excites. Only along a principal axis, or for a spherical top, are they parallel.

Worked check. Principal moments (2, 3, 6) kg·m², ω = (3, 0, 1) rad/s. L = (6, 0, 6) kg·m²/s. K = (1/2)(2 × 9 + 6 × 1) = (1/2)(24) = 12 J. Also (1/2) ω · L = (1/2)(18 + 6) = 12 J. Agreement is the check. Angle between ω and L: cos = (ω · L)/(|ω||L|) = 24/(√10 × √72) = 24/26.8 ≈ 0.894, angle ≈ 27°. A modest tilt of ω away from a principal axis produces a larger tilt of L toward the heavy axis. Remember that lever effect; Topic 6's precession is built on it.

> **Misconception:** "Rotational energy is (1/2) I ω², so for a given body it depends only on spin speed." Only about a fixed principal axis. In general K = (1/2) ω · L with direction-dependent effective inertia. Two spins with equal |ω| about different axes of a brick can differ in energy by the ratio I₃/I₁, easily a factor of two or three. Any argument that treats K as a function of |ω| alone, for an asymmetric body, is wrong before it starts.

## 4.2 The two ellipsoids and torque-free constraints

Fix the energy: (1/2)(I₁ω₁² + I₂ω₂² + I₃ω₃²) = K. In ω-space this is an ellipsoid with semi-axes √(2K/Iᵢ). Fix instead the angular momentum magnitude: L² = I₁²ω₁² + I₂²ω₂² + I₃²ω₃², another ellipsoid in ω-space, with semi-axes L/Iᵢ. In torque-free motion both K and the vector L are conserved, so the tip of ω, viewed in the body frame, must stay on the intersection curve of these two ellipsoids. That curve is called the **polhode**. Its shape decides stability: near the I₁ and I₃ axes the intersection curves are small closed loops around the axis (stable wobble); near I₂ they cross in a figure-eight-like separatrix (instability). Topic 6 derives this from Euler's equations; here, note that two conservation laws already restrict the motion to a one-dimensional curve. Geometry first, dynamics second, is often the fastest route to understanding.

The same picture in L-space: K = (1/2)(L₁²/I₁ + L₂²/I₂ + L₃²/I₃). For fixed |L|, energy is smallest when L aligns with the largest moment I₃, largest when aligned with I₁. A dissipative body — a satellite with flexing parts, fuel sloshing, a damper — loses K while keeping L nearly fixed, so it settles toward spin about its maximum-moment axis. This is not a curiosity: the first US satellite, Explorer 1, was spun about its long (small-moment) axis and ended up tumbling end over end, because flexible antennas dissipated energy and physics chose the I₃ axis instead. Spacecraft are now spun about their maximum-moment axis, or actively controlled. Energy dissipation plus angular momentum conservation is a design rule with a famous failure attached.

Worked check. Moments (2, 3, 6), |L| = 12 kg·m²/s. Spin purely about axis 3: ω₃ = 2 rad/s, K = (1/2)(6)(4) = 12 J. Purely about axis 1: ω₁ = 6 rad/s, K = (1/2)(2)(36) = 36 J. Same angular momentum, triple the energy. A dissipative body starting near axis 1 has 24 J to shed on its way to axis 3, and it will shed it, however the designer felt about the plan.

## 4.3 Work, power, and torque in vector form

The rotational work-energy theorem generalises directly: dK/dt = τ · ω, power equals torque dotted with angular velocity. Only the component of torque along ω changes the energy; a torque perpendicular to ω changes the direction of L (and of ω) at constant K, which is exactly what a gyroscope's gravity torque does in steady precession. Similarly τ = dL/dt in an inertial frame, always, with τ the external torque about the CM or a fixed point. Every equation in this sprint is a consequence of these two statements plus the tensor relation L = I ω in a rotating frame. If a derived result contradicts either, the derivation is wrong.

Worked check. A motor applies τ = 40 N·m along the spin axis of a flywheel at ω = 150 rad/s. Power = 40 × 150 = 6,000 W. If the same torque were applied perpendicular to ω (a bearing couple trying to tilt the axle), power would be zero: the axle would precess, energy unchanged, but bearings would still feel the full 40 N·m. Force without energy transfer is normal in rotation; do not use energy arguments to dismiss bearing loads.

Angular impulse also generalises: ∫τ dt = ΔL, vectorially. A brief torque perpendicular to L rotates L by Δθ ≈ |ΔL|/|L| without changing its size, to first order. Reaction-wheel attitude control, gyroscope steering, and the hammer blow that reorients a tumbling body all use this.

## 4.4 Choosing the right conserved quantity

Problem solving in this area is mostly choosing correctly among: L vector conserved (no external torque), one component of L conserved (torque perpendicular to that axis, as for a top about the vertical), K conserved (no non-conservative work; note internal dissipation breaks it while sparing L), or none conserved and equations of motion required. State the choice and why before computing. Most wrong answers in rigid-body dynamics are conservation-law misidentifications, not arithmetic slips.

A compact example. A torque-free asymmetric body is given ω along its intermediate axis, exactly. L is parallel to ω, K is whatever it is, both conserved — yet the motion is unstable to the smallest perturbation, as Topic 6 shows. Conservation laws constrain; they do not guarantee stability. That distinction — allowed versus stable — recurs across physics, from orbits to plasmas, and this is a clean place to learn it.

## Exercises — calculation

1. Moments (1, 4, 9) kg·m², ω = (2, 1, 1) rad/s. Find L and K two ways.
2. Same body, |L| = 18 kg·m²/s. Find K for spin purely about each principal axis.
3. ω = (0, 5, 0) rad/s with moments (2, 3, 6). Find L, K, and the angle between L and ω.
4. A torque τ = (0, 0, 30) N·m acts on a body with ω = (10, 0, 0) rad/s. Find the power. What is the torque doing?
5. L = (6, 0, 6) kg·m²/s receives an angular impulse ΔL = (0, 0.6, 0). Estimate the angle through which L rotates.
6. Moments (0.065, 0.10, 0.125) kg·m² (the block of Topic 3). Spin at |ω| = 20 rad/s about each axis in turn; find K each time.
7. A dissipative satellite has moments (100, 120, 150) kg·m² and |L| = 300 kg·m²/s, initially spinning about axis 1. Find initial and final K after settling about axis 3.
8. K_rot = 50 J, moments (2, 3, 6). If ω is along axis 2, find ω₂ and L₂.

## Exercises — essay

1. Explain why a dissipative torque-free body settles to spin about its maximum-moment axis, using K as a function of L direction. Reference Explorer 1 or an equivalent example.
2. A torque perpendicular to ω does no work yet changes the motion. Explain what it changes, with a gyroscope or bearing example, and why energy arguments cannot rule out large bearing forces.
3. "Conservation laws determine the motion." Attack or defend this claim using the polhode picture: what do K and L conservation fix, and what remains for the equations of motion?

## Solutions

1. L = (2, 4, 9). K = (1/2)(1 × 4 + 4 × 1 + 9 × 1) = (1/2)(17) = 8.5 J. Check: (1/2) ω · L = (1/2)(4 + 4 + 9) = 8.5 J.
2. K = L²/(2I): axis 1: 324/2 = 162 J; axis 2: 324/8 = 40.5 J; axis 3: 324/18 = 18 J.
3. L = (0, 15, 0), parallel to ω, angle zero. K = (1/2)(3)(25) = 37.5 J.
4. Power = τ · ω = 0. The torque rotates L (precession/tilt) at constant energy; bearings still carry it.
5. |L| = √72 ≈ 8.49. Δθ ≈ 0.6/8.49 ≈ 0.071 rad ≈ 4.0°.
6. K = (1/2) I (400) = 200 I: 13 J, 20 J, 25 J about axes 1, 2, 3.
7. Initial K = 90,000/(200) = 450 J. Final K = 90,000/(300) = 300 J. Dissipated: 150 J as heat in flexing/sloshing.
8. 50 = (1/2)(3)ω₂², ω₂² = 33.3, ω₂ ≈ 5.77 rad/s. L₂ = 3 × 5.77 ≈ 17.3 kg·m²/s.

## Summary

Rotational energy is K = (1/2) ω · L = (1/2) Σ Iᵢωᵢ² in principal axes, direction-dependent, with L generally tilted from ω toward the large-moment axis. Torque-free motion keeps K and L fixed, confining ω to polhode curves; dissipation at fixed L drives spin toward the maximum-moment axis. Power is τ · ω; perpendicular torque reorients without energising.

**What you can now do:** compute L and K for arbitrary ω, find angles between them, use the two-ellipsoid picture, and choose the correct conserved quantities with reasons.

**Forward:** Topic 5 turns τ = dL/dt into Euler's equations in the body frame. The energy geometry here explains the stability results there and in Topic 6.
