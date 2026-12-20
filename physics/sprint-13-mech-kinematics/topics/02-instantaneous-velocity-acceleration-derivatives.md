# 2. Instantaneous Velocity and Acceleration as Derivatives

A speedometer needle points at 60 km/h at one instant, even though the car was slower a second ago and will be faster a second later. What does "velocity at an instant" mean, when velocity was defined as displacement over a time interval, and an instant has no interval? Calculus answers this: take average velocity over shorter and shorter intervals around that instant, and see what value it approaches. That limit is the derivative. You have met derivatives as slopes and rates in calculus; here they become the two central quantities of mechanics. We use g = 9.8 m/s² where gravity appears.

## Instantaneous velocity

**Instantaneous velocity** v(t) is the derivative of position with respect to time:

v(t) = dx/dt = limit of Δx/Δt as Δt → 0

On an x–t graph it is the slope of the **tangent** line at that point, not a secant. Its sign gives direction of motion at that instant; its magnitude |v| is the **speed**, what a speedometer shows. If x(t) is given as a formula, differentiate it with the rules you know: power rule, sum rule, chain rule.

Example: x(t) = 2t³ − 9t² + 12t (metres, seconds). Then v(t) = 6t² − 18t + 12. At t = 0, v = 12 m/s. At t = 1 s, v = 6 − 18 + 12 = 0: instantaneously at rest. At t = 3 s, v = 54 − 54 + 12 = 12 m/s again. Units check: each term of x must be metres, so the coefficient 2 carries units m/s³, 9 carries m/s², 12 carries m/s. Coefficients in physics formulas are rarely pure numbers; their units are whatever makes the equation consistent. That is a powerful error check.

## Acceleration

**Acceleration** a(t) is the rate of change of velocity:

a(t) = dv/dt = d²x/dt²

Units: (m/s)/s = m/s². Read it as "metres per second, per second": velocity changes by that many m/s each second. For the example above, a(t) = 12t − 18. At t = 0, a = −18 m/s²: velocity is decreasing fast. At t = 1.5 s, a = 0. At t = 3 s, a = +18 m/s².

Signs need care. Acceleration sign alone does not say "speeding up" or "slowing down". Compare signs of v and a:

- v and a same sign: speed increases.
- v and a opposite signs: speed decreases (braking, or rising against gravity).
- v = 0 with a ≠ 0: instantaneously at rest but about to move; the top of a thrown ball's flight is the standard case (Topic 4).

In the example at t = 0: v = +12, a = −18, so the object moves in +x but slows. It stops at t = 1 s (v = 0, a = −6, still pulling it back), moves in −x for a while, stops again at t = 2 s (v = 24 − 36 + 12 = 0), then moves in +x with growing speed. One cubic position function contains a whole story; derivatives let you read it.

## Going backwards: integration

Differentiation goes x → v → a. Integration reverses it, given initial conditions. If a(t) is known, v(t) = v₀ + integral of a dt from 0 to t, where v₀ = v(0). Then x(t) = x₀ + integral of v dt. The constants x₀ and v₀ are not mathematical clutter; they are the physical starting position and velocity, and without them the motion is not determined. This is why mechanics problems always state initial conditions.

A useful graphical version: displacement between two times is the area under the v–t graph; change in velocity is the area under the a–t graph. Areas carry signs: velocity below the time axis contributes negative displacement. When data come as graphs or sensor traces rather than formulas, area estimation is often the only route, and it is a legitimate one.

> **Misconception:** "If velocity is zero, acceleration must be zero." False. Velocity zero means position is momentarily not changing; acceleration is about how velocity is changing. A ball at the top of its arc has v = 0 and a = −9.8 m/s² (with up positive). A car stopped at a light with the driver pressing the accelerator as the clutch engages passes through v = 0 with nonzero a. The reverse error also occurs: constant velocity (a = 0) at high speed is perfectly possible; acceleration measures change, not motion itself. Confusing velocity with acceleration is the single most common mechanics error; the derivative definitions are the cure.

## Worked example 1: from position to everything

A test cart moves with x(t) = 5t² − 20t + 15 (m, s), for t ≥ 0. Find v(t), a(t), when it is at rest, and its position then.

v(t) = 10t − 20. a(t) = 10 m/s², constant. At rest when 10t − 20 = 0, t = 2.0 s. Position then: x(2) = 5(4) − 40 + 15 = −5.0 m. Interpretation: the cart starts at x = 15 m moving at v(0) = −20 m/s (in −x), decelerates (a opposite v), stops at x = −5.0 m at t = 2.0 s, then accelerates back in +x. Check by symmetry: constant acceleration, so motion is symmetric in time about t = 2.0 s; at t = 4.0 s it should be back at x = 15 m with v = +20 m/s. Indeed x(4) = 80 − 80 + 15 = 15 m, v(4) = 20 m/s. Size check: 20 m/s is 72 km/h, fast for a cart but this is a formula exercise, not a product claim.

