# Topic 4 — Harmonics and Total Harmonic Distortion

An ideal AC supply is a pure sine wave at 60 Hz. Real loads — rectifiers, variable-speed drives, LED drivers, chargers, and the inverters themselves — draw current in pulses, and a periodic non-sinusoidal waveform is, by Fourier's theorem, a sum of sine waves at integer multiples of the fundamental. Those multiples are harmonics: the 3rd at 180 Hz, the 5th at 300 Hz, the 7th at 420 Hz, and so on. Harmonics are not noise in the statistical sense; they are deterministic, measurable, and they heat equipment, distort voltage for everyone sharing the feeder, and confuse protection. This topic builds the arithmetic; Topic 5 covers consequences and mitigation.

## Fourier description of a distorted waveform

Any periodic current with fundamental frequency f₁ can be written as a sum of harmonic components with RMS magnitudes I₁, I₂, I₃, … and phases. Half-wave symmetry — the negative half-cycle mirroring the positive, true of most rectifier loads — eliminates even harmonics, so practical spectra are dominated by odd orders: 3, 5, 7, 9, 11, 13. A single-phase diode rectifier with a capacitive DC link draws short pulses near the voltage peaks; its 3rd harmonic can reach 60–80 percent of fundamental in cheap equipment, less with power-factor correction. A three-phase six-pulse rectifier produces characteristic harmonics of order h = 6k ± 1: 5, 7, 11, 13, 17, 19, with ideal magnitudes near I₁/h — 20 percent 5th, 14 percent 7th, and so on.

Total harmonic distortion compresses the spectrum into one number:

$$ THD_I = \frac{\sqrt{I_2^2 + I_3^2 + I_4^2 + \cdots}}{I_1}, \qquad I_{rms} = I_1\sqrt{1 + THD_I^2} $$

and identically for voltage. A current with I₁ = 10 A, I₃ = 3 A, I₅ = 2 A, I₇ = 1 A has THD_I = √(9 + 4 + 1)/10 ≈ 37 percent, and RMS current 10 × √1.14 ≈ 10.7 A. Note what THD hides: two spectra with equal THD but different orders behave differently in neutrals, transformers, and resonances. THD is a screening number, not a complete description; the spectrum is the data.

Reference points calibrate intuition. A square wave has THD ≈ 48 percent. The ideal six-pulse spectrum (1/h magnitudes) sums to about 28 percent through the 19th harmonic. A modern PV inverter at rated output typically specifies current THD below 3–5 percent; a well-designed active front end can be below 3 percent across much of its range. Voltage THD on a healthy utility feeder is often 2–4 percent; planning limits in many codes sit near 5 percent voltage THD at the point of connection, with individual harmonic limits below that. Exact limits are set by the applicable Brazilian norms and distributor requirements and must be checked for a real project; the orders of magnitude here are for design reasoning.

## From current distortion to voltage distortion

Harmonic currents distort voltage by flowing through source impedance: V_h ≈ I_h × |Z_source(h)|. Source impedance is largely inductive, so |Z| grows with harmonic order: X_h = h·X₁. A modest 5th-harmonic current through a weak source therefore makes a disproportionate 5th-harmonic voltage. Numbers: a 100 kVA transformer with 4 percent impedance on a 220 V base has X₁ ≈ 0.04 × 220²/100000 ≈ 0.019 Ω per phase equivalent. A 5th-harmonic current of 20 A sees X₅ ≈ 0.097 Ω and produces V₅ ≈ 1.9 V, about 0.9 percent of 220 V, from that component alone. Halve the transformer size (weaker source, same load) and the distortion doubles. This is why the same nonlinear load is harmless in a factory with a stiff supply and unacceptable at the end of a long rural feeder: voltage distortion is a ratio between load harmonic current and source strength, often expressed against short-circuit capacity.

The short-circuit ratio frames the whole topic. If a point of connection has short-circuit capacity S_sc = 500 kVA and nonlinear load draws harmonic currents equivalent to, say, 30 kVA of distortion, voltage THD will be of order a few percent. Designers estimate, then measure; a power-quality meter recording spectra over a week of real operation settles arguments that nameplate arithmetic cannot.

## Power factor with distortion

Topic 1 defined power factor through P, Q, and S for sinusoids. With distortion, apparent power grows by the RMS factor: S = V_rms I_rms, while only the fundamental components exchange average power (assuming voltage nearly sinusoidal). True power factor factorises:

$$ PF_{true} = \frac{\cos\varphi_1}{\sqrt{1 + THD_I^2}} $$

displacement factor times distortion factor. A load with displacement factor 0.95 and THD_I = 40 percent has true PF = 0.95/√1.16 ≈ 0.88. Capacitor banks correct displacement only; they do nothing for distortion and, as Topic 5 shows, can amplify it. Equipment billed or penalised on true power factor, and cables sized on RMS current, both care about the distinction.

Crest factor — peak divided by RMS — is the companion number. A sine wave has crest factor √2 ≈ 1.41. Pulsed rectifier currents reach 2–3, stressing inverter peak-current limits and breaker magnetic trips sized from RMS alone. A 10 A RMS load with crest factor 2.5 peaks at 25 A; an inverter that current-limits at 22 A peak will clip the waveform, worsening distortion in a feedback loop.

## Measurement honesty

