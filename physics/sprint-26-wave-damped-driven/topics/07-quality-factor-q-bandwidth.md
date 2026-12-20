# 7. Quality Factor Q and Bandwidth

A quartz watch crystal and a car shock absorber are both oscillators, but one rings for millions of cycles and the other is designed to stop in one. A single number captures that difference and predicts, at once, resonance height, resonance width, decay time, and energy loss per cycle. That number is the **quality factor**, Q. If you learn one parameter from this sprint for later use in electronics, acoustics, optics, and structures, learn Q and its several equivalent definitions — and learn when the equivalences are only approximate.

## Definitions of Q

For the oscillator m x'' + b x' + k x = F(t), the quality factor is

$$Q = ω₀/(2γ) = m ω₀/b = √(k m)/b = 1/(2ζ)$$

Recurring system: Q = 20/(0.80) = 25. Check by ζ: 1/(2 × 0.020) = 25. Consistent.

Four faces of the same number, for light damping:

**Energy face:** Q = 2π × (stored energy)/(energy lost per cycle). At resonance in Topic 5, stored peak energy was 6.25 J and loss per cycle 1.57 J; 2π × 6.25/1.57 ≈ 25. Yes. High Q means energy survives many cycles; fractional loss per cycle is 2π/Q.

**Amplification face:** resonant amplitude ≈ Q × static deflection. Recurring system: 25 × 0.010 m = 0.25 m. Yes.

**Bandwidth face:** Q = f₀/Δf = ω₀/Δω, where Δω is the **half-power bandwidth**: the width between frequencies where power response falls to half its resonant value (amplitude to 1/√2 ≈ 0.707 of peak). For this oscillator Δω = 2γ = b/m exactly (for velocity/power response). Recurring: Δω = 0.80 rad/s, Δf = 0.127 Hz, Q = 3.18/0.127 = 25.

**Ringdown face:** amplitude e-fold time τ = 2Q/ω₀, so cycles per e-fold = Q/π. Recurring: τ = 50/20 = 2.5 s, cycles per e-fold ≈ 7.96. Also δ ≈ π/Q: logarithmic decrement 0.126 versus π/25 = 0.126.

These equivalences are exact or near-exact for light damping and diverge for heavy damping, where Q < 1 and the concept itself loses usefulness. A critically damped system has Q = 0.5; quoting its bandwidth is formally possible and practically meaningless. Q is a language for resonators, ζ for control and settling; they are reciprocals (Q = 1/(2ζ)) but each community reaches for its own.

## Bandwidth and selectivity

Bandwidth is where Q earns its keep in communications. A tuner at f₀ = 100 MHz with Q = 500 has Δf = 200 kHz, about one FM channel: it selects one station and rejects neighbours. Halve Q and two stations blend. An AM radio at 1 MHz with 10 kHz channels needs Q ≈ 100 in its tuned circuits. A quartz crystal at 10 MHz with Q = 100,000 has Δf = 100 Hz, which is why crystal oscillators hold frequency so precisely: the resonance is a needle, and the circuit locks to its tip.

The trade-off is time. A narrow bandwidth means slow response: build-up and ringdown time τ = 2Q/ω₀ = 1/(π Δf). The crystal above takes about 3 ms to build up; a high-Q mechanical resonator in a sensor may take seconds to respond to a change, however precisely it then measures frequency. Selectivity in frequency is slowness in time. This is not a design flaw to engineer around; it is the Fourier uncertainty relation wearing work clothes, the same trade-off as in signal processing: short observation, wide frequency spread; long observation, sharp frequency. Every filter design negotiates it.

## Worked example 1: measuring Q three ways

