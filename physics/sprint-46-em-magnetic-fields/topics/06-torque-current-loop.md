# Topic 6 — Torque on a Current Loop

A DC motor, a moving-coil meter, a galvanometer, the needle of an analogue multimeter: all are a coil of wire in a magnetic field, twisting. Topic 5 showed a closed loop in uniform B feels no net force. What it feels instead is a **torque**, a twisting couple, because opposite sides are pushed in opposite directions. This topic derives that torque, defines the loop's magnetic dipole moment in passing (Topic 7 develops it), and explains the two great applications: the motor, which must keep twisting forever and therefore needs commutation, and the meter, which must twist to a readable angle and stop.

## Derivation for a rectangular loop

Take a rectangular loop, sides a (length along the rotation axis direction) by b (width), carrying current I, in uniform B. Let the loop rotate about an axis in its plane, parallel to the a-sides, with B perpendicular to that axis. Define θ as the angle between B and the **normal** to the loop plane (the perpendicular to the flat face of the loop). This choice of θ is the standard one; half of all torque errors come from measuring θ from the plane instead of from the normal, which swaps sine and cosine. State your θ definition every time.

Forces: the two a-sides carry current in opposite directions, perpendicular to B in the relevant component, and feel forces F = IaB in opposite directions, separated by the width b (projected lever arm b sin θ). They form a couple with torque magnitude F × lever arm = IaB × b sin θ = I(ab)B sin θ. The b-sides feel forces along the rotation axis direction, contributing no torque about that axis. With area A = ab, one turn gives torque magnitude IAB sin θ. For N turns wound together, currents add:

$$ τ = NIAB sin θ $$

Direction: the torque rotates the loop normal toward alignment with B. At θ = 0 (normal parallel to B, loop face perpendicular to field lines) torque is zero and the position is stable: disturb it and torque restores it. At θ = 180 degrees torque is also zero but unstable: the slightest disturbance flips it around. Maximum torque is at θ = 90 degrees, loop plane parallel to B. A compass needle is this system with a permanent moment instead of a coil; it settles at θ = 0, normal — its north direction — along B.

In vector form, with magnetic dipole moment **μ** of magnitude NIA directed along the loop normal by the right-hand rule (fingers curl with current, thumb gives μ direction):

$$ τ = μ × B $$

## The motor: defeating the stable point

A single loop in a fixed field twists to θ = 0 and stops, oscillating if undamped. A motor must not stop. The classic solution is the **commutator**: a split ring that reverses the coil current every half-turn, just as the loop passes θ = 0. Reversing I reverses μ, so the torque keeps the same rotational sense and the loop is always being pulled toward an alignment it never reaches. Brushes sliding on the commutator make and break the connection; they wear, spark, and generate radio interference, which is why brushless motors exist — electronic switching with position sensors instead of sliding contacts. The principle is unchanged: keep μ roughly perpendicular to B, current timed so torque never reverses.

