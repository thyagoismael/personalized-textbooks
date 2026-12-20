# 5. Vector Kinematics in Two and Three Dimensions

A drone does not move along a line. It drifts east, north, and up at once, and its controller tracks all three. One-dimensional kinematics was training; real motion lives in two or three dimensions, and the tool for it is the vector, which you met in algebra and linear algebra. The good news: the derivative definitions do not change. Position becomes a vector r(t), velocity is dr/dt, acceleration is dv/dt, and each component behaves like a 1D motion of its own. We use g = 9.8 m/s² where gravity appears.

## Position, velocity, acceleration as vectors

Write position with unit vectors î, ĵ, k̂ along x, y, z axes:

r(t) = x(t)î + y(t)ĵ + z(t)k̂

**Velocity** v = dr/dt, computed component by component: v = v_x î + v_y ĵ + v_z k̂ with v_x = dx/dt, and so on. **Acceleration** a = dv/dt = d²r/dt², likewise componentwise. Speed is the magnitude |v| = √(v_x² + v_y² + v_z²). Direction of velocity is the direction of motion at that instant — the tangent to the path. Acceleration, however, need not point along the path: it points wherever velocity is changing toward, which includes turning (Topic 8).

Displacement Δr = r_f − r_i is a vector; average velocity is Δr/Δt. In components, everything from Topics 1–3 applies per axis. That independence of components is the working principle of this whole topic: solve x-motion and y-motion separately, then recombine. It holds because the axes are perpendicular and the derivative acts componentwise. When forces enter (next sprint), gravity acts only in y, which is why projectile motion splits so cleanly.

## Worked example 1: differentiating a path

A particle moves with r(t) = (3t²)î + (4t − t²)ĵ, metres and seconds. Find v(t), a(t), speed at t = 2.0 s, and where it is then.

v(t) = 6t î + (4 − 2t) ĵ. a(t) = 6 î − 2 ĵ, constant. At t = 2.0 s: r = 12 î + (8 − 4) ĵ = (12, 4) m. v = 12 î + 0 ĵ, speed 12 m/s, moving purely in +x at that instant, even though a has a −y component that will curve it downward next. Check units: coefficient 3 in 3t² carries m/s², so v_x = 6t has (m/s²)(s) = m/s. Consistent. Note a is constant as a vector, so Topic 3 equations apply componentwise with a_x = 6, a_y = −2.

## Worked example 2: components from magnitude and angle

A ball is launched at 30 m/s at 40° above horizontal. Find components. Later its velocity is measured as v = 23 î − 5.0 ĵ m/s. Find its speed and direction then.

Launch: v_x = 30 cos 40° = 30 × 0.766 = 23.0 m/s. v_y = 30 sin 40° = 30 × 0.643 = 19.3 m/s. Check: √(23.0² + 19.3²) = √(529 + 372) = √901 = 30.0 m/s. Good — always verify components reconstruct the magnitude.

Later: speed = √(23² + 5.0²) = √(529 + 25) = √554 = 23.5 m/s. Direction: arctan(−5.0/23) = −12.3°, i.e. 12.3° below horizontal. Note v_x is unchanged from launch (23 m/s): with no horizontal acceleration, horizontal velocity is constant. That observation is the heart of Topic 6.

Angle conventions cause silent errors. State them: "40° above horizontal", "30° east of north". The component adjacent to the angle gets cosine, the opposite gets sine — but only after you identify which side is adjacent. Drawing the triangle, even roughly, prevents the classic sin/cos swap.

## Relative position and the path

The **path** (trajectory) is the curve traced by r(t). Eliminating t between x(t) and y(t) gives y as a function of x, the shape of the path without timing. For constant acceleration in y and constant velocity in x, that shape is a parabola (Topic 6). For uniform circular motion it is a circle (Topic 8). Knowing the path shape and knowing the timing along it are different information; r(t) contains both.

In three dimensions nothing conceptual changes: add z. A drone with r(t) = 2t î + 3t² ĵ + (10 − t) k̂ has v = 2 î + 6t ĵ − 1 k̂ and a = 6 ĵ. Speed at t = 1 s: √(4 + 36 + 1) = √41 = 6.4 m/s. GPS, robotics, and flight dynamics all run on exactly this componentwise bookkeeping, usually with more axes and rotating frames, but the derivative idea is identical.

