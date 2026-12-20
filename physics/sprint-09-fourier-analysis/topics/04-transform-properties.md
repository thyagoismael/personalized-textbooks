# 4. Transform Properties: Scaling, Shifting, Derivatives

Computing every transform from the integral definition would be like re-deriving every derivative from limits. A short list of properties, each proved once from the definition, turns most problems into table lookups plus algebra. Throughout, our convention stands: F(ω) = ∫f(t)e^{−iωt}dt, inverse with 1/(2π). Every property below is stated for that convention; under another convention the 2π factors move.

## Linearity

Transform of a sum is the sum of transforms; constants pass through: if f ↔ F and g ↔ G, then αf + βg ↔ αF + βG. Trivial from the integral, and the reason superposition works frequency by frequency. (The symbol ↔ reads "transforms to".)

## Time shifting: delay becomes phase

Delay a signal by t₀: f(t − t₀) ↔ e^{−iωt₀}F(ω). Proof: substitute u = t − t₀ in the integral; the factor e^{−iωt₀} comes out. Magnitude is unchanged — a delayed pulse has the same spectrum shape — but phase rotates linearly with ω, slope −t₀. This is how radar and sonar measure distance: echo delay appears as phase slope across frequency. It also warns you that phase is timing information; a system that scrambles phase smears events in time even if it passes every magnitude perfectly.

The dual property: **frequency shifting** (modulation). Multiplying by a tone shifts the spectrum: e^{iω₁t}f(t) ↔ F(ω − ω₁). Radio is built on this: audio multiplied by a carrier at ω₁ moves up to sit around ω₁, travels, and is multiplied back down at the receiver. With a cosine carrier, cos(ω₁t)f(t) ↔ (1/2)[F(ω − ω₁) + F(ω + ω₁)]: two copies, which is why amplitude modulation occupies twice the audio bandwidth.

## Scaling: compression in time is expansion in frequency

f(at) ↔ (1/|a|)F(ω/a), for nonzero a. Playing a recording at double speed (a = 2) doubles every frequency and halves the duration; the 1/|a| keeps areas consistent (check at ω = 0: ∫f(2t)dt = (1/2)∫f, and (1/2)F(0) matches). Negative a includes time reversal: f(−t) ↔ F(−ω). Scaling is the quantitative form of "short pulse, broad spectrum" from Topic 3.

## Derivatives: differentiation becomes multiplication

If f decays at infinities, integration by parts gives

f′(t) ↔ iωF(ω), and generally f⁽ⁿ⁾(t) ↔ (iω)ⁿF(ω)

Differentiation amplifies high frequencies (factor ω) and rotates phase by 90° per derivative. The dual: multiplication by t corresponds to differentiation in frequency, t·f(t) ↔ i dF/dω.

This property is the engine for differential equations. A linear ODE with constant coefficients, say y″ + 3y′ + 2y = x(t), transforms into algebra: (−ω² + 3iω + 2)Y(ω) = X(ω), so Y(ω) = X(ω)/(2 − ω² + 3iω). Solve by division, transform back. The denominator's roots govern resonance: where it is small, response is large. Topic 6 develops this into transfer functions.

Integration is the inverse operation: ∫_{−∞}^{t} f(s)ds ↔ F(ω)/(iω), plus a delta term πF(0)δ(ω) if the integral settles to a nonzero constant (a step has a delta in its spectrum). The 1/(iω) factor suppresses high frequencies: integrators smooth, differentiators sharpen — and amplify noise, which is why numerical differentiation of measured data is treacherous while integration is forgiving.

## Worked example 1: shifted, scaled rectangle

Let g(t) = 1 for 0 < t < 2 (a pulse starting at 0, width 2), 0 else. Write g as a rectangle centered at t = 1 with half-width a = 1: g(t) = rect(t − 1) where rect is Topic 3's pulse with a = 1, transform 2sin(ω)/ω. Apply the shift: G(ω) = e^{−iω}·2sin(ω)/ω. Check G(0) = 2, the area. Magnitude |G| = |2sin(ω)/ω|, same as the centered pulse; all the "starts at 0" information sits in the phase factor e^{−iω}. If a measurement gives you only |G|, you cannot tell when the pulse happened.

## Worked example 2: derivative of the exponential pulse

f(t) = e^{−at} for t ≥ 0 (Topic 3), F(ω) = 1/(a + iω). Its derivative, ignoring the jump at 0 for a moment, is −ae^{−at} for t > 0. But f jumps from 0 to 1 at t = 0, and a jump contributes a delta: f′(t) = δ(t) − a·f(t) in the generalized sense. Transform both ways: iωF(ω) should equal 1 − a/(a + iω) = iω/(a + iω). It does. The property survives jumps if deltas are admitted — a good consistency check on the whole framework.

## Worked example 3: modulation numbers

Audio signal with content up to 5 kHz, modulated onto a 1 MHz carrier by multiplication with cos(2π×10⁶t). Spectrum: copies centered at ±1 MHz, each 10 kHz wide (from 995 to 1005 kHz on the positive side). A receiver filter must pass 995–1005 kHz and reject neighboring stations; channel spacing of 10 kHz is the bare minimum, which is why AM channels are spaced as they are. The arithmetic is just the shift property plus bookkeeping in Hz (ω = 2πf).

## Table of pairs (our convention)

