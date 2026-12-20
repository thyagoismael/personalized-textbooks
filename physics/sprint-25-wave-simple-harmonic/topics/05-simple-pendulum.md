# 5. The Simple Pendulum

A weight on a string — a plumb bob, a playground swing, the pendulum of a wall clock, a crane load swaying on its cable. Displace it a little, release, and it swings with a period that, famously, does not depend on the mass or (for small swings) the amplitude, only on the length and gravity. Galileo noticed the regularity watching a lamp swing in a cathedral; clockmakers built three centuries of timekeeping on it; surveyors still use pendulums to measure g. This topic derives the pendulum period and, just as important, states where the simple formula breaks: large angles. The pendulum is also your first oscillator where the restoring force is not exactly linear, so it teaches the small-angle approximation honestly, with its error budget.

## Setup and equation of motion

A **simple pendulum** is a point mass m on a massless, inextensible string or rod of length L, pivoting without friction, swinging in a plane. Let θ be the angle from vertical, in radians. Forces: weight mg downward, tension along the string. Resolve weight into components along and perpendicular to the string. Along the string, tension balances mg cos θ plus the centripetal requirement. Perpendicular (tangential) direction, the only force is −mg sin θ, restoring toward θ = 0. Tangential acceleration is L θ'' (arc length s = Lθ, so s'' = Lθ''). Newton's second law tangentially:

$$ m L \theta'' = -m g \sin\theta \qquad \Rightarrow \qquad \theta'' + (g/L)\sin\theta = 0 $$

Mass cancels — first surprise, and it is exact, not an approximation: heavier bob, proportionally larger restoring force, same acceleration. This is the equivalence of gravitational and inertial mass showing up in a clock. The equation is nonlinear because of sin θ. No exact sinusoidal solution exists. But for small θ, sin θ ≈ θ (with θ in radians; error about θ²/6, so at θ = 0.1 rad the error is 0.17%, at 0.3 rad about 1.5%). Then:

$$ \theta'' + (g/L)\theta = 0 $$

which is exactly the SHM equation of Topic 2 with x replaced by θ and:

$$ \omega = \sqrt{g/L}, \qquad T = 2\pi\sqrt{L/g}, \qquad f = (1/2\pi)\sqrt{g/L} $$

Lengthen the pendulum, slower swing; stronger gravity, faster. A pendulum of L = 1.00 m on Earth: T = 2π√(1/9.81) ≈ 2.01 s, the classic "seconds pendulum" (one second each way). L = 0.25 m: T ≈ 1.00 s. Quarter the length, halve the period. On the Moon, g ≈ 1.62 m/s², the same 1 m pendulum has T ≈ 4.93 s, swinging in slow motion, as Apollo footage shows for anything pendular.

## Energy, speed, and tension

Energy gives speeds without solving the nonlinear equation. Choose U = 0 at the bottom. At angle θ, height above bottom is L(1 − cos θ), so U = mgL(1 − cos θ). Released from rest at θ₀: E = mgL(1 − cos θ₀). At the bottom, (1/2)m v_max² = E, so v_max = √(2gL(1 − cos θ₀)). For small θ₀, 1 − cos θ₀ ≈ θ₀²/2, giving v_max ≈ θ₀√(gL) = (Lθ₀)ω, i.e. arc amplitude times ω, matching SHM. Tension is largest at the bottom: T_tension − mg = m v_max²/L, so tension = mg + m v_max²/L = mg(3 − 2cos θ₀). Released from horizontal (θ₀ = 90°), tension at the bottom is 3mg. Crane operators and swing designers care: dynamic loads exceed static weight by factors, not percents. A load swung through large angles can overload a cable rated comfortably for the static weight.

## Large angles: the period grows

For larger amplitudes the true period exceeds 2π√(L/g), because sin θ grows more slowly than θ, so the restoring torque is weaker than the linear model assumes, and the bob lingers. The correction series (amplitude θ₀ in radians):

