# 1. Angular kinematics: describing rotation

A ceiling fan blade tip moves fast. A point near the hub moves slowly. Yet the blade is one rigid object, so both points finish each revolution together. Describing rotation point by point with ordinary speed is therefore clumsy: every radius has a different speed. The fix is to describe the angle turned, which is the same for the whole blade, and then recover each point's speed from its distance from the axle. That is angular kinematics: the rotation version of position, velocity, and acceleration. Motors, wheels, turbines, drills, and planets all speak this language.

If radians are already comfortable, skim to section 1.3 and do the exercises.

## 1.1 Angle in radians

An **angle** θ (theta) measures how far something has turned. Degrees divide a circle into 360 arbitrary parts. Physics prefers the **radian** (rad), defined by arc length: θ = s / r, where s is the length of arc swept out at radius r. One radian is the angle for which arc length equals radius. A full circle has arc 2πr, so a full turn is 2π rad ≈ 6.283 rad, and 180° = π rad. To convert, multiply degrees by π/180; multiply radians by 180/π to get degrees.

Why insist on radians? Because the formulas become clean. Arc length is s = rθ with no correction factor. In degrees it would be s = rθ(π/180), and every later formula would carry that junk factor. Radians are dimensionless — metres divided by metres — but we write "rad" to remind ourselves an angle is meant.

Worked check. A wheel of radius 0.35 m rolls so its rim arc moves 2.1 m. The angle turned is θ = s/r = 2.1/0.35 = 6.0 rad, just under one full turn (6.283 rad). Units: m/m, dimensionless, as expected. Size check: circumference is 2π(0.35) ≈ 2.20 m, so 2.1 m is slightly less than one revolution. Consistent.

> **Misconception:** "Radians are just another unit like degrees, so I can use degrees in formulas if I am consistent." No. The formulas s = rθ, v = rω, and a = rα are derived assuming radians. Feed in degrees and every answer is wrong by a factor near 57.3. Convert first, always.

## 1.2 Angular velocity and acceleration

**Angular velocity** ω (omega) is the rate of change of angle: ω = dθ/dt, in rad/s. It is the rotation analogue of velocity. A common shop unit is revolutions per minute (rpm). Convert: multiply rpm by 2π/60 to get rad/s. A drill at 1,500 rpm has ω = 1,500 × 2π/60 ≈ 157 rad/s. The **period** T is the time for one revolution, T = 2π/ω, and the **frequency** f = 1/T counts revolutions per second (hertz, Hz). So ω = 2πf.

**Angular acceleration** α (alpha) is the rate of change of ω: α = dω/dt, in rad/s². It is the analogue of linear acceleration. Sign matters: choose a positive turning direction (say counterclockwise seen from one side), and ω, α carry signs accordingly. Speeding up in the positive direction gives α with the same sign as ω; braking gives opposite signs. This is exactly the sign logic of one-dimensional motion, transplanted.

For constant α, the familiar kinematic equations reappear with θ, ω, α in place of x, v, a:

$$ ω = ω₀ + αt $$

$$ θ = θ₀ + ω₀t + (1/2)αt² $$

$$ ω² = ω₀² + 2α(θ − θ₀) $$

Worked check. A motor shaft starts from rest and reaches 1,800 rpm in 3.0 s at constant α. Final ω = 1,800 × 2π/60 ≈ 188 rad/s. Then α = Δω/Δt = 188/3.0 ≈ 63 rad/s². Angle turned while spinning up: θ = (1/2)αt² = 0.5 × 63 × 9.0 ≈ 283 rad, which is 283/(2π) ≈ 45 revolutions. Check by average ω: mean ω is 94 rad/s over 3.0 s, giving 282 rad. Agreement confirms the arithmetic.

## 1.3 From angle to point motion: v = rω

A point at radius r on a rotating rigid body moves along a circle. Its arc length is s = rθ, so differentiating gives its **tangential speed** v = rω. Direction: tangent to the circle, perpendicular to the radius. This one line explains the fan: double the radius, double the speed, same ω.

Tangential acceleration — the rate at which the point's speed changes — is a_t = rα. But even at constant ω, the point's velocity direction rotates, so it accelerates toward the centre. That **centripetal acceleration** is a_c = v²/r = rω², directed inward. Total acceleration combines both components at right angles. Keep them separate in your head: α changes the speed, ω²/r bends the path.

Worked check. A car tyre radius 0.32 m, car moving 25 m/s (90 km/h). Wheel ω = v/r = 25/0.32 ≈ 78 rad/s, about 750 rpm. A point on the tread has centripetal acceleration rω² = 0.32 × 78² ≈ 1,950 m/s², roughly 200 times gravity. That is why tyre balance and tread integrity matter at highway speed: the rubber is being yanked inward with enormous acceleration just to stay on the circle. Units: m × (rad/s)² = m/s². Correct.

