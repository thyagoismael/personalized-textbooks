# 7. Bandwidth and Uncertainty Relations (Introduction)

A camera flash lasting a microsecond and a pure 440 Hz tuning-fork tone sit at opposite extremes: one is precisely located in time and smeared over all frequencies; the other is precisely located in frequency and lasts forever. Neither extreme can be improved in both directions at once. This is not a limitation of instruments. It is a theorem about the Fourier transform, and it prices everything from radar resolution to how fast a communication channel can send symbols.

## Measuring width

To state the theorem we need a definition of duration and bandwidth that works for any pulse shape. Use energy-weighted spreads, like standard deviations. For a signal f(t) with transform F(ω) (our convention), define

Δt² = ∫t²|f(t)|²dt / ∫|f(t)|²dt (assuming the pulse is centered at t = 0)
Δω² = ∫ω²|F(ω)|²dω / ∫|F(ω)|²dω (spectrum centered at ω = 0)

Then the **uncertainty relation** states

Δt · Δω ≥ 1/2

with equality only for Gaussians. In ordinary frequency, Δt · Δf ≥ 1/(4π) ≈ 0.0796. (Other width definitions — full width at half maximum, first-null width — give different constants but the same inverse trade-off. Always ask which definition a quoted "time–bandwidth product" uses.)

## Worked example 1: the Gaussian saturates the bound

f(t) = e^{−t²/(2σ²)} has energy density |f|² = e^{−t²/σ²}, a Gaussian with variance σ²/2, so Δt = σ/√2. Its transform (Topic 3) F(ω) = σ√(2π)e^{−σ²ω²/2}, so |F|² ∝ e^{−σ²ω²}, variance 1/(2σ²), Δω = 1/(σ√2). Product: ΔtΔω = 1/2 exactly. The Gaussian is the optimally concentrated pulse — one reason Gaussian-shaped pulses appear in radar, optics, and communications design. Numbers: σ = 1 ms gives Δt ≈ 0.71 ms, Δω ≈ 707 rad/s, Δf ≈ 113 Hz. Product ΔtΔf ≈ 0.0796. Check: 0.00071 × 113 ≈ 0.080. Consistent.

## Worked example 2: the rectangle is far from optimal

Rectangular pulse width 2a: Δt = a/√3 (variance of a uniform distribution). But its spectrum 2sin(ωa)/ω decays like 1/ω, so ω²|F|² does not decay at all and Δω is infinite. The product is infinite: the sharp edges cost unlimited RMS bandwidth. This is Topic 2's decay rule wearing new clothes, and the practical moral is that abruptly switched signals spray energy across the spectrum — why transmitters shape their pulses and why digital signals on cables need slew-rate control to pass emissions tests.

## Why it must be so (sketch)

Suppose f is concentrated in a short time window. Its transform is an integral over that window of f(t)e^{−iωt}; as ω varies, the integrand's phase rotates, and F(ω) can only change appreciably when ω changes enough to rotate phase across the window, i.e. Δω ~ 1/Δt. A narrow spectrum would require cancellations that a short window cannot arrange. The formal proof uses the derivative property and Cauchy–Schwarz; the intuition is phase rotation across the support.

## Consequences you can use

**Radar and sonar resolution.** Two targets separated by ΔR return echoes separated by Δt = 2ΔR/c. To resolve them, the pulse must be shorter than Δt, requiring bandwidth B roughly 1/Δt = c/(2ΔR). For ΔR = 1 m, B ≈ 150 MHz. Resolution is bought with bandwidth, not with power. (Pulse compression — long chirped pulses — buys energy and bandwidth separately, a standard trick that respects, not violates, the relation.)

**Communication symbol rate.** A channel of bandwidth B supports symbols no faster than roughly one per 1/B seconds without intersymbol interference. A 3 kHz voice channel carries at most a few thousand symbols per second; higher bit rates come from more bits per symbol (more amplitude/phase levels), trading signal-to-noise ratio. This is the doorway to Shannon's capacity theorem, beyond this sprint.

**Spectroscopy and measurement time.** To resolve two spectral lines Δf apart, observe for at least about 1/Δf seconds. Resolving 1 Hz requires about a second of data; 0.01 Hz requires about 100 s. No algorithm evades this for arbitrary signals; claims otherwise assume extra structure (known line shape, sparsity) and pay in fragility.

**Filter delay.** A sharp filter (narrow transition band Δf) has an impulse response lasting about 1/Δf. A 10 Hz-wide notch rings for roughly 0.1 s. Sharpness in frequency is duration in time, the same trade as Topic 6's ideal filter.

## Relation to quantum mechanics

The Heisenberg uncertainty principle ΔxΔp ≥ ħ/2 is the same mathematics: position and momentum wavefunctions are Fourier pairs, with p = ħω-type scaling supplying the ħ. It is not an analogy; it is literally this theorem applied to wave packets. When you meet it in physics, you already own the machinery.

> **Misconception:** "Uncertainty means our instruments are imprecise; better equipment will measure a short pulse's exact frequency." The relation constrains the signal itself, before any instrument. A 1 µs pulse does not possess a frequency defined to better than roughly 100 kHz; there is nothing sharper there to measure. Instruments add their own errors on top. Confusing the two leads to impossible specifications: "10 ns pulse, frequency known to 1 Hz" describes no physical signal.

