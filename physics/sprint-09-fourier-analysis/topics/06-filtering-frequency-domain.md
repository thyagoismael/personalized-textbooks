# 6. Frequency-Domain Thinking and Filtering

A radio receiver picks one station out of hundreds sharing the same antenna wire. Nothing in the time-domain waveform labels which wiggle belongs to which station; in frequency they are separate, non-overlapping bands, and selection is just multiplication by a function that is 1 in the wanted band and 0 elsewhere. That is **filtering**, and the habit of asking "what does this look like in frequency?" before touching the time domain is the main practical payoff of this sprint.

## Transfer functions

For a linear time-invariant (LTI) system with impulse response h(t), the **transfer function** (frequency response) is H(ω) = ∫h(t)e^{−iωt}dt, our convention as always. Input x with transform X gives output Y(ω) = H(ω)X(ω). Each frequency component is scaled by |H(ω)| and phase-shifted by arg H(ω), independently. Sinusoid in, sinusoid out, same frequency (Topic 5, Exercise 7) — this is the defining convenience of LTI systems, and the reason Fourier methods and linear systems are inseparable.

Standard shapes: **low-pass** passes low frequencies, blocks high; **high-pass** the reverse; **band-pass** passes a band around a center; **band-stop (notch)** rejects a narrow band, e.g. 60 Hz hum. The **cutoff frequency** is conventionally where |H| falls to 1/√2 ≈ 0.707 of its passband value, the **−3 dB point** (decibels: 20log₁₀ of amplitude ratio; 20log₁₀(0.707) ≈ −3.01). Bandwidth is the width of the passed band.

## Worked example 1: RC low-pass, complete analysis

Series resistor R, shunt capacitor C, output across C. From Topic 5, H(ω) = 1/(1 + iωRC). Magnitude 1/√(1 + (ωRC)²), phase −arctan(ωRC). Cutoff at ωc = 1/(RC), fc = 1/(2πRC). With R = 1 kΩ, C = 1 µF: fc ≈ 159 Hz. At f = 1590 Hz (ten times cutoff), |H| ≈ 1/10, i.e. −20 dB. Each factor of 10 in frequency beyond cutoff costs another factor of 10 in amplitude: a slope of −20 dB per decade, characteristic of a single pole. Phase goes from 0 at DC to −90° at high frequency, −45° at cutoff. If this filter cleans a sensor signal, you now know exactly what it does to every component, and what delay (phase) it introduces.

## Worked example 2: resonance, the second-order system

A mass–spring–damper, or series RLC circuit, obeys ÿ + 2ζωₙẏ + ωₙ²y = ωₙ²x, with natural frequency ωₙ and damping ratio ζ. Transforming (Topic 4): H(ω) = ωₙ²/(ωₙ² − ω² + 2iζωₙω). At ω = ωₙ, |H| = 1/(2ζ). Light damping ζ = 0.05 gives amplification 10 at resonance: a bridge deck, a building floor, or an LC tank responds ten times more at its natural frequency than statically. Phase passes through −90° at ωₙ. This single formula explains tuned radio circuits (want high peak, small ζ), vibration isolation (want operation well above ωₙ, where |H| falls like (ωₙ/ω)²), and why pushing a swing at its own frequency works. Check limits: ω → 0 gives H → 1 (static load, full deflection); ω → ∞ gives H → 0 like 1/ω² (−40 dB/decade, two poles).

## Ideal filters and their price

An **ideal low-pass** H(ω) = 1 for |ω| < ωc, 0 else, has impulse response h(t) = sin(ωct)/(πt): it rings forever in both time directions, including before the input arrives. It is non-causal and unrealizable exactly. Truncating h to make it causal reintroduces ripple — Gibbs again, now in the frequency response. Every real filter trades transition sharpness, ripple, phase distortion, and delay. The mathematics tells you the trade exists and prices it; it does not let you evade it. Topic 7's uncertainty relation is the deep reason.

## Worked example 3: removing hum, keeping signal

A microphone signal occupies 100 Hz–8 kHz; mains hum sits at 60 Hz and harmonics 120, 180, 240 Hz…. A high-pass with cutoff 80 Hz removes the 60 Hz fundamental but not the harmonics inside the band. Options: notch filters at each harmonic (narrow, minimal signal damage, but each notch rings briefly), or fix the grounding that caused hum (usually correct). Frequency-domain thinking frames the choice quantitatively: how much signal energy sits exactly at 120 Hz? Very little, for speech. A 5 Hz-wide notch costs almost nothing. The same notch in a music recording of a sustained note at 120 Hz would be audible. Context decides; spectra inform.

## Reading a spectrum like an engineer

Peaks at harmonics of a fundamental: periodic source (motor, mains, vibrating structure). Broadband hump: noise or transient. Peak that moves with rotation speed: mechanical imbalance. Peak fixed at 60/120 Hz regardless: electrical pickup. Sidebands spaced ±f around a carrier: amplitude modulation by f, e.g. a gear mesh modulated by shaft rotation. Slope of rolloff: smoothness or number of poles. A spectrum is a diagnostic instrument; most fault-finding in rotating machinery is spectrum reading.

> **Misconception:** "A filter removes the unwanted part of the signal and leaves the rest untouched." Multiplication by H(ω) touches everything: passband components get phase shift and some amplitude change, transients ring, and anything overlapping the stopband in frequency is removed whether it was "signal" or "noise". Filters separate by frequency only. If noise and signal share frequencies, no linear filter can part them; you need better sensing, shielding, or nonlinear/statistical methods.

