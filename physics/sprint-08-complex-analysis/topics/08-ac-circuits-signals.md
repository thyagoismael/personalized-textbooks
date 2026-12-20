# 8. AC Circuits and Signals with Complex Numbers

A resistor, an inductor, and a capacitor in series across 120 V AC: how much current flows, and how much real power heats the resistor? With phasors this is one complex division. Without them it is a differential equation. This topic is the payoff of the sprint: impedance, series and parallel combinations, power, resonance, and filters, all as complex arithmetic. Engineers write j for the imaginary unit here (i is current); we keep i and note the equivalence. Phasors are RMS, cosine reference, unless stated otherwise — the convention from Topic 3, chosen so average power is Re(V I*).

## Impedance: Ohm's law for phasors

For each element, relate voltage phasor V to current phasor I (same frequency ω throughout).

Resistor: v = Ri at every instant, so V = R I. Impedance Z_R = R, real. Voltage and current in phase.

Inductor: v = L di/dt. Differentiation multiplies phasor by iω (Topic 3), so V = iωL I. Impedance Z_L = iωL. The factor i means voltage leads current by 90°. Inductive reactance X_L = ωL grows with frequency: an inductor resists rapid change, blocks high frequencies, passes DC (ω = 0 gives Z = 0, a short, ignoring winding resistance).

Capacitor: i = C dv/dt, so I = iωC V, hence V = I/(iωC) = −i I/(ωC). Impedance Z_C = 1/(iωC) = −i/(ωC). Voltage lags current by 90° (current leads). Capacitive reactance X_C = 1/(ωC) falls with frequency: a capacitor blocks DC (ω → 0, |Z| → ∞, open circuit) and passes high frequencies.

**Impedance** Z = V/I is a complex number in ohms: Z = R + iX, with R the resistance (real part, dissipates power) and X the **reactance** (imaginary part, stores and returns energy). Ohm's law V = IZ, Kirchhoff's laws, series and parallel rules all carry over from DC with complex numbers: series impedances add, parallel impedances combine by reciprocals. That carry-over is the entire method. AC circuit analysis is DC analysis with complex arithmetic, at one frequency at a time.

## Worked example: series RLC

R = 30 Ω, L = 0.1 H, C = 100 µF (100×10⁻⁶ F), source 120 V RMS at 60 Hz, ω = 377 rad/s. Reactances: X_L = ωL = 37.7 Ω. X_C = 1/(ωC) = 1/(377 × 10⁻⁴) ≈ 26.5 Ω. Impedance Z = 30 + i(37.7 − 26.5) = 30 + 11.2i Ω. Modulus |Z| = √(900 + 125) ≈ 32.0 Ω. Angle arctan(11.2/30) ≈ 20.4°. Current I = V/Z: modulus 120/32.0 ≈ 3.75 A RMS, phase −20.4° relative to voltage (current lags, net inductive). So i(t) = 3.75√2 cos(377t − 20.4°) A peak form. Element voltages (RMS moduli): resistor 3.75 × 30 = 112.5 V; inductor 3.75 × 37.7 ≈ 141 V; capacitor 3.75 × 26.5 ≈ 99 V. Inductor voltage exceeds source voltage — possible because inductor and capacitor voltages are 180° out of phase and partially cancel: 141 − 99 = 42 V net reactive, and √(112.5² + 42²) ≈ 120 V. Check passes. Near resonance this voltage magnification grows with Q and destroys components rated only for source voltage; it is a real failure mode, not a paradox.

Power: average power is dissipated only in R: P = I²_rms R = 3.75² × 30 ≈ 422 W. Via phasors: complex power S = V I* (RMS phasors). I phasor = 3.75e^(−i20.4°), so S = 120 × 3.75e^(i20.4°) = 450(cos20.4° + i sin20.4°) ≈ 422 + 157i. Real part P ≈ 422 W (average power), imaginary part Q ≈ 157 var (reactive power, energy sloshing to L and C and back). Apparent power |S| = 450 VA. **Power factor** = P/|S| = cos(20.4°) ≈ 0.937. Utilities penalize low power factor because current — hence line losses and required capacity — grows for the same real power. Correction capacitors are sized to cancel net reactance, bringing power factor near 1. That is a direct industrial application of making Z real.

> **Misconception:** "Impedance is just resistance at AC, and |Z| is what matters." Wrong on both counts. The angle of Z decides phase, power factor, and how element voltages combine; two circuits with equal |Z| can draw equal current magnitude with completely different real power. And reactive elements dissipate no average power despite carrying current and dropping voltage — confusing VA with W overstates energy use and understates equipment stress, simultaneously.

## Resonance