## Worked example 2: from acceleration back to position

An elevator starts from rest at x = 0 with acceleration a(t) = 1.2 − 0.30t (m/s², t in s), valid for the first 4.0 s. Find v and x at t = 4.0 s.

Integrate: v(t) = 1.2t − 0.15t² + v₀, v₀ = 0. At t = 4.0: v = 4.8 − 2.4 = 2.4 m/s. Integrate again: x(t) = 0.60t² − 0.050t³ + x₀, x₀ = 0. At t = 4.0: x = 0.60(16) − 0.050(64) = 9.6 − 3.2 = 6.4 m. Check plausibility: average velocity over the interval is 6.4/4.0 = 1.6 m/s, between the starting 0 and final 2.4 m/s, as expected since velocity grew throughout (a stayed positive: a(4) = 1.2 − 1.2 = 0, just reaching zero). Acceleration easing to zero is exactly how a comfortable elevator drive is programmed; jerk limits come later in engineering, but the pattern starts here.

## Numerical caution

Real sensors give positions at discrete times with noise. Estimating v by (x₂ − x₁)/(t₂ − t₁) over a very short interval amplifies noise: a 1 mm position error over 1 ms becomes a 1 m/s velocity error. Engineers therefore filter or fit before differentiating. The mathematical derivative assumes a smooth exact function; measured data are neither. Remember this when a computed acceleration from raw GPS data looks absurd — it usually is.

## Exercises

1. x(t) = 4t² − 3t + 7. Find v(t), a(t), and v at t = 2.0 s.
2. x(t) = t³ − 6t² + 9t. Find times when v = 0, and a at those times.
3. A particle has v(t) = 8 − 2t (m/s). Find a, the time it stops, and displacement from t = 0 to that time (integrate or use area).
4. a(t) = 6t, starting from rest at x₀ = 0. Find v(t) and x(t); evaluate at t = 2.0 s.
5. x(t) = 10 cos(2t) (m). Find v(t) and a(t). What is the maximum speed, and where is the object when speed is maximum?
6. At some instant v = −15 m/s and a = +3.0 m/s². Is the object speeding up or slowing down? Estimate v one second later if a stays constant.
7. A v–t graph is a triangle: v rises linearly from 0 to 12 m/s at t = 3.0 s, then falls linearly to 0 at t = 6.0 s. Find displacement and acceleration in each half.
8. Position samples: x = 10.00 m at t = 1.000 s, x = 10.03 m at t = 1.010 s. Estimate v. If each position has ±0.01 m error, how large could the velocity error be?

## Solutions

1. v = 8t − 3; a = 8 m/s². v(2) = 13 m/s.
2. v = 3t² − 12t + 9 = 3(t − 1)(t − 3); v = 0 at t = 1 s and t = 3 s. a = 6t − 12; a(1) = −6 m/s², a(3) = +6 m/s².
3. a = −2 m/s². Stops when 8 − 2t = 0, t = 4.0 s. Displacement = integral 0 to 4 of (8 − 2t) dt = 32 − 16 = 16 m. Triangle area check: (1/2)(4.0)(8) = 16 m.
4. v = 3t²; x = t³. At t = 2.0 s: v = 12 m/s, x = 8.0 m.
5. v = −20 sin(2t); a = −40 cos(2t). Maximum speed 20 m/s when sin(2t) = ±1, i.e. cos(2t) = 0, so x = 0. Speed is greatest passing through the centre, zero at the extremes x = ±10 m.
6. Opposite signs: slowing down (moving in −x, acceleration in +x). v ≈ −15 + 3.0 = −12 m/s.
7. Displacement = triangle area (1/2)(6.0)(12) = 36 m. Acceleration: +12/3.0 = +4.0 m/s², then −12/3.0 = −4.0 m/s².
8. v ≈ 0.03/0.010 = 3.0 m/s. Worst-case error in Δx is 0.02 m, giving velocity error up to 0.02/0.010 = 2 m/s. Short intervals amplify noise.

## Essay prompts

1. Explain what instantaneous velocity means to someone who objects that at a single instant nothing moves. Use the limit and the speedometer.
2. Why is "acceleration" in physics not the same as the everyday word? Give two motions where everyday language and the physics definition disagree.
3. A data logger records position with small errors. Explain why differentiating raw data is dangerous and what you would do instead to estimate velocity and acceleration.

## Summary

Velocity is dx/dt, the tangent slope on an x–t graph; acceleration is dv/dt = d²x/dt², in m/s². Signs of v and a together tell whether speed grows or shrinks. Integration with initial conditions reverses the process; areas under v–t and a–t graphs give displacement and velocity change.

**What you can now do:** differentiate a position function to get velocity and acceleration, find rest instants, integrate acceleration back to position, and judge speeding up versus slowing down from signs.

**Forward link:** constant acceleration (Topic 3) is the integrable special case behind braking distances, free fall, and projectile motion.
