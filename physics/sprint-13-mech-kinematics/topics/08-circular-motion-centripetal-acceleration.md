# 8. Circular Motion and Centripetal Acceleration

A stone whirled on a string, a car on a roundabout, a satellite in orbit, the tip of a fan blade: all move in circles, all accelerate continuously, even at constant speed. Topic 5 warned that turning is acceleration. This topic quantifies it. **Uniform circular motion** is motion in a circle of radius r at constant speed v. We use g = 9.8 m/s² for comparisons with gravity, the natural unit for how violent an acceleration feels.

## Period, frequency, angular speed

One revolution covers circumference 2πr. The **period** T is the time per revolution; **frequency** f = 1/T is revolutions per second, in hertz (Hz). Speed and period: v = 2πr/T. **Angular speed** ω (omega) is angle swept per second, in radians per second: ω = 2π/T = 2πf. Since arc length s = rθ with θ in radians, v = ωr. Radians are not optional decoration here; the formulas assume them. Convert: 1 revolution = 2π rad; rpm to rad/s multiply by 2π/60 ≈ 0.105. A motor at 3000 rpm has ω = 314 rad/s.

Angle itself can be a function of time, θ(t), with ω = dθ/dt and angular acceleration α = dω/dt, exact analogues of x, v, a. For constant α, the Topic 3 equations repeat with θ, ω, α in place of x, v, a. Rotational mechanics later in the graph builds directly on this.

## Centripetal acceleration

In uniform circular motion, velocity is tangent to the circle, constantly rotating. Its rate of change points toward the centre, with magnitude:

a_c = v²/r = ω²r

**Centripetal** means centre-seeking. Derivation sketch: in a short time Δt the velocity direction rotates by Δθ = ωΔt; the change in velocity vector has magnitude approximately vΔθ (for small Δθ) and points inward; dividing by Δt gives a = vω = v²/r. The full vector derivation uses the same limit idea as Topic 2.

Two scalings to remember. At fixed radius, a_c grows with v²: double the speed on a curve, four times the required inward acceleration. At fixed speed, smaller radius means larger a_c: tight curves are dangerous at speeds that are safe on gentle ones. Road design, roller coasters, and centrifuges all live on a_c = v²/r.

If speed also changes (non-uniform circular motion), acceleration has two components: centripetal v²/r inward, plus **tangential** component a_t = dv/dt along the tangent, changing the speed. Total magnitude √(a_c² + a_t²). A car accelerating out of a roundabout has both.

## Worked example 1: car on a curve

A car rounds a flat curve of radius 50 m at 15 m/s (54 km/h). Find a_c and compare with g. What speed doubles a_c? What speed gives a_c = g?

a_c = 225/50 = 4.5 m/s² ≈ 0.46g. Doubling a_c needs v multiplied by √2: 21.2 m/s. For a_c = 9.8: v = √(9.8 × 50) = √490 = 22.1 m/s (80 km/h). Interpretation: friction between tyres and road must supply this inward acceleration (next sprint makes that precise). Dry-road friction can supply roughly up to μg with μ near 0.7–1.0; wet road far less. At 22 m/s on this curve you are asking for 1.0g sideways — at or beyond the limit, and the car slides outward, not because of an outward force, but because insufficient inward force lets it follow a straighter path. That distinction matters.

## Worked example 2: rotating machinery

A centrifuge rotor of radius 0.10 m spins at 6000 rpm. Find ω, rim speed, and a_c in units of g.

ω = 6000 × 2π/60 = 628 rad/s. Rim speed v = ωr = 62.8 m/s. a_c = ω²r = 628² × 0.10 = 39,400 m/s² ≈ 4020g. Check via v²/r: 62.8²/0.10 = 39,400 m/s². Consistent. Thousands of g is the point of a centrifuge: it separates blood components and enriches uranium by making "gravity" enormous. It also explains why rotors are precision-balanced and armoured: at 63 m/s rim speed, a fragment carries serious kinetic energy.

For scale at the other extreme: Earth orbiting the Sun, r = 1.50 × 10¹¹ m, T = 1 year = 3.16 × 10⁷ s, v = 2πr/T = 29,800 m/s, a_c = v²/r = 0.0059 m/s², about 0.0006g. Tiny acceleration, enormous speed, huge radius. The same formula spans centrifuges and planets; that range is why it is worth learning exactly.

> **Misconception:** "Centrifugal force throws you outward in a turning car." In an inertial frame there is no outward force on you. The car turns inward under friction; your body tends to continue straight (inertia), so relative to the car you press against the outer door, and the door pushes you inward, supplying your centripetal acceleration. "Centrifugal force" is a bookkeeping term that appears only in rotating (non-inertial) frames. A second misconception: "Constant speed means no acceleration, so circular motion needs no force." Velocity direction changes, so acceleration is nonzero, so a net inward force is required — string tension, friction, gravity, as the case may be.

