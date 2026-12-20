# 2. Underdamped Motion

Strike a tuning fork and hold it near your ear. The pitch stays constant while the loudness fades smoothly to nothing. That one observation contains this whole topic: the oscillation keeps (almost) its natural frequency, while its amplitude decays exponentially. The same shape appears in a plucked guitar string, a bouncing car with tired dampers, a seismometer needle after a tremor, and the ringing of a struck metal bar in a workshop. Underdamped motion — ζ < 1 — is the most common regime in nature and machinery, because most systems are built to move, and damping is usually a side effect rather than the main design.

## The solution

For γ < ω₀, the characteristic roots are complex: r = −γ ± i ω_d, where the **damped angular frequency** is

$$ω_d = √(ω₀² - γ²) = ω₀ √(1 - ζ²)$$

The general real solution of the free equation is

$$x(t) = A e^(-γ t) cos(ω_d t - φ)$$

Read it in two parts. The cosine oscillates at ω_d, slightly below ω₀. The factor A e^(−γ t) is the **envelope**: the amplitude available at time t. A and φ (phase) are set by the initial position and velocity. Equivalently, x(t) = e^(−γ t) [C₁ cos(ω_d t) + C₂ sin(ω_d t)], which is often easier for applying initial conditions.

Three consequences matter. First, zero crossings stay equally spaced: the damped period T_d = 2π/ω_d is constant, even as amplitude shrinks. The fork's pitch does not sag as it quietens. Second, successive peaks shrink by the same factor each cycle, because the envelope is exponential. Third, the frequency shift is second-order small for light damping: ζ = 0.02 gives ω_d = ω₀√(1 − 0.0004) ≈ 0.9998 ω₀. Even ζ = 0.3 gives ω_d ≈ 0.954 ω₀, under 5% low. Damping mainly eats amplitude; it barely touches frequency until ζ approaches 1. This is why a clock pendulum's rate is set by length, not by air resistance — and why counting cycles is a reliable way to measure time even as the swing decays.

## Time constant and settling

The envelope e^(−γ t) has **time constant** τ = 1/γ: after one τ, amplitude is e⁻¹ ≈ 37% of its start; after 3τ, about 5%; after 4.6τ, about 1%. Engineers quote settling time as roughly 4τ (to 2%) or 5τ, depending on the tolerance that matters. Note τ depends only on γ = b/(2m), not on k. A stiffer spring oscillates faster inside the same envelope: more cycles before settling, same settling time. Conversely, doubling b halves τ but, past ζ = 1, stops helping (Topic 3).

How many cycles fit in one time constant? N = τ/T_d ≈ ω₀/(2πγ) = 1/(2πζ). For ζ = 0.02, about 8 cycles per e-fold of amplitude; for ζ = 0.001, a good pendulum or quartz crystal, about 160 cycles. This count is closely tied to the quality factor Q of Topic 7: Q ≈ π × (cycles per e-fold).

## Worked example 1: release from rest

Recurring system: m = 0.50 kg, k = 200 N/m, b = 0.40 N·s/m, so ω₀ = 20 rad/s, γ = 0.40 s⁻¹, ζ = 0.020. Pull to x₀ = 0.100 m and release from rest.

ω_d = √(400 − 0.16) ≈ 19.996 rad/s; T_d ≈ 0.3142 s, indistinguishable from T₀ at this precision. τ = 1/0.40 = 2.5 s.

Applying x(0) = 0.100 and x'(0) = 0 to x = e^(−γ t)[C₁ cos ω_d t + C₂ sin ω_d t] gives C₁ = 0.100 and C₂ = γ x₀/ω_d ≈ 0.0020 m. So

x(t) ≈ e^(−0.40 t) [0.100 cos(20.0 t) + 0.0020 sin(20.0 t)] metres.