T ≈ T₀ [1 + θ₀²/16 + 11θ₀⁴/3072 + ...]

At θ₀ = 10° (0.175 rad), correction ≈ 0.19%. At 30° (0.524 rad), ≈ 1.7%. At 60° (1.05 rad), about 7%. At 90°, about 18%. A clock pendulum swings a few degrees, so the correction is small but not zero; precision clocks keep amplitude constant precisely because period depends on it. This amplitude dependence is the pendulum's tell that it is not a perfect linear oscillator — contrast the mass-spring, whose period is amplitude-independent until the spring itself goes nonlinear. When a problem says "small oscillations", it is licensing sin θ ≈ θ; when it gives θ₀ = 60° and asks for period, it is testing whether you know the licence has expired. Estimate with the correction series or state the approximation and its error.

Also note what does not matter: bob mass (exact), string mass (neglected; a heavy rod is Topic 6), and, for small angles, amplitude. What does matter: L measured to the bob's centre of mass, and local g, which varies by about 0.5% over Earth's surface — enough that a pendulum clock moved from pole to equator loses minutes per day, and enough that pendulum gravimeters map ore bodies by tiny period changes.

## Worked examples

Example 1. A clock pendulum must have T = 2.00 s. L = g(T/2π)² = 9.81 × (0.3183)² ≈ 0.994 m. If the clock runs slow by 1 minute per day (period too long by factor 1 + 60/86400 ≈ 1.00069), shorten L by twice that fraction (T ∝ √L): ΔL/L ≈ −0.00139, about −1.4 mm. Clockmakers adjust a nut under the bob by millimetres; now you know why the adjustment is so fine. Temperature matters too: a steel rod expands about 12×10⁻⁶ per kelvin, so a 10 K warming lengthens L by 0.012%, slowing the clock by about 5 s/day — hence temperature-compensated pendulum designs.

Example 2. Swing: seat effectively L = 2.5 m from pivot. T = 2π√(2.5/9.81) ≈ 3.17 s, f ≈ 0.32 Hz. A child pumping a swing adds energy in phase with the motion — pushing at the right phase, resonance in embryo (next sprint). Push at the wrong phase and you remove energy. Phase, Topic 3, is the difference.

Example 3. Measure g: time 50 swings of an L = 0.800 m pendulum: total 89.7 s, so T = 1.794 s. g = 4π²L/T² = 39.48 × 0.800/3.218 ≈ 9.81 m/s². Timing many cycles divides your reaction-time error by 50; that is the standard trick for period measurement, in the lab and in the workshop.

> **Misconception:** "A heavier pendulum bob swings faster because gravity pulls it harder." Gravity pulls harder in exact proportion to the extra inertia; acceleration, and hence period, are unchanged. What a heavier bob does do is resist air-drag disturbances better (more energy stored relative to drag losses) and stretch the string more, slightly increasing L. In vacuum, a lead bob and a wooden bob on equal strings keep identical time. If your pendulum's period changes when you swap bobs, look for changed length or pivot friction, not mass.

## Exercises

1. Find T and f for L = 0.50 m and L = 2.0 m on Earth. What length gives T = 1.0 s?
2. A pendulum on Mars (g = 3.71 m/s²) has L = 1.0 m. Find T. What L on Mars gives the same T as L = 1.0 m on Earth?
3. A pendulum is released from rest at θ₀ = 20°, L = 1.5 m. Find v_max at the bottom, exactly from energy and approximately from SHM (arc amplitude × ω). Compare.
4. For Exercise 3, find the tension at the bottom in units of mg, and at release.
5. Estimate the period correction at amplitude 45° using T ≈ T₀(1 + θ₀²/16). If T₀ = 2.00 s, what is T? How many seconds per day would a clock lose if its amplitude grew to 45° (assume it was correct at small amplitude)?
6. Timing 100 swings takes 201 s for L = 1.00 m. Find T and the implied g. If your stopwatch error is 0.2 s total, what is the fractional error in g?
7. A crane load hangs on a 12 m cable. Estimate the sway period. Why do operators move slowly and wait before landing a load?
8. Show that sin θ ≈ θ has fractional error about θ²/6, and find the angle where the error reaches 1%. (Use sin θ = θ − θ³/6 + ...)

