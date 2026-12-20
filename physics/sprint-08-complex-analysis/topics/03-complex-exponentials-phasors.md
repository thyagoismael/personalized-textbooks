# 3. Complex Exponentials and Phasors

A guitar string, a mains voltage, a radio wave, and a vibrating bridge all do the same mathematical thing: they oscillate sinusoidally. Writing A cos(ωt + φ) and adding several such terms with different phases using trig identities is slow and error-prone. The phasor method replaces each sinusoid by a single complex number, turns addition into complex addition, differentiation into multiplication by iω, and integration into division by iω. This is probably the highest-value practical technique in the whole sprint. If you learn one thing here, learn this.

## From rotation to oscillation

Consider e^(iωt) = cos ωt + i sin ωt, where ω (omega) is the **angular frequency** in radians per second and t is time. As t increases, this point travels counterclockwise around the unit circle, completing one revolution when ωt increases by 2π, i.e. every period T = 2π/ω seconds. The ordinary frequency in hertz is f = 1/T = ω/(2π). Brazilian mains: f = 60 Hz, so ω = 120π ≈ 377 rad/s, T ≈ 16.7 ms.

The real part, cos ωt, is the projection of the rotating point onto the horizontal axis. A physical oscillation A cos(ωt + φ) is the real part of A e^(iφ) e^(iωt). The constant complex number

Ã = A e^(iφ)

is the **phasor** (the tilde marks it as a phasor; many texts use bold or a hat). Its modulus A is the amplitude; its argument φ is the **phase**, the timing offset. The full time-dependent complex quantity is Ã e^(iωt), sometimes called the complex amplitude times the rotation factor. The physical signal is its real part. Everything in this topic is bookkeeping to make that sentence do work.

Why is it legitimate to compute with the complex version and take the real part at the end? Because the operations we use — addition, multiplication by constants, differentiation, integration — commute with taking real parts. Re(z₁ + z₂) = Re(z₁) + Re(z₂), and d/dt Re(z) = Re(dz/dt). So: convert to complex, do easy algebra, take the real part at the end. The one operation that does not commute is multiplying two time-varying signals together; Topic 8 handles power with a conjugate trick instead.

## Adding sinusoids of the same frequency

Add 5 cos ωt and 5 cos(ωt + 60°). Phasors: 5 and 5e^(iπ/3) = 5(1/2 + i√3/2) = 2.5 + 4.33i. Sum: 7.5 + 4.33i. Modulus √(56.25 + 18.75) = √75 ≈ 8.66. Angle arctan(4.33/7.5) = 30°. Result: 8.66 cos(ωt + 30°). Check at t = 0: original sum is 5 + 5cos60° = 5 + 2.5 = 7.5. Result: 8.66 cos30° = 8.66 · 0.866 = 7.5. Correct. Two equal oscillations 60° apart reinforce partially: amplitude 8.66, not 10 (in phase) and not 0 (opposite phase, 180° apart). Interference of waves in Topic 7 is exactly this calculation with spatial phase added.

The condition "same frequency" is essential. Phasors freeze the rotation e^(iωt) and keep only the constant Ã; that freezing is valid only if every term rotates at the same ω. Different frequencies need separate phasors per frequency — which is precisely how Fourier analysis (next sprint) organizes a general signal: one phasor per frequency component.

## Differentiation and integration become algebra

Differentiate the complex oscillation:

d/dt [Ã e^(iωt)] = iω Ã e^(iωt).

So in phasor terms, differentiation multiplies the phasor by iω. Multiplication by i rotates 90° counterclockwise: the derivative of a cosine is a sine shifted ahead — indeed d/dt cos ωt = −ω sin ωt = ω cos(ωt + 90°). Amplitude scales by ω, phase advances 90°. Integration divides by iω: ∫Ã e^(iωt) dt = Ã e^(iωt)/(iω), amplitude divided by ω, phase retarded 90° (plus a constant of integration, which is a zero-frequency term handled separately).

