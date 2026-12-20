# 6. Projectile Motion

Kick a football and it rises, slows vertically, hangs for an instant, and falls in a curve. Throw a stone from a cliff and it curves down to the water. A **projectile** is an object moving under gravity alone after launch, air resistance neglected. Its motion looks two-dimensional and complicated, but it is two one-dimensional motions sharing a clock: horizontally, constant velocity; vertically, free fall. That split, plus g = 9.8 m/s², solves every projectile problem in this topic.

## The component equations

Launch from origin with speed v₀ at angle θ above horizontal. Components: v₀x = v₀ cos θ, v₀y = v₀ sin θ. Acceleration: a_x = 0, a_y = −g. Then:

x(t) = v₀ cos θ · t
y(t) = v₀ sin θ · t − (1/2)g·t²
v_x = v₀ cos θ (constant)
v_y(t) = v₀ sin θ − g·t

Time is the shared variable. Strategy for any problem: write both components, identify the unknown, use the vertical equation for times and heights, the horizontal for distances. If launch and landing heights differ, do not use symmetry shortcuts; solve y(t) = y_land as a quadratic and take the positive root.

Eliminating t (t = x/(v₀ cos θ)) gives the trajectory:

y = x tan θ − g·x²/(2 v₀² cos²θ)

a parabola opening downward. The path shape depends on v₀ and θ; the timing along it is separate information.

## Range, height, flight time (level ground)

For launch and landing at the same height: flight time T = 2v₀ sin θ/g (up time doubled). **Range** R = v₀x·T = v₀² sin(2θ)/g. Maximum height H = (v₀ sin θ)²/(2g). Range is maximum at θ = 45°, where sin(2θ) = 1, giving R_max = v₀²/g. Angles θ and 90° − θ give the same range (sin(2θ) symmetric about 45°): a low flat throw and a high lob can land at the same spot, with very different flight times. Height, by contrast, grows monotonically with θ.

These formulas assume level ground and no drag. Memorising them without the assumptions is how errors happen; deriving from components takes under a minute and works for cliffs and rooftops too.

## Worked example 1: level-ground launch

A ball is launched at 30 m/s at 40° above horizontal from ground level. Find flight time, range, and maximum height.

Components: v₀x = 30 cos 40° = 23.0 m/s; v₀y = 30 sin 40° = 19.3 m/s.
Flight time: T = 2 × 19.3/9.8 = 3.94 s.
Range: R = 23.0 × 3.94 = 90.6 m. Check with formula: v₀² sin(80°)/g = 900 × 0.985/9.8 = 90.5 m. Consistent (rounding).
Height: H = 19.3²/(19.6) = 372/19.6 = 19.0 m.
Size check: 30 m/s is 108 km/h, a strong throw or a machine launch; 90 m range and 19 m height are plausible for it. At the top, velocity is purely horizontal, 23.0 m/s — not zero. The ball never stops moving; only v_y vanishes. That sentence corrects half of all projectile misconceptions.

## Worked example 2: launch from a cliff

A stone is thrown horizontally at 15 m/s from a 45 m cliff. How long to hit the water, how far from the base, and with what velocity?

Horizontal launch: v₀x = 15 m/s, v₀y = 0. Vertical: 45 = (1/2)(9.8)t², so t = √(90/9.8) = 3.03 s — exactly the drop time from Topic 4. Horizontal distance: 15 × 3.03 = 45.5 m. Impact velocity: v_x = 15 m/s, v_y = −9.8 × 3.03 = −29.7 m/s. Speed √(225 + 882) = √1107 = 33.3 m/s, direction arctan(29.7/15) = 63.2° below horizontal. Key insight: horizontal speed does not affect fall time. A dropped stone and a horizontally thrown stone from the same height land simultaneously (neglecting drag). This is component independence made visible, and it surprises almost everyone the first time.

## Air resistance in the real world

Drag reduces range, lowers height, makes the descent steeper than the ascent, and shifts the optimal angle below 45°. For a baseball at 40 m/s, drag is large; real range is far below the vacuum formula. For a dense stone at 15 m/s over 45 m, the vacuum model is decent. Artillery, ballistics, and sports engineering all add drag models and integrate numerically. The vacuum projectile is the baseline you correct from, not the final answer for fast light objects. State the assumption when you use it.

> **Misconception:** "At the top of the trajectory the projectile stops, then falls straight down." Only v_y is zero at the top; v_x continues unchanged, so the projectile moves horizontally at full horizontal speed throughout. Related error: "Horizontal motion keeps it up longer." It does not; fall time depends only on vertical motion and height. And: "45° always gives maximum range." Only for level ground without drag; from a height, the optimal angle is below 45°, and with drag lower still.

## A note on choosing the angle

