# 1. Periodic Signals and Fourier Series Coefficients

A cheap inverter in a workshop does not produce a clean sine wave. It switches: +12 V, then −12 V, then +12 V again, 60 times per second. A motor connected to it mostly responds to the 60 Hz part, hums at some multiples of 60 Hz, and heats because of the rest. Fourier analysis is the accounting system that separates that switching waveform into pure sine and cosine components, with an exact amount for each. Once separated, each component can be passed through a circuit, a structure, or a differential equation on its own, because linear systems treat each frequency independently. That separation is the whole subject of this sprint.

## Periodic signals

A **signal** here is just a function of time, f(t): a voltage, a displacement, a temperature. It is **periodic** with **period** T if f(t + T) = f(t) for every t. The smallest such positive T is the fundamental period. The **fundamental frequency** is f₀ = 1/T cycles per second (hertz, Hz), and the **fundamental angular frequency** is ω₀ = 2π/T radians per second. Do not mix f₀ and ω₀: they differ by 2π, and confusing them is the most common numerical error in this subject. In this sprint, ω always means angular frequency.

The **harmonics** are the multiples nω₀ for n = 1, 2, 3, … The claim of Fourier series is that a reasonable periodic signal is a sum of harmonics:

f(t) = a₀/2 + Σₙ₌₁^∞ [aₙ cos(nω₀t) + bₙ sin(nω₀t)]

The constant a₀/2 is the average value (the DC level, in electronics language). Each pair (aₙ, bₙ) says how much of the n-th harmonic is present and with what phase. A single harmonic can also be written as Aₙ cos(nω₀t − φₙ), with amplitude Aₙ = √(aₙ² + bₙ²) and tan φₙ = bₙ/aₙ. Amplitude and phase are often easier to read; aₙ and bₙ are easier to compute.

## Why the coefficient formulas work: orthogonality

Two functions are **orthogonal** over an interval if the integral of their product over that interval is zero. Over one full period, cos(mω₀t) and cos(nω₀t) are orthogonal when m ≠ n, and likewise for sine–sine and sine–cosine pairs. You can verify one case with a product-to-sum identity: cos(mω₀t)cos(nω₀t) = (1/2)[cos((m−n)ω₀t) + cos((m+n)ω₀t)], and each cosine integrates to zero over whole periods. The exceptions are the self-products: ∫ cos²(nω₀t) dt over one period equals T/2, and the same for sin².

That is the mechanism. To extract aₙ, multiply the series by cos(nω₀t) and integrate over one period. Every term dies by orthogonality except aₙcos²(nω₀t), which integrates to aₙT/2. Solving gives the coefficient formulas, valid for any starting point t₀:

aₙ = (2/T) ∫ f(t) cos(nω₀t) dt, integrated over any one period
bₙ = (2/T) ∫ f(t) sin(nω₀t) dt, integrated over any one period
a₀ = (2/T) ∫ f(t) dt, so a₀/2 is the mean

This is the same idea as components of a vector: dot with a basis direction to get the component along it. The harmonics are perpendicular directions in a space of functions.

## Symmetry shortcuts

Before integrating, look at the shape. If f is **even**, f(−t) = f(t), all bₙ = 0: cosines only. If f is **odd**, f(−t) = −f(t), then a₀ and all aₙ are zero: sines only. If f(t + T/2) = −f(t) (**half-wave symmetry**, true of the ±12 V inverter), only odd harmonics survive. Each symmetry you spot halves or quarters the work and, more importantly, gives a check: if your integral produces a coefficient that symmetry forbids, the integral is wrong.

## Worked example 1: the square wave

Let f(t) = +1 for 0 < t < π and f(t) = −1 for π < t < 2π, so T = 2π and ω₀ = 1. The mean is zero, so a₀ = 0. The function is odd about t = 0 if extended periodically (check: just left of 0 the value is −1, just right it is +1), so all aₙ = 0. Then

bₙ = (1/π)[∫₀^π sin(nt) dt − ∫_π^{2π} sin(nt) dt] = (2/(nπ))(1 − cos(nπ))

For even n, cos(nπ) = 1 and bₙ = 0, as half-wave symmetry promised. For odd n, bₙ = 4/(nπ). So

f(t) = (4/π)[sin t + (1/3) sin 3t + (1/5) sin 5t + …]

Check: at t = π/2 the series gives (4/π)(1 − 1/3 + 1/5 − …) = (4/π)(π/4) = 1, using the known alternating sum. The fundamental amplitude 4/π ≈ 1.273 exceeds the square wave's own height 1; the higher harmonics subtract at the peaks to flatten the top. That is not an error, it is how a flat top is built from round waves.

## Worked example 2: a rectified sine

A full-wave rectifier outputs |sin t|, period T = π, ω₀ = 2. It is even, so bₙ = 0. The mean is (1/π)∫₀^π sin t dt = 2/π ≈ 0.637, so a₀/2 = 2/π. For n ≥ 1, aₙ = (2/π)∫₀^π sin t cos(2nt) dt = −4/(π(4n² − 1)). Hence

|sin t| = 2/π − (4/π)[cos 2t/3 + cos 4t/15 + cos 6t/35 + …]

