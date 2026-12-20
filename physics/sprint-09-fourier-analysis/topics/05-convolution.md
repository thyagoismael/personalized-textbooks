# 5. Convolution

Push a shopping cart and let go: it rolls, slowing gradually. Push again while it still moves: the motions add. Every linear system with memory behaves this way — its present output is a weighted sum of past inputs, weights given by how it responds to a single kick. That weighted sum is **convolution**, and the Fourier transform's deepest property is that convolution in time is plain multiplication in frequency. This one fact is why frequency-domain methods dominate engineering.

## Definition

The convolution of f and g is

(f * g)(t) = ∫_{−∞}^{∞} f(s) g(t − s) ds

Read it as: flip g, slide it by t, multiply by f, integrate the overlap. The result at each t measures overlap between f and a reversed, shifted g. Convolution is commutative, f * g = g * f (substitute u = t − s), associative, and distributive over addition. The delta is its identity: f * δ = f, since δ picks out s = t. A shifted delta shifts: f * δ(t − t₀) = f(t − t₀), consistent with Topic 4.

For causal signals (zero for t < 0, as physical responses are), the integral runs from 0 to t: output now depends only on inputs up to now.

## Worked example 1: rectangle convolved with rectangle

f = g = 1 on |t| < 1 (width 2), else 0. At shift t, the overlap of two width-2 intervals whose centers are t apart has length 2 − |t| when |t| < 2, else 0. So (f * g)(t) = 2 − |t| for |t| < 2: a triangle, peak 2 at t = 0, base width 4. Checks: area of result = (1/2)(4)(2) = 4, and area of f times area of g = 2×2 = 4. In general ∫(f*g)(t) dt = (∫f(t) dt)(∫g(t) dt) — set ω = 0 in the theorem below. Note the smoothing: two discontinuous rectangles convolve to a continuous triangle. Convolve again and corners round further. Convolution with anything reasonably spread out smooths; this is the mathematics of blurring, moving averages, and long-exposure photography.

## The convolution theorem

Under our convention F(ω) = ∫f(t)e^{−iωt}dt:

f * g ↔ F(ω)G(ω) (convolution in time = multiplication in frequency)
f·g ↔ (1/(2π))(F * G)(ω) (multiplication in time = convolution in frequency, with 1/(2π))

Proof sketch for the first: insert the definition, swap integrals, substitute u = t − s; the double integral factors into F(ω)G(ω). The 1/(2π) in the dual comes from the inverse transform's prefactor. This asymmetry is a convention artifact, exactly the kind of factor that must be tracked, not memorized blindly.

Check with Worked example 1: rect (a = 1) has transform 2sin(ω)/ω. Product: 4sin²(ω)/ω². So the triangle 2 − |t| on |t| < 2 transforms to 4sin²(ω)/ω², which is nonnegative and decays like 1/ω² — matching Topic 2's rule, since the triangle is continuous with corners. At ω = 0: limit 4, the area. Consistent on all checks.

## Worked example 2: RC circuit response by convolution

An RC low-pass filter (output = capacitor voltage) has **impulse response** h(t) = (1/(RC))e^{−t/(RC)} for t ≥ 0: kick it with a voltage impulse and the capacitor charges instantly then discharges. For input x(t), output y = x * h. Take a step input x(t) = 1 for t ≥ 0 (switch on 1 V at t = 0). Then for t ≥ 0,

y(t) = ∫₀^t h(s) ds = ∫₀^t (1/(RC))e^{−s/(RC)}ds = 1 − e^{−t/(RC)}