This converts differential equations into algebra. Example: a mass-spring-damper or an RLC circuit driven at frequency ω obeys, in phasor form, an algebraic equation like (something complex) × (response phasor) = (drive phasor). Solve by division. Topic 8 does this for circuits; the same pattern governs mechanical vibration, acoustics, and optics. The steady-state response to sinusoidal drive is always sinusoidal at the same frequency — phasors compute its amplitude and phase in one division.

Worked example. A signal x(t) = 3 cos(10t − 30°) (units: meters, say). Its phasor is 3e^(−iπ/6) = 3(√3/2 − i/2) ≈ 2.598 − 1.5i. Velocity phasor: iω times that = 10i(2.598 − 1.5i) = 15 + 25.98i. Modulus √(225 + 675) = √900 = 30 = Aω, as expected for peak velocity. Angle arctan(25.98/15) = 60°, which is −30° + 90°. So v(t) = 30 cos(10t + 60°) m/s. Check at t = 0 by direct differentiation: x = 3cos(10t − π/6), v = −30 sin(10t − π/6), v(0) = −30 sin(−30°) = 15. Phasor result: 30 cos60° = 15. Correct.

> **Misconception:** "The phasor is the signal; the imaginary part is a second physical signal flowing in the wire." Wrong. One wire carries one real voltage. The phasor is a compact encoding of amplitude and phase of that single real sinusoid. The imaginary part of Ã e^(iωt) is the same sinusoid shifted 90°, kept because it makes the algebra work. Forgetting to take the real part at the end — or reporting a complex voltage as if a voltmeter could read it — is a category error.

## Sine versus cosine reference

Some fields write signals as A sin(ωt + φ). Since sin θ = cos(θ − 90°), a sine-referenced phasor differs by a factor e^(−iπ/2) = −i from a cosine-referenced one. Neither is wrong; mixing them inside one calculation is. This sprint uses cosine reference throughout: physical signal = Re(Ã e^(iωt)). When reading other sources, check their convention before comparing phases. A 90° discrepancy in a phase is usually a convention mismatch, not new physics.

## Amplitude conventions: peak and RMS

Phasor modulus can represent peak amplitude or **root-mean-square** (RMS) amplitude. For a sinusoid, RMS = peak/√2 ≈ 0.707 × peak. Mains "120 V" and "220 V" in Brazil are RMS values; the peak of 220 V RMS is 220√2 ≈ 311 V, which is what insulation and capacitor voltage ratings must withstand. Circuit phasor calculations in Topic 8 use RMS phasors, because then average power is simply Re(V I*) with no factor 1/2. With peak phasors, average power is (1/2)Re(V I*). State your convention every time; silent convention switches are a classic source of factor-of-two errors.

## Negative frequencies

Euler's identity cos ωt = (e^(iωt) + e^(−iωt))/2 shows a real cosine as two counter-rotating complex exponentials, each of amplitude 1/2. In frequency-domain language, a real signal has both +ω and −ω components, conjugate to each other. This is not physical double-counting; it is the price of using complex exponentials as basis functions for real signals. Fourier analysis makes this systematic. For phasor work at one frequency, we keep only the +ω term and take the real part, which automatically restores the other half.

## A complete small example

Two vibration sources act on a machine mount at 50 Hz: x₁ = 2 cos(2π·50 t) mm and x₂ = 2 cos(2π·50 t + 120°) mm. Phasors: 2 and 2e^(i2π/3) = 2(−1/2 + i√3/2) = −1 + 1.732i. Sum: 1 + 1.732i, modulus √(1 + 3) = 2, angle 60°. Total: 2 cos(100π t + 60°) mm. Adding a second equal source at 120° did not increase the amplitude at all — it only shifted the phase. Add a third source at 240° and the total is zero: the roots-of-unity cancellation from Topic 2, now doing vibration isolation. Check at t = 0: 2 + 2cos120° + 2cos240° = 2 − 1 − 1 = 0. Correct.

## Exercises

