# 7. Phasors and Complex Representation

Add two oscillations of the same frequency but different amplitudes and phases — two sound waves reaching your ear, two AC voltages in a circuit, two shaking forces on a foundation — and the result is another oscillation of that frequency. What are its amplitude and phase? Doing this with trigonometric identities every time is slow and error-prone. Phasors turn the problem into adding arrows, or equivalently adding complex numbers. This is not a mathematical decoration. Electrical engineering runs on phasors; acoustics, optics, vibration analysis, and quantum mechanics use the same idea. Learn it here on mechanical oscillation, where you can picture everything, and you will recognise it everywhere later.

## The rotating arrow

Represent x(t) = A cos(ωt + φ) as the projection of a rotating arrow. The arrow (**phasor**) has length A and makes angle θ(t) = ωt + φ with the horizontal axis, rotating counterclockwise at angular speed ω. Its horizontal projection is A cos θ = x(t); its vertical projection is A sin θ. As the arrow rotates, the projection oscillates. Velocity: v = −Aω sin(ωt + φ) is, up to the factor −ω, the vertical projection. Acceleration is −ω² times the horizontal projection. Differentiation becomes rotation by 90° and scaling by ω — geometrically obvious once drawn, painful in trig.

At any instant, all phasors of the same frequency rotate together, keeping fixed angles between them. So freeze time (say t = 0): each oscillation is an arrow of length A at angle φ. Adding oscillations corresponds to adding arrows head-to-tail, because projections add. The resultant arrow has length A_total and angle φ_total, and the sum oscillation is A_total cos(ωt + φ_total). Same-frequency addition is vector addition. That is the whole method.

## Complex numbers do the arrow arithmetic

Write the phasor as a complex number. Euler's formula, e^{iθ} = cos θ + i sin θ (i² = −1), gives:

$$ A e^{i(\omega t + \varphi)} = A\cos(\omega t + \varphi) + i A\sin(\omega t + \varphi) $$

The physical oscillation x(t) is the real part. Define the **complex amplitude** (phasor amplitude) as the constant complex number Ã = A e^{iφ}. Then x(t) = Re[ Ã e^{iωt} ]. Addition: Ã_total = Ã₁ + Ã₂, ordinary complex addition. Differentiation: d/dt of e^{iωt} brings down iω, so velocity phasor is iωÃ, acceleration phasor is −ω²Ã. The equation of motion x'' + ω₀²x = 0 becomes algebraic. In the next sprint, driving and damping turn into complex impedance by exactly this move; in AC circuits, iωL and 1/(iωC) are phasor arithmetic. The i is not imaginary physics; it encodes 90° phase shift. Multiplying by i rotates an arrow by +90°. That sentence demystifies most of electrical engineering.

Practical computation: convert each Ã = A(cos φ + i sin φ) to rectangular form a + ib, add real and imaginary parts separately, convert back: A_total = √(a² + b²), tan φ_total = b/a with quadrant from signs of a and b. Keep amplitudes positive; let phase carry the sign information.

## Worked examples

Example 1. x₁ = 3 cos(ωt) and x₂ = 4 cos(ωt + π/2) (units arbitrary). Phasors: Ã₁ = 3, Ã₂ = 4i. Sum: 3 + 4i, magnitude 5, phase arctan(4/3) ≈ 0.927 rad (53.1°). Sum: 5 cos(ωt + 0.927). Check at t = 0: x₁ = 3, x₂ = 4 cos(π/2) = 0, total 3; formula: 5 cos(0.927) = 5 × 0.6 = 3. Correct. Note amplitudes 3 and 4 did not add to 7; phase difference π/2 makes them add in quadrature, √(3² + 4²) = 5, like perpendicular vectors — because phasors at π/2 *are* perpendicular.

Example 2, interference. Two equal oscillations amplitude A, phase difference Δφ. Resultant amplitude: A_total = 2A|cos(Δφ/2)|. Δφ = 0: 2A, constructive. Δφ = π: 0, destructive — noise cancellation, Topic 3. Δφ = π/2: √2 A. Δφ = 2π/3: 2A cos(π/3) = A. This formula governs double-slit interference, phased-array antennas, and multi-cylinder engine balance. Memorise its shape: smooth cosine fall from 2A to 0 as Δφ goes 0 to π.

Example 3, three phases. Electrical power distribution uses three voltages 120° apart: Ã = A(1 + e^{i2π/3} + e^{i4π/3}) = 0. Sum zero, which is why balanced three-phase systems need no neutral return current and deliver constant total power. Phasor addition explains in one line what trig takes a page to show. If one phase fails, the sum is no longer zero and neutral current flows — a real fault condition diagnosed by phasor reasoning.

Example 4, velocity and force phase. For x = A cos(ωt + φ), v phasor = iωÃ: velocity leads displacement by 90° (π/2). Acceleration phasor = −ω²Ã: antiphase with displacement, as F = −kx demands. In vibration measurement, an accelerometer signal must be phase-shifted to compare with displacement; mixing them up inverts conclusions about stiffness versus mass behaviour. Phasors keep the bookkeeping honest.

## Limits of the method

Phasors require a single frequency. Add oscillations of different frequencies and the resultant is not sinusoidal; phasors rotate at different rates, their relative angle drifts, and you get beats (next sprint / wave topics) instead of a fixed resultant. The cure is Fourier decomposition: treat each frequency separately with its own phasors, then sum the time signals. Also, phasor amplitude Ã is constant only for undamped, undriven steady oscillation; with damping it decays, with driving it is set by the drive. The method extends to those cases (complex frequency, impedance), but know the boundary: one frequency, linear system.