Because range depends on sin(2θ), the range is insensitive to angle near 45°: at 40° or 50°, sin(80°) = sin(100°) ≈ 0.985, so you lose only about 1.5% of maximum range. Flight time and height, however, change substantially: the 50° launch stays airborne longer and rises higher, which matters if the projectile must clear a wall, a net, or a defender, or must arrive before a target moves. Conversely, a low launch reaches a given range faster and flatter, which is why a football pass to a nearby receiver is thrown on a line and a long punt is kicked high. When a problem asks only for range, many angles work; when it also constrains time, height, or arrival angle, the angle is pinned down. Reading which quantity is actually constrained is half of applied projectile work, and the same logic governs hose nozzles, sprinkler heads, and mortar settings, where the high-angle and low-angle solutions for one target are both tabulated and chosen between for obstacle clearance and time of flight.

## Exercises

1. Launch 25 m/s at 30° from ground level. Find T, R, H.
2. Launch 40 m/s at 60° from ground level. Find T, R, H. Compare R with a 30° launch at the same speed.
3. A ball thrown horizontally at 20 m/s from a 20 m roof: fall time, landing distance from the wall, impact speed.
4. What launch speed at 45° gives range 100 m on level ground? What is H then?
5. A projectile launched at 50 m/s at 37° (sin ≈ 0.60, cos ≈ 0.80) from ground level. Find velocity components at t = 2.0 s and position then.
6. From a 30 m cliff, a stone is thrown at 20 m/s at 30° above horizontal. Find flight time and range from the base. (Solve the quadratic.)
7. A water jet leaves a hose horizontally at 12 m/s, 1.5 m above ground. Where does it land?
8. Two launches, same speed 28 m/s, angles 20° and 70°, level ground. Compare ranges and flight times numerically.

## Solutions

1. v₀y = 12.5 m/s; T = 25/9.8 = 2.55 s. v₀x = 21.7 m/s; R = 21.7 × 2.55 = 55.3 m. H = 156/19.6 = 8.0 m.
2. v₀y = 34.6 m/s; T = 69.3/9.8 = 7.07 s. v₀x = 20 m/s; R = 141 m. H = 1200/19.6 = 61.2 m. At 30°: R = 1600 sin 60°/9.8 = 141 m, same range, but T = 4.08 s and H = 20.4 m.
3. t = √(40/9.8) = 2.02 s. Distance 20 × 2.02 = 40.4 m. v_y = −19.8 m/s; speed √(400 + 392) = 28.1 m/s.
4. R = v₀²/g at 45°, so v₀ = √(100 × 9.8) = 31.3 m/s. H = (v₀ sin 45°)²/(2g) = (22.1)²/19.6 = 25 m, one quarter of the range.
5. v₀x = 40 m/s, v₀y = 30 m/s. At t = 2.0: v_x = 40 m/s, v_y = 30 − 19.6 = 10.4 m/s. x = 80 m; y = 60 − 19.6 = 40.4 m.
6. v₀x = 17.3 m/s, v₀y = 10 m/s. y(t) = 30 + 10t − 4.9t² = 0 gives 4.9t² − 10t − 30 = 0, t = [10 + √(100 + 588)]/9.8 = [10 + 26.2]/9.8 = 3.70 s. Range = 17.3 × 3.70 = 64.0 m.
7. t = √(3.0/9.8) = 0.553 s. Distance 12 × 0.553 = 6.6 m.
8. R = 784 sin(40°)/9.8 = 51.4 m for 20°; sin(140°) = sin(40°), so R = 51.4 m for 70° too. Times: T = 2 × 28 sin 20°/9.8 = 1.95 s versus 2 × 28 sin 70°/9.8 = 5.37 s. Same range, very different flights.

## Essay prompts

1. Explain why a dropped ball and a horizontally thrown ball land at the same time, and what would change with strong air resistance. Why do people find this counterintuitive?
2. The 45° maximum-range rule fails for a shot putter (release above ground, optimal angle near 42°) and more for a javelin with drag and lift. Explain the height effect from the component equations.
3. Design, in words, an experiment to test the vacuum projectile model with a phone camera and a thrown ball. What would you measure, and what deviation would drag produce?

## Summary

Projectile motion splits into horizontal constant velocity and vertical free fall with g = 9.8 m/s², sharing time t. Level-ground results: T = 2v₀ sin θ/g, R = v₀² sin(2θ)/g, H = (v₀ sin θ)²/(2g). For unequal heights, solve the vertical quadratic. Drag breaks the symmetry and reduces range.

**What you can now do:** solve level and elevated projectile problems from components, find impact velocity, and state when the vacuum model is trustworthy.

**Forward link:** relative motion (Topic 7) changes the observer; circular motion (Topic 8) covers acceleration perpendicular to velocity.