Series RLC resonates when X_L = X_C: ω₀L = 1/(ω₀C), so ω₀ = 1/√(LC), f₀ = 1/(2π√(LC)). At resonance Z = R (minimum, purely real), current maximum and in phase with source, inductor and capacitor voltages equal and opposite, each Q times source voltage, where Q = ω₀L/R = (1/R)√(L/C). Example: L = 0.1 H, C = 100 µF gives f₀ = 1/(2π√(10⁻⁵)) ≈ 50.3 Hz — near mains frequency, which is why power systems watch for accidental resonance with capacitor banks. With R = 10 Ω, Q = √(0.1/10⁻⁴)/10 = √1000/10 ≈ 3.16. Inductor voltage at resonance ≈ 3.16 × source. Parallel resonance is the dual: impedance maximum, current minimum, used in tuned circuits and traps. Radio tuning, induction heating, wireless power transfer, and MRI coils all exploit resonance deliberately; power grids and audio systems avoid it where it amplifies harmonics.

## Parallel combinations and admittance

Parallel: 1/Z_total = 1/Z₁ + 1/Z₂ + …. The reciprocal Y = 1/Z is **admittance**, in siemens, Y = G + iB (conductance and susceptance). Example: 50 Ω resistor in parallel with inductive reactance 50i Ω. Y = 1/50 + 1/(50i) = 0.02 − 0.02i S. Z = 1/Y = 1/(0.02 − 0.02i) = (0.02 + 0.02i)/(0.0008) = 25 + 25i Ω. Modulus ≈ 35.4 Ω, angle 45°. Check: current through resistor V/50 in phase; through inductor V/50 lagging 90°; total current modulus √2 V/50 at −45°; hence |Z| = 50/√2 ≈ 35.4 at +45°. Consistent.

## Filters and transfer functions

A **transfer function** H(iω) = output phasor / input phasor, a complex function of frequency. Its modulus is gain, its argument is phase shift. Simplest low-pass filter: series R, shunt C, output across C. H = Z_C/(R + Z_C) = 1/(1 + iωRC). Cutoff (corner) frequency f_c = 1/(2πRC), where ωRC = 1. Example: R = 1 kΩ, C = 1 µF: f_c = 1/(2π × 10⁻³) ≈ 159 Hz. At f_c, H = 1/(1 + i) = (1 − i)/2, modulus 1/√2 ≈ 0.707 (−3 dB), phase −45°. Well below f_c, H ≈ 1 (passes). Well above, |H| ≈ 1/(ωRC), falling 20 dB per decade, phase → −90°. Swap R and C for high-pass. Cascading stages multiplies transfer functions — adds decibels and phases. Every audio equalizer, anti-alias filter before an ADC, and power-supply smoothing network is this idea with more components.

In Laplace language (s = σ + iω), H(s) is a rational function; its poles (Topic 6) determine stability and transient response, zeros shape frequency response. Frequency response is H evaluated on the imaginary axis s = iω. Bode plots graph 20log₁₀|H| and arg H versus log frequency. You now have the vocabulary: pole, zero, residue, phase margin. Control engineering is largely the art of placing poles where the system behaves.

## Signals: one phasor per frequency

A general periodic signal is a sum of sinusoids (Fourier series, next sprint): one phasor per harmonic. A linear circuit processes each harmonic independently through H(iω) at that harmonic's frequency, and outputs sum. Nonlinear elements break this — they create new frequencies (harmonics, intermodulation) — which is why amplifier distortion is specified as harmonic content. The phasor method's limit is exactly linearity plus fixed frequency; inside that limit it is exact, not an approximation.

Worked signal example. Input v(t) = 10 cos(1000t) + 2 cos(3000t) V (peak) into the RC low-pass above (R = 1 kΩ, C = 1 µF, ω_c = 1000 rad/s). At ω = 1000: H = 1/(1+i), modulus 0.707, phase −45°, output component 7.07 cos(1000t − 45°). At ω = 3000: H = 1/(1 + 3i), modulus 1/√10 ≈ 0.316, phase −71.6°, output 0.632 cos(3000t − 71.6°). The third harmonic is attenuated more and delayed more: waveform shape changes, which is filtering. Check moduli: |1 + 3i| = √10 ≈ 3.162, 2/3.162 = 0.632. Correct.

## Exercises

