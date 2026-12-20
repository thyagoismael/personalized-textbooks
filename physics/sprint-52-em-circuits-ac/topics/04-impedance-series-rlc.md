# 4. Impedance of series RLC circuits

A resistor, a coil, and a capacitor in series across 220 V. The resistor alone would draw one current, the coil alone another, the capacitor alone a third. Together they draw something none of the three predicts alone — and the voltage across the coil can exceed the supply voltage, legitimately, with every meter honest. Impedance is the tool that resolves this. It is Ohm's law extended to AC, with phasors doing the bookkeeping from Topic 2 and reactances from Topic 3.

## 4.1 Impedance defined

**Impedance** Z is the complex ratio of voltage phasor to current phasor: Z = V/I, in ohms. For each ideal component:

- Resistor: Z_R = R (phase 0°; voltage and current in phase).
- Inductor: Z_L = jX_L (voltage leads current 90°; multiplication by j is +90° rotation).
- Capacitor: Z_C = -jX_C (voltage lags current 90°, i.e. current leads).

Series impedances add as complex numbers, exactly as series resistances add, because the same current flows through all and voltages add as phasors. For a series RLC circuit:

$$ Z = R + j(X_L - X_C) $$

The magnitude and phase are:

$$ |Z| = √(R² + (X_L - X_C)²), , φ = arctan((X_L - X_C)/(R)) $$

φ is the angle by which voltage leads current. Positive φ (net inductive, X_L > X_C): current lags. Negative φ (net capacitive): current leads. Current magnitude is I_rms = V_rms/|Z|.

Note what the formula says physically. Resistive and reactive voltage drops are 90° apart, so they combine by Pythagoras, not by addition. And inductive and capacitive reactances subtract, because their voltages are 180° apart: when the coil voltage peaks positive, the capacitor voltage peaks negative. They fight; the difference is what the source must supply.

## 4.2 Worked example, with the surprising voltages

Series circuit: R = 30 Ω, X_L = 80 Ω, X_C = 40 Ω, source 220 V RMS.

Net reactance: X_L - X_C = 40 Ω. Impedance: Z = 30 + j40 Ω, |Z| = 50 Ω, φ = arctan(40/30) ≈ 53.1°. Current: I = 220/50 = 4.40 A RMS, lagging source voltage by 53.1°.

Component voltages (magnitudes): V_R = IR = 4.40 × 30 = 132 V. V_L = IX_L = 4.40 × 80 = 352 V. V_C = IX_C = 4.40 × 40 = 176 V.

V_L = 352 V exceeds the 220 V source. This is not an error. Phasor check: take current as reference (angle 0°). V_R = 132 ∠ 0°, V_L = 352 ∠ 90°, V_C = 176 ∠ -90°. Sum: real part 132; imaginary part 352 - 176 = 176. Total = 132 + j176, magnitude √(132² + 176²) = √(17424 + 30976) = √(48400) = 220 V. Angle arctan(176/132) = 53.1°. The source voltage is recovered exactly. Kirchhoff holds for phasors; magnitudes were never required to add.

Practical consequence: components must be rated for their own voltage, not the supply voltage. A capacitor in a series-resonant or motor-start circuit can see far more than mains voltage. Rating by supply voltage alone is how parts die.

Checks. Units: ohms throughout, volts = amps × ohms. Limiting case: if X_L = X_C, Z = R, current maximum and in phase — resonance, Topic 5. If R → 0 with net reactance nonzero, φ → ± 90°, current purely reactive, no average power (Topic 6). Size: 4.4 A at 220 V is plausible for a small motor-class load.

## 4.3 Reading the impedance triangle

Plot R horizontally and (X_L - X_C) vertically. The hypotenuse is |Z|; the angle at the origin is φ. This **impedance triangle** is similar (same angles) to the voltage triangle (V_R, V_L - V_C, V) and, scaled by current, to the power triangle of Topic 6. One triangle, three readings. If you can draw one, you can read all three.

Second example, capacitive side. R = 60 Ω, X_L = 20 Ω, X_C = 100 Ω, source 127 V. Net reactance -80 Ω. Z = 60 - j80, |Z| = 100 Ω, φ = arctan(-80/60) ≈ -53.1°. Current I = 127/100 = 1.27 A, **leading** voltage by 53.1°. Component voltages: V_R = 76.2 V, V_L = 25.4 V, V_C = 127 V. Phasor sum: 76.2 + j(25.4 - 127) = 76.2 - j101.6, magnitude √(76.2² + 101.6²) = 127 V. Correct. Note V_C equals the full source voltage here while other drops also exist — again, phasors, not magnitudes.

Frequency dependence is built in: X_L grows with f, X_C shrinks. Every series RLC circuit is inductive above one frequency, capacitive below it, and purely resistive at exactly one. That frequency is resonance.