1. Write phasors (cosine reference) for: 10 cos(377t + 45°); 4 sin(100t); −6 cos(50t). Give rectangular forms.
2. Add 3 cos ωt + 4 cos(ωt + 90°). Give amplitude and phase. Check at t = 0.
3. A current i(t) = 5 cos(1000t − 60°) A. Find phasors for di/dt and for ∫i dt (ignore constant). State amplitudes and phases.
4. Mains voltage is 220 V RMS at 60 Hz. Write v(t) with peak amplitude, ω, and period. What peak voltage must a capacitor across the mains withstand, ignoring transients?
5. Two signals: 8 cos(ωt + 30°) and 8 cos(ωt − 30°). Find the sum. Why is the result in phase with cos ωt?
6. Convert x(t) = 5 sin(20t + 30°) to cosine form and give its phasor.
7. A phasor is Ã = 6 − 8i (peak convention). Write the time signal A cos(ωt + φ) with A and φ, for ω = 200 rad/s.
8. Three equal phasors at angles 0°, 120°, 240° sum to zero. If one source fails (amplitude drops to zero), what is the modulus of the remaining sum, in terms of the single amplitude A?

## Solutions

1. 10e^(iπ/4) = 10(√2/2 + i√2/2) ≈ 7.07 + 7.07i. 4 sin(100t) = 4 cos(100t − 90°), phasor 4e^(−iπ/2) = −4i. −6 cos(50t) = 6 cos(50t + 180°), phasor −6.
2. Phasors 3 and 4i. Sum 3 + 4i, modulus 5, angle arctan(4/3) ≈ 53.13°. Result 5 cos(ωt + 53.13°). At t = 0: 3 + 0 = 3; check 5 cos53.13° = 5 · 0.6 = 3.
3. Current phasor 5e^(−iπ/3). Derivative phasor i·1000·5e^(−iπ/3) = 5000e^(iπ/6): amplitude 5000 A/s, phase +30°. Integral phasor 5e^(−iπ/3)/(1000i) = 0.005e^(−i5π/6): amplitude 0.005 A·s (coulombs, if this is charge), phase −150°.
4. Peak = 220√2 ≈ 311 V. v(t) = 311 cos(377t + φ) V, ω = 120π ≈ 377 rad/s, T = 1/60 ≈ 16.7 ms. Capacitor must withstand at least 311 V peak; real designs add margin for transients.
5. Phasors 8e^(iπ/6) + 8e^(−iπ/6) = 16cos30° = 8√3 ≈ 13.86, purely real. Sum = 13.86 cos ωt. The imaginary parts cancel by symmetry, so phase is zero.
6. 5 sin(20t + 30°) = 5 cos(20t + 30° − 90°) = 5 cos(20t − 60°). Phasor 5e^(−iπ/3) = 2.5 − 4.33i.
7. Modulus √(36 + 64) = 10. Angle arctan(−8/6) ≈ −53.13°. x(t) = 10 cos(200t − 53.13°).
8. The three sum to zero, so two of them sum to minus the third: modulus A. Losing one of three balanced sources leaves a resultant as large as one source alone — relevant to three-phase faults and vibration cancellation design.

## Essay prompts

1. Explain why phasor algebra is legitimate: which operations commute with taking the real part, and which do not? What goes wrong if you multiply two phasors and call the result the phasor of the product signal?
2. A colleague says phase is "just a mathematical artifact; only amplitude is real." Refute with a concrete system where phase decides whether something works, overheats, or cancels.
3. Peak versus RMS conventions cause real engineering errors. Describe a scenario, with numbers, where confusing them damages equipment or misstates power by a factor of two.

## Summary

A sinusoid A cos(ωt + φ) is Re(Ã e^(iωt)) with phasor Ã = A e^(iφ). Same-frequency sinusoids add as phasors. Differentiation multiplies the phasor by iω; integration divides by iω. State cosine/sine reference and peak/RMS convention explicitly.

**What you can now do:** convert between time signals and phasors; add sinusoids via complex addition; differentiate and integrate sinusoids algebraically; check results at t = 0.

**Forward link:** Topics 4–6 build the calculus of complex functions that justifies this machinery and extends it to integrals; Topic 7 applies phasors to waves, Topic 8 to AC circuits and signals.
