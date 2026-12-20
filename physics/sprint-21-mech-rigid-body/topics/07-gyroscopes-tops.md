# 7. Gyroscopes and tops

A spinning top leans, refuses to fall, and instead its axis slowly circles the vertical. A ship's gyrocompass points north without magnetism. A phone's gyroscope measures rotation for navigation and games. All three are one piece of physics: a large angular momentum vector, a torque applied to it, and τ = dL/dt read as geometry. This topic does the heavy symmetric top properly enough to predict precession rates and stability, then connects to instruments.

## 7.1 The fast top: precession from τ = dL/dt

Set up the standard model. A symmetric top, I₁ = I₂, I₃ about its symmetry axis, pivots about a fixed point on that axis. The CM is a distance d from the pivot along the axis. The axis tilts at angle θ from vertical and spins fast, ω₃ large. Gravity exerts torque about the pivot: τ = r_CM × M g, magnitude M g d sinθ, direction horizontal, perpendicular to the plane containing the axis and the vertical.

For a fast top, L is dominated by spin: L ≈ I₃ω₃ along the symmetry axis. The torque is perpendicular to L, so |L| barely changes; instead the tip of L moves in the torque direction, and the axis sweeps around the vertical. This steady circling is **precession**, at rate Ω found by matching |dL/dt| = Ω L sinθ (tip of a vector of length L at angle θ, circling at rate Ω) to the torque magnitude M g d sinθ. The sinθ cancels:

Ω ≈ M g d / (I₃ ω₃)   (fast top).

Faster spin, slower precession. Heavier or higher CM, faster precession. The direction: precession is in the same rotational sense as the spin, for a top with CM above the pivot. This is the formula from the rotation sprint, now with its assumptions visible: fast spin, L along the axis, steady θ. When those fail, nutation (Section 7.3) appears.

Worked check. A top M = 0.20 kg, d = 0.030 m, I₃ = 4.0 × 10⁻⁵ kg·m², ω₃ = 200 rad/s. Ω = (0.20 × 9.8 × 0.030)/(4.0 × 10⁻⁵ × 200) = 0.0588/0.0080 ≈ 7.4 rad/s, about 1.2 revolutions per second of precession. As friction slows the spin to 50 rad/s, Ω grows to about 29 rad/s, the wobble widens, the fast-top approximation collapses, and the top falls. The observed death spiral of a top is this formula running in reverse.

> **Misconception:** "The top does not fall because centrifugal force holds it up." No force holds it up; gravity's torque is fully present and fully effective — it changes L continuously. It just changes L's direction rather than tipping the axis down, because dL points sideways. Remove the spin and the same torque tips it over in the familiar way. The explanation is vector geometry, not a mysterious anti-gravity effect of spinning.

## 7.2 Euler angles and the conserved quantities

The full motion uses **Euler angles**: θ, the tilt from vertical; φ, precession of the axis around the vertical; ψ, spin about the body's own axis. Then ω₃ = ψ̇ + φ̇ cosθ. Two quantities are conserved for the heavy top with a fixed pivot: energy, and the vertical component of angular momentum L_z, because gravity's torque is horizontal, with no vertical component. A third, L₃ = I₃ω₃ along the symmetry axis, is also conserved, since gravity's torque has no component along that axis either (it is perpendicular to the axis). These conservation laws reduce the motion to one-dimensional oscillation in θ — nutation between two turning angles — with φ̇ and ψ̇ then determined by θ. This is the Lagrangian method (mech-lagrangian) doing heavy lifting: three conservation laws instead of three coupled equations. The effective potential for θ, U_eff(θ), with its centrifugal-like barrier from the conserved momenta, decides the nutation range exactly as in central-force problems.

Steady precession at constant θ is motion at a minimum of U_eff. Solving it exactly gives a quadratic for the precession rate Ω = φ̇:

I₁ cosθ Ω² − I₃ω₃ Ω + M g d = 0,

