# 2. Deriving the Wave Equation for a String

Stretch a guitar string between two posts and pluck it. It does not move as one rigid piece; different parts move differently, and the shape evolves. To predict that shape you cannot write one Newton's law for the whole string. You write Newton's law for a tiny piece, then let the piece shrink. The result is a partial differential equation — the wave equation — and it is worth deriving once, slowly, because the same derivation pattern produces sound, water, and electromagnetic waves. Assumptions will be stated, not hidden: small displacement, uniform tension, no stiffness, no gravity, no friction. Real strings violate each slightly; Topic 8 shows one consequence.

## Setup and notation

The string lies along x from 0 to L, under tension F_T (newtons). Its mass per unit length is **linear density** μ = m/L, kg/m. Displacement sideways is y(x, t), assumed small: slopes ∂y/∂x are much less than 1, so the string never stretches appreciably and tension magnitude stays F_T everywhere. Each point moves only transversely; longitudinal motion is second order and ignored.

Consider the segment between x and x + Δx. Its mass is μΔx. Forces on it come from tension at both ends, pulling along the string's local direction. Because the string is sloped, tension has a transverse component. At the right end the slope is (∂y/∂x) at x + Δx, so the transverse pull is approximately F_T times that slope, upward if slope is positive. At the left end the pull is F_T times slope at x, in the opposite sense. Net transverse force:

$$F_y = F_T [ (∂y/∂x)_{x+Δx} − (∂y/∂x)_x ]$$

Newton's second law for the segment, acceleration ∂²y/∂t²:

$$μΔx ∂²y/∂t² = F_T [ (∂y/∂x)_{x+Δx} − (∂y/∂x)_x ]$$

Divide by Δx and let Δx → 0. The bracket over Δx becomes the second derivative ∂²y/∂x²:

$$μ ∂²y/∂t² = F_T ∂²y/∂x²$$

Rearranged, the **wave equation**:

$$∂²y/∂t² = v² ∂²y/∂x², \quad v = √(F_T/μ)$$

Read it in words: transverse acceleration at a point is proportional to curvature of the string there. Where the string is curved like a hilltop (∂²y/∂x² negative), acceleration is downward, restoring. Where it is straight but sloped, curvature is zero and there is no acceleration at that instant, even though displacement is nonzero. Curvature, not displacement, drives a string. That is the mechanical heart of the equation.

## Checking the derivation

Units: F_T/μ is N/(kg/m) = (kg·m/s²)/(kg/m) = m²/s². Square root gives m/s. Good. Limiting cases: more tension, faster wave — a tighter string sounds higher. Heavier string, slower wave — bass strings are thick or wound. Both match experience before any formula is trusted.

Numbers. A guitar high-E string: length 0.65 m, tension about 73 N, μ about 0.00040 kg/m (0.26 g over the speaking length, roughly). v = √(73/0.00040) = √182500 ≈ 427 m/s. Faster than sound in air, which surprises people; the string is light and tight. Fundamental frequency will be v/(2L) = 427/1.30 ≈ 329 Hz, which is E4. The formula and the instrument agree.

A clothesline: μ = 0.020 kg/m, tension 50 N. v = √(2500) = 50 m/s. A flick crosses a 10 m line in 0.2 s. Plausible.

A power line span: μ = 1.0 kg/m, tension 20,000 N, v = 141 m/s. Wind-driven vibration waves run along conductors at highway speeds; galloping and aeolian vibration are wave-equation problems with damping added.

## What was assumed, and what breaks

Small slope: if you yank the string far, tension rises as it stretches, v rises with amplitude, pitch bends sharp then settles — guitarists hear this on a hard pluck. Perfect flexibility: real strings resist bending, which adds a fourth-derivative term and makes high harmonics slightly sharp; piano tuning stretches octaves partly for this reason. Uniform μ: wound strings, corrosion, or a knot make v position-dependent and reflect waves internally. No damping: real amplitude decays, energy leaves as sound and heat. The ideal equation is a controlled lie; knowing which lie you told tells you which correction to add.

Gravity was ignored because tension dominates: sag of a tight string is a static shape, and waves ride on it. For a slack cable, sag matters and the equation changes. Engineering judgement is choosing the model whose neglected terms are smallest for the job.

> **Misconception:** "The wave equation is an empirical fit, like a friction coefficient." No. It is Newton's second law applied to a continuum, plus geometry of small slopes. Every symbol is measurable independently: tension with a scale, μ with a balance and ruler. The prediction v = √(F_T/μ) can be tested with a stopwatch on a long rope, and it holds. Empirical input enters only in the idealizations listed above.

## The equation beyond strings

The same form, ∂²u/∂t² = v²∂²u/∂x², governs sound pressure in a pipe, voltage along a transmission line, torsion in a shaft, and each component of electric field in vacuum. In three dimensions ∂²/∂x² becomes the Laplacian ∇². This is why one sprint on strings pays off across physics: solve the equation once, reuse everywhere, changing only v and boundary conditions. The PDE sprint gave methods; here the equation has a physical face.