A resonator is driven and its amplitude recorded: peak 10.0 units at f₀ = 50.0 Hz, falling to 7.07 units at 49.5 and 50.5 Hz. Bandwidth Δf = 1.0 Hz, so Q = 50/1.0 = 50. Predict ringdown: τ = Q/(π f₀) = 50/(157) ≈ 0.318 s; amplitude halves in τ ln 2 ≈ 0.22 s, about 11 cycles. Predict amplification: resonant amplitude 50 times static. Predict δ = π/Q ≈ 0.0628, peak ratio per cycle e^(−0.0628) ≈ 0.939. One measurement, four predictions, each checkable by a different experiment. If they disagree, damping is not simple viscous or the system is nonlinear — disagreement is diagnostic, as with decay plots in Topic 4.

## Worked example 2: Q values across the world

| System | Typical Q | Consequence |
|---|---|---|
| Car suspension corner | ~1 | settles in ~1 cycle |
| Building, steel frame | 25–50 | earthquake amplification risk |
| Guitar string | ~1000 | seconds of audible ring |
| Tuning fork | ~1000–5000 | pure, long tone |
| Quartz crystal | 10⁴–10⁶ | precise clocks |
| Superconducting cavity | up to 10¹⁰ | particle accelerators |
| Optical cavity / laser | 10⁵–10⁹ | narrow spectral line |

Read the table as design intent. Low Q where energy must be absorbed and motion controlled; high Q where frequency must be defined or faint periodic signals accumulated. Nobody wants a high-Q bridge or a low-Q clock. When a specification says "resonator," ask for Q before anything else; it predicts behaviour faster than any other single number.

Energy check for the guitar string: Q ≈ 1000 at f₀ = 196 Hz gives τ = Q/(π f₀) ≈ 1.62 s amplitude e-fold, matching the few-seconds ring of Topic 4. Bandwidth Δf = 196/1000 ≈ 0.20 Hz: the string responds strongly only to driving within a fifth of a hertz of its note, which is why sympathetic resonance between strings needs accurate tuning.

> **Misconception:** "High Q is high quality, so higher is always better." Q's name is a historical accident, not a grade. High Q means narrow bandwidth, slow response, large resonant amplification, and sensitivity to detuning: a high-Q structure driven slightly off its design frequency, or whose frequency drifts with temperature, loses its response or, worse, finds a new drive frequency to amplify. The right Q is set by the job: selectivity versus speed, amplification versus safety.

## Half-power points, precisely

Power response is proportional to v_amp². Half-power frequencies satisfy |k − mω²| = bω, giving ω = ∓γ + √(γ² + ω₀²) in the two cases, separated by exactly Δω = 2γ. For light damping they sit near ω₀ ± γ. Amplitude there is A_res/√2, phase is 45° and 135°. Those phase values give a practical measurement: sweep frequency, find where phase crosses 45° and 135°, subtract. Phase crossings are sharper to detect than amplitude ratios on a noisy bench.

Note the decibel language of electronics: half power is −3 dB, so bandwidth is quoted as the −3 dB bandwidth, and Q = f₀/Δf_(−3dB). When you meet filter specifications later, this topic is the translation key.

## Exercises

1. Recurring system: compute Q from m, ω₀, b; from ζ; from bandwidth; from δ. Confirm agreement.
2. A resonator at f₀ = 10 kHz has Δf = 100 Hz. Find Q, τ (amplitude), cycles per e-fold, and δ.
3. An FM tuner needs Δf = 200 kHz at 100 MHz. Required Q? If component losses limit Q to 250, what bandwidth results and what goes wrong?
4. Q = 200, f₀ = 440 Hz (concert A string). Find Δf, τ, and time for amplitude to fall to 10%.
5. A building mode: f₀ = 0.50 Hz, ζ = 0.01. Find Q, Δf, resonant amplification, and ringdown τ. Comment on earthquake relevance.
6. Show Q = 2π × stored/lost per cycle using E = (1/2)kA² at resonance and loss per cycle = average power × period, with A = Q x_st. (Algebra check; keep symbols.)
7. Two resonators at same f₀, Q = 10 and Q = 1000, are driven by a short pulse. Compare ringdown times and frequency selectivity qualitatively and by ratio.
8. Half-power frequencies measured at 48 and 52 Hz for a system with peak near 50 Hz. Find Q, γ, ζ, and predicted peak ratio per cycle in free decay.

