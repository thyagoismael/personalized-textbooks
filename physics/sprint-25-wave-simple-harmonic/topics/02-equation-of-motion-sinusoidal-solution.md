# 2. Equation of Motion and the Sinusoidal Solution

Release the mass from Topic 1 and watch its position against time. The graph is a smooth wave: slow at the extremes, fast through the middle, perfectly repeating. This topic derives that wave from Newton's second law. The result is one of the most reused solutions in all of physics: if acceleration is proportional to minus displacement, the motion is sinusoidal, with a frequency fixed by the system and an amplitude and phase fixed by how you start it. Separate those two roles — system versus initial conditions — and most confusion about oscillators disappears.

## From force to differential equation

Let x be displacement from equilibrium. Net force F = −kx (Topic 1). Newton's second law, F = m a, with a = d²x/dt², written x'' for short:

$$ m x'' = -k x $$

Divide by m and define a constant with units of (1/time)²:

$$ x'' + (k/m) x = 0, \qquad \omega^2 = k/m, \qquad \omega = \sqrt{k/m} $$

So the **equation of motion** for simple harmonic motion is:

$$ x'' = -\omega^2 x $$

Read it in words: acceleration equals minus a constant times displacement. When x is positive, acceleration is negative (back toward zero); when x is negative, acceleration is positive. The farther out, the harder the pull back, in exact proportion. ω (omega) is the **angular frequency**, in radians per second. It is set by k and m only. How hard you pull the mass before releasing it does not appear. That is the mathematical root of a famous experimental fact: for a linear oscillator, the period is independent of amplitude. A clock pendulum (small swings) and a mass-spring keep the same time whether the swing is large or small, within the linear domain. That independence is why oscillators make clocks.

Check units: k is kg/s² (Topic 1, Exercise 8), m is kg, k/m is 1/s², its square root is 1/s. Radians are dimensionless, so ω is rad/s. If your ω comes out in metres or newtons, you have made an algebra error, not a physics discovery.

## The sinusoidal solution, verified

Claim: x(t) = A cos(ωt + φ) solves x'' = −ω²x for any constants A and φ. Verify by differentiating, which you should do by hand once:

x = A cos(ωt + φ)
v = x' = −Aω sin(ωt + φ)
a = x'' = −Aω² cos(ωt + φ) = −ω² x. Done.

Sine works too, and any combination C₁ cos ωt + C₂ sin ωt. These are not different motions; they are the same family written with different phase conventions (Topic 3). The general solution needs exactly two constants, A and φ (or C₁ and C₂), because the equation is second order: to predict the future you must specify position and velocity now. That matches physical intuition. Tell me where the mass is and how fast it is moving at t = 0, and the whole future is determined.

**A** is the **amplitude**: the maximum displacement from equilibrium. **φ** (phi) is the **phase constant** (initial phase), which sets where in the cycle the motion starts. ω is the system's; A and φ are yours, set by initial conditions. Double the initial pull and A doubles, φ stays, ω stays. Start the mass at equilibrium with a push instead of pulling it, and φ shifts by a quarter cycle. Same system, different start, same rhythm.

## Fixing A and φ from initial conditions

Given x(0) = x₀ and v(0) = v₀:

x₀ = A cos φ
v₀ = −Aω sin φ

Square and add, using cos² + sin² = 1: A² = x₀² + (v₀/ω)², so:

$$ A = \sqrt{x_0^2 + (v_0/\omega)^2}, \qquad \tan\varphi = -v_0/(\omega x_0) $$

The tangent formula alone loses the quadrant; use the signs of x₀ = A cos φ and v₀ = −Aω sin φ to place φ. Two standard starts cover most problems. Released from rest at x₀ = A: v₀ = 0, φ = 0, x = A cos ωt. Struck at equilibrium, x₀ = 0, v₀ = v_max: φ = −π/2, x = A sin ωt with A = v₀/ω. Recognise these on sight; do not re-derive them every time.

Worked example. m = 0.50 kg, k = 200 N/m, so ω = √(200/0.50) = √400 = 20 rad/s. Pull the mass 0.10 m from equilibrium and release from rest. Then A = 0.10 m, φ = 0, x(t) = 0.10 cos(20t) metres. Maximum speed: v_max = Aω = 2.0 m/s, reached at equilibrium. Maximum acceleration: a_max = Aω² = 0.10 × 400 = 40 m/s², about 4g, reached at the extremes where speed is zero. Check force: at x = 0.10 m, F = −kx = −20 N, a = F/m = −40 m/s². Consistent. Note the pattern: speed peaks where acceleration is zero, acceleration peaks where speed is zero. They are a quarter cycle out of step. Topic 3 makes phase precise; Topic 4 explains it with energy.

Second example, mixed start. Same system, x₀ = 0.06 m, v₀ = −1.6 m/s (moving toward equilibrium and beyond). A = √(0.06² + (1.6/20)²) = √(0.0036 + 0.0064) = √0.010 = 0.10 m. Same amplitude as before — the numbers were chosen so the energy matches. tan φ = −(−1.6)/(20 × 0.06) = 1.6/1.2 = 1.33, and cos φ = x₀/A = 0.6 positive, sin φ = −v₀/(Aω) = 0.8 positive, so φ is in the first quadrant: φ ≈ 0.927 rad (53.1°). x(t) = 0.10 cos(20t + 0.927). Check t = 0: 0.10 × 0.6 = 0.06 m. Correct.

## Why sinusoids and nothing else

You might ask whether some non-sinusoidal motion could also satisfy x'' = −ω²x. For this linear equation, no: the two-constant family above is the complete general solution, a standard result from ordinary differential equations (mech-ordinary-differential-equations in the graph). Intuition: the equation ties curvature of the x–t graph to minus its height. A cosine has exactly that property everywhere; a triangle wave has zero curvature on its straight sides but nonzero height, so it fails. Linearity also gives superposition: sum of two solutions is a solution. That property, trivial here, becomes the foundation of Fourier analysis and wave physics later.

