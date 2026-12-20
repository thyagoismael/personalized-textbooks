# 3. The Fourier Transform

A single hammer strike on a steel plate is not periodic. It happens once. Fourier series, built for repetition, seem useless — yet the strike clearly contains some frequencies more than others, and a microphone spectrum shows a smooth curve, not discrete lines. The **Fourier transform** is the tool for such one-off signals. It is not a new idea; it is the Fourier series with the period sent to infinity, so the harmonics crowd together into a continuum.

## From series to transform

Take a signal that is nonzero only for a short time, and pretend it repeats with a huge period T. The harmonic spacing is Δω = 2π/T, tiny when T is large. The complex coefficients are cₙ = (1/T)∫f(t)e^{−inω₀t}dt. Rewrite 1/T = Δω/(2π). Then f(t) = Σₙ cₙ e^{inω₀t} becomes a Riemann sum over ω = nω₀:

f(t) ≈ (1/(2π)) Σₙ F(nω₀) e^{inω₀t} Δω, where F(ω) = ∫ f(t) e^{−iωt} dt over all t

As T → ∞, Δω → 0 and the sum becomes an integral. This fixes our convention for the whole sprint:

**Convention (used everywhere in PHYS-009):**
F(ω) = ∫_{−∞}^{∞} f(t) e^{−iωt} dt (forward transform)
f(t) = (1/(2π)) ∫_{−∞}^{∞} F(ω) e^{iωt} dω (inverse transform)

Other books put the 1/(2π) elsewhere or use frequency in Hz with e^{−i2πft}. All are correct; mixing them mid-calculation is not. When you read another source, check its convention before copying any formula. Note the asymmetry: our forward transform has no prefactor, the inverse carries 1/(2π). Angular frequency ω is in radians per second; ordinary frequency is f = ω/(2π) Hz.

F(ω) is generally complex. Its magnitude |F(ω)| is the **amplitude spectrum**: how much of frequency ω is present. Its argument is the **phase spectrum**: where in its cycle that component sits. For real f(t), F(−ω) is the conjugate of F(ω), so |F| is even and phase is odd; negative frequencies again carry no independent information for real signals.

When does the integral exist? If ∫|f(t)|dt is finite (f is absolutely integrable), F(ω) exists for all ω and is continuous, decaying to zero as |ω| → ∞. Signals like a pure eternal sine wave fail this test and need the Dirac delta, introduced below as a useful limit.

## Worked example 1: the rectangular pulse

Let f(t) = 1 for |t| < a, and 0 otherwise: a gate open for 2a seconds. Then

F(ω) = ∫_{−a}^{a} e^{−iωt} dt = 2 sin(ωa)/ω

Check at ω = 0: the formula's limit is 2a, and indeed F(0) = ∫f(t)dt = area = 2a. Always check F(0) against the area; it catches prefactor errors instantly. The spectrum is real and even (f is real and even), crosses zero at ωa = π, 2π, …, i.e. ω = π/a, 2π/a, …, and decays like 1/ω — the signature, from Topic 2, of the jumps at t = ±a. A short pulse (small a) has its first zero at large ω: short in time means broad in frequency. A 1 ms pulse has spectral content out to roughly 1 kHz and beyond. Remember this pairing; Topic 7 makes it a theorem.

## Worked example 2: decaying exponential

Let f(t) = e^{−at} for t ≥ 0, 0 for t < 0, with a > 0: the discharge of an RC circuit after a switch opens, a = 1/(RC). Then

F(ω) = ∫₀^∞ e^{−(a+iω)t} dt = 1/(a + iω)

Magnitude: |F(ω)| = 1/√(a² + ω²). Phase: −arctan(ω/a). At ω = 0, F = 1/a, matching the area ∫₀^∞ e^{−at}dt = 1/a. The spectrum falls to 1/√2 of its DC value at ω = a, the **corner frequency**; in Hz, f = a/(2π) = 1/(2πRC). For R = 1 kΩ and C = 1 µF, a = 1000 s⁻¹ and the corner is at about 159 Hz. One integral has located the bandwidth of the circuit.

## Worked example 3: the Gaussian

f(t) = e^{−t²/(2σ²)} transforms to F(ω) = σ√(2π) e^{−σ²ω²/2}. A Gaussian in time is a Gaussian in frequency, with width inverted: narrow σ in time gives broad spectrum. It is the only shape (up to scaling) that is its own transform family, and it decays faster than any power in both domains because it is smooth everywhere. We state this result; deriving it uses completing the square with a complex shift, which complex analysis (the parallel sprint) justifies.

## The Dirac delta and eternal tones

The **Dirac delta** δ(t) is an idealized impulse: zero except at t = 0, with total area 1. It is a limit of ever-narrower unit-area pulses. Its transform is F(ω) = 1 for all ω: an impulse contains all frequencies equally. Conversely, a pure tone e^{iω₁t} existing for all time transforms to 2πδ(ω − ω₁): all its content at one frequency. And cos(ω₁t) gives π[δ(ω − ω₁) + δ(ω + ω₁)]. These are not ordinary functions, but they obey the algebra consistently and let periodic signals live inside transform language: a periodic signal's transform is a row of deltas at its harmonics, weights 2πcₙ. Series and transform are one theory.