## Solutions

1. Q = mω₀/b = 0.5 × 20/0.40 = 25. ζ = 0.020, 1/(2ζ) = 25. Δω = b/m = 0.80 rad/s, ω₀/Δω = 25. δ = 0.126, π/δ = 25. Four routes, one number.
2. Q = 10,000/100 = 100. τ = Q/(π f₀) = 100/(31,416) ≈ 3.18 ms. Cycles per e-fold = Q/π ≈ 31.8. δ = π/Q ≈ 0.0314.
3. Q = 100 MHz/200 kHz = 500. With Q = 250, Δf = 400 kHz: adjacent channels overlap, selectivity fails. Real receivers use multiple tuned stages and intermediate-frequency filtering to achieve effective selectivity no single resonator provides.
4. Δf = 440/200 = 2.2 Hz. τ = 200/(π × 440) ≈ 0.145 s. To 10%: t = τ ln 10 ≈ 0.333 s. A piano string rings longer because its Q is higher; a muted string is Q deliberately destroyed.
5. Q = 1/(2ζ) = 50. Δf = 0.50/50 = 0.010 Hz. Amplification ≈ 50. τ = Q/(π f₀) = 50/1.57 ≈ 31.8 s. If ground motion contains energy near 0.50 Hz for tens of seconds, response builds toward fifty times static; duration matters because build-up takes ~τ. Short shaking never reaches full resonant amplitude.
6. Stored E = (1/2)kA². At resonance v_amp = ω₀A, average dissipated power = (1/2)b(ω₀A)², period T = 2π/ω₀, loss per cycle = (1/2)b ω₀² A² × 2π/ω₀ = π b ω₀ A². Ratio 2πE/loss = 2π × (1/2)kA²/(π b ω₀ A²) = k/(bω₀) = mω₀/b = Q. Shown.
7. Ringdown τ scales with Q: the Q = 1000 resonator rings 100 times longer. Its bandwidth is 100 times narrower: it selects frequency 100 times more sharply but responds 100 times more slowly to changes. Pulse excitation reveals both: long pure ring versus short broad thud.
8. Δf = 4 Hz, f₀ ≈ 50 Hz, Q = 12.5. γ = π Δf ≈ 12.6 s⁻¹ (since Δω = 2γ = 2πΔf). ζ = 1/(2Q) = 0.040. δ = π/Q ≈ 0.251, peak ratio per cycle e^(−0.251) ≈ 0.778.

## Essay prompts

1. Explain the selectivity–speed trade-off to a shopkeeper using a radio tuner and a swing: why must a sharply tuned system respond slowly? Connect to Fourier uncertainty in words.
2. A bridge and a quartz clock sit at opposite ends of the Q table. Argue from energy per cycle why each wants its Q, and what failure looks like if each got the other's.
3. You measure Q by bandwidth and by ringdown and get answers differing by 30%. List physical causes (nonlinearity, amplitude-dependent damping, nearby modes, measurement error) and how you would test each.

## Summary

Q = ω₀/(2γ) = 1/(2ζ) simultaneously gives resonant amplification, inverse fractional bandwidth (Δω = ω₀/Q), energy loss per cycle (2π/Q fraction), and ringdown time (τ = 2Q/ω₀). High Q: sharp, slow, large amplification. Low Q: broad, fast, controlled. The right value is set by the job, and the four measurement routes must agree if the linear model holds.

What you can now do: compute Q from any of its faces, predict bandwidth, amplification, and ringdown from one measurement, and judge resonator specifications.

Forward link: Topic 8 assembles everything — transients, beats, build-up time — and surveys resonance across everyday systems (wave-damped-driven).
