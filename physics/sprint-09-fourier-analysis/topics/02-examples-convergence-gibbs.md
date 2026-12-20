# 2. Fourier Series Examples, Convergence and the Gibbs Phenomenon

Add more harmonics to the square wave from Topic 1 and watch the partial sums. With one term you get a sine wave taller than the target. With five terms the top flattens, the sides steepen — and a spike grows just after each jump, overshooting the target by about 9% of the jump height. Add a hundred terms: the spike gets narrower but not shorter. It never goes away. This is the **Gibbs phenomenon**, and it matters anywhere a sharp edge is reconstructed from limited bandwidth: oscilloscopes ringing on a step, image compression halos at edges, audio filters. This topic makes convergence precise enough to predict such behavior instead of being surprised by it.

## More examples: how fast coefficients decay

The decay rate of coefficients encodes the smoothness of f. Three standard cases, all with T = 2π:

- **Square wave** (jump discontinuity): bₙ = 4/(nπ) for odd n. Decay like 1/n.
- **Sawtooth** f(t) = t on (−π, π): bₙ = 2(−1)^{n+1}/n. Also 1/n, because the periodic extension jumps from π to −π.
- **Triangle wave** f(t) = |t| on (−π, π), extended periodically: continuous, but with corners. It is even; a₀/2 = π/2 and aₙ = (2/(πn²))(cos(nπ) − 1), so aₙ = −4/(πn²) for odd n, 0 for even n. Decay like 1/n².

The rule: each derivative you can take without hitting a jump buys one extra power of 1/n. A jump in f gives 1/n. Continuous f with jump in f′ gives 1/n². Smooth f (all derivatives continuous, like e^{cos t}) gives decay faster than any power. Read backwards, this is a diagnostic: measure a spectrum, see the rolloff slope, and you learn how sharp the underlying waveform is. A 1/n spectrum means there is a discontinuity somewhere, whether or not you can see it in the time plot.

## Worked example 1: summing a series by evaluating at a point

The triangle series is |t| = π/2 − (4/π)[cos t + cos(3t)/9 + cos(5t)/25 + …] for −π ≤ t ≤ π. Set t = 0: 0 = π/2 − (4/π)[1 + 1/9 + 1/25 + …], so 1 + 1/9 + 1/25 + … = π²/8 ≈ 1.2337. Check numerically: 1 + 0.111 + 0.04 + 0.0204 ≈ 1.172, closing in on 1.234 from below. Fourier series are a machine for evaluating infinite sums; this trick returns in the evaluation.

## Convergence: three different questions

"Does the series converge to f?" is three questions wearing one coat.

**Pointwise.** If f is piecewise smooth (finitely many jumps and corners per period, derivative existing except at those points), the series at each t converges to the midpoint of the jump: (f(t⁺) + f(t⁻))/2, where f(t⁺) and f(t⁻) are the right- and left-hand limits. At continuity points that is just f(t). At the square wave's jump at t = 0, the series sums to 0, halfway between −1 and +1 — indeed every sine term is 0 there. This is the Dirichlet convergence theorem; we use it, we do not prove it.

**Mean-square (energy).** Define the error energy over a period. Partial sums minimize it among all trigonometric polynomials of that degree, and the error tends to zero as terms are added, even for the square wave. **Parseval's identity** states the bookkeeping exactly:

(1/T)∫|f(t)|² dt = Σₙ |cₙ|² over all integers n = (a₀/2)² + (1/2)Σₙ₌₁^∞ (aₙ² + bₙ²)

The mean square of the signal equals the sum of mean squares of its harmonics. Energy is neither created nor lost by changing basis. For the square wave, mean square is 1, and (1/2)Σ over odd n of 16/(n²π²) = (8/π²)(π²/8) = 1, using Worked example 1. Consistent.

**Uniform.** Convergence is uniform if the worst error over the whole period shrinks to zero. This holds when f is continuous (and piecewise smooth) — the triangle wave qualifies. It fails at any jump, and Gibbs is the visible failure: near a jump, partial sums overshoot by about 8.95% of the jump size, no matter how many terms. For our square wave (jump size 2), the peak tends to about 1.179 instead of 1. The overshoot region narrows like T/N for N harmonics, so the error energy still vanishes, reconciling Gibbs with mean-square convergence. The spike carries less and less energy while keeping its height.

## Worked example 2: how many harmonics for 99% of the energy?

A square-wave inverter feeds a load. What fraction of the power is in the fundamental alone? Power is proportional to mean square. Fundamental mean square: (1/2)(4/π)² = 8/π² ≈ 0.811. So 81% of the power is at 60 Hz; the 3rd harmonic adds (1/2)(4/(3π))² = 8/(9π²) ≈ 0.090, reaching 90%; the 5th adds 0.032, reaching 93%. The remaining 7% is spread over all higher odd harmonics, mostly heating things. Check the total: 0.811 + 0.090 + 0.032 + 0.017 + … → 1. This is why "modified sine wave" inverters are acceptable for resistive loads and bad for motors: a fifth of the power is at frequencies the motor converts to heat and vibration, not torque.