## 1.4 ω as a vector

Angular velocity is a vector pointing along the rotation axis, by the **right-hand rule**: curl your fingers in the turning direction, your thumb points along ω. This sounds like a bookkeeping trick until Topic 8, where torque perpendicular to ω makes the axis itself move. For now, note that two rotations about different axes add as vectors, and that "clockwise" is meaningless until you say from which side you look. The axis vector removes that ambiguity. Likewise α is a vector along the axis when the axis is fixed; if the axis moves, α can have a component perpendicular to ω, which is precession territory.

A rigid body rotating about a fixed axis is fully described by one number θ(t). That economy is the point. Every point's motion follows from r and θ. The next topics ask what causes α (torque), what resists it (moment of inertia), and what is conserved when nothing pushes (angular momentum).

## Exercises — calculation

1. Convert to radians: 30°, 135°, 270°. Convert to degrees: 0.50 rad, 4.0 rad.
2. A wheel turns through 12 rad in 0.40 s at constant ω. Find ω in rad/s and rpm, and the period.
3. A fan at 300 rpm has blade radius 0.60 m. Find ω and the tip speed.
4. A shaft accelerates from rest at α = 20 rad/s² for 5.0 s. Find final ω, angle turned, and revolutions.
5. A grinding wheel (r = 0.10 m) spins at 3,000 rpm. Find rim speed and centripetal acceleration of a rim point.
6. A car wheel (r = 0.30 m) rotates at 60 rad/s. How fast is the car, in m/s and km/h? How far does it travel in 10 s?
7. A motor slows from 120 rad/s to 40 rad/s in 2.0 s at constant α. Find α and the angle turned while slowing.
8. Earth rotates once per day. Find ω in rad/s, and the speed of a point on the equator (r = 6.37 × 10⁶ m).

## Exercises — essay

1. Explain to a shopkeeper why a larger pulley rim moves faster than a smaller one on the same shaft, even though "they turn together". Use v = rω but in plain words.
2. A point on a spinning wheel has acceleration even when the wheel's speed never changes. Explain where that acceleration points, what it does, and what would happen to a loose bolt if it vanished.
3. Why does physics insist on radians instead of degrees? Give one formula that breaks in degrees and explain the factor that appears.

## Solutions

1. 30° = 0.524 rad; 135° = 2.36 rad; 270° = 4.71 rad. 0.50 rad = 28.6°; 4.0 rad = 229°.
2. ω = 12/0.40 = 30 rad/s = 30 × 60/(2π) ≈ 286 rpm. T = 2π/30 ≈ 0.21 s.
3. ω = 300 × 2π/60 ≈ 31.4 rad/s. Tip speed v = rω = 0.60 × 31.4 ≈ 18.8 m/s.
4. ω = αt = 100 rad/s. θ = (1/2)(20)(25) = 250 rad ≈ 39.8 revolutions.
5. ω = 3,000 × 2π/60 ≈ 314 rad/s. v = 0.10 × 314 = 31.4 m/s. a_c = rω² = 0.10 × 314² ≈ 9,870 m/s², about 1,000 g. This is why grinding wheels have maximum rpm ratings and guards.
6. v = rω = 0.30 × 60 = 18 m/s = 64.8 km/h. Distance = 18 × 10 = 180 m.
7. α = (40 − 120)/2.0 = −40 rad/s². θ = ω₀t + (1/2)αt² = 240 − 80 = 160 rad. Check with average ω = 80 rad/s × 2.0 s = 160 rad.
8. ω = 2π/86,400 ≈ 7.27 × 10⁻⁵ rad/s. v = rω = 6.37 × 10⁶ × 7.27 × 10⁻⁵ ≈ 463 m/s. You are moving at 463 m/s right now, plus Earth's orbital motion.

## Summary

Rotation is described by angle θ in radians, angular velocity ω = dθ/dt, and angular acceleration α = dω/dt, with kinematic equations copied from linear motion. A point at radius r has speed v = rω, tangential acceleration rα, and centripetal acceleration rω² toward the axis. ω is a vector along the axis by the right-hand rule.

**What you can now do:** convert between rpm, rad/s, Hz, and period; use constant-α equations; find rim speeds and centripetal accelerations and sanity-check them.

**Forward:** Topic 2 asks what causes α. The answer is torque, and it leads to rotational dynamics (mech-rotation) and later to rigid-body mechanics in engineering statics and dynamics.