The sine term is a 2% correction ensuring the initial velocity is exactly zero (the envelope itself is shrinking, so a pure cosine would start with a small inward velocity). Peak amplitude after 2.5 s: 0.100 × e⁻¹ ≈ 0.037 m. After 5 s: 0.014 m. After 10 s: 0.0018 m. Meanwhile it has oscillated about 32 times. Check energy: initial E = (1/2) k x₀² = 0.5 × 200 × 0.010 = 1.0 J. Topic 4 shows E decays as e^(−2γ t), twice as fast as amplitude: after 2.5 s only e⁻² ≈ 13.5% of the energy remains, 0.135 J, consistent with amplitude ratio 0.37 squared.

Maximum speed occurs near the first zero crossing, roughly ω₀ × amplitude ≈ 20 × 0.098 ≈ 1.96 m/s (slightly under the undamped 2.0 m/s). A useful check on any such solution: v_max ≈ ω₀ A, a_max ≈ ω₀² A = 40 m/s² here, about 4 g. If your differentiated solution gives wildly different peaks, the algebra, not the physics, is wrong.

## Worked example 2: how long does a swing last?

A playground swing, modelled as a pendulum with f₀ = 0.50 Hz (ω₀ = 3.14 rad/s), is observed to halve its amplitude in about 40 s. Halving means e^(−γ × 40) = 0.5, so γ = ln 2 / 40 ≈ 0.0173 s⁻¹. Then ζ = γ/ω₀ ≈ 0.0055, τ ≈ 58 s, and amplitude reaches 1% after ln 100 / γ ≈ 266 s, about four and a half minutes and 133 swings. This is how damping is measured in practice: no force gauge, just a stopwatch and peak readings. Topic 4 formalises it as the logarithmic decrement.

The same measurement on a car corner (push down, release, count bounces and their shrinking) estimates ζ from the ratio of successive peaks. If the second peak is half the first, one cycle already halved the amplitude: e^(−γ T_d) = 0.5 with T_d ≈ 0.8 s gives γ ≈ 0.87 s⁻¹, ζ ≈ 0.11 — worn dampers. A healthy ζ ≈ 0.4 corner barely shows a second peak at all.

> **Misconception:** "Damping slows the oscillation down, so the period gets longer and longer as it dies." Half true, then wrong. Damping does make ω_d slightly less than ω₀, but that shift is fixed from the start; the period does not keep growing as amplitude falls. In the linear model, period is amplitude-independent, exactly as in undamped SHM. If you observe period changing with amplitude in a real system, something nonlinear is present — a pendulum at large angle, a spring going slack, dry friction — and the linear model needs replacing, not patching.

## Initial conditions, generally

Given x(0) = x₀ and x'(0) = v₀: C₁ = x₀, and differentiating gives C₂ = (v₀ + γ x₀)/ω_d. Amplitude A = √(C₁² + C₂²), phase from tan φ = C₂/C₁ (with quadrant care). Two limiting cases build intuition. Release from rest at x₀: mostly cosine, small sine term, as above. Strike at equilibrium, x₀ = 0, v₀ given (a hammer blow, a plucked string's opposite): pure sine, x = (v₀/ω_d) e^(−γ t) sin(ω_d t), first peak near a quarter period. Most real starts are mixtures; linearity means you may solve each part and add.

## Exercises

1. For ω₀ = 10 rad/s and ζ = 0.10, find γ, ω_d, T_d, and τ. How many cycles in one time constant?
2. An oscillator's amplitude falls from 80 mm to 20 mm in 6.0 s. Find γ and τ. How long until amplitude is 5.0 mm?
3. Recurring system released from x₀ = 0.100 m at rest: estimate amplitude after 20 cycles, and the time that takes.
4. A guitar string at f₀ = 196 Hz (G string) has τ = 2.0 s for amplitude. Find γ, ζ, and cycles per e-fold.
5. m = 1.0 kg, k = 100 N/m, b = 2.0 N·s/m, struck at equilibrium with v₀ = 0.50 m/s. Write x(t) and estimate the first peak displacement and when it occurs.
6. Show that ω_d differs from ω₀ by less than 1% when ζ < 0.14. (Use √(1 − ζ²) ≈ 1 − ζ²/2.)
7. A seismometer mass has T_d = 1.0 s and successive peaks in ratio 0.70. Find γ and ζ.
8. Two oscillators have the same ω₀ = 20 rad/s; one has ζ = 0.02, the other ζ = 0.20. Compare τ, settling time to 2%, and cycles to settle.