1. At 60 Hz, find Z_L for L = 0.05 H and Z_C for C = 50 µF. Which has larger reactance magnitude?
2. Series circuit: R = 40 Ω, X_L = 60 Ω, X_C = 30 Ω, source 100 V RMS. Find Z, I (modulus and phase), P, Q, power factor.
3. Parallel: R = 100 Ω with C such that X_C = 100 Ω at the operating frequency. Find Z_total. Is net current leading or lagging?
4. Series RLC: L = 10 mH, C = 1 µF, R = 20 Ω. Find f₀ and Q. Inductor voltage at resonance with 10 V RMS source?
5. RC low-pass: R = 10 kΩ, C = 0.1 µF. Find f_c. Gain modulus and phase at f = 10 f_c.
6. A load draws 5 kW at power factor 0.8 lagging from 220 V RMS. Find current, apparent power, reactive power. What capacitor reactance (parallel) corrects power factor to 1? (Capacitor must supply Q; X_C = V²/Q.)
7. Transfer function H(iω) = iω/(1000 + iω) (high-pass). Evaluate modulus and phase at ω = 1000 and ω = 100.
8. Input 5 cos(500t) + 5 cos(5000t) into RC low-pass with ω_c = 500 rad/s. Give output components (amplitude, phase). Which dominates?

## Solutions

1. ω = 377. X_L = 377 × 0.05 ≈ 18.85 Ω, Z_L = 18.85i Ω. X_C = 1/(377 × 50×10⁻⁶) ≈ 53.1 Ω, Z_C = −53.1i Ω. Capacitor reactance larger.
2. Z = 40 + i(60 − 30) = 40 + 30i Ω, |Z| = 50 Ω, angle 36.87°. I = 100/50 = 2 A RMS, lagging 36.87°. P = I²R = 4 × 40 = 160 W. Q = I²X = 4 × 30 = 120 var. |S| = 200 VA. Power factor 160/200 = 0.8 lagging.
3. Y = 1/100 + 1/(−100i) = 0.01 + 0.01i S. Z = 1/Y = 50 − 50i Ω, |Z| ≈ 70.7 Ω, angle −45°. Net current leads voltage by 45° (capacitive).
4. f₀ = 1/(2π√(0.01 × 10⁻⁶)) = 1/(2π × 10⁻⁴) ≈ 1592 Hz. Q = (1/R)√(L/C) = (1/20)√(0.01/10⁻⁶) = (1/20)(100) = 5. Inductor voltage at resonance ≈ Q × 10 = 50 V RMS. Component rating must exceed this.
5. f_c = 1/(2π × 10⁴ × 10⁻⁷) = 1/(2π × 10⁻³) ≈ 159 Hz. At 10f_c: H = 1/(1 + 10i), modulus 1/√101 ≈ 0.0995 (≈ −20 dB), phase −arctan(10) ≈ −84.3°.
6. |S| = P/0.8 = 6250 VA. I = 6250/220 ≈ 28.4 A. Q = √(6250² − 5000²) = 3750 var. Capacitor must supply 3750 var: X_C = V²/Q = 48400/3750 ≈ 12.9 Ω. At 60 Hz, C = 1/(ωX_C) = 1/(377 × 12.9) ≈ 205 µF. After correction current falls to P/V = 22.7 A.
7. ω = 1000: H = 1000i/(1000 + 1000i) = i/(1 + i) = (1 + i)/2, modulus 0.707, phase +45°. ω = 100: H = 100i/(1000 + 100i), modulus 100/√(1000² + 100²) ≈ 0.0995, phase 90° − arctan(0.1) ≈ 84.3°. High-pass: blocks low frequencies, phase lead.
8. ω = 500 = ω_c: H modulus 0.707, phase −45°, component 3.54 cos(500t − 45°). ω = 5000 = 10ω_c: modulus ≈ 0.0995, phase ≈ −84.3°, component 0.498 cos(5000t − 84.3°). Low-frequency component dominates output by about 7 to 1, though inputs were equal. That is low-pass filtering.

## Essay prompts

1. "AC analysis is DC analysis with complex numbers." State precisely what carries over, what conditions are required (linearity, single frequency, steady state), and what breaks outside them.
2. Power factor correction saves money without changing the load's real work. Explain, with the current and line-loss numbers, who benefits and why utilities mandate it.
3. Resonance magnifies voltage by Q. Describe one design that exploits this and one failure it causes, including how you would detect the risk from component values before energizing.

## Summary

Impedances: R, iωL, 1/(iωC). Series adds, parallel reciprocals; V = IZ with RMS phasors. Complex power S = V I* = P + iQ; power factor cos of phase angle. Series resonance f₀ = 1/(2π√(LC)), Q = (1/R)√(L/C), voltage magnification Q. Transfer function H(iω) gives gain and phase per frequency; poles govern stability.

**What you can now do:** analyze series/parallel RLC circuits at a given frequency; compute current, element voltages, P, Q, power factor; find resonance and Q; evaluate simple filters; process multi-harmonic signals frequency by frequency.

**Forward link:** Fourier analysis (next sprint, math-fourier-analysis) supplies the phasor-per-frequency decomposition for arbitrary signals; differential equations and Laplace transforms complete the pole/residue picture for transients.
