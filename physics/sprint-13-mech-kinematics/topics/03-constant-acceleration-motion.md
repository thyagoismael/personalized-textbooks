# 3. Constant-Acceleration Motion

A car braking hard on a dry road slows at roughly a steady rate until it stops. A dropped stone speeds up at a steady rate (Topic 4). A train pulling away from a station, a lift in its middle phase, a sprinter in the first steps — approximately constant acceleration is everywhere, and it is exactly solvable with three equations. This topic derives them once, from integration, so you never need to memorise them blindly. We use g = 9.8 m/s² when gravity is the acceleration.

## Deriving the equations

Assume acceleration a is constant in time. Integrate a = dv/dt from initial velocity v₀ at t = 0:

v(t) = v₀ + a·t

Integrate again, with initial position x₀:

x(t) = x₀ + v₀·t + (1/2)a·t²

These two are the whole theory. Everything else is algebra. Eliminate t between them (t = (v − v₀)/a, substitute, simplify) to get the time-free relation:

v² = v₀² + 2a(x − x₀)

And because velocity changes linearly, average velocity over an interval is the mean of endpoints, v_avg = (v₀ + v)/2 — true only for constant acceleration, which resolves the misconception flagged in Topic 1. Displacement can then also be written Δx = ((v₀ + v)/2)·t.

That is four equations, but really one assumption. In a problem, list what is known among x₀, x, v₀, v, a, t; pick the equation containing the unknown and only knowns besides it. Set x₀ = 0 and t = 0 at the start whenever you can; it removes clutter without removing physics.

Sign discipline: choose a positive direction and keep it. If east is positive and the car brakes while moving east, a is negative. If up is positive and gravity acts, a = −g = −9.8 m/s². Most wrong answers in this topic are sign errors, not algebra errors.

## Worked example 1: braking distance

A car at 25 m/s (90 km/h) brakes with constant deceleration of magnitude 5.0 m/s². How far does it travel before stopping, and how long does it take?

Take +x in the direction of travel: v₀ = 25 m/s, a = −5.0 m/s², v = 0. Time: 0 = 25 − 5.0t, so t = 5.0 s. Distance from v² = v₀² + 2aΔx: 0 = 625 − 10Δx, so Δx = 62.5 m. Check with average velocity: (25 + 0)/2 = 12.5 m/s over 5.0 s gives 62.5 m. Consistent.

Now the engineering point: braking distance grows with the square of speed. At 50 m/s (180 km/h) with the same deceleration, Δx = 2500/10 = 250 m, four times farther for twice the speed. Add reaction distance: at 25 m/s, one second of driver reaction adds 25 m before braking even starts. Total stopping distance near 88 m from 90 km/h is why following distances are what they are. Quadratic scaling is not an abstraction; it is the difference between a scare and a crash.

## Worked example 2: two-phase motion

A motorcycle accelerates from rest at 3.0 m/s² for 6.0 s, then cruises at constant velocity for 10 s, then brakes at −4.0 m/s² to rest. Find total distance and total time.

Phase 1: v = 0 + 3.0(6.0) = 18 m/s. Δx₁ = (1/2)(3.0)(36) = 54 m.
Phase 2: Δx₂ = 18 × 10 = 180 m.
Phase 3: time to stop 18/4.0 = 4.5 s. Δx₃ = v²/(2|a|) = 324/8 = 40.5 m.
Total distance: 54 + 180 + 40.5 = 274.5 m. Total time: 6.0 + 10 + 4.5 = 20.5 s. Average speed: 274.5/20.5 ≈ 13.4 m/s, below the 18 m/s cruise, as it must be. Method note: split any motion into constant-acceleration phases, carry the final velocity of one phase as the initial velocity of the next, and add displacements. This piecewise approach handles most real vehicle problems.

> **Misconception:** "These equations work for any motion if I use the average acceleration." No. v = v₀ + a·t with a replaced by average acceleration gives the correct final velocity by definition of average acceleration, but x = x₀ + v₀t + (1/2)a·t² then generally gives the wrong position, because position depends on when during the interval the velocity changed. A car that accelerates early covers more distance than one that accelerates late, with the same average acceleration. Use the equations only where a is genuinely (approximately) constant, phase by phase.

## Checking answers like an engineer

Three checks, every time. Units: a·t has units (m/s²)(s) = m/s, matching v; a·t² has units m, matching x; 2aΔx has units m²/s², matching v². If units fail, the equation is wrong before arithmetic begins. Limiting cases: if a = 0, the equations must reduce to v = v₀ and x = x₀ + v₀t. If t = 0, x = x₀ and v = v₀. Size: a human sprint reaches about 10 m/s; a car 0–100 km/h (27.8 m/s) in 8 s means average a ≈ 3.5 m/s². An answer giving a bicycle a = 30 m/s² is wrong however clean the algebra looks.