## Solutions

1. T = 2π√(L/g). L = 0.50: T ≈ 1.42 s, f ≈ 0.70 Hz. L = 2.0: T ≈ 2.84 s, f ≈ 0.35 Hz. T = 1.0 s needs L = g/(4π²) ≈ 0.248 m.
2. T = 2π√(1/3.71) ≈ 3.26 s. Same T as Earth 1.0 m (T ≈ 2.01 s) needs L = g_Mars (T/2π)² = 3.71 × 0.102 ≈ 0.378 m. Shorter pendulum compensates weaker gravity.
3. v_max = √(2gL(1 − cos 20°)) = √(2 × 9.81 × 1.5 × 0.0603) = √1.775 ≈ 1.33 m/s. SHM: ω = √(9.81/1.5) ≈ 2.56 rad/s, arc amplitude Lθ₀ = 1.5 × 0.349 = 0.524 m, v_max ≈ 0.524 × 2.56 ≈ 1.34 m/s. Agreement within 1% at 20°, as the correction estimates promised.
4. Tension at bottom = mg(3 − 2cos θ₀) = mg(3 − 1.879) ≈ 1.12 mg. At release, speed zero, tension = mg cos θ₀ ≈ 0.94 mg. Dynamic excess is modest at 20°, large at 90° (3mg).
5. θ₀ = 0.785 rad, θ₀²/16 ≈ 0.0385, T ≈ 2.00 × 1.0385 ≈ 2.077 s. Fractional increase 3.85%, so the clock loses about 0.0385 × 86400 ≈ 3330 s/day, roughly 55 minutes. Large amplitude destroys timekeeping; that is the point.
6. T = 2.01 s. g = 4π² × 1.00/2.01² ≈ 9.77 m/s². Fractional timing error 0.2/201 ≈ 0.001; g depends on 1/T², so fractional error in g ≈ 0.002, about 0.02 m/s². Length measurement usually dominates in student labs.
7. T = 2π√(12/9.81) ≈ 6.95 s. Slow sway, large excursion: a load displaced 1 m takes about 1.7 s (quarter period) to swing back through centre. Operators wait for sway to damp or counter-move the crane in antiphase; landing a swinging load risks impact loads several times static weight.
8. (θ − sin θ)/θ ≈ θ²/6. Set θ²/6 = 0.01: θ = √0.06 ≈ 0.245 rad ≈ 14°. Below about 14°, the linear model is good to 1% in force; period error is smaller still (θ₀²/16).

## Essay prompts

1. Explain to a shopkeeper why the mass of a clock bob does not affect the clock's rate, but the length of the rod and the temperature of the room do. Include numbers.
2. "Small-angle approximation" is a licence with conditions. State the conditions, the error at 10°, 30°, 60°, and one situation where using the simple period formula at large amplitude would cause a real engineering mistake.
3. A pendulum measures g; a spring-mass system does not (its period is the same on the Moon). Explain why, from the equations, and what that difference tells you about what each device actually measures.

## Summary

The simple pendulum obeys θ'' + (g/L) sin θ = 0; for small angles sin θ ≈ θ, giving SHM with ω = √(g/L) and T = 2π√(L/g), independent of mass and, approximately, amplitude. Energy gives v_max = √(2gL(1 − cos θ₀)) and bottom tension mg(3 − 2cos θ₀). At large amplitude the period grows, by about θ₀²/16 fractionally, which limits pendulum clocks and must be estimated, not ignored.

What you can now do: compute pendulum period, length, and g from timing; find speeds and tensions from energy; and state the small-angle error budget for any amplitude.

Forward link: Topic 6 generalises to extended bodies (physical pendulum) and twisting (torsion oscillator); pendulum dynamics returns in mech-chaos and in seismometers and gravimeters.