The familiar charging curve, obtained without solving an ODE. Check limits: y(0) = 0, y(∞) = 1, time constant RC. In frequency: H(ω) = 1/(1 + iωRC) (Topic 3's exponential pair, scaled), and Y = X·H. Two descriptions, one system: h(t) in time, H(ω) in frequency. Topic 6 builds on H.

## Worked example 3: moving average as a filter

Averaging the last T seconds: y(t) = (1/T)∫_{t−T}^{t} x(s)ds is convolution with a rectangle of height 1/T on [0, T]. Its transform: H(ω) = e^{−iωT/2}·sin(ωT/2)/(ωT/2). Magnitude has zeros at ωT/2 = π, 2π, …: frequencies completing whole cycles inside the averaging window average to exactly zero. With T = 1/60 s ≈ 16.7 ms, 60 Hz mains hum and all its harmonics are nulled. That is why precision instruments integrate over whole mains cycles. Check H(0) = 1: a constant passes unchanged, as an average must.

## Correlation, briefly

**Cross-correlation** (f corr g)(τ) = ∫f(t)g(t + τ)dt slides without flipping; it measures similarity at lag τ and peaks when signals align. GPS receivers, radar, and echo ranging correlate the received signal against a stored copy to find delay. In frequency, correlation becomes F*(ω)G(ω) (conjugate on one factor). Convolution answers "what does the system produce"; correlation answers "where does this pattern occur".

> **Misconception:** "Convolution is just a fancy integral with no physical meaning; the flip is arbitrary." The flip is forced by causality bookkeeping: input at time s contributes to output at time t through the response evaluated at elapsed time t − s. Writing the sum over s produces g(t − s) with its argument decreasing in s — the flip. Remove it and you get correlation, a different question. If a derivation produces convolution where you expected correlation (or the reverse), a sign error in a delay is the usual cause.

## Numerical convolution and its cost

On a computer, convolution of sequences of length N and M done directly costs about N×M multiply-adds. For audio reverb with a 2-second impulse response at 48 kHz (96,000 taps) applied to a minute of audio (2.88 million samples), direct convolution is roughly 2.8×10¹¹ operations — too slow in naive form, feasible only with the FFT route: transform both, multiply pointwise, transform back, at cost near N log N. This is why the convolution theorem is not merely elegant; it is the reason real-time convolution reverb, long FIR filters in software radio, and large-kernel image processing exist at all. The overlap-add and overlap-save methods chunk long signals into FFT-sized blocks to make the theorem practical for streaming data. Whenever a system performs a long weighted sum over past inputs, the frequency-domain multiplication is waiting as the fast implementation, and recognizing a convolution in disguise — in a spreadsheet smoothing formula, in a control loop, in a physics simulation — is the first step to computing it efficiently.

## Exercises

1. Compute (f * g)(0) where f = g = e^{−|t|}. (Integral of e^{−2|s|}.) Then state the area check for the full convolution.
2. f is a rectangle height 2, width 1 (area 2); g is height 3, width 1 (area 3), both centered at 0. Sketch in words the convolution: shape, peak, base width, area.
3. Using the theorem, find the transform of the triangle from Worked example 1 scaled to peak 1, base |t| < 1. (Scale time and height; or note it is (1/2)rect_{a=1/2} * rect_{a=1/2} times a factor — verify your factor at ω = 0 against area 1.)
4. A system has h(t) = e^{−2t} for t ≥ 0. Find H(ω) and the step response y(t) for t ≥ 0 by convolution or by H and known pairs.
5. Moving average with T = 0.02 s: which frequencies in Hz are exactly nulled? What is |H| at 25 Hz, roughly?
6. Show f * δ(t − t₀) = f(t − t₀) from the definition, stating the sifting property you use.
7. Input x(t) = cos(ω₁t) into a system with transfer function H. Using convolution theorem reasoning, write y(t). (Hint: cosine is two deltas in frequency; multiplication samples H at ±ω₁.)
8. Two cascaded moving averages, each T = 10 ms. What is the combined impulse response shape, and the combined H(ω)? Where are the zeros?

## Solutions

1. ∫e^{−2|s|}ds = 1. Area of convolution = (area f)(area g) = 2×2 = 4.
2. Triangle, base width 2, peak = overlap at t = 0: ∫f(s)g(−s)ds = 2×3×1 = 6. Area = 2×3 = 6; also (1/2)(2)(6) = 6. Consistent.
3. Triangle peak 1, |t| < 1 has area 1. It equals 2·(r * r) where r is height-1 rectangle |t| < 1/2? Check: r*r peak = 1 (overlap length 1), base |t| < 1, so r*r is exactly the triangle. R(ω) = 2sin(ω/2)/ω. Transform = 4sin²(ω/2)/ω². At ω = 0: limit 4(ω/2)²/ω² = 1 = area. Correct.
4. H(ω) = 1/(2 + iω). Step response: y(t) = ∫₀^t e^{−2s}ds = (1 − e^{−2t})/2, settling at 1/2 = H(0). Correct.
5. Zeros at multiples of 1/T = 50 Hz: 50, 100, 150, … |H| at 25 Hz: sin(π/2)/(π/2) = 2/π ≈ 0.64.
6. ∫f(s)δ(t − t₀ − s)ds; delta sifts s = t − t₀, giving f(t − t₀).
7. y(t) = |H(ω₁)|cos(ω₁t + phase of H(ω₁)). Steady sinusoid in, same frequency out, scaled and phase-shifted. No new frequencies from a linear system.
8. Convolution of two rectangles: triangle of base 20 ms. H(ω) = [e^{−iωT/2}sin(ωT/2)/(ωT/2)]² with T = 0.01; zeros at multiples of 100 Hz (double zeros, deeper nulls, faster rolloff).

## Essay prompts

1. "Every linear time-invariant system is a convolution." Explain what each word (linear, time-invariant) buys, and give a system where the statement fails because one word fails.
2. Convolution smooths. Connect this to photography (motion blur), to audio (reverb), and to the coefficient-decay rule of Topic 2, in one coherent account.
3. A colleague confuses convolution with correlation in a radar delay estimator and gets delays with the wrong sign. Explain the difference and how you would test which operation the code is actually performing.

## Summary

Convolution (f*g)(t) = ∫f(s)g(t−s)ds is the output of a linear time-invariant system with impulse response g, and it transforms to a product: F(ω)G(ω). Rectangles convolve to triangles; areas multiply; smoothing is automatic. Correlation is the unflipped cousin, used to find delays.

**What you can now do:** compute simple convolutions by overlap, use the theorem to get transforms of smoothed signals, and derive step responses from impulse responses.

**Forward link:** Topic 6 turns H(ω) into the central design object: filtering, resonance, and frequency-domain thinking.