with two roots: slow precession, Ω ≈ M g d/(I₃ω₃), the familiar one, and fast precession, Ω ≈ I₃ω₃/(I₁ cosθ), rarely seen because it needs to be launched just so. Real solutions require the discriminant to be non-negative: (I₃ω₃)² ≥ 4 I₁ M g d cosθ. Spin too slow and no steady precession exists at that tilt; the top falls. Note the fast-top formula is the small root of an exact equation, not an ad hoc approximation — knowing the parent equation tells you when the child formula can be trusted.

## 7.3 Nutation, the sleeping top, and release conditions

Release a top from rest at a tilt, with spin but no initial precession, and it does not settle into steady precession: θ oscillates (nutation) while φ advances unevenly, the axis tip tracing loops or cusps. Nutation frequency for a fast top is approximately I₃ω₃/I₁, typically much faster than precession. Real tops show nutation briefly after a clumsy launch; friction damps it, leaving clean precession — one of the few places friction simplifies the observed motion.

A **sleeping top** spins upright, θ = 0. It is stable only if the spin exceeds a threshold,

ω₃² > 4 I₁ M g d / I₃².

Below threshold, the upright position is unstable and the top falls into precession and eventually down. Above it, small disturbances nutate without growing. Worked check: I₁ = 6.0 × 10⁻⁵, I₃ = 4.0 × 10⁻⁵ kg·m², M = 0.20 kg, d = 0.030 m. Threshold ω₃² > 4 × 6.0 × 10⁻⁵ × 0.20 × 9.8 × 0.030/(1.6 × 10⁻⁹) = (1.41 × 10⁻⁵)/(1.6 × 10⁻⁹) ≈ 8,800, so ω₃ > 94 rad/s, about 900 rpm. A top launched at 200 rad/s sleeps; as friction brings it toward 94 rad/s it begins to wobble, then precesses, then falls. Three regimes, one threshold formula.

## 7.4 Gyroscopes as instruments

A gyroscope is a fast rotor mounted to minimise torque: gimbals, or in modern devices no moving rotor at all. With τ ≈ 0, L keeps its direction in inertial space, so the rotor axis is a fixed direction reference. Gyrocompasses exploit Earth's rotation plus gravity torque to seek north. Inertial navigation systems measure rotations and accelerations and integrate; errors grow with time, so they are corrected by GPS or star trackers. Spacecraft use reaction wheels and control-moment gyroscopes to exchange angular momentum deliberately — Topic 5's equations with engineered torques.

Your phone's gyroscope is a MEMS device: a vibrating microscopic mass whose Coriolis deflection measures ω, no spinning top inside. The physics name survives; the mechanism changed. Optical gyroscopes (ring laser, fibre-optic) measure rotation by the Sagnac effect, interference between counter-propagating light beams. All of them answer the same question the top answers: which way is the rotation, and how fast, without looking outside. When GPS is denied — submarines, spacecraft, tunnels — that question still has to be answered, and gyroscopes answer it.