## Solutions

1. γ = ζ ω₀ = 1.0 s⁻¹. ω_d = 10√(1 − 0.01) ≈ 9.95 rad/s. T_d ≈ 0.631 s. τ = 1.0 s. Cycles per τ ≈ 1.0/0.631 ≈ 1.6. (Formula 1/(2πζ) = 1.59. Agrees.)
2. Ratio 20/80 = 0.25 = e^(−6γ), so γ = ln 4 / 6 ≈ 0.231 s⁻¹, τ ≈ 4.33 s. To 5 mm is another factor 4: another 6.0 s, total 12 s. Equal ratios take equal times — the signature of exponential decay.
3. T_d ≈ 0.314 s, so 20 cycles ≈ 6.28 s. Amplitude = 0.100 e^(−0.40 × 6.28) = 0.100 e^(−2.51) ≈ 0.0081 m, about 8 mm.
4. γ = 1/τ = 0.50 s⁻¹. ω₀ = 2π × 196 ≈ 1232 rad/s. ζ = 0.50/1232 ≈ 4.1×10⁻⁴. Cycles per e-fold = f₀ τ = 196 × 2.0 = 392. Strings ring hundreds of cycles; that is why pitch is clear.
5. ω₀ = 10 rad/s, γ = 2.0/2.0 = 1.0 s⁻¹, ω_d = √(100 − 1) ≈ 9.95 rad/s. x(t) = (0.50/9.95) e^(−t) sin(9.95 t) ≈ 0.050 e^(−t) sin(9.95 t) m. First peak near t ≈ T_d/4 ≈ 0.158 s, value ≈ 0.050 × e^(−0.158) ≈ 0.043 m.
6. Fractional shift ≈ ζ²/2. Setting ζ²/2 = 0.01 gives ζ = √0.02 ≈ 0.14. Below that, frequency shift is under 1% while amplitude decay is usually obvious — measure decay, not frequency, to find light damping.
7. Peak ratio per cycle 0.70 = e^(−γ T_d), γ = −ln 0.70 / 1.0 ≈ 0.357 s⁻¹. ω_d = 2π ≈ 6.28 rad/s, ω₀ = √(ω_d² + γ²) ≈ 6.29, ζ = γ/ω₀ ≈ 0.057.
8. ζ = 0.02: γ = 0.40, τ = 2.5 s, settle to 2% in ln 50/γ ≈ 9.8 s, about 31 cycles. ζ = 0.20: γ = 4.0, τ = 0.25 s, settle in ≈ 0.98 s, about 3 cycles. Ten times the damping ratio, ten times faster settling, same frequency to within 2%.

## Essay prompts

1. A tuning fork's pitch stays constant as it fades, but a large-angle pendulum's period depends on amplitude. Explain the difference, and what each fact tells you about linearity.
2. You must measure the damping of a footbridge using only a phone accelerometer and a friend jumping once. Describe the procedure, what you plot, and how you extract γ and ζ. What could fool you?
3. "Settling time depends only on γ, not on stiffness." Explain why, then give a design situation where stiffening a mount makes vibration problems worse despite faster oscillation.

## Summary

Underdamped motion (ζ < 1) is x(t) = A e^(−γ t) cos(ω_d t − φ), with ω_d = √(ω₀² − γ²). Amplitude decays with time constant τ = 1/γ; period stays constant and near 2π/ω₀ for light damping. Successive peaks shrink by a constant factor per cycle, which makes damping measurable with a stopwatch and peak readings.

What you can now do: write the underdamped solution for given initial conditions, predict amplitude at any later time or cycle count, and infer γ and ζ from observed decay.

Forward link: Topic 3 covers ζ ≥ 1, where oscillation disappears and the design question becomes fastest return without overshoot; Topic 4 turns peak ratios into energy accounting (wave-damped-driven).