> **Misconception:** "Impedance is just resistance measured with AC, so |Z| = R + X_L + X_C." No. That sum for the first example gives 150 Ω and predicts 1.47 A; the true current is 4.40 A, three times larger. Reactances subtract from each other and combine with R by Pythagoras. Anyone sizing a fuse or wire from R + X_L + X_C undersizes by a large factor.

A useful habit: always compute net reactance first and say its sign out loud — "net inductive, current lags" or "net capacitive, current leads" — before touching magnitudes. Half of AC errors are sign errors that a magnitude calculation cannot catch, because |Z| is the same for +40 Ω and -40 Ω net reactance while the phase, the power factor sign, and the correct correction (Topic 6) are opposite. The sign is physical information; do not throw it away early.

## Summary

Z = R + j(X_L - X_C); |Z| = √(R² + (X_L-X_C)²); φ = arctan((X_L-X_C)/R); I_rms = V_rms/|Z|. Component voltages can exceed the source; phasor sums, not magnitude sums, satisfy Kirchhoff. Sign of X_L - X_C decides lead versus lag.

**What you can now do:** compute impedance, current, phase, and every component voltage for a series RLC circuit; verify with a phasor sum; explain voltage magnification across reactive components; state whether a given circuit is net inductive or capacitive and what that implies.

**Used later in:** Topic 5 (resonance), Topic 6 (power), Topic 7 (filters are impedance dividers), motor equivalent circuits, and transmission-line models.

## Calculation exercises

1. Series: R = 30 Ω, X_L = 80 Ω, X_C = 40 Ω, source 220 V. Find Z, |Z|, φ, and I. (This is the worked example; redo it without looking.)
2. Series: R = 10 Ω, X_L = 30 Ω, X_C = 30 Ω, source 220 V. Find I, φ, V_R, V_L, V_C.
3. Series: R = 60 Ω, X_L = 20 Ω, X_C = 100 Ω, source 127 V. Find I and state lead or lag, with angle.
4. Series: R = 40 Ω, net reactance -30 Ω, source 100 V. Find |Z|, I, φ.
5. A series circuit draws 2.0 A from 220 V with current lagging 53.1°. Find |Z|, R, and net reactance.
6. R = 50 Ω, L = 0.1 H, C = 70.4 µF, source 220 V at 60 Hz. Compute X_L, X_C, then I and φ. What is special?
7. In exercise 2, a capacitor rated 200 V is used for C. Is it adequately rated? Justify with a number.
8. A series RL circuit (no capacitor): R = 30 Ω, X_L = 40 Ω, source 220 V. Find I, φ, V_R, V_L, and verify V_R² + V_L² = V².

## Solutions

1. Z = 30 + j40 Ω, |Z| = **50 Ω**, φ ≈ **53.1°** (voltage leads), I = 220/50 = **4.40 A lagging**.
2. Net reactance zero: Z = 10 Ω, I = 220/10 = **22.0 A**, φ = **0°**. V_R = 22 × 10 = **220 V**. V_L = V_C = 22 × 30 = **660 V**. Three times the source across each reactive component; they cancel as phasors.
3. Z = 60 - j80, |Z| = 100 Ω, I = 127/100 = **1.27 A**, φ ≈ -53.1°: current **leads** by 53.1°.
4. |Z| = √(40²+30²) = **50 Ω**. I = 100/50 = **2.00 A**. φ = arctan(-30/40) ≈ **−36.9°** (current leads).
5. |Z| = 220/2.0 = 110 Ω. R = |Z|cos φ = 110 × 0.6 = **66 Ω**. Net reactance = |Z|sin φ = 110 × 0.8 = **88 Ω** inductive. (cos 53.1° = 0.6, sin 53.1° = 0.8.)
6. X_L = 377 × 0.1 ≈ 37.7 Ω. X_C = 1/(377 × 70.4 × 10⁻⁶) ≈ 37.7 Ω. Net reactance ≈ 0, so I = 220/50 = **4.40 A**, φ ≈ **0°**. The circuit is at resonance at 60 Hz (Topic 5).
7. V_C = 660 V RMS, peak ≈ 933 V. A 200 V rating is **grossly inadequate**; the part would fail. Rate components by their own voltage.
8. |Z| = 50 Ω, I = **4.40 A**, φ ≈ **53.1° lagging**. V_R = 132 V, V_L = 176 V. Check: 132² + 176² = 17424 + 30976 = 48400 = 220². Verified.

## Essay prompts

1. Explain how the voltage across a coil in a series circuit can be 352 V when the source is 220 V, without violating energy conservation or Kirchhoff's law. Where does the "extra" voltage come from?
2. A technician adds R + X_L + X_C to estimate current and chooses a fuse accordingly. Describe concretely what goes wrong, using numbers from this topic.
3. Why do inductive and capacitive reactances subtract rather than add? Answer from phase: what is happening at the instant the inductor voltage peaks?