Harmonic measurement has traps. Clamp meters without true-RMS response under-read distorted current, sometimes by 20–40 percent on pulsed waveforms. Cheap meters also lack bandwidth: capturing to the 25th harmonic of 60 Hz needs honest response to 1.5 kHz. Sampling instruments must avoid aliasing, and spectra taken at one instant miss the daily pattern — a feeder clean at noon can be distorted at 19:00 when every charger and television is on. Report the spectrum, the loading, and the time window, or the THD number is decoration.

> **Misconception:** Harmonics are a utility problem injected from upstream. Voltage distortion at a site is usually manufactured locally: local nonlinear loads draw harmonic currents through the source impedance, and the resulting harmonic voltage is then shared with neighbours. The cure starts with the load spectrum and source strength at that point, not with blaming the distant grid.

## Worked examples

**Example 1 — THD and RMS.** I₁ = 20 A, I₃ = 6 A, I₅ = 4 A, I₇ = 2 A, I₉ = 1 A. Harmonic RMS = √(36 + 16 + 4 + 1) = √57 ≈ 7.55 A. THD_I = 7.55/20 ≈ 38 percent. I_rms = √(400 + 57) ≈ 21.4 A. A cable or breaker chosen from the 20 A fundamental alone is undersized by 7 percent in current and 14 percent in I² heating.

**Example 2 — Voltage distortion from a weak source.** A load draws I₅ = 15 A and I₇ = 9 A. Source reactance X₁ = 0.03 Ω. V₅ = 15 × 5 × 0.03 = 2.25 V; V₇ = 9 × 7 × 0.03 = 1.89 V. Combined harmonic voltage = √(2.25² + 1.89²) ≈ 2.94 V, so THD_V ≈ 2.94/220 ≈ 1.3 percent. On a source three times weaker (X₁ = 0.09 Ω) the same load gives about 4.0 percent — near planning limits.

**Example 3 — True power factor.** A drive load: P = 7.6 kW at 220 V, displacement factor 0.95, THD_I = 45 percent. Fundamental current I₁ = P/(V cos φ₁) = 7600/(220 × 0.95) ≈ 36.4 A. RMS current = 36.4 × √(1 + 0.45²) ≈ 39.9 A. True PF = 0.95/√1.2025 ≈ 0.87. Apparent power is 220 × 39.9 ≈ 8.78 kVA for 7.6 kW of work.

## Exercises

1. A current has I₁ = 12 A, I₃ = 4.8 A, I₅ = 2.4 A, I₇ = 1.2 A. Find THD_I and I_rms.
2. A voltage waveform has V₁ = 220 V, V₃ = 4.4 V, V₅ = 6.6 V, V₇ = 3.3 V. Find THD_V. Which single harmonic dominates?
3. An ideal six-pulse rectifier draws I₁ = 60 A with I_h = I₁/h for h = 5, 7, 11, 13. Find those components and the partial THD from these four alone.
4. A load draws I₅ = 10 A through source X₁ = 0.05 Ω at 220 V. Find V₅ and its percentage. Repeat for a source with X₁ = 0.015 Ω and comment.
5. A load has displacement factor 0.92 and THD_I = 60 percent. Find true power factor and the RMS current for P = 4.6 kW at 220 V.
6. A pulsed load draws 8 A RMS with crest factor 2.8. Find peak current. An inverter limits at 20 A peak; what RMS of this waveform can it supply without clipping, and what sine-wave RMS would the same peak limit allow?

## Solutions

1. Harmonic RMS = √(23.04 + 5.76 + 1.44) = √30.24 ≈ 5.50 A. THD_I = 5.50/12 ≈ 46 percent. I_rms = √(144 + 30.24) ≈ 13.2 A.
2. Harmonic RMS = √(19.36 + 43.56 + 10.89) = √73.81 ≈ 8.59 V. THD_V = 8.59/220 ≈ 3.9 percent. The 5th harmonic (6.6 V, 3 percent alone) dominates.
3. I₅ = 12 A, I₇ ≈ 8.57 A, I₁₁ ≈ 5.45 A, I₁₃ ≈ 4.62 A. Harmonic RMS = √(144 + 73.5 + 29.7 + 21.3) ≈ √268.5 ≈ 16.4 A; partial THD ≈ 27 percent, before higher orders.
4. V₅ = 10 × 5 × 0.05 = 2.5 V, about 1.1 percent. With X₁ = 0.015 Ω, V₅ = 0.75 V, about 0.34 percent. Same load, threefold difference in voltage distortion: source strength is half the story.
5. True PF = 0.92/√(1 + 0.36) = 0.92/1.166 ≈ 0.79. I_rms = P/(V × PF_true) = 4600/(220 × 0.79) ≈ 26.5 A.
6. Peak = 8 × 2.8 = 22.4 A. With a 20 A peak limit, maximum RMS of this waveform = 20/2.8 ≈ 7.14 A. A sine wave with 20 A peak has RMS 20/√2 ≈ 14.1 A — nearly double. Peak limits punish pulsed loads.

## Essay prompts

1. Two sites have identical nonlinear loads and identical current THD, but one fails voltage-distortion limits and the other passes easily. Explain the mechanism quantitatively, and list what you would measure, where, and for how long, to prove the diagnosis.
2. THD compresses a spectrum into one number. Give two spectra with the same THD but different engineering consequences, and argue what a competent power-quality report should contain beyond THD.
