# 3. Travelling Wave Solutions

Send a single hump down a long rope. In the ideal model it keeps its shape and moves at constant speed v, neither spreading nor shrinking. A square pulse, a triangle, a sine wave: all travel the same way. That shape-preserving motion is the general solution of the wave equation, found by d'Alembert in 1747, and it is simpler than most PDE solutions. This topic proves it, uses it, and marks where reality departs: dispersion spreads pulses, damping shrinks them, boundaries reflect them.

## The general solution

Claim: any twice-differentiable function of the single variable (x − vt) solves ∂²y/∂t² = v²∂²y/∂x², and any function of (x + vt) does too. So the general solution is

$$y(x, t) = f(x − vt) + g(x + vt)$$

where f is a shape travelling right at speed v and g a shape travelling left. Proof by chain rule: let u = x − vt, y = f(u). Then ∂y/∂x = f′(u), ∂²y/∂x² = f′′(u). And ∂y/∂t = −v f′(u), ∂²y/∂t² = v² f′′(u). Hence ∂²y/∂t² = v²∂²y/∂x². Done. The same works for g(x + vt) with signs cancelling in the second derivative. Linearity lets us add them.

Physical reading: the value of y at position x and time t equals the initial shape's value at position x − vt. The whole graph shifts right by vt, unchanged. A crest initially at x₀ is at x₀ + vt later. Nothing in f was assumed sinusoidal; shape is arbitrary. That is why a shout, a click, and a pure tone all cross a room at 343 m/s in the ideal model: air, like the string, is (nearly) non-dispersive for sound.

## Sinusoidal travelling waves

The workhorse special case: y = A cos(kx − ωt + φ) with ω = vk. Verify: it is a function of (x − vt) since kx − ωt = k(x − vt). Constant phase: kx − ωt = const gives x = (ω/k)t + const/k, moving right at ω/k = v. The minus sign between kx and ωt means rightward; y = A cos(kx + ωt) travels left. Sign errors here flip direction; check with constant phase every time until it is automatic.

Equivalent forms, all the same wave: A cos(k(x − vt)), A sin(ωt − kx) up to phase, complex form Re[A e^(i(kx − ωt))] using the complex-analysis sprint. Complex form turns derivatives into multiplication by ik and −iω, which makes boundary problems (Topic 6) algebra instead of trigonometry. Use whichever form makes the current step easiest; convert freely.

Worked example 1. y = 0.030 sin(4.0x − 60t). Read off k = 4.0 rad/m, ω = 60 rad/s, v = 15 m/s rightward, λ = 2π/4 = 1.57 m, f = 60/2π = 9.5 Hz, A = 3.0 cm. At x = 0, y = 0.030 sin(−60t) = −0.030 sin(60t): the origin starts at zero moving down. Max particle speed Aω = 1.8 m/s, far below pattern speed 15 m/s. Max slope Ak = 0.12, small, so the linear model is self-consistent. Always run that slope check: if Ak approaches 1, Topic 2's derivation no longer applies.

Worked example 2. A pulse f(x) = h exp(−x²/a²) at t = 0 on a string with v = 50 m/s. At t = 0.10 s it is h exp(−(x − 5.0)²/a²): same height h, same width a, centred at x = 5.0 m. No calculation beyond shifting. If instead the string were dispersive, width would grow and height fall; Topic 8 quantifies that for real media.

## Initial conditions determine f and g

Given initial shape y(x, 0) = Y(x) and initial velocity ∂y/∂t(x, 0) = V(x) on an infinite string, d'Alembert's formula gives

$$y(x, t) = [Y(x − vt) + Y(x + vt)]/2 + (1/2v) ∫_{x−vt}^{x+vt} V(s) ds$$

Read it physically. A plucked string released from rest (V = 0): the initial shape splits into two half-height copies travelling opposite ways. Pluck a long rope in the middle and watch: yes, two humps leave in both directions, each half as tall. A struck string (Y = 0, localized V): disturbance spreads between x − vt and x + vt. The integral term is the accumulated effect of initial velocity inside the interval that can influence (x, t).

That interval is causality made visible: point x at time t is influenced only by initial data between x − vt and x + vt. Nothing travels faster than v. In relativity v becomes c and this becomes the light cone; on a string it is the same idea at 50 m/s. Finite propagation speed is a direct consequence of the wave equation being hyperbolic, unlike diffusion, where influence is instant (tiny but nonzero everywhere). Heat and waves differ fundamentally here.

Worked example 3. Triangular pluck, height 2.0 cm at centre of a long string, released from rest. Immediately after release, two triangular pulses of height 1.0 cm travel left and right. On a finite string they reflect at ends (Topic 6) and recombine; the familiar standing-wave picture (Topic 4) is these travelling pulses bouncing and overlapping. Both pictures are exact; choose per problem.

## Particle motion versus pattern motion, again