| f(t) | F(ω) |
|---|---|
| δ(t) | 1 |
| 1 (constant) | 2πδ(ω) |
| e^{iω₁t} | 2πδ(ω − ω₁) |
| cos(ω₁t) | π[δ(ω−ω₁) + δ(ω+ω₁)] |
| rect, height 1, \|t\| < a | 2sin(ωa)/ω |
| e^{−at}, t ≥ 0 | 1/(a + iω) |
| e^{−a\|t\|} | 2a/(a² + ω²) |
| e^{−t²/(2σ²)} | σ√(2π) e^{−σ²ω²/2} |
| step u(t), 1 for t > 0 | πδ(ω) + 1/(iω) |

> **Misconception:** "Delaying a signal changes its frequency content, since the waveform looks different." The magnitude spectrum is identical; only phase changes, linearly in ω. Two signals can share every harmonic magnitude and look completely different — a pulse and its time-reverse, or speech played backwards (roughly). Magnitude says what frequencies; phase says when and in what alignment. Systems that preserve magnitude but distort phase (cheap filters, long cables at high frequency) smear edges while passing spectrum-analyzer tests.

## A note on causality and phase

The shift property has a deeper companion: for a causal system, one whose impulse response is zero before the input arrives, the real and imaginary parts of H(ω) are not independent; each is determined by the other through the Hilbert transform relations (Kramers–Kronig relations in physics). Practically, this means you cannot specify magnitude response arbitrarily and then demand zero phase: a causal filter that changes magnitude must introduce phase shift, hence delay. Minimum-phase filters are the ones that introduce the least delay for a given magnitude response, and most analog filters are of this type. When a datasheet promises sharp magnitude cutoff with negligible delay, causality is the theorem it is violating. The same relations govern optical materials: absorption at some frequencies forces dispersion (frequency-dependent refractive index) at others. You do not need the Hilbert transform machinery in this sprint, but file the principle: in causal systems, magnitude and phase are a package deal, and the shift property is the simplest visible piece of that package.

## Exercises

1. f(t) ↔ F(ω). Write transforms of f(t − 3), f(2t), f(−t), and e^{i5t}f(t).
2. A pulse delayed by 1 ms: what phase shift at 250 Hz? At 500 Hz? (Use ω = 2πf.)
3. Using scaling, find the transform of rect with height 1, |t| < 0.001, from the a = 1 case. First zero in Hz?
4. y′ + 2y = x(t). Write Y(ω) in terms of X(ω). At what ω is |Y/X| largest, and what is that maximum?
5. Differentiate cos(ω₁t) via the property and verify against the table pair for −ω₁sin(ω₁t) obtained from sine's pair. (Sine: (π/i)[δ(ω−ω₁) − δ(ω+ω₁)].)
6. Audio up to 15 kHz is modulated on a 100 MHz carrier. What band does it occupy (positive frequencies)?
7. f(t) = e^{−3|t|}. Find the transform of f(t − 2) and of f′(t) (as a formula in ω).
8. A differentiator circuit acts on noise with flat spectrum up to 100 kHz. By what factor is 100 kHz noise amplified relative to 1 kHz signal content, compared with their input ratio?

## Solutions

1. e^{−i3ω}F(ω); (1/2)F(ω/2); F(−ω); F(ω − 5).
2. Phase −ωt₀ = −2πf(0.001). At 250 Hz: −π/2 (−90°). At 500 Hz: −π (−180°).
3. F(ω) = 2sin(0.001ω)/ω. First zero 0.001ω = π, f = ω/(2π) = 500 Hz.
4. (iω + 2)Y = X, Y/X = 1/(2 + iω). Magnitude largest at ω = 0, value 1/2. (Low-pass behavior.)
5. iω·π[δ(ω−ω₁)+δ(ω+ω₁)] = iω₁πδ(ω−ω₁) − iω₁πδ(ω+ω₁), using ωδ(ω−ω₁) = ω₁δ(ω−ω₁). And −ω₁×(π/i)[δ(ω−ω₁)−δ(ω+ω₁)] = iω₁π[δ(ω−ω₁)−δ(ω+ω₁)]. Same.
6. 100 MHz ± 15 kHz: 99.985 to 100.015 MHz.
7. f ↔ 6/(9 + ω²). Shifted: e^{−i2ω}·6/(9 + ω²). Derivative: iω·6/(9 + ω²).
8. Factor ω: ratio scales by 100. Noise at 100 kHz is amplified 100 times more, relative to 1 kHz content, than at input. Hence differentiators need bandwidth limits.

## Essay prompts

1. Phase slope measures delay. Explain how a radar could measure distance to a target using only phase measurements at several frequencies, and what ambiguity arises.
2. "Differentiation amplifies noise, integration suppresses it." Explain from the iω factor, and give one design decision this forces in a real instrument.
3. Modulation moves a spectrum without changing its shape. Why is this worth doing at all — what physical problem does shifting audio to 1 MHz solve that baseband transmission cannot?

## Summary

Linearity, shift (delay ↔ phase factor e^{−iωt₀}), modulation (multiply by tone ↔ shift spectrum), scaling (f(at) ↔ F(ω/a)/|a|), and differentiation (f′ ↔ iωF) turn transform computation into algebra and ODEs into division. Magnitude alone never determines a signal; phase carries timing.

**What you can now do:** transform shifted/scaled/modulated versions of known signals, convert linear ODEs to algebraic equations in ω, and estimate bandwidths of modulated signals.

**Forward link:** Topic 5 introduces convolution, the time-domain operation that multiplication in frequency corresponds to — the mathematical core of every linear system.