Torque magnitude at the design point: τ_max = NIAB. A small motor coil, N = 100, I = 2.0 A, A = 0.10 × 0.050 = 0.0050 m², B = 0.30 T gives μ = NIA = 1.0 A·m² and τ_max = 0.30 N·m. At θ = 60 degrees, τ = 0.30 × sin 60 ≈ 0.26 N·m. Mechanical power is τ × angular speed: at 3000 rpm (314 rad/s), 0.30 N·m corresponds to about 94 W if that torque were maintained at speed — in reality current, hence torque, falls as back-EMF rises with speed (Topic 5's energy account), and the torque-speed curve is the motor's character sheet. Stall torque (maximum, at zero speed, current limited only by winding resistance) and no-load speed (back-EMF nearly equals supply voltage, current near zero) are its two ends. Every DC motor question reduces to those ends and the line between.

## The meter: torque balanced by a spring

A moving-coil meter uses the same torque but opposes it with a hairspring whose restoring torque is proportional to deflection angle. Equilibrium deflection is then proportional to current: a linear scale, the reason analogue ammeters and voltmeters read evenly across the dial. To make torque independent of θ over the swing, the magnet poles are shaped and a cylindrical iron core placed inside the coil, making B radial: always perpendicular to the coil sides, so sin θ factor stays at its maximum and τ = NIAB exactly, whatever the deflection. Clever geometry removing a sine is typical instrument engineering. Sensitivity follows from the formula: more turns, larger area, stronger B, weaker spring — traded against robustness, size, and the current the meter itself draws from the circuit it measures.

> **Misconception:** "Torque is maximum when the loop faces the field, normal along B, because then the field 'hits' the whole loop." Backwards. At θ = 0 the forces on opposite sides act along lines through the axis region with no lever arm about the rotation axis; torque is zero, and that is the stable rest position. Maximum torque is edge-on, θ = 90 degrees, plane parallel to B. The same inversion — confusing facing with twisting — appears with electric dipoles (PHYS-042) and with sails and solar panels; always ask where the lever arm is.

## Worked checks

**Check 1 — torque at angle.** Coil N = 50, I = 3.0 A, A = 0.0020 m², B = 0.40 T, θ = 90 degrees. μ = NIA = 50 × 3.0 × 0.0020 = 0.30 A·m². τ = μB = 0.12 N·m. At θ = 30 degrees, τ = 0.12 × sin 30 = 0.060 N·m. Check by sides: if the coil is 0.050 m by 0.040 m, force on each long side F = NIaB = 50 × 3.0 × 0.050 × 0.40 = 3.0 N, lever arm at θ = 90 degrees is the width 0.040 m, torque = 3.0 × 0.040 = 0.12 N·m. Two routes, same answer.

**Check 3 — stall versus running.** A 12 V motor, winding resistance 2.0 Ω. Stall current = 12/2.0 = 6.0 A, maximum torque proportional to 6.0 A. Running at speed where back-EMF is 10 V, current = (12 − 10)/2.0 = 1.0 A, torque one sixth of stall. Electrical input running: 12 V × 1.0 A = 12 W; heating I²R = 2.0 W; mechanical output about 10 W. Balance holds. This is why a stalled motor overheats: full voltage across resistance, no back-EMF, no mechanical output, all input becomes heat.

## Calculation exercises

1. A loop N = 80, I = 1.5 A, A = 0.0030 m² in B = 0.25 T. Find μ and τ at θ = 90, 45, and 0 degrees.
2. A rectangular coil 0.12 m by 0.060 m, N = 120, I = 0.80 A, B = 0.50 T. Find maximum torque, and the force on each long side at that orientation.
3. A motor must deliver τ = 2.0 N·m with B = 0.60 T, coil area 0.010 m², N = 200. Find the required current at the maximum-torque orientation. What current if the effective sin θ averages 0.64 over a revolution (the average of |sin θ| is 2/π ≈ 0.64)?
4. A moving-coil meter has N = 150, A = 3.0 × 10⁻⁴ m², B = 0.15 T radial, spring constant (torque per radian) 2.0 × 10⁻⁶ N·m/rad. Find deflection at I = 100 μA, in radians and degrees.
5. A loop with μ = 0.50 A·m² sits in B = 0.80 T at θ = 120 degrees. Find torque magnitude, and state which way it rotates (toward smaller or larger θ). Find U = −μB cos θ.
6. A 24 V motor has winding resistance 3.0 Ω. Find stall current. Running with back-EMF 20 V, find current, electrical input power, heating, and mechanical power.
7. A coil N = 100, A = 0.0040 m², I = 2.0 A, B = 0.35 T is held at θ = 90 degrees, then released. Estimate the work done by magnetic torque as it swings to θ = 0. (Use ΔU.) If the coil's moment of inertia is 2.0 × 10⁻⁵ kg·m², estimate its angular speed passing θ = 0, ignoring friction and induced currents.
8. Two identical loops, μ = 0.20 A·m² each, in B = 0.40 T: one at θ = 20 degrees, one at θ = 160 degrees. Compare torque magnitudes and stability. What happens to each if slightly disturbed?

## Essay prompts

1. Explain commutation to a mechanic who knows engines: why a plain coil in a fixed field stops, what the split ring does each half-turn, and what brushless motors replace it with. Where is the analogy with engine timing useful, and where does it mislead?
2. A moving-coil meter has a linear scale but a moving-iron meter's scale is crowded at the low end. Using τ = NIAB sin θ and spring balance, explain the linear scale, and what the radial-field pole shaping is for.
3. "A stronger magnet always makes a better motor." Assess: torque, back-EMF, speed, heating, cost, and saturation of iron. When would a designer deliberately choose a weaker field?

## Solutions

1. μ = 80 × 1.5 × 0.0030 = 0.36 A·m². τ_max = μB = 0.090 N·m at 90 degrees. At 45 degrees: 0.090 × 0.707 ≈ 0.064 N·m. At 0: zero, stable.
2. A = 0.0072 m². μ = 120 × 0.80 × 0.0072 ≈ 0.69 A·m². τ_max = 0.69 × 0.50 ≈ 0.35 N·m. Force on each long side F = NIaB = 120 × 0.80 × 0.12 × 0.50 ≈ 5.8 N; lever arm 0.060 m gives 0.35 N·m. Consistent.
3. τ = NIAB gives I = 2.0/(200 × 0.010 × 0.60) ≈ 1.7 A at peak orientation. With average factor 0.64, I ≈ 1.7/0.64 ≈ 2.6 A for the same average torque.
4. τ = NIAB = 150 × 1.0 × 10⁻⁴ × 3.0 × 10⁻⁴ × 0.15 ≈ 6.8 × 10⁻⁷ N·m. Deflection = τ/spring constant = 6.8 × 10⁻⁷/2.0 × 10⁻⁶ ≈ 0.34 rad ≈ 19 degrees.
5. τ = μB sin θ = 0.50 × 0.80 × sin 120 ≈ 0.35 N·m, rotating toward smaller θ, i.e. toward alignment. U = −0.50 × 0.80 × cos 120 = −0.40 × (−0.50) = +0.20 J.
6. Stall: 24/3.0 = 8.0 A. Running: I = (24 − 20)/3.0 ≈ 1.3 A. Input 24 × 1.3 ≈ 32 W. Heating I²R ≈ 1.3² × 3.0 ≈ 5.3 W. Mechanical ≈ 27 W (also back-EMF × I = 20 × 1.3 ≈ 27 W). Balance holds within rounding.
7. μ = 100 × 0.0040 × 2.0 = 0.80 A·m². Work from 90 to 0 degrees = μB = 0.80 × 0.35 = 0.28 J. (1/2)Jω² = 0.28 gives ω = sqrt(2 × 0.28/2.0 × 10⁻⁵) ≈ 170 rad/s. In reality induced EMF in the swinging coil and friction reduce this; the estimate is an upper bound.
8. Torque magnitude μB sin θ: sin 20 = sin 160 ≈ 0.34, so both τ ≈ 0.20 × 0.40 × 0.34 ≈ 0.027 N·m. The θ = 20 degree loop is near stable alignment and returns toward θ = 0 if disturbed. The θ = 160 degree loop is near unstable anti-alignment; a disturbance sends it flipping toward θ = 0 the long way around, gaining speed. Same torque magnitude, opposite stability: torque value alone does not tell you the fate; the sign of dτ/dθ does.

## Summary

A current loop in uniform B feels no net force but a torque τ = NIAB sin θ = μB sin θ, with θ measured from the loop normal, maximum edge-on, zero at alignment (stable) and anti-alignment (unstable). Commutation keeps a motor's torque one-signed; a spring balances a meter's torque into a linear scale, helped by radial-field geometry. Back-EMF links torque, current, speed, and power balance. You can now size motor and meter coils and reason about stall, running, and stability. Forward: Topic 7 promotes μ to a full dipole theory — energy, field of a dipole, and permanent magnets.