Also note what constant acceleration does to graphs: x(t) is a parabola, v(t) a straight line, a(t) horizontal. Recognising these shapes in sensor data tells you immediately whether the model fits.

## When the model fails

Real acceleration is rarely perfectly constant: engine force varies with gear and speed, air resistance grows with speed, braking fades as brakes heat. The constant-a model is a first approximation, good for estimates and design margins, not for exact prediction. Knowing a model's limits is part of using it. Later, with Newton's laws and drag forces, you will compute a(t) from forces and integrate numerically when no closed form exists — the numerical methods sprint exists for exactly that.

## Exercises

1. A cyclist accelerates from rest at 1.5 m/s² for 8.0 s. Find final velocity and distance.
2. A car moving at 20 m/s brakes at −4.0 m/s². Find stopping time and distance.
3. An object starts at v₀ = 6.0 m/s with a = −2.0 m/s². Find v and Δx at t = 5.0 s, and explain the sign of Δx.
4. A train accelerates from 10 m/s to 30 m/s over 400 m at constant a. Find a and the time taken.
5. From rest, a dragster covers 100 m in 4.0 s at constant a. Find a and final velocity. Comment on the size of a in units of g.
6. A ball rolls up a ramp with v₀ = 8.0 m/s, a = −2.0 m/s² (up positive). How far up does it go, and when does it return to the start? What is its velocity then?
7. Two cars: A starts from rest with a = 2.0 m/s²; B passes the start line at the same moment at constant 15 m/s. When and where does A catch B?
8. A driver at 30 m/s reacts for 0.80 s, then brakes at −6.0 m/s². Find total stopping distance. Compare with braking distance alone.

## Solutions

1. v = 1.5 × 8.0 = 12 m/s. Δx = (1/2)(1.5)(64) = 48 m.
2. t = 20/4.0 = 5.0 s. Δx = 400/(2 × 4.0) = 50 m.
3. v = 6.0 − 10 = −4.0 m/s. Δx = 6.0(5.0) + (1/2)(−2.0)(25) = 30 − 25 = 5.0 m. Still net positive displacement: it moved forward, stopped at t = 3.0 s, and came back partway.
4. v² = v₀² + 2aΔx: 900 = 100 + 800a, a = 1.0 m/s². Time: (30 − 10)/1.0 = 20 s. Check: average v 20 m/s × 20 s = 400 m.
5. 100 = (1/2)a(16), a = 12.5 m/s² ≈ 1.28g. v = 12.5 × 4.0 = 50 m/s (180 km/h). Plausible for a dragster, impossible for a road car on street tyres — friction limits a to roughly μg.
6. Stops after Δx = 64/(2 × 2.0) = 16 m, at t = 4.0 s. Returns at t = 8.0 s with v = 8.0 − 16 = −8.0 m/s: same speed, reversed. Symmetry of constant acceleration.
7. Positions: x_A = (1/2)(2.0)t² = t²; x_B = 15t. Equal when t² = 15t, t = 15 s (besides t = 0). x = 225 m. A's velocity then is 30 m/s, double B's — it catches up only by going faster at the end.
8. Reaction distance: 30 × 0.80 = 24 m. Braking: 900/(12) = 75 m. Total 99 m. Reaction adds about a third; at higher speed its share shrinks while braking distance grows quadratically.

## Essay prompts

1. Explain why braking distance scales with speed squared, to a new driver, without equations first and then with one equation. What does this imply for speed limits in rain, where deceleration might halve?
2. The constant-acceleration equations were derived, not handed down. Reconstruct the derivation in words and state exactly where the assumption "a constant" was used.
3. A manufacturer claims 0–100 km/h in 6.0 s and a top speed of 200 km/h. What can and cannot you infer about acceleration at high speed? What extra data would you ask for?

## Summary

For constant a: v = v₀ + a·t, x = x₀ + v₀t + (1/2)a·t², v² = v₀² + 2aΔx, and v_avg = (v₀ + v)/2. Split real motion into constant-a phases, keep signs consistent, and check units, limits, and size. Braking distance scales with v².

**What you can now do:** solve any constant-acceleration problem from knowns and unknowns, handle multi-phase vehicle motion, and estimate stopping distances including reaction time.

**Forward link:** free fall (Topic 4) is constant acceleration with a = −g; projectile motion (Topic 6) runs it independently in two directions.