> **Misconception:** "If speed is constant, acceleration is zero." False in more than one dimension. Acceleration is the rate of change of the velocity vector; turning changes the vector even at constant speed. A car rounding a curve at steady 15 m/s accelerates toward the centre of the curve (Topic 8). The 1D intuition — acceleration means speeding up or slowing down — only covers the component of a parallel to v. The perpendicular component turns the motion. Decomposing a into parallel (speed change) and perpendicular (direction change) parts is a permanent tool from here on.

## Adding vectors in motion problems

Velocity addition appears when motions combine: a boat crossing a river, a plane in wind, a person walking in a moving train. The rule is vector addition of components (Topic 7 treats reference frames properly). Quick example: a boat heads north at 4.0 m/s relative to the water; the river flows east at 3.0 m/s. Relative to the bank, v = 3.0 î + 4.0 ĵ, speed 5.0 m/s, direction arctan(3.0/4.0) = 36.9° east of north. To land directly opposite the start, the boat must head partly upstream so the eastward components cancel — a standard navigation calculation, done entirely with components.

## Exercises

1. r(t) = (5t)î + (2t²)ĵ. Find v(t), a(t), and speed at t = 3.0 s.
2. A velocity is v = −6.0 î + 8.0 ĵ m/s. Find speed and direction (angle from +x axis).
3. Resolve 50 m/s at 30° below horizontal into components (x horizontal, y up).
4. r(t) = (t³)î + (6t)ĵ − (2t²)k̂. Find v and a at t = 1.0 s, and speed then.
5. A particle moves from r_i = (2, −3) m to r_f = (−4, 5) m in 4.0 s. Find Δr and average velocity (components, magnitude, direction).
6. v(t) = (4 − 2t)î + 3ĵ m/s, r(0) = 0. Find r(t). When is v_x = 0, and where is the particle then?
7. A plane flies north at 60 m/s relative to the air; wind blows east at 15 m/s. Find velocity relative to the ground: speed and direction. How far east does it drift in 10 min if uncorrected?
8. A particle has constant a = 2.0 î − 9.8 ĵ m/s² and initial v₀ = 10 î + 10 ĵ m/s, r₀ = 0. Find r and v at t = 2.0 s.

## Solutions

1. v = 5 î + 4t ĵ; a = 4 ĵ m/s². At t = 3.0: v = (5, 12), speed 13 m/s.
2. Speed √(36 + 64) = 10 m/s. Angle arctan(8.0/−6.0) in quadrant II: 180° − 53.1° = 126.9° from +x.
3. v_x = 50 cos 30° = 43.3 m/s. v_y = −50 sin 30° = −25 m/s.
4. v = 3t² î + 6 ĵ − 4t k̂; at t = 1: (3, 6, −4), speed √(9 + 36 + 16) = √61 = 7.8 m/s. a = 6t î − 4 k̂; at t = 1: (6, 0, −4) m/s².
5. Δr = (−6, 8) m. v_avg = (−1.5, 2.0) m/s, magnitude 2.5 m/s, direction 126.9° from +x (53.1° west of north).
6. Integrate: r = (4t − t²)î + 3t ĵ. v_x = 0 at t = 2.0 s; r = (8 − 4, 6) = (4, 6) m.
7. v_ground = 15 î + 60 ĵ; speed √(225 + 3600) = √3825 = 61.8 m/s; direction arctan(15/60) = 14.0° east of north. Drift: 15 × 600 = 9000 m = 9.0 km east.
8. v = v₀ + a·t = (10 + 4.0, 10 − 19.6) = (14, −9.6) m/s. r = v₀t + (1/2)a·t² = (20 + 4.0, 20 − 19.6) = (24, 0.4) m.

## Essay prompts

1. Explain why x and y motions can be solved independently, and give a situation where components would not be independent. What property of the axes and the acceleration makes independence work here?
2. A car at constant speed on a curve is accelerating. Explain this to a driver who insists the speedometer proves otherwise, using velocity as a vector.
3. Why do engineers decompose vectors into components instead of working with magnitudes and angles throughout? Where do angles cause trouble that components avoid?

## Summary

Position, velocity, and acceleration are vectors; derivatives act component by component, so each axis is a 1D problem. Speed is |v|; direction of v is the path tangent; a can turn motion without changing speed. Resolve with sine and cosine after stating the angle convention, and verify components reconstruct the magnitude.

**What you can now do:** differentiate and integrate vector motion, resolve and recombine components, find speed and direction, and add velocities componentwise.

**Forward link:** projectile motion (Topic 6) is component independence with a_x = 0, a_y = −g; circular motion (Topic 8) is the perpendicular-acceleration case.
