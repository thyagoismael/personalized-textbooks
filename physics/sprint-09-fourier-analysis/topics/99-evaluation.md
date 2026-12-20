# Evaluation — PHYS-009 Fourier Analysis

Sprint UUID: aea9fc55-04ec-4103-9314-4542a05720e3

This evaluation is the only part of the sprint fed back into the system. Your answers here are used to find gaps and adapt future material; they are not a verdict. Partial mastery is normal data. Work without looking back at the topics if you can; if you do look something up, say so next to that question — that is also useful data. Show calculation steps, not just final numbers. State the Fourier transform convention you are using at the top of your answers (the sprint convention was F(ω) = ∫f(t)e^{−iωt}dt, inverse with 1/(2π)); if you use another, say so and stay consistent. When you submit, give the sprint UUID above so the answers are matched to this sprint.

## Calculation questions

1. A periodic signal has T = 0.04 s. Find f₀, ω₀, and the frequency in Hz of the 3rd harmonic. A waveform with this period satisfies half-wave symmetry f(t + T/2) = −f(t); which harmonics are absent?

2. Compute the Fourier series of f(t) = t² for −π < t < π, extended periodically. Use symmetry first. Then evaluate at t = 0 to find 1 − 1/4 + 1/9 − 1/16 + … .

3. For the square wave f(t) = +2 for 0 < t < π, −2 for π < t < 2π: write the first three nonzero terms of its series, state the value the series converges to at t = 0, and estimate the Gibbs peak value near the jump.

4. Use Parseval to find the mean square and RMS value of f(t) = 2 − 3cos(5t) + 4sin(5t) (period 2π/5). What fraction of the mean square is in the DC term?

5. Compute the Fourier transform of f(t) = e^{−3t} for t ≥ 0, 0 for t < 0. Give |F(ω)|, the phase, F(0) checked against the area, and the corner frequency in Hz.

6. A rectangular pulse has height 4 and runs from t = 0 to t = 0.01 s. Find its transform using Topic 3's centered rectangle plus the shift property. Give F(0) and the first spectral zero in Hz.

7. f(t) ↔ F(ω). Write the transforms of f(t − 2), f(3t), and cos(20t)f(t). Then: a signal is delayed by 2 ms; what phase shift does a 125 Hz component acquire?

8. A system obeys ÿ + 4ẏ + 3y = x(t). Find H(ω) = Y(ω)/X(ω). Evaluate H(0) and estimate |H| at ω = 30 rad/s. Is this system resonant? Justify from the form of the denominator or the damping.

9. Convolve f(t) = 1 for |t| < 0.5 with itself. Give the resulting function (shape, peak, support), its area, and its Fourier transform. Check the transform at ω = 0.

10. An RC low-pass has R = 4.7 kΩ, C = 0.22 µF. Find fc. A 60 Hz hum and a 2 kHz signal enter with equal amplitude; estimate the ratio of output amplitudes (signal/hum) relative to the input ratio.

11. A Gaussian pulse has σ = 0.5 ms. Find Δt, Δω, Δf, and verify ΔtΔf. A second pulse (any shape) has Δt = 0.5 ms; what is the smallest Δf it can have, and which shape achieves it?

12. A sensor signal has content to 2 kHz; interference exists at 7 kHz. You sample at fₛ = 10 kHz with no anti-alias filter. Where does the 7 kHz interference appear? What sampling rate and anti-alias specification would you choose instead, and why? With fₛ = 10 kHz, how many samples give DFT bin spacing of 5 Hz?

## Essay questions

1. A colleague claims the Gibbs overshoot proves Fourier series "fail" at discontinuities and that adding enough terms fixes it. Correct the claim precisely: what converges, in what senses, and what never goes away. Say what an engineer who cannot tolerate overshoot should do instead.

2. Two signals have identical magnitude spectra but look completely different in time. Explain how, give an example, and discuss what this implies for a system that preserves magnitude but distorts phase.

3. "Convolution in time is multiplication in frequency" is called the central fact of linear systems. Explain why it matters so much in practice — what it lets you compute, design, or diagnose that would be painful otherwise. Include the role of the impulse response and H(ω).

4. A specification asks for a 1 µs pulse with frequency certified to 10 Hz, sampled at 1 MSa/s to capture content up to 800 kHz. Identify every problem with this specification, quantify each, and rewrite it into something physically realizable.

## Self-report

Answer briefly and honestly; this calibrates future material.

- Which topics felt solid, which felt shaky? Name topic numbers.
- Where did you look something up, guess, or run out of time?
- Which single idea in this sprint seems most useful for building or measuring real things, and why?
- What prerequisite (integrals, series, complex exponentials) slowed you down most, if any?