Note the equation is linear: if y₁ and y₂ are solutions, so is y₁ + y₂. That single fact licenses superposition — adding waves — which Topics 4 and 6 exploit and the next sprint develops into interference and beats. Nonlinear waves (shock waves, breaking surf) violate superposition and are harder; linearity is the small-amplitude gift.

Also note the equation is second order in time, so a solution needs two initial conditions: shape y(x, 0) and velocity ∂y/∂t at t = 0 everywhere. Plucked string: shape given, velocity zero. Struck string: velocity impulse, shape near zero. Same equation, different music.

Worked example. A string μ = 0.0050 kg/m under 200 N tension. v = √(200/0.0050) = √40000 = 200 m/s. If at some point curvature ∂²y/∂x² = −8.0 m⁻¹ (hilltop), acceleration = v² × (−8.0) = −320,000 m/s²? That seems huge. Check: curvature 8 m⁻¹ means radius of curvature 0.125 m, a sharp kink on a tight string; yes, restoring acceleration is enormous, which is why kinks smooth out in milliseconds. For a gentle sine wave A = 1 mm, λ = 1.3 m, max curvature = A k² = 0.001 × (4.83)² ≈ 0.023 m⁻¹, acceleration = 40000 × 0.023 ≈ 930 m/s², matching Aω² with ω = vk ≈ 966 rad/s: 0.001 × 966² ≈ 933 m/s². Two routes, same answer. That cross-check is the habit to build.

## Energy in the wave

Each segment has kinetic energy (1/2)μ(∂y/∂t)² per unit length and potential energy (1/2)F_T(∂y/∂x)² per unit length, stored in stretching against tension where slope is nonzero. For a travelling sine wave the two are equal on average, total energy per length (1/2)μω²A², and it moves at speed v, giving power P = (1/2)μvω²A². Numbers: μ = 0.0050, v = 200, ω = 966, A = 0.001: P = 0.5 × 0.0050 × 200 × 933000 × 10⁻⁶ ≈ 0.47 W. A millimetre of vibration on a tight string carries about half a watt — plenty to drive a soundboard. Check the A² and ω² dependence against Topic 1: consistent.

## Exercises

1. String μ = 0.010 kg/m, tension 90 N. Find v. Time for a pulse to cross 3.0 m?
2. A rope 20 m long, mass 1.0 kg, tension 125 N. Find μ and v.
3. To double wave speed on the same string, what must happen to tension? To halve it by changing string at fixed tension, what μ is needed relative to original?
4. Guitar A string: L = 0.65 m, f₁ = 110 Hz. Find v on string from v = 2Lf₁, then μ if tension is 55 N.
5. At a point, ∂²y/∂x² = 0.50 m⁻¹ and v = 100 m/s. Find transverse acceleration and its direction relative to displacement if y there is negative.
6. A sine wave A = 2.0 mm, f = 200 Hz on string μ = 0.0040 kg/m, v = 150 m/s. Find power carried.
7. A cable μ = 2.5 kg/m must carry waves at 80 m/s. Required tension? Is that plausible for a steel cable?
8. Show units work: verify F_T(∂y/∂x)² has units of energy per length.

## Solutions

1. v = √(90/0.010) = √9000 ≈ 95 m/s. Time = 3.0/95 ≈ 0.032 s.
2. μ = 0.050 kg/m. v = √(125/0.050) = √2500 = 50 m/s.
3. v ∝ √F_T, so tension ×4. v ∝ 1/√μ, so μ ×4.
4. v = 2 × 0.65 × 110 = 143 m/s. μ = F_T/v² = 55/20449 ≈ 0.0027 kg/m = 2.7 g/m.
5. a = v² × 0.50 = 5000 m/s², positive (upward). With y negative (below equilibrium, valley curvature positive), acceleration is toward equilibrium: restoring, as expected.
6. ω = 1257 rad/s. P = 0.5 × 0.0040 × 150 × (1257)² × (0.0020)² = 0.5 × 0.0040 × 150 × 1.58 × 10⁶ × 4.0 × 10⁻⁶ ≈ 1.9 W.
7. F_T = μv² = 2.5 × 6400 = 16,000 N, about 1.6 tonne-force. Plausible for a steel cable of that mass per length.
8. F_T is N = J/m. Slope is dimensionless. Product is J/m, energy per length. Correct.

## Essay prompts

1. Derive the wave equation in your own words for a reader who knows Newton's second law but not PDEs. Where exactly does curvature enter?
2. List the idealizations in the derivation and, for a real piano string, rank which violation matters most. Defend the ranking.
3. Why does linearity matter so much? What would music sound like if string waves did not superpose?

## Summary

Newton's law on a small segment, with tension's transverse component from slope, gives ∂²y/∂t² = v²∂²y/∂x² with v = √(F_T/μ). Acceleration follows curvature. The equation is linear, second order in time, and reappears across physics with different v.

What you can now do: derive the equation, compute v from tension and density, estimate pulse transit times and wave power, and state the assumptions and their failure modes.

Forward link: Topic 3 solves the equation — travelling waves of arbitrary shape moving at v without distortion (wave-equation).
