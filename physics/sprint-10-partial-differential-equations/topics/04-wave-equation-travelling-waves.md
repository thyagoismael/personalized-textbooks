# 4. The Wave Equation: Derivation and Travelling Waves

Flick one end of a stretched rope and a hump travels along it, keeping its shape, at a definite speed. Pluck a guitar string and the disturbance bounces between the ends hundreds of times per second. The wave equation uₜₜ = c²uₓₓ governs both, plus sound, light (each field component), and seismic waves. Where heat smoothing was irreversible, waves propagate information at finite speed c and can run backwards in time. This topic derives the equation for a string and solves it on an infinite line; Topic 5 puts the ends back.

## Derivation for a stretched string

String along x, tension T [N] assumed constant (small slopes), mass per unit length μ [kg/m], transverse displacement u(x, t) small so slope uₓ is small. Consider a segment [x, x + Δx]. Vertical component of tension at a point is approximately T·uₓ (since sin θ ≈ tan θ = uₓ for small θ). Net vertical force: T uₓ(x + Δx, t) − T uₓ(x, t) ≈ T uₓₓ Δx. Mass of segment: μΔx. Newton's second law, vertical acceleration uₜₜ:

μΔx·uₜₜ = T uₓₓ Δx, so uₜₜ = (T/μ) uₓₓ, with c² = T/μ, c = √(T/μ).

Units checked in Topic 1: c is a speed. Numbers: guitar string T ≈ 70 N, μ ≈ 0.001 kg/m gives c = √70,000 ≈ 265 m/s. For a string of length 0.65 m, fundamental frequency c/(2L) ≈ 204 Hz (Topic 5). Plausible for a guitar. Assumptions to remember: perfectly flexible (no bending stiffness), uniform μ, constant T, small displacement, no damping, no gravity. Real strings violate these slightly; piano strings' stiffness is why their overtones run sharp.

Same equation, other physics: sound in air, c ≈ 343 m/s; electromagnetic waves in vacuum, c = 3×10⁸ m/s, from Maxwell's equations; longitudinal waves in a rod, c = √(E/ρ) with E Young's modulus — steel: √(2×10¹¹/7800) ≈ 5,060 m/s. Whenever a restoring effect is proportional to curvature (or divergence of a gradient) and inertia resists, expect this equation.

## Travelling wave solutions

Try u(x, t) = F(x − ct) for any twice-differentiable profile F. Compute with the chain rule: uₓ = F′, uₓₓ = F″; uₜ = −cF′, uₜₜ = c²F″. So uₜₜ = c²uₓₓ. Any shape F, moving right at speed c without distortion, is a solution. Similarly G(x + ct) moves left. General solution on the infinite line (**d'Alembert's formula**):

u(x, t) = F(x − ct) + G(x + ct).

Why general? Change variables ξ = x − ct, η = x + ct. The chain rule turns uₜₜ − c²uₓₓ into −4c²u_ξη, so the PDE becomes u_ξη = 0, meaning u_ξ is independent of η, and integrating gives u = F(ξ) + G(η). Lines ξ = constant and η = constant, i.e. x − ct = const and x + ct = const, are the **characteristics** of Topic 1: paths in space-time along which the profile is carried.

Fit ICs u(x, 0) = f(x), uₜ(x, 0) = g(x). Then F + G = f and −cF′ + cG′ = g. Solving and integrating gives d'Alembert's formula in full:

u(x, t) = [f(x − ct) + f(x + ct)]/2 + (1/(2c)) ∫_{x−ct}^{x+ct} g(s) ds.

Read it: displacement at (x, t) depends on initial displacement at the two points x ± ct and on initial velocity between them. Nothing outside [x − ct, x + ct] can influence (x, t): finite propagation speed, domain of dependence. Contrast heat, where everything influences everything instantly (in the model).

## Worked example 1: plucked shape, zero initial velocity

f is a triangular hump: f(x) = 1 − |x| for |x| ≤ 1, else 0; g = 0. Then u(x, t) = [f(x − ct) + f(x + ct)]/2: the hump splits into two half-height humps travelling left and right. At t = 0 they coincide and sum to full height. Energy check: each travelling hump carries half the energy. This splitting surprises people expecting the hump to choose a direction; with zero initial velocity there is no preferred direction, so it does both. Give the string an initial velocity g shaped like −c f′ and the left-moving part cancels: pure rightward travel. That is how you launch a one-way pulse on a rope: shape plus matched velocity.

## Worked example 2: numbers and domain of dependence

c = 340 m/s (sound). A clap at x = 0, t = 0. Where can it be heard at t = 0.5 s? |x| ≤ ct = 170 m. A listener at x = 100 m first hears it at t = 100/340 ≈ 0.29 s. In the heat model, by contrast, u(100, t) would be nonzero (astronomically small, but nonzero) for any t > 0. Check d'Alembert with constant f = u₀, g = 0: u = (u₀ + u₀)/2 = u₀. A uniformly displaced string with no velocity and no curvature stays. Correct: uₓₓ = 0 means no restoring force.

> **Misconception:** "The wave equation's solutions are sine waves." Sine waves are solutions, and on a finite string with fixed ends they are the building blocks (Topic 5). But on an infinite line any profile F(x − ct) solves it, including pulses, steps (idealised), and noise. Sinusoids are special because they are eigenfunctions, not because the PDE demands them.