## Banked curves and loops, preview

Engineers tilt (bank) curves so the road's normal force has an inward component, reducing reliance on friction. At the design speed, a banked curve needs no friction at all: tan θ = v²/(rg). For r = 50 m, v = 15 m/s: tan θ = 4.5/9.8 = 0.459, θ = 24.7° — steep, which is why highway curves use large radii instead. Vertical loops need v²/r at the top at least g to stay on the track without restraints. The force analysis behind these belongs to the next sprint; the kinematics, a_c = v²/r, is already yours.

## Exercises

1. A wheel of radius 0.35 m rolls so its rim speed relative to the axle is 7.0 m/s. Find ω, T, and a_c of a rim point.
2. A satellite in circular orbit at r = 6.8 × 10⁶ m from Earth's centre has period 92 min. Find v and a_c. Compare a_c with g.
3. A car takes a curve of radius 80 m. What speed gives a_c = 0.40g? Give km/h too.
4. A record turntable spins at 33 rpm; a point at r = 0.15 m: find ω, v, a_c.
5. A stone on a 0.80 m string moves in a horizontal circle at 4.0 m/s. Find T and a_c. If speed doubles, what happens to a_c and T?
6. A cyclist leans into a turn of radius 12 m at 8.0 m/s. Find a_c and the lean angle from vertical, using tan θ = a_c/g.
7. Non-uniform: a car on a 40 m curve has speed 12 m/s and is accelerating tangentially at 2.0 m/s². Find total acceleration magnitude and its angle from the inward radial direction.
8. A washing-machine drum, radius 0.25 m, spins at 1200 rpm. Find a_c at the drum wall in g units. Why does this extract water?

## Solutions

1. ω = v/r = 20 rad/s. T = 2π/20 = 0.314 s. a_c = 49/0.35 = 140 m/s² ≈ 14g.
2. T = 5520 s. v = 2π(6.8 × 10⁶)/5520 = 7740 m/s. a_c = v²/r = (5.99 × 10⁷)/(6.8 × 10⁶) = 8.8 m/s² ≈ 0.90g. Orbit is continuous free fall with sideways speed; gravity supplies a_c.
3. a_c = 0.40 × 9.8 = 3.92 m/s². v = √(3.92 × 80) = √314 = 17.7 m/s = 64 km/h.
4. ω = 33 × 0.105 = 3.46 rad/s. v = 3.46 × 0.15 = 0.52 m/s. a_c = ω²r = 12.0 × 0.15 = 1.8 m/s².
5. T = 2π(0.80)/4.0 = 1.26 s. a_c = 16/0.80 = 20 m/s² ≈ 2.0g. Double speed: a_c quadruples to 80 m/s²; T halves to 0.63 s.
6. a_c = 64/12 = 5.33 m/s². tan θ = 5.33/9.8 = 0.544, θ = 28.5° from vertical.
7. a_c = 144/40 = 3.6 m/s² inward; a_t = 2.0 m/s² tangential. Total √(12.96 + 4.0) = √16.96 = 4.12 m/s², at arctan(2.0/3.6) = 29.1° from radial toward tangential.
8. ω = 1200 × 0.105 = 125.7 rad/s. a_c = ω²r = 15,800 × 0.25 = 3950 m/s² ≈ 403g. Water is flung outward relative to the drum (inertially, it goes straight while the drum curves away) through holes in the wall; 400g vastly exceeds gravity's hold.

## Essay prompts

1. Explain to a passenger why they feel thrown outward in a turning car when physics says the net force on them points inward. Where does the inward force come from, concretely?
2. Speed limits on curves are set with a_c = v²/r and friction limits in mind. Argue why doubling speed on a curve is far more dangerous than it feels, and why wet roads change the limit.
3. A satellite in orbit is in free fall yet never lands. Explain using centripetal acceleration and horizontal velocity, and estimate what would happen if its speed dropped by half.

## Summary

Uniform circular motion: v = 2πr/T = ωr, with ω = 2π/T. Acceleration points to the centre with magnitude a_c = v²/r = ω²r, even at constant speed. Non-uniform motion adds a tangential component dv/dt. There is no outward force in an inertial frame; insufficient inward force means a straighter path.

**What you can now do:** compute period, angular speed, and centripetal acceleration for vehicles, machinery, and orbits; compare accelerations with g; and explain turning without invoking centrifugal force.

**Forward link:** Newton's laws (mech-newtons-laws) supply the inward forces this kinematics requires; rotation and gravitation nodes extend circular motion to rigid bodies and orbits.