Nonlinear systems break superposition itself: double the input, output does not double, and new frequencies (harmonics) appear. Phasor analysis then applies only approximately, per harmonic. Knowing when superposition holds is knowing when phasors are legal tender.

> **Misconception:** "Complex numbers in physics mean the quantity is not real, so phasor results must be converted back by discarding something arbitrary." Nothing is discarded arbitrarily. The physical signal is the real part by construction; the imaginary part is the quadrature component, the same oscillation shifted by 90°, carrying phase information. Ã = a + ib simply packages two real numbers — in-phase and quadrature components — that a lock-in amplifier literally measures as two voltages. The mathematics is a bookkeeping device for two real quantities, chosen because multiplication by i equals phase shift.

## Exercises

1. Add x₁ = 5 cos(ωt) and x₂ = 5 cos(ωt + π). Give resultant amplitude and phase. What physical situation is this?
2. Add x₁ = 6 cos(ωt + 0.5) and x₂ = 8 cos(ωt + 0.5 + π/2). Find resultant amplitude and phase.
3. Two oscillations amplitude 2.0 each, phase difference 60° (π/3). Find resultant amplitude using A_total = 2A|cos(Δφ/2)| and by rectangular addition. Confirm agreement.
4. Write Ã for x = 0.04 cos(ωt − π/3) in rectangular form. Add Ã₂ = 0.02 + 0.01i and give the resultant oscillation.
5. Displacement phasor Ã = 3 − 4i (metres, at some ω). Find amplitude, phase, and velocity phasor in terms of ω. What is v_max if ω = 10 rad/s?
6. Three oscillations amplitude 1, phases 0, 2π/3, 4π/3. Show phasor sum is zero. What is the sum if the third is removed?
7. x₁ = A cos(ωt), x₂ = A cos(ωt + Δφ). Find Δφ for resultant amplitude A, and for resultant amplitude 1.5A.
8. A force F = F₀ cos(ωt) drives a mass; in steady state displacement lags force by phase δ. Write phasors for F and x and state what δ = π/2 would mean physically (which quantity peaks when force peaks?).

## Solutions

1. Ã₁ = 5, Ã₂ = −5, sum 0. Complete destructive interference: antiphase equal oscillations cancel. Noise-cancelling headphones, balanced engine forces.
2. Relative phase π/2, so amplitude = √(36 + 64) = 10. Phase = 0.5 + arctan(8/6) ≈ 0.5 + 0.927 = 1.427 rad. Result: 10 cos(ωt + 1.427).
3. Formula: 2 × 2.0 × cos(π/6) = 4 × 0.866 = 3.46. Rectangular: Ã₁ = 2, Ã₂ = 2(cos 60° + i sin 60°) = 1 + 1.732i, sum = 3 + 1.732i, magnitude √(9 + 3) = √12 ≈ 3.46. Agreement exact.
4. Ã = 0.04(cos(−60°) + i sin(−60°)) = 0.04(0.5 − 0.866i) = 0.020 − 0.0346i. Add Ã₂: 0.040 − 0.0246i. Amplitude √(0.0016 + 0.000605) ≈ √0.002205 ≈ 0.0470 m. Phase arctan(−0.0246/0.040) ≈ −0.552 rad. Result x ≈ 0.047 cos(ωt − 0.552) m.
5. Amplitude √(9 + 16) = 5 m, phase arctan(−4/3) ≈ −0.927 rad. Velocity phasor iωÃ = iω(3 − 4i) = ω(4 + 3i). v_max = ω × 5 = 50 m/s at ω = 10 rad/s. Note velocity amplitude is ω times displacement amplitude, phase advanced 90°.
6. 1 + (−1/2 + i√3/2) + (−1/2 − i√3/2) = 0. Removing third: sum = 1/2 + i√3/2 = e^{iπ/3}, amplitude 1, phase 60°. Balanced three-phase sums to zero; lose a phase and a full-amplitude residual appears.
7. 2A|cos(Δφ/2)| = A gives cos(Δφ/2) = 1/2, Δφ/2 = 60°, Δφ = 120° (2π/3). For 1.5A: cos(Δφ/2) = 0.75, Δφ/2 ≈ 41.4°, Δφ ≈ 82.8° (1.445 rad).
8. F phasor = F₀ (real), x phasor = A e^{−iδ} (lag means negative phase relative to force). δ = π/2: displacement is x = A cos(ωt − π/2) = A sin(ωt), so displacement is zero and velocity maximum when force peaks. Force in phase with velocity does maximum average work per cycle — resonance condition, next sprint.

## Essay prompts

1. Explain to a shopkeeper, using two people pushing a swing or two ropes pulling a load, why oscillations add like arrows and not like plain numbers. Where does the 90° case (3-4-5) appear in his world?
2. "Multiplying by i rotates by 90°" — defend this as the key to AC circuit analysis. What do inductor and capacitor do to phase, in words, before any formulas?
3. Phasors fail for mixed frequencies and nonlinear systems. Give one example of each failure, describe what the actual signal looks like, and state the standard workaround.

## Summary

A sinusoid A cos(ωt + φ) is the real part of Ã e^{iωt} with complex amplitude Ã = A e^{iφ}, pictured as a rotating arrow. Same-frequency oscillations add by phasor (complex) addition; differentiation multiplies by iω, a 90° phase advance. Two equal amplitudes with phase difference Δφ give resultant 2A|cos(Δφ/2)|. The method requires one frequency and linearity; Fourier decomposition extends it frequency by frequency.

What you can now do: add oscillations of equal frequency by rectangular phasor arithmetic, compute interference resultants, and translate between displacement, velocity, and acceleration phases without trig identities.

Forward link: phasors become impedance and resonance analysis in wave-damped-driven, AC circuits in electromagnetism, and interference in wave-interference and optics.