## Reflection preview

On a half-line x > 0 with fixed end u(0, t) = 0, an incoming pulse F(x + ct) travelling left must reflect as −F(−x + ct) travelling right, inverted, so the sum vanishes at x = 0. Fixed-end reflection flips sign; free-end (uₓ = 0) reflection does not. This is the method of images, and it also solves finite-string problems by extending f oddly (fixed ends) or evenly (free ends) — an alternative to separation, giving the same answer. Topic 5 uses separation because it reveals frequencies, which is what instruments and structures care about.

## Exercises

1. Verify u = sin(k(x − ct)) and u = (x + ct)³ satisfy uₜₜ = c²uₓₓ. For the second, comment on physical realism.
2. A rope: T = 100 N, μ = 0.04 kg/m. Find c. A pulse travels 10 m in how long?
3. Steel rod longitudinal waves c ≈ 5,060 m/s. Time for a pulse to cross a 2 m rod and return?
4. f(x) = e^(−x²), g = 0, c = 1. Write u(x, t) and u(0, 1). Evaluate numerically (e⁻¹ ≈ 0.368).
5. Using d'Alembert, show that if f and g are zero outside [−1, 1], then u(x, t) = 0 for |x| > 1 + ct. State the physical meaning.
6. Derive u_ξη = 0 form: with ξ = x − ct, η = x + ct, compute uₓ and uₜ in terms of u_ξ, u_η, then uₜₜ − c²uₓₓ.
7. A string has f = 0, g(x) = 1 for |x| < 1, else 0, c = 2. Find u(0, t) for t = 0.25 and t = 1. (Use the integral term; interval [−2t, 2t].)
8. Sound c = 343 m/s, wavelength 0.5 m. Frequency? A heat mode with the same spatial scale in steel: compare timescales qualitatively.

## Solutions

1. u = sin(kx − kct): uₜₜ = −k²c²u, uₓₓ = −k²u, so uₜₜ = c²uₓₓ. u = (x + ct)³: uₓₓ = 6(x + ct), uₜ = 3c(x + ct)², uₜₜ = 6c²(x + ct) = c²uₓₓ. Mathematically valid, physically absurd: unbounded displacement, violates small-slope assumption. PDEs admit solutions outside the model's validity; conditions and assumptions exclude them.
2. c = √(100/0.04) = √2500 = 50 m/s. Time = 10/50 = 0.2 s.
3. Round trip 4 m at 5,060 m/s ≈ 7.9×10⁻⁴ s, under a millisecond. This is why a struck rod's pitch is high.
4. u = [e^(−(x−t)²) + e^(−(x+t)²)]/2. u(0,1) = [e⁻¹ + e⁻¹]/2 = e⁻¹ ≈ 0.368. Two half-pulses centred at x = ±1.
5. If |x| > 1 + ct then x ± ct lie outside [−1, 1] on the same side, so f terms vanish; interval [x − ct, x + ct] does not meet [−1, 1], so the g integral vanishes. Meaning: disturbance spreads at most at speed c; outside the cone |x| ≤ 1 + ct, nothing has happened yet.
6. uₓ = u_ξ + u_η; uₜ = −c u_ξ + c u_η. Then uₓₓ = u_ξξ + 2u_ξη + u_ηη; uₜₜ = c²(u_ξξ − 2u_ξη + u_ηη). Subtract: uₜₜ − c²uₓₓ = −4c²u_ξη. Setting = 0 gives u_ξη = 0.
7. u(0, t) = (1/4)∫_{−2t}^{2t} g(s)ds. t = 0.25: interval [−0.5, 0.5] inside support, integral = 1, u = 0.25. t = 1: interval [−2, 2], integral = 2 (only |s| < 1 contributes), u = 0.5. After the wavefronts pass, centre displacement stays at 0.5 in this ideal model.
8. Frequency = c/λ = 343/0.5 = 686 Hz, period ≈ 1.5 ms. Heat: mode wavelength 0.5 m means nπ/L = 2π/0.5, decay rate α²(4π)² ≈ 1.7×10⁻⁵ × 158 ≈ 0.0027 /s, time constant ≈ 370 s. Waves: milliseconds; diffusion over the same scale: minutes. Orders of magnitude apart — that is the parabolic/hyperbolic divide in numbers.

## Essay prompts

1. Why does a plucked hump split into two half-humps instead of travelling one way? What extra input would send it one way, and how does a loudspeaker cone or a rope-flick achieve that?
2. Compare domain of dependence for wave and heat equations. Which behaviour matches your intuition about cause and effect, and where does the heat model go wrong physically?
3. The derivation assumed small slopes and constant tension. Pick one assumption, describe a real system violating it, and say what changes in the equation or the sound.

## Summary

Newton's law on a string segment gives uₜₜ = c²uₓₓ, c = √(T/μ). On the infinite line the general solution is F(x − ct) + G(x + ct): arbitrary profiles travelling undistorted at speed c. d'Alembert's formula fits ICs and shows finite propagation speed and a bounded domain of dependence.

What you can now do: derive the wave equation, compute wave speeds from material data, and use d'Alembert's formula for initial displacement and velocity.

Forward link: Topic 5 fixes the ends and recovers standing waves and frequencies by separation; characteristics return in fluid mechanics and relativity.
