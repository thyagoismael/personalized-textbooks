# 4. Line integrals and work

Push a loaded cart along a path through a workshop. The force you must exert changes along the way: uphill segments cost more, a turn into the wind costs more, a downhill segment pays you back. Total work is not force times distance with single numbers. It is the accumulation, step by step, of the component of force along each small step. The line integral is that accumulation made precise. It is also how voltage is defined, how circulation is computed, and how you will check energy budgets in every machine you ever analyse.

## 4.1 Work as an integral along a curve

Let a curve C be given parametrically by r(t) = (x(t), y(t), z(t)) for t from a to b, as in Calculus III. A small step along the curve is dr = r′(t) dt. The work done by a force field F along that step is F · dr: only the component of F parallel to the step does work; the perpendicular component merely steers. Summing all steps gives the **line integral**

$$ W = ∫_C F·dr = ∫_a^b F(r(t))·r′(t) dt $$

The recipe is mechanical. One: parametrize the curve. Two: substitute the parametrization into F. Three: compute r′(t), take the dot product, integrate in t. Every line integral in this topic is those three steps. The physics is in choosing the path and interpreting the sign: positive W means the field does work on the object, negative means the object does work against the field.

Worked example. F = (x, y), path the straight segment from (0, 0) to (1, 2). Parametrize r(t) = (t, 2t), t from 0 to 1. Then F(r(t)) = (t, 2t) and r′(t) = (1, 2). Dot product: t + 4t = 5t. Integrate 0 to 1: 5/2 = 2.5. Check by potential: F = ∇f with f = (x² + y²)/2, and f(1, 2) − f(0, 0) = 5/2 − 0 = 2.5. Agreement, as Section 4.3 promises.

Worked example, closed loop. F = (−y, x), path the unit circle counterclockwise: r(t) = (cos t, sin t), t from 0 to 2π. F(r(t)) = (−sin t, cos t), r′(t) = (−sin t, cos t). Dot product: sin²t + cos²t = 1. Integral: 2π ≈ 6.28. The field pushes along the motion everywhere (Topic 1: F is tangent to circles), so work accumulates steadily. Reverse the direction of travel and the answer is −2π. Direction is part of the data; a line integral without a stated direction is an incomplete problem.

> **Misconception:** "Work is force magnitude times path length." Only if the force is constant, parallel to the path, and in the direction of travel. In general the dot product discards the perpendicular part and the sign flips when you walk against the field. Carrying a sack horizontally at constant height: gravity is large, path is long, work by gravity is zero, because force and step are perpendicular at every instant. Your muscles still tire, for internal reasons; the physics statement is about the field's work, and it is zero.

## 4.2 Scalar line integrals

Sometimes you accumulate a scalar along a curve: mass of a wire with varying density, for instance. The **scalar line integral** is

$$ ∫_C f(x, y, z) ds = ∫_a^b f(r(t)) |r′(t)| dt $$

where ds = |r′(t)| dt is the element of arc length. Note the difference from Section 4.1: no dot product, no direction dependence. Walking the wire backwards gives the same mass. Direction matters for F · dr and does not matter for f ds. Mixing the two formulas is a standard error; the presence or absence of the dot product is the tell.

Worked example. Compute ∫_C x ds where C is the segment y = x from (0, 0) to (1, 1). Parametrize r(t) = (t, t), t from 0 to 1. |r′(t)| = √(1 + 1) = √2. Integral: ∫₀¹ t√2 dt = √2/2 ≈ 0.707. Check by geometry: average value of x along the segment is 0.5, length is √2 ≈ 1.414, product ≈ 0.707. The average-value check is worth building as a reflex.

## 4.3 Conservative fields: path independence

If F = ∇f, then F(r(t)) · r′(t) is, by the chain rule, exactly d/dt [f(r(t))]. The integral collapses:

$$ ∫_C ∇f·dr = f(end) − f(start) $$

This is the **fundamental theorem for line integrals**. The path does not matter, only the endpoints. Around any closed loop the work is zero: you return to the start, f returns to its value. Gravity is the everyday case. Lifting a 10 kg sack from floor to a shelf 1.5 m up: work against gravity is mgh = 10 × 9.8 × 1.5 = 147 J, whether you lift straight, carry it up a ramp, or walk it around the shop first (ignoring friction, which is not conservative and does charge by the metre). With U = mgy and F = −∇U, work by gravity is −(U_end − U_start) = −147 J for the lift, +147 J for the lowering. Sign discipline, again.

The converse matters as much: if work around every closed loop is zero, or equivalently work between two points is path-independent, then F is conservative (on a region without holes), and Topic 3's curl test decides the question in practice. Friction fails the test brutally: drag a crate around a closed loop on a rough floor and friction does negative work on every segment, total strictly negative, energy converted to heat. No potential function can describe that, because a potential would have to return to its starting value while the energy did not.

Worked example. F = (2xy, x² + 3y²), potential f = x²y + y³ from Topic 3. Work from (0, 0) to (1, 2) along any path: f(1, 2) − f(0, 0) = (2 + 8) − 0 = 10. No parametrization needed. Check plausibility: F at the endpoint is (4, 13), magnitudes of order 10, path length of order 2, work of order 10 to 20. The answer 10 is the right size.