Check at t = 0: the right side is 2/π − (4/π)(1/3 + 1/15 + 1/35 + …). The bracket sums to 1/2, giving 0, correct. Engineering reading: a rectifier's output is mostly DC (0.637 of peak) plus ripple at twice the line frequency, amplitude 4/(3π) ≈ 0.424. A filter capacitor must remove that 120 Hz ripple; there is no 60 Hz component to worry about. That is a design fact obtained from two integrals.

## Complex form

Using e^{iθ} = cos θ + i sin θ, the series compresses to f(t) = Σₙ cₙ e^{inω₀t}, summed over all integers n, positive, negative, and zero, with

cₙ = (1/T) ∫ f(t) e^{−inω₀t} dt over one period

For real f, c_{−n} is the complex conjugate of cₙ, and aₙ = cₙ + c_{−n}, bₙ = i(cₙ − c_{−n}). Negative frequencies are not physical oscillations running backwards; they are bookkeeping that makes formulas shorter. This complex form is the direct ancestor of the Fourier transform in Topic 3, so get comfortable with it now.

> **Misconception:** "The Fourier series is an approximation that engineers use because the true waveform is complicated." No. For the square wave above, the infinite series equals the function at every point except the jumps themselves (Topic 2). Truncating after a few terms is an approximation, and its error is measurable. The series itself is exact, the same way 1/3 = 0.333… is exact.

## Exercises

1. A signal has period T = 0.02 s. Find f₀ and ω₀, and the frequency in Hz of the 5th harmonic.
2. Compute a₀/2, a₁, b₁ for f(t) = 3 + 2cos(2t) − sin(4t) with T = π, without integrating. State ω₀.
3. f(t) = t for −π < t < π, extended periodically (sawtooth). Use symmetry to say which coefficients vanish, then compute bₙ.
4. For the square wave of Worked example 1, compute the amplitude of the 3rd and 7th harmonics numerically. What fraction of the fundamental is the 7th?
5. f(t) = cos²t. Write it as a Fourier series using a trig identity. What is its period and mean?
6. A periodic voltage has mean 5 V and first harmonic 10cos(ω₀t) + 10sin(ω₀t). Write the first harmonic in amplitude–phase form.
7. Using the complex form, find cₙ for f(t) = cos(ω₀t). Then check a₁ and b₁ from the conversion formulas.
8. A waveform satisfies f(t + T/2) = f(t). Which harmonics can be present? Explain in one sentence using ω₀.

## Solutions

1. f₀ = 50 Hz, ω₀ = 100π ≈ 314 rad/s. 5th harmonic: 250 Hz.
2. ω₀ = 2π/π = 2. Mean 3, so a₀/2 = 3. a₁ = 2, b₁ = 0 (the sin(4t) term is b₂ = −1).
3. f is odd, so a₀ = aₙ = 0. bₙ = (1/π)∫_{−π}^{π} t sin(nt) dt = (2/(nπ))(−cos(nπ))·… evaluating by parts: bₙ = 2(−1)^{n+1}/n. So f(t) = 2[sin t − sin(2t)/2 + sin(3t)/3 − …].
4. 4/(3π) ≈ 0.424; 4/(7π) ≈ 0.182. Ratio to fundamental: 1/7 ≈ 14%.
5. cos²t = 1/2 + (1/2)cos(2t). Period π, mean 1/2.
6. Amplitude √(10² + 10²) ≈ 14.14 V, φ = arctan(10/10) = π/4, so 14.14cos(ω₀t − π/4).
7. cos(ω₀t) = (e^{iω₀t} + e^{−iω₀t})/2, so c₁ = c_{−1} = 1/2, others 0. a₁ = 1/2 + 1/2 = 1, b₁ = i(1/2 − 1/2) = 0. Correct.
8. Only even harmonics. If the true period is T/2, the real fundamental is 2ω₀, so all content sits at multiples of 2ω₀.

## Essay prompts

1. Explain to a shopkeeper with an inverter why his motor hums at 180 Hz and 300 Hz but not at 120 Hz, using half-wave symmetry. No equations allowed in the first paragraph.
2. Orthogonality is described above as "perpendicular directions in a space of functions." What does this analogy get right, and where does it break down?
3. A colleague says negative frequencies are nonsense and refuses the complex form. Argue for or against, separating mathematical convenience from physical meaning.

## Summary

A periodic signal decomposes exactly into harmonics nω₀. Coefficients come from projecting onto cosines and sines, which works because distinct harmonics are orthogonal over a period. Symmetry (even, odd, half-wave) kills whole families of coefficients before you integrate. The complex form f(t) = Σ cₙ e^{inω₀t} with cₙ = (1/T)∫f(t)e^{−inω₀t}dt is the version that generalizes.

**What you can now do:** given any periodic waveform defined on one period, compute its mean, its harmonic amplitudes and phases, and predict which harmonics a filter or motor will see.

**Forward link:** Topic 2 asks when this series actually converges to f, and why sharp corners overshoot (Gibbs phenomenon). Later, PDE separation of variables (math-pdes) reuses exactly these coefficients.