## Worked example 3: Gibbs numbers

Jump from −1 to +1 at t = 0, partial sum with odd harmonics up to N. Numerically, the first peak sits near t ≈ π/N and reaches about 1.179 for large N (we verified 1.179 with 200 harmonics). Overshoot above the plateau: 0.179, which is 8.95% of the jump 2. If instead the waveform jumps from 0 to 5 V (a logic signal), expect ringing peaks near 5 + 0.0895×5 ≈ 5.45 V when the signal is band-limited, and undershoot to about −0.45 V before the edge. On an oscilloscope with insufficient bandwidth, that undershoot is real measured voltage, not an artifact of the math — the scope's own filtering performs the truncation.

Practical mitigations exist: window functions (tapering coefficients instead of cutting them abruptly) trade a wider transition for less ringing. That trade — sharpness against overshoot — is fundamental, not a design flaw.

> **Misconception:** "Gibbs overshoot means Fourier series are wrong near discontinuities, so more terms will eventually fix it." The series is exactly right in the limit; at the jump it converges to the midpoint. What fails is uniform convergence of finite partial sums. More terms move the overshoot closer to the jump and narrow it, but its height stays near 8.95% of the jump forever. If your application cannot tolerate overshoot, the fix is windowing or more bandwidth in the physical system, not more terms in the same truncated sum.

## Exercises

1. For the sawtooth f(t) = t on (−π, π), evaluate the series at t = π/2 to find 1 − 1/3 + 1/5 − … .
2. A periodic signal is continuous but its derivative jumps. Predict the coefficient decay rate and state whether convergence is uniform.
3. Use Parseval on f(t) = 3 + 4cos(2t) (T = π) to compute its mean square and RMS value. Check by direct integration reasoning.
4. What fraction of the square wave's power lies in harmonics above the 7th? Use 8/π² ≈ 0.811 and add terms.
5. A signal jumps from 2 V to 10 V. Estimate the Gibbs peak and the pre-jump undershoot in a band-limited reconstruction.
6. The series for |t| at t = π: compute both sides and extract a known sum if possible.
7. A measured spectrum decays like 1/n³. What does that suggest about f and f′?
8. Show the square-wave series sums to 0 at t = π, and explain via the midpoint rule.

## Solutions

1. π/2 = 2[1 − 1/3 + 1/5 − …] with sin(nπ/2) pattern, so the bracket is π/4 ≈ 0.785.
2. Decay like 1/n². Continuous and piecewise smooth implies uniform convergence; no Gibbs overshoot.
3. Mean square = 9 + (1/2)(16) = 17. RMS = √17 ≈ 4.12. Direct: average of 9 + 24cos(2t) + 16cos²(2t) is 9 + 0 + 8 = 17. Matches.
4. Through 7th: 0.811 + 0.090 + 0.032 + 0.0165 ≈ 0.950. Above 7th: about 5%.
5. Jump 8 V; overshoot 0.0895×8 ≈ 0.72 V. Peak ≈ 10.72 V, undershoot ≈ 2 − 0.72 = 1.28 V.
6. Left: |π| = π. Right: π/2 − (4/π)[−1 − 1/9 − 1/25 − …] = π/2 + (4/π)(π²/8) = π/2 + π/2 = π. Consistent; no new sum.
7. f and f′ continuous, f″ has jumps (each smooth derivative buys a power of 1/n).
8. sin(nπ) = 0 for all n, sum 0. Midpoint of +1 (left) and −1 (right) is 0. Agrees.

## Essay prompts

1. Energy converges but the peak error does not. Explain how both can be true, to someone who thinks one of them must be a mistake.
2. An oscilloscope shows −0.4 V undershoot before a 0-to-5 V logic edge. A technician says the circuit is faulty. Argue the case that the measurement chain, not the circuit, may be responsible, and say what test would settle it.
3. "Smoothness in time is decay in frequency." Give one engineering use of reading this rule backwards, from a measured spectrum to a conclusion about the source.

## Summary

Coefficient decay mirrors smoothness: jumps give 1/n, corners 1/n², smooth signals faster than any power. Pointwise, the series converges to the midpoint at jumps. Parseval equates signal energy with the sum of harmonic energies. Uniform convergence fails at jumps, producing Gibbs overshoot of about 8.95% of the jump, narrowing but never shrinking in height as terms are added.

**What you can now do:** predict truncation error behavior, compute power per harmonic, evaluate infinite sums by choosing a point, and recognize ringing as bandwidth limitation rather than mystery.

**Forward link:** Topic 3 lets the period grow to infinity; the discrete harmonics merge into the continuous Fourier transform.