Practical limits: bearing friction, mass imbalance (Topic 3's products of inertia), and gimbal lock, where two gimbal axes align and a degree of freedom is lost — a real failure mode in early spacecraft attitude systems, avoided by redundant gimbals or strapdown MEMS designs. Every instrument is a physics model plus an error budget.

## Exercises — calculation

1. Top M = 0.15 kg, d = 0.025 m, I₃ = 3.0 × 10⁻⁵ kg·m², ω₃ = 150 rad/s. Find the fast-top precession rate Ω and period.
2. The top of Exercise 1 slows to ω₃ = 60 rad/s. Find Ω now. What else changes qualitatively?
3. Sleeping-top threshold: I₁ = 8.0 × 10⁻⁵, I₃ = 5.0 × 10⁻⁵ kg·m², M = 0.30 kg, d = 0.040 m. Find minimum ω₃.
4. Estimate nutation frequency I₃ω₃/I₁ for I₃ = 4.0 × 10⁻⁵, I₁ = 6.0 × 10⁻⁵ kg·m², ω₃ = 200 rad/s. Compare with Ω from Section 7.1.
5. A gyroscope rotor I₃ = 0.020 kg·m² spins at 500 rad/s. A steady disturbing torque of 0.010 N·m acts perpendicular to L. Find the drift (precession) rate of the axis.
6. Use the quadratic of Section 7.2: I₁ = 6.0 × 10⁻⁵, I₃ω₃ = 0.0080, M g d = 0.0588, θ = 30°. Find both precession roots.
7. A top precesses at Ω = 5.0 rad/s with M = 0.20 kg, d = 0.030 m, I₃ = 4.0 × 10⁻⁵ kg·m². Infer ω₃ from the fast-top formula.
8. Earth as a top: precession of the equinoxes has period about 26,000 years, driven by solar and lunar torques on Earth's equatorial bulge. State qualitatively why the axis precesses instead of tipping over, and which formula structure applies.

## Exercises — essay

1. Derive Ω ≈ M g d/(I₃ω₃) from τ = dL/dt, stating every approximation. When does it fail, and what motion replaces steady precession?
2. A top released with spin but no precession nutates; a top launched into steady precession does not. Explain using conserved quantities and release conditions.
3. Compare a mechanical gyroscope, a MEMS gyroscope, and an optical gyroscope: what physical effect does each measure, and what limits each?

## Solutions

1. Ω = (0.15 × 9.8 × 0.025)/(3.0 × 10⁻⁵ × 150) = 0.0368/0.0045 ≈ 8.2 rad/s. Period ≈ 0.77 s.
2. Ω = 0.0368/(3.0 × 10⁻⁵ × 60) = 0.0368/0.0018 ≈ 20 rad/s. Faster, wider precession; fast-top approximation worsening; eventual fall.
3. ω₃² > 4 × 8.0 × 10⁻⁵ × 0.30 × 9.8 × 0.040/(2.5 × 10⁻⁹) = (3.76 × 10⁻⁵)/(2.5 × 10⁻⁹) ≈ 15,000. ω₃ > 123 rad/s.
4. (4.0/6.0) × 200 ≈ 133 rad/s, versus Ω ≈ 7.4 rad/s. Nutation is roughly 18 times faster: small fast wobble on slow precession.
5. L = 0.020 × 500 = 10 kg·m²/s. Drift rate = τ/L = 0.010/10 = 0.0010 rad/s, about 0.057°/s — far too much for navigation; real gyro torques are vastly smaller.
6. Equation: 6.0 × 10⁻⁵ × 0.866 Ω² − 0.0080 Ω + 0.0588 = 0, i.e. 5.2 × 10⁻⁵ Ω² − 0.0080 Ω + 0.0588 = 0. Discriminant: 6.4 × 10⁻⁵ − 4 × 5.2 × 10⁻⁵ × 0.0588 = 6.4 × 10⁻⁵ − 1.22 × 10⁻⁵ = 5.18 × 10⁻⁵, root ≈ 0.00720. Ω = (0.0080 ± 0.00720)/(1.04 × 10⁻⁴): slow root ≈ 7.7 rad/s, fast root ≈ 146 rad/s.
7. ω₃ = M g d/(I₃Ω) = 0.0588/(4.0 × 10⁻⁵ × 5.0) = 0.0588/0.00020 = 294 rad/s.
8. Solar/lunar gravity torques act on the equatorial bulge, perpendicular to Earth's large spin angular momentum, so the axis precesses (Ω ∝ τ/L structure) rather than tipping; period 26,000 years reflects the small torque against huge L.

## Summary

A fast top precesses at Ω ≈ M g d/(I₃ω₃) because gravity's torque, perpendicular to L, rotates L's direction. Euler angles and three conserved quantities (energy, L_z, L₃) reduce the full motion to nutation in θ; steady precession has slow and fast roots, and a sleeping top needs ω₃² > 4I₁Mgd/I₃². Gyroscopes turn fixed L into direction references.

**What you can now do:** predict precession and nutation rates, test sleeping-top stability, use the exact quadratic, and explain gyro instruments by mechanism and error source.

**Forward:** Topic 8 returns to contact problems: rolling and slipping, solved with the CM split of Topic 1. Gyroscope physics feeds mech-noninertial-frames and navigation engineering.
