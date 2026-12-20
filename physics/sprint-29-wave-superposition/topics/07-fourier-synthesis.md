# 7. Fourier synthesis of waves and signals

An organist pulls out stops and builds a tone: fundamental plus selected harmonics, each with its own loudness. A synthesiser does the same electronically. Fourier analysis, from your earlier sprint, runs the other way: given a waveform, find its components. **Fourier synthesis** is the forward direction: given components, build the waveform. Together they say that sinusoids are a complete kit of parts for waves and signals, and superposition is the assembly rule. This topic makes that practical: what components common waveforms need, what truncation costs, and how synthesis is used to make and process signals.

## 7.1 The synthesis recipe

A periodic signal of period T, fundamental f₁ = 1/T, is a sum of harmonics:

$$ y(t) = a₀ + Σ [a_n cos(2πn f₁t) + b_n sin(2πn f₁t)] $$

Each harmonic n contributes amplitude √(a_n² + b_n²) and a phase set by the ratio of a_n to b_n. Synthesis means choosing those amplitudes and phases. Analysis means computing them from a given y(t) by integrals. The pair is exact: with all harmonics included, the sum reproduces the signal, including sharp corners, in the limit.

Non-periodic signals use the Fourier integral: a continuous spread of frequencies instead of a ladder, which is exactly the wave packet of Topic 5 written as a synthesis. Periodic or not, the statement is one: a signal is its spectrum, amplitudes and phases together. Discard the phases and you cannot rebuild the waveform; many different signals share one amplitude spectrum. Timbre of an instrument depends mainly on harmonic amplitudes, which is why phase-scrambling a recording leaves it recognisable but changes its waveform shape completely.

## 7.2 What common waveforms are made of

- **Square wave** (amplitude ±A): odd harmonics only, amplitudes falling as 1/n. Fundamental carries most power; 3rd harmonic 1/3 the amplitude, 5th 1/5, alternating in the standard phase arrangement. Sharp edges need high harmonics; that is Topic 5's bandwidth relation in periodic dress.
- **Triangle wave:** odd harmonics, amplitudes falling as 1/n². Much smoother spectrum, sounds mellow, close to a sine.
- **Sawtooth wave:** all harmonics, amplitudes 1/n. Bright, buzzy; the raw material of analogue synthesisers, filtered down to taste.
- **Narrow pulse train:** harmonics of nearly equal amplitude out to frequencies of order 1/(pulse width), then falling. Short in time, broad in frequency, again.

The pattern to remember: smoothness in time means fast fall-off in frequency. A discontinuity (square edge) forces slow 1/n fall-off. A corner (triangle) gives 1/n². A smooth analytic waveform gives faster-than-any-power fall-off. When you see a spectrum, you can read the waveform's smoothness off its tail, and when you need a sharp edge, you know you must pay bandwidth.

Worked example. Synthesise an approximate 100 Hz square wave keeping harmonics up to the 9th (900 Hz). The result has rounded edges and ripples near them. The ripple overshoot near a discontinuity does not shrink as you add harmonics; it compresses toward the edge, keeping about 9% overshoot. That is the **Gibbs phenomenon**. It is not a numerical error; it is what truncated Fourier synthesis of a jump does. Filters and image sharpening show the same ringing. If a calculation promises a perfect square wave from finite bandwidth, Gibbs is the refutation.

## 7.3 Synthesis as engineering

**Additive synthesis** in music builds tones harmonic by harmonic, as the organ does. **Subtractive synthesis** starts from a harmonically rich sawtooth and filters. Both are Fourier bookkeeping with knobs.

**Signal generation and testing:** a function generator's square wave is a truncated synthesis or a switched output whose spectrum follows the 1/n law; its high harmonics are why fast digital edges radiate interference and why edge-rate control matters for electromagnetic compatibility. Slow the edge, shrink the high-frequency tail.

**Filtering is spectrum editing.** A low-pass filter removes high harmonics: square becomes rounded, speech becomes muffled, image becomes blurred. Equalisers adjust band amplitudes. Noise reduction estimates the noise spectrum and subtracts it. Every one of these operations is synthesis after editing the component list, which is why Fourier language is the native language of audio and communications engineering.

**Sampling** connects synthesis to digital systems. A signal band-limited to B hertz is fully determined by samples at rate above 2B, the **Nyquist rate**, and can be re-synthesised from them. CD audio: bandwidth about 20 kHz, sampling 44.1 kHz. Undersample and high frequencies alias, masquerading as false low frequencies that no later processing can remove. Synthesis is exact only if the component list was complete and uncorrupted.

> **Misconception:** "Fourier components are a mathematical fiction; the real signal is just the waveform." Both descriptions are complete and equivalent; neither is more real. A resonant filter physically responds to one component, a string physically vibrates in its modes, and the ear's cochlea physically separates frequencies. Components are as physical as the sum.