For y = A cos(kx − ωt), particle velocity ∂y/∂t = Aω sin(kx − ωt), particle acceleration −Aω² cos(kx − ωt) = −ω²y. Each point executes simple harmonic motion at frequency ω, as in the SHM sprint, with phase depending on x. Neighbouring points oscillate with a phase lag kΔx. A wave is a coordinated array of oscillators, each driving the next. Slope ∂y/∂x = −Ak sin(kx − ωt) is 90 degrees out of phase with displacement: slope is max where displacement crosses zero. Energy density, kinetic plus potential from Topic 2, peaks at zero crossings for a travelling wave and moves with the pattern. For standing waves (next topic) energy sloshes in place instead.

> **Misconception:** "A travelling sine wave is the general solution; other shapes are approximations." Backwards. Arbitrary f(x − vt) is general; sine is one convenient basis shape. Fourier analysis (earlier sprint) says arbitrary shapes decompose into sines, which is why sine waves are the right tool for boundaries and dispersion — each sine component can be tracked separately — but a pulse is not an approximation of a sine. It is an exact solution in its own right.

## When shape preservation fails

Three real effects break it. **Damping**: amplitude decays e^(−γt) roughly, shape mostly kept. **Dispersion**: v depends on frequency, sine components separate, pulse spreads and chirps — ocean swell sorting itself by wavelength across an ocean, light spreading in glass, Topic 8. **Nonlinearity**: v depends on amplitude, crest outruns trough, pulse steepens into a shock — sonic boom, breaking wave. The ideal wave equation is the baseline; each correction has a name and a regime. Knowing the baseline cold is what lets you spot which correction a real system needs.

Also boundaries: on a finite string f and g reflect into each other, so a pure one-way wave exists only until the first reflection returns. Time to reflection, L/v, sets how long "infinite string" reasoning is safe. For a guitar string L = 0.65 m, v = 427 m/s, that is 1.5 ms — after that, standing waves rule. For a 100 m cable with signal speed 2 × 10⁸ m/s, reflections return in 1 μs, which is why cable termination matters in electronics (Topic 6).

## Exercises

1. y = 0.050 cos(2.0x − 30t). Find direction, v, λ, f, A, max particle speed, max slope.
2. y = 0.010 sin(10t + 3.0x). Direction and speed? Rewrite as function of (x + vt) form.
3. A pulse centred at x = 2.0 m at t = 0 travels right at 25 m/s. Where is its centre at t = 0.40 s? A leftward pulse from same start: where?
4. Verify by differentiation that y = (x − vt)³ solves the wave equation, and state why it is still not a physical string shape for large x.
5. Initial triangular pluck height 3.0 cm, released from rest on a long string. Heights and directions of resulting pulses?
6. Sound pulse in air, v = 343 m/s. How far does influence spread in 10 ms? A listener 5.0 m away: earliest arrival time?
7. y = A cos(kx − ωt) with A = 5.0 mm, λ = 0.50 m, v = 20 m/s. Find ω, max particle speed, max slope. Is small-slope assumption safe?
8. A cable 60 m, signal speed 2.0 × 10⁸ m/s. Round-trip reflection time? A digital pulse 50 ns wide: does it overlap its own reflection?

## Solutions

1. Rightward (kx − ωt). v = 30/2 = 15 m/s. λ = π ≈ 3.14 m. f = 4.77 Hz. A = 5.0 cm. Max particle speed Aω = 1.5 m/s. Max slope Ak = 0.10, small.
2. Leftward: phase constant gives x decreasing with t. v = 10/3 ≈ 3.33 m/s. y = 0.010 sin(3.0(x + 3.33t)).
3. Right: 2.0 + 10 = 12 m. Left: 2.0 − 10 = −8.0 m.
4. y = u³, u = x − vt. ∂²y/∂x² = 6u, ∂²y/∂t² = 6v²u = v²∂²y/∂x². Solves it. But displacement grows without bound and slope 3u² violates small-slope; mathematics allows, physics does not.
5. Two pulses, height 1.5 cm each, travelling opposite directions.
6. Spread ±3.43 m. Arrival at 5.0 m: t = 5.0/343 ≈ 14.6 ms.
7. k = 12.6 rad/m, ω = vk = 251 rad/s. Max particle speed Aω = 1.26 m/s. Max slope Ak = 0.063, safe.
8. Round trip 120 m / 2.0 × 10⁸ = 600 ns. Pulse width 50 ns is much shorter; reflection returns as separate event, can be mistaken for a second signal if unterminated.

## Essay prompts

1. Explain d'Alembert's solution to a reader who thinks sine waves are fundamental. What is actually general, and why do we still use sines?
2. Causality: use the interval [x − vt, x + vt] to argue nothing on the string influences a distant point instantly. Contrast with heat diffusion.
3. A plucked shape splits in two. Where does the energy go, and why is each pulse half height rather than full height (check energy: two pulses at half height carry half the potential energy — where is the rest?).

## Summary

General solution y = f(x − vt) + g(x + vt): arbitrary shapes travel undistorted at v. Sine waves are the basis case with ω = vk, direction from the sign. Initial shape splits into two half-height pulses; influence spreads at exactly v.

What you can now do: read direction and speed from any wave expression, shift pulses in time, apply d'Alembert reasoning to plucks and strikes, and check small-slope validity.

Forward link: Topic 4 adds two opposite travelling waves and gets standing waves — the pattern of every stringed instrument (wave-equation).