**Parseval for transforms:** ∫|f(t)|²dt = (1/(2π))∫|F(ω)|²dω. Energy in time equals energy in frequency, with the 1/(2π) owed to our convention.

> **Misconception:** "The Fourier transform of a real signal should be real, since the signal is real." Only even real signals give real transforms. A pulse shifted in time, or the one-sided exponential above, gives a genuinely complex F(ω); the phase encodes timing. Discarding phase discards where things happen — reconstructing from magnitude alone gives a smeared, time-symmetric ghost of the signal. In imaging and audio alike, phase carries most of the structure.

## Reading a spectrum quantitatively

Three habits separate reading a spectrum from glancing at it. First, check units: F(ω) carries units of f times time (volt-seconds for a voltage), because it is an integral over time; a spectrum analyzer displaying volts is usually showing a density or a bin amplitude, and the conversion involves the resolution bandwidth. Second, distinguish peak height from total content: a narrow tall peak and a broad low hump can carry equal energy, and Parseval, not peak height, settles the comparison. Third, ask what the phase is doing before concluding two signals are similar; identical magnitude spectra with different phases are different signals, as the misconception box warned. A concrete calibration: a 1 V, 1 ms rectangular pulse has F(0) = 0.001 V·s and first spectral zero at 1 kHz. If a measurement chain reports a DC spectral value wildly different from the pulse area, something in the chain — gain, windowing, units — is miscalibrated, and the transform itself has given you the test that exposes it. This style of cross-check, area against F(0), energy against Parseval, decay rate against smoothness, is worth more than any single formula: it catches errors that formula recall cannot.

## Exercises

1. Compute F(0) for f(t) = e^{−2t} (t ≥ 0) two ways: area and formula. Give the corner frequency in Hz.
2. A rectangular pulse has height 5, width 0.004 s (from −0.002 to 0.002). Write F(ω), find F(0), and the first zero in Hz.
3. f(t) = e^{−a|t|}. Show F(ω) = 2a/(a² + ω²). (Split the integral at 0.) Check F(0) against the area.
4. Using the Gaussian result with σ = 0.001 s, at what ω does the spectrum fall to e^{−1/2} ≈ 0.61 of its peak? Convert to Hz.
5. A signal is real. Given F(10) = 3 + 4i (units V·s), find F(−10) and |F(10)|.
6. Which decays faster at large ω: the rectangle's transform or the Gaussian's? Connect to smoothness.
7. Write the transform of f(t) = 2cos(100πt) using deltas. What frequency in Hz?
8. A pulse area is 0.02 V·s. What is F(0)? If the pulse is compressed to half the width at double height (same area), what happens to F(0) and to the first spectral zero?

## Solutions

1. Area = 1/2. Formula 1/(2 + iω) at ω = 0 gives 1/2. Corner ω = 2 rad/s, f = 2/(2π) ≈ 0.32 Hz.
2. F(ω) = 5·2sin(0.002ω)/ω = 10sin(0.002ω)/ω. F(0) = 5×0.004 = 0.02. First zero: 0.002ω = π, ω ≈ 1571 rad/s, f = 250 Hz.
3. ∫₀^∞ e^{−(a+iω)t}dt + ∫_{−∞}⁰ e^{(a−iω)t}dt = 1/(a+iω) + 1/(a−iω) = 2a/(a²+ω²). F(0) = 2/a; area = 2∫₀^∞ e^{−at}dt = 2/a. Matches.
4. Exponent −σ²ω²/2 = −1/2 when ω = 1/σ = 1000 rad/s, f ≈ 159 Hz.
5. F(−10) = 3 − 4i. |F(10)| = 5.
6. Gaussian, faster than any power; rectangle only 1/ω. The rectangle has jumps, the Gaussian is smooth — Topic 2's rule in continuous form.
7. 2π[δ(ω − 100π) + δ(ω + 100π)]. Frequency 50 Hz.
8. F(0) = 0.02 V·s, unchanged (same area). First zero doubles in frequency: narrower pulse, broader spectrum.

## Essay prompts

1. Explain why letting T → ∞ turns a sum over harmonics into an integral, in words a careful non-specialist could follow. Where does the 1/(2π) come from?
2. Two textbooks give different transforms for the same pulse, differing by factors of 2π. How do you decide whether one is wrong or merely using another convention? What checks settle it?
3. "An impulse contains all frequencies equally" and "a pure tone lasts forever" are two faces of one fact. Explain the symmetry and one place it bites in practice (measurement time, filter design, or imaging).

## Summary

With the convention F(ω) = ∫f(t)e^{−iωt}dt and inverse carrying 1/(2π), aperiodic signals get a continuous spectrum: magnitude for amount, phase for timing. Rectangle → 2sin(ωa)/ω, one-sided exponential → 1/(a+iω), Gaussian → Gaussian, impulse → flat, eternal tone → delta. F(0) is always the area; smoothness controls spectral decay; Parseval conserves energy with a 1/(2π).

**What you can now do:** compute transforms of standard pulses, read corner frequencies and spectral zeros, and sanity-check any transform at ω = 0.

**Forward link:** Topic 4 builds the property toolkit — shifting, scaling, differentiating — that makes transforms of complicated signals routine.