## Decibels and Bode plots

Engineers rarely plot |H(ω)| on linear axes; the range from passband to deep stopband spans factors of thousands. A **Bode plot** shows 20log₁₀|H| in decibels against log frequency, plus phase against log frequency. On these axes the RC low-pass becomes two straight-line asymptotes — flat at 0 dB, then falling at −20 dB per decade — joined near cutoff, and cascaded systems add their decibel curves, since multiplication becomes addition. A second-order resonance shows a peak whose height reads damping directly. The decibel habit also clarifies specifications: "60 dB rejection" means amplitude reduced by 1000, power by 10⁶. Half of filter design fluency is reading and sketching these plots quickly: poles contribute −20 dB/decade each beyond their corner and −90° of phase; zeros contribute the opposite. With that, the response of a complicated H(ω) can be sketched from its factored form before any computation, and computation then verifies rather than discovers.

## Exercises

1. RC low-pass, R = 10 kΩ, C = 0.1 µF. Find fc, |H| at fc and at 10fc, phase at fc.
2. Express amplitude ratios 2, 0.5, 0.01 in dB (20log₁₀).
3. Second-order system, ωₙ = 100 rad/s, ζ = 0.1. Find |H| at ω = 0, 100, 1000 rad/s.
4. A notch removes 60 Hz. Why might 120 Hz hum remain, and what does its presence suggest about the hum waveform?
5. Ideal low-pass cutoff fc = 1 kHz. Its impulse response first zero at what t? Why is exact realization impossible? Give two reasons.
6. Input x(t) = cos(10t) + cos(1000t) into H(ω) = 1/(1 + iω/100). Estimate output amplitudes of each component.
7. A vibration spectrum shows peaks at 30, 60, 90, 120 Hz. Shaft speed is 1800 rpm. Interpret.
8. Design choice: average over exactly 1/60 s (Topic 5) versus RC low-pass fc = 10 Hz, for measuring a slowly varying DC level with 60 Hz hum. Which nulls hum exactly? Which responds faster to a genuine step? Estimate step settling for the RC (time constant).

## Solutions

1. RC = 10⁴ × 10⁻⁷ = 10⁻³ s. fc = 1/(2π×10⁻³) ≈ 159 Hz. |H(fc)| = 0.707, phase −45°. At 10fc, |H| ≈ 0.0995 ≈ 0.1.
2. 20log₁₀2 ≈ +6.02 dB; 0.5 → −6.02 dB; 0.01 → −40 dB.
3. ω=0: 1. ω=100: 1/(2ζ) = 5. ω=1000: ≈ (100/1000)² = 0.01 (more precisely ωₙ²/|ωₙ²−ω²| ≈ 10000/990000 ≈ 0.0101).
4. Hum is not a pure sine; rectification or saturation creates harmonics. A notch at 60 removes only the fundamental. Presence of strong 120 Hz suggests full-wave rectification ripple.
5. h(t) = sin(ωct)/(πt), ωc = 2000π; first zero at t = π/ωc = 0.5 ms. Impossible: h(t) ≠ 0 for t < 0 (non-causal, needs future input) and h lasts forever (infinite memory).
6. |H(10)| = 1/√(1 + 0.01) ≈ 0.995. |H(1000)| = 1/√(1 + 100) ≈ 0.0995. Output ≈ 0.995cos(10t − 5.7°) + 0.1cos(1000t − 84°).
7. 1800 rpm = 30 Hz shaft frequency. Peaks at shaft frequency and harmonics: periodic mechanical source tied to rotation (imbalance, misalignment), not mains (which would sit at 60/120 regardless of speed — note 60 and 120 coincide here; vary speed to distinguish).
8. The 1/60 s average nulls 60 Hz and harmonics exactly. RC fc = 10 Hz: τ = 1/(2π×10) ≈ 15.9 ms, settles in ~5τ ≈ 80 ms, but attenuates 60 Hz only by factor ≈ 1/√(1+36) ≈ 0.16. The average responds fully within 16.7 ms and nulls hum; it wins here, at the cost of delay T/2 ≈ 8.3 ms.

## Essay prompts

1. "Filters separate by frequency only." Give a case where this is exactly what you want and a case where signal and noise overlap in frequency; what other structure (time, statistics, space) could separate them then?
2. Resonance is a blessing in a radio tuner and a hazard in a bridge. Using H(ω) for the second-order system, explain what design parameter controls the difference and what it costs.
3. The ideal filter is non-causal. Explain why this is not an engineering failure but a mathematical necessity, connecting to the ringing impulse response.

## Summary

An LTI system multiplies each frequency by H(ω): magnitude scales, phase shifts. RC low-pass: H = 1/(1+iωRC), cutoff 1/(2πRC), −20 dB/decade. Second-order resonance peaks at 1/(2ζ). Ideal brick-wall filters ring non-causally; real design trades sharpness, ripple, phase, and delay. Spectra diagnose sources: harmonic combs, hum lines, sidebands, rolloff slopes.

**What you can now do:** analyze a filter from its H(ω), compute cutoffs and resonance amplification, choose between notch, averaging, and low-pass strategies with numbers.

**Forward link:** Topic 7 asks how sharply a signal can be localized in time and frequency at once — bandwidth and uncertainty.