> **Misconception:** "Path independence means the field is weak or the work is small." No. It means the bookkeeping is endpoint-only. Gravity near a neutron star is ferocious and still conservative. What path independence forbids is net gain around a loop: no perpetual-motion machine can be built from a conservative field, because every cycle nets zero. That impossibility is a feature; it is energy conservation wearing a mathematical costume.

## 4.4 Circulation and voltage

The line integral around a closed loop, written ∫_C F · dr with C a closed curve, is the **circulation** of F around that loop. (Many books write a small circle on the integral sign to mark a closed loop; the meaning is the same.) Topic 3 defined curl as circulation per unit area for tiny loops. Topic 6 and 7 relate circulation around big loops to curl inside them.

In electricity, voltage between two points is defined as a line integral of the electric field: V = −∫ E · dr along a path, and because the electrostatic field is conservative, the path does not matter, which is why "the voltage at a point" is a meaningful phrase for a battery terminal. When magnetic fields change with time, E acquires curl, path starts to matter, and careful engineers specify the measurement path. That is Faraday's law, and it is Stokes' theorem in work clothes.

## Summary

Work along a curve is ∫_C F · dr, computed by parametrizing, substituting, dotting with r′(t), and integrating. Scalar accumulation ∫_C f(x, y, z) ds uses arc length and ignores direction. For conservative fields F = ∇f, work is f(end) − f(start), path-independent, and zero around closed loops. Circulation is the closed-loop integral.

**What you can now do:** compute work along parametrized paths including circles and segments, distinguish vector from scalar line integrals, use a potential to skip parametrization, and explain why friction has no potential.

**Used later in:** Topics 6 and 7 (Green and Stokes), mechanics (work-energy), and electromagnetism (voltage, Faraday's law).

## Exercises

1. Compute ∫_C F · dr for F = (y, x) along r(t) = (t, t²), t from 0 to 1.
2. F = (3, 4) constant. Compute work from (0, 0) to (2, 1) along a straight segment, then along the path right 2 then up 1. Compare.
3. Compute circulation of F = (−y, x) around a circle of radius 3, counterclockwise.
4. Compute ∫_C (x + y) ds where C is the segment from (0, 0) to (3, 4).
5. F = ∇f with f = x² − y². Find work from (1, 1) to (3, 2) along any path.
6. Gravity F = (0, −mg) with m = 5 kg, g = 9.8 m/s². A sack is carried from (0, 0) to (10, 2) (metres). Work done by gravity? Work done against gravity, ignoring friction?
7. Compute ∫_C F · dr for F = (x², 0) along the x-axis from x = 0 to x = 2, then back from x = 2 to x = 0 along the same line. Sum?
8. A wire along the segment from (0, 0) to (0, 4) has density ρ(y) = 2 + y kg/m. Find its mass using a scalar line integral.

## Solutions

1. r′(t) = (1, 2t), F(r(t)) = (t², t). Dot: t² + 2t² = 3t². Integral 0 to 1: **1**. Check by potential: F = ∇(xy), f(1, 1) − f(0, 0) = 1. Agreement.
2. Straight: r(t) = (2t, t), r′ = (2, 1), F · r′ = 6 + 4 = 10, integral 0 to 1 is **10**. Two-segment: rightward work 3 × 2 = 6, upward work 4 × 1 = 4, total **10**. Equal, as a constant field is conservative with f = 3x + 4y; f(2, 1) = 10.
3. r(t) = (3 cos t, 3 sin t), F = (−3 sin t, 3 cos t), r′ = (−3 sin t, 3 cos t), dot = 9. Integral over 0 to 2π: **18π ≈ 56.5**. Pattern: circulation = 2πR² for this field.
4. Parametrize r(t) = (3t, 4t), t 0 to 1; |r′| = 5; x + y = 7t. Integral ∫₀¹ 35t dt = **17.5**. Check: average of x + y is 3.5, length 5, product 17.5. Correct.
5. f(3, 2) − f(1, 1) = (9 − 4) − (1 − 1) = **5**.
6. Work by gravity = −mg × (height gain) = −5 × 9.8 × 2 = **−98 J**. Horizontal distance is irrelevant. Work against gravity is **+98 J**, ignoring friction.
7. Forward: ∫₀² x² dx = 8/3 ≈ **2.67**. Backward: the integral reverses sign, **−8/3**. Sum **0**. This field is conservative (potential x³/3), so a closed loop nets zero even though the return retraces the path.
8. ds = dy along the vertical segment. Mass = ∫₀⁴ (2 + y) dy = [2y + y²/2]₀⁴ = 8 + 8 = **16 kg**. Check: average density 4 kg/m over 4 m is 16 kg. Correct.

## Essay prompts

1. Why does friction have no potential function? Argue from a closed loop, and state what physical fact (energy to heat) the mathematics is encoding.
2. Explain to a shopkeeper why carrying a sack around his shop and back to the same shelf does zero net work against gravity, but still leaves him tired. Separate the field's work from his body's energy use.
3. What would break in electrical engineering if the electrostatic field were not conservative? Consider what "the voltage of a battery" would then mean.