Worked check. A 1 kHz square wave passes through a filter cutting everything above 3 kHz. Surviving harmonics: 1 kHz and 3 kHz (odd only; 5 kHz is cut). Output is a rounded wave, fundamental plus one-third amplitude third harmonic, recognisably not square. Estimate its edge time from bandwidth: Δt ≈ 1/(3 kHz) ≈ 0.33 ms, a third of the 1 ms period. Edges that slow cannot look square. Consistent.

## 7.4 Synthesis on a string: pluck position

Topic 4 gave string modes. A plucked string's initial triangular shape synthesises from those modes, and pluck position controls the recipe. Pluck at the midpoint: modes with a node at the midpoint (even harmonics) are not excited, so the tone is hollow, odd harmonics only, like the closed pipe. Pluck near the bridge: many harmonics, bright tone. Guitarists use this daily without naming it. The general rule: to excite a mode, act where it moves; to suppress it, act at its node. The same rule governs where to place a microphone, a sensor, or a vibration absorber.

## Summary

Any periodic signal synthesises from harmonics with definite amplitudes and phases; non-periodic signals from a continuous spectrum. Smoothness controls spectral fall-off: square 1/n, triangle 1/n². Truncation rounds edges and rings (Gibbs, about 9%). Filtering, synthesisers, sampling, and pluck position are all spectrum editing.

**What you can now do:** state the harmonic content of square, triangle, and sawtooth waves, predict the effect of bandwidth limits and filtering on waveform shape, apply the Nyquist criterion, and explain pluck-position timbre by mode excitation.

**Used later in:** acoustics and audio engineering, communications, image processing, vibration analysis, and quantum mechanics, where states synthesise from eigenmodes exactly as signals from harmonics.

## Calculation exercises

1. Square wave fundamental amplitude (in the series) is 4A/π for amplitude ±A. For A = 1.0 V, amplitudes of 1st, 3rd, 5th harmonics? Power ratio 3rd to 1st?
2. Triangle wave harmonics fall as 1/n², odd only. Ratio of 3rd to 1st amplitude? Compare with square wave and comment on sound.
3. A 200 Hz sawtooth is low-pass filtered at 2,000 Hz. How many harmonics survive? What happens to the waveform?
4. Signal bandwidth 15 kHz. Minimum sampling rate by Nyquist? A system samples at 20 kHz: what goes wrong, name and mechanism?
5. Gibbs overshoot is about 9% of the jump. Square wave jumping from −1.0 V to +1.0 V, synthesised with many harmonics: peak value near the edge?
6. A pulse train, pulse width 10 µs, period 1.0 ms. Harmonics are roughly equal out to what frequency? Fundamental frequency?
7. String plucked at 1/3 of its length. Which harmonics have a node there and are suppressed? (Mode n has nodes at multiples of L/n.)
8. Edge time estimate: a digital signal must switch in 1.0 ns. Bandwidth required, order of magnitude? Why do fast edges cause interference problems?

## Solutions

1. 1st: 4/π ≈ **1.27 V**; 3rd: **0.42 V**; 5th: **0.25 V**. Power ratio (1/3)² = **1/9**. Fundamental dominates power.
2. Ratio **1/9** in amplitude, versus 1/3 for square. Far less harmonic energy: mellower, nearer a sine.
3. Harmonics at 200, 400, …, 2,000 Hz: **10 harmonics**. Sharp flyback edge rounds off; waveform tilts toward a sine-like shape as cutoff lowers further.
4. Minimum **30 kHz** sampling (in practice, somewhat above). At 20 kHz sampling, components between 10 and 15 kHz **alias** to false frequencies between 5 and 10 kHz, unremovable afterwards.
5. Jump is 2.0 V; overshoot ≈ 0.09 × 2.0 = 0.18 V; peak ≈ **1.18 V**, however many harmonics are kept. Ringing narrows but does not shrink.
6. Equal harmonics out to about 1/(10 µs) = **100 kHz**. Fundamental 1/(1.0 ms) = **1.0 kHz**. About 100 significant harmonics: narrow pulse, broad spectrum.
7. Modes with node at L/3: n = 3, 6, 9, … **multiples of 3** are suppressed. Pluck position deletes a harmonic family.
8. Bandwidth ≈ 1/Δt = **1 GHz** order. The edge contains radio-frequency components, which radiate and couple into nearby circuits. Slow edges where speed is not needed.

## Essay prompts

1. Explain why a square wave needs infinite bandwidth in principle, what a real 1 kHz square wave from a generator actually contains, and how Gibbs ringing shows the difference.
2. Two signals have identical amplitude spectra but different phases. Can they look completely different in time? Can they sound similar? Explain both answers.
3. A guitarist plucks near the bridge for a bright tone and over the soundhole for a mellow one. Explain using modes and nodes, and predict the effect of plucking exactly at the midpoint.