## Windowing: the uncertainty trade in daily practice

Every finite measurement applies a window: you observe a signal for duration T and nothing outside. In frequency, that observation window convolves the true spectrum with the window's transform, whose main lobe width is of order 1/T. A rectangular window has the narrowest main lobe but high sidelobes (the 1/ω decay of Topic 3), so a strong tone leaks across the spectrum and can mask a weak neighbor. A Hann window tapers the edges, widening the main lobe by about a factor of two while dropping sidelobes dramatically. Neither is better absolutely; the choice is which error you fear, poor resolution or leakage. This is Topic 7 operationalized: finite observation time is finite Δt, spectral smearing of order 1/T is the Δf you pay, and window design only redistributes the cost between main lobe and sidelobes. Anyone who has measured a spectrum has made this trade, knowingly or not; making it knowingly is the skill.

One more calibration example fixes the scale in memory. A click of duration 0.1 ms — a switch bounce, a relay contact — has Δf at least about 800 Hz by the Gaussian bound and in practice spreads energy over tens of kilohertz because its edges are sharp. That is why a single relay click can disturb a nearby radio receiver across the whole band, and why snubber circuits that slow the edge (increasing Δt) reduce interference far more cheaply than shielding. Conversely, a crystal oscillator with frequency stability of 1 part in 10⁹ is, in time language, a signal whose phase remains predictable over enormous durations; its spectrum is an extremely narrow line, purchased with a resonator that rings for a very long time. Precision in frequency and responsiveness in time are the same resource spent two ways, in oscillators as in radar.

## Exercises

1. A Gaussian pulse has σ = 0.1 ms. Find Δt, Δω, Δf, and verify the product.
2. A radar needs range resolution 0.3 m. Estimate required bandwidth. (c = 3×10⁸ m/s.)
3. Two audio tones at 1000 Hz and 1005 Hz. Minimum observation time to resolve them, order of magnitude?
4. A signal has Δt = 2 ms. Smallest possible Δf? Which pulse shape achieves it?
5. Why does the rectangular pulse have infinite Δω while the triangle pulse (Topic 5) has finite Δω? Use decay rates.
6. A filter transition band is 100 Hz wide. Estimate its impulse-response duration. What if the transition is 1 Hz?
7. Convert ΔtΔω ≥ 1/2 to ΔtΔf form and check the constant.
8. A burst of 60 Hz hum lasts exactly 3 cycles. Estimate its spectral width Δf (order of magnitude) and say whether a spectrum will show a sharp line at 60 Hz.

## Solutions

1. Δt = σ/√2 ≈ 70.7 µs. Δω = 1/(σ√2) ≈ 7071 rad/s. Δf = Δω/(2π) ≈ 1125 Hz. Product ΔtΔf ≈ 0.0796. Minimum achieved.
2. B ≈ c/(2ΔR) = 3×10⁸/0.6 = 5×10⁸ Hz = 500 MHz.
3. Δf = 5 Hz, observe about 1/5 = 0.2 s or longer.
4. Δf ≥ 1/(4πΔt) = 1/(4π×0.002) ≈ 39.8 Hz. Gaussian pulse.
5. Rectangle spectrum decays 1/ω, so ω²|F|² ~ constant, integral diverges. Triangle spectrum decays 1/ω², ω²|F|² ~ 1/ω², integrable. Corners versus jumps, again.
6. Duration ~ 1/100 = 10 ms. For 1 Hz: ~1 s of ringing/delay.
7. Δω = 2πΔf, so Δt·2πΔf ≥ 1/2, ΔtΔf ≥ 1/(4π) ≈ 0.0796.
8. Duration 3/60 = 0.05 s. Δf ~ 1/(duration) in order of magnitude, roughly 10–20 Hz (Gaussian bound gives ≥ 1.6 Hz; a rectangular burst is wider). No sharp line: a broad hump centered at 60 Hz. Short bursts do not have precise frequencies.

## Essay prompts

1. A specification demands a 10 ns pulse whose carrier frequency is certified to 1 Hz. Write the reply explaining why no vendor can meet it, without invoking quantum mechanics.
2. Pulse compression in radar seems to cheat: a long pulse with fine resolution. Explain what quantity is actually large, and why the uncertainty relation is respected.
3. Heisenberg's principle is "the same theorem." Explain what plays the roles of f(t) and F(ω) for a particle, and where ħ enters.

## Summary

Duration and bandwidth obey ΔtΔω ≥ 1/2 (ΔtΔf ≥ 1/(4π)), saturated by Gaussians. Sharp edges cost infinite RMS bandwidth. Radar resolution, symbol rate, spectral resolution, and filter ringing are all this one trade in different units. The limit is in the signal, not the instrument.

**What you can now do:** estimate bandwidth from duration and vice versa, price radar resolution and observation times, and spot impossible specifications.

**Forward link:** Topic 8 discretizes time itself: sampling, aliasing, and the discrete Fourier transform used in every digital instrument.