Limiting cases build trust. Very stiff spring, k large: ω large, fast oscillation, small period. Very heavy mass: ω small, slow, lazy motion. k → 0: no restoring force, ω → 0, the mass drifts at constant velocity — Newton's first law recovered. If a formula does not reduce sensibly in limits you understand, distrust it.

> **Misconception:** "If I pull the spring twice as far, the mass has twice as far to travel, so the period should be longer." It travels twice as far but also moves, on average, twice as fast, because the restoring force at every corresponding point is doubled. The two effects cancel exactly in a linear system. Period depends on k and m only. This fails for a real spring pulled beyond its linear domain, and for a pendulum swung through large angles (Topic 5) — which is precisely how you detect nonlinearity experimentally: amplitude-dependent period.

## Exercises

1. m = 2.0 kg, k = 800 N/m. Find ω. The mass is released from rest at x = 0.05 m. Write x(t), v(t), a(t), and give v_max and a_max.
2. A mass oscillates with x(t) = 0.04 cos(15t + 0.5) m. Find A, ω, φ, x(0), v(0), and a_max.
3. Verify by differentiation that x = C₁ cos ωt + C₂ sin ωt satisfies x'' = −ω²x for any C₁, C₂.
4. m = 0.25 kg, k = 100 N/m. At t = 0, x₀ = 0 and v₀ = 3.0 m/s. Find A, φ, and x(t). When does the mass first reach maximum displacement?
5. Same system as Exercise 4, but x₀ = 0.12 m, v₀ = −1.8 m/s. Find A and φ (give the quadrant reasoning).
6. An oscillator has ω = 10 rad/s and A = 0.20 m. Find v_max, a_max, and the speed when x = 0.12 m. (Hint: use v = −Aω sin(ωt + φ) and sin² = 1 − cos², or wait for energy in Topic 4 and check both ways.)
7. If k is quadrupled and m is doubled, by what factor do ω and the period change?
8. A mass-spring system has period such that ω = 6.28 rad/s. If m = 1.0 kg, find k. What mass on the same spring gives ω = 3.14 rad/s?

## Solutions

1. ω = √(800/2.0) = 20 rad/s. x = 0.05 cos(20t); v = −1.0 sin(20t) m/s; a = −20 cos(20t) m/s². v_max = Aω = 1.0 m/s; a_max = Aω² = 20 m/s².
2. A = 0.04 m, ω = 15 rad/s, φ = 0.5 rad. x(0) = 0.04 cos 0.5 ≈ 0.035 m. v(0) = −0.04 × 15 × sin 0.5 ≈ −0.60 × 0.479 ≈ −0.29 m/s. a_max = Aω² = 0.04 × 225 = 9.0 m/s².
3. x' = −C₁ω sin ωt + C₂ω cos ωt; x'' = −C₁ω² cos ωt − C₂ω² sin ωt = −ω²(C₁ cos ωt + C₂ sin ωt) = −ω²x. Holds for all C₁, C₂.
4. ω = √(100/0.25) = 20 rad/s. A = v₀/ω = 3.0/20 = 0.15 m. x₀ = 0 with v₀ positive gives φ = −π/2, so x = 0.15 sin(20t). First maximum when 20t = π/2, t = π/40 ≈ 0.0785 s, a quarter period.
5. ω = 20 rad/s. A = √(0.12² + (1.8/20)²) = √(0.0144 + 0.0081) = √0.0225 = 0.15 m. cos φ = 0.12/0.15 = 0.8; sin φ = −v₀/(Aω) = 1.8/(0.15 × 20) = 0.6. Both positive: first quadrant, φ ≈ 0.644 rad (36.9°).
6. v_max = 0.20 × 10 = 2.0 m/s. a_max = 0.20 × 100 = 20 m/s². At x = 0.12, cos term = 0.12/0.20 = 0.6, sin term magnitude = 0.8, so |v| = Aω × 0.8 = 1.6 m/s. Sign depends on direction of travel; magnitude is fixed by position.
7. ω = √(k/m): factor √(4/2) = √2 ≈ 1.41. Period, inversely proportional to ω, shrinks by factor 1/√2 ≈ 0.71.
8. k = mω² = 1.0 × 39.5 ≈ 39.5 N/m. For ω = 3.14, m = k/ω² = 39.5/9.86 ≈ 4.0 kg. Halving ω needs four times the mass.

## Essay prompts

1. Explain why the period of a linear oscillator is independent of amplitude, in words a mechanic would accept, and name two real systems where this independence fails and why.
2. "ω belongs to the system; A and φ belong to the start." Defend or attack this statement using the equation of motion and initial conditions. What changes if friction is added?
3. A student claims x = A cos²(ωt) might also solve x'' = −ω²x because it oscillates. Test the claim by differentiation and explain, in one paragraph, what property the cosine has that the squared cosine lacks.

## Summary

Newton's second law with F = −kx gives x'' = −ω²x with ω = √(k/m). The general solution is x = A cos(ωt + φ); velocity and acceleration follow by differentiation, with v_max = Aω and a_max = Aω². Amplitude and phase are fixed by initial position and velocity through A = √(x₀² + (v₀/ω)²) and the signs of cos φ and sin φ. Period is independent of amplitude in the linear domain.

What you can now do: derive the equation of motion, verify the sinusoidal solution, and build x(t) from any initial conditions, with unit and limiting-case checks.

Forward link: Topic 3 defines frequency, period, and phase carefully; the same equation returns for pendulums (Topic 5), circuits, and waves (wave-damped-driven, wave-standing-waves).
