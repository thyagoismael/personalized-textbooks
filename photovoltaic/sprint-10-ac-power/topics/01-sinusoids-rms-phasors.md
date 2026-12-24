# Topic 1 — Sinusoids, RMS Values, and Phasors

Alternating current in power systems is sinusoidal by design: generators rotate, transformers and motors are built for sine waves, and grid codes specify voltage quality around a sine reference. A sinusoid is described by amplitude, frequency, and phase. Power engineering adds two tools: RMS values, which connect AC to heating and power, and phasors, which turn differential equations into algebra. This topic builds both, because every later topic — reactive power, three-phase systems, harmonics — speaks this language.

## Sinusoid description

Voltage v(t) = V_m cos(ωt + θ), where V_m is peak amplitude, ω = 2πf angular frequency, f is 60 Hz in Brazil (50 Hz in many countries), and θ is phase angle. Period T = 1/f ≈ 16.7 ms at 60 Hz. Current through a linear load is sinusoidal at the same frequency, shifted by phase angle φ: i(t) = I_m cos(ωt + θ − φ). Inductors make current lag voltage; capacitors make it lead; resistors keep them in phase. Phase shift is the origin of reactive power in Topic 2.

Peak values matter for insulation, semiconductor ratings, and capacitor voltage: 220 V RMS sine peaks at 311 V; 127 V RMS peaks at 180 V. Rectifiers charge capacitors toward peak voltage, which is why DC buses inside equipment sit near √2 times RMS input. Measuring instruments must state whether they report peak, average, or true RMS; cheap meters calibrated for sine waves misread distorted waveforms.

## RMS: the heating equivalent

Root-mean-square value is defined by heating: V_{rms} is the DC voltage delivering the same average power to a resistor. For a sinusoid,

$$ V_{rms} = V_m/√2 ≈ 0.707 V_m $$

Average power in a resistor is V_{rms}²/R = V_{rms} I_{rms} when voltage and current are in phase. Nameplate voltages — 127 V, 220 V, 380 V — are RMS. Average value over a full cycle is zero; rectified average is 2V_m/π ≈ 0.637 V_m, the basis of some meter designs and the form factor 1.11 relating RMS to rectified average for sine waves.

RMS generalises to any waveform: square, average, root. Harmonic content adds in quadrature: V_{rms} = √(V_1² + V_2² + …) with each harmonic RMS. A waveform with 220 V fundamental and 11 V third harmonic has total RMS √(220² + 11²) ≈ 220.3 V, barely changed, yet distortion may still matter for equipment. True-RMS meters compute the definition; average-responding meters assume sine shape and err under distortion.

## Phasors and impedance

A phasor represents a sinusoid by magnitude and phase as a complex number, suppressing the common e^{jωt} rotation. Voltage phasor V = V_{rms}∠θ; current I = I_{rms}∠(θ − φ). Circuit laws become algebra: impedance Z = V/I = R + jX, with inductive reactance X_L = ωL, capacitive reactance X_C = −1/(ωC). Series impedances add; parallel admittances add. Kirchhoff laws hold for phasors exactly as for DC quantities, which is why AC network analysis is complex arithmetic rather than calculus.

Example: R = 30 Ω in series with L such that X_L = 40 Ω at 60 Hz. Impedance magnitude |Z| = 50 Ω, phase arctan(40/30) ≈ 53°. Applied 220 V RMS drives I = 220/50 = 4.4 A lagging by 53°. Resistor voltage = 132 V, inductor voltage = 176 V, and 132² + 176² = 220²: phasor voltages add geometrically, not arithmetically. That right-triangle arithmetic is the single most useful habit in AC power.

Frequency dependence is built in: X_L grows with frequency, X_C falls. At harmonics, inductors impede more and capacitors less, shaping filter behaviour and resonance. Resonance occurs where X_L + X_C = 0, impedance purely resistive and, in series circuits, minimum; parallel resonance maximises impedance. Power systems avoid sustained resonance near harmonic frequencies produced by converters and non-linear loads.

Phasor diagrams make phase relationships visible: voltage as reference horizontal, inductive current rotated clockwise (lagging), capacitive counterclockwise, resistor current aligned. Power triangle, impedance triangle, and voltage triangle are similar figures, so one sketch solves many problems. Engineers sketch before calculating to catch sign errors, because a leading/lagging mistake reverses reactive-power decisions while leaving magnitudes plausible.

Instrument transformers and measurement chains preserve phasor relationships only within their accuracy class; phase errors of a degree matter for power measurement at low power factor, where small angle errors cause large relative power errors. Revenue metering, protection relaying, and power-quality analysis all budget magnitude and phase errors explicitly. The phasor is exact mathematics applied through imperfect sensors, and uncertainty analysis belongs with every serious measurement.

Frequency variation shifts reactances and resonant points. A filter tuned at 60 Hz sees different impedance at 59 or 61 Hz and at harmonic frequencies; capacitor banks, detuning reactors, and harmonic filters are specified across tolerance and temperature ranges for this reason. Sinusoidal steady state is an idealisation approached closely in well-run grids and violated during faults, switching, and converter transients, where time-domain analysis takes over.

A practical check follows: any AC calculation whose element voltages sum arithmetically to supply voltage in a reactive circuit, or whose peak and RMS values are interchanged, is wrong before arithmetic begins. Sketching the phasor triangle and labelling peak versus RMS prevents the two most common errors in this sprint.

> **Misconception:** AC voltages and currents add like DC quantities, and 220 V AC is gentler than 220 V DC because it averages zero. Phasor addition is geometric — series element voltages can each approach supply voltage while summing to it — and heating, insulation stress, and shock hazard follow RMS and peak values, not the zero average. Zero mean does not mean zero effect.

## Worked examples

**Example 1 — Peak and RMS.** Supply 127 V RMS: peak ≈ 180 V. A rectifier with capacitor filter charges toward about 180 V minus diode drops. Equipment insulation and capacitor ratings must exceed 180 V plus transients, although the nameplate says 127 V.

**Example 2 — Series RL circuit.** R = 16 Ω, X_L = 12 Ω, supply 220 V. |Z| = 20 Ω, I = 11 A, phase = arctan(12/16) ≈ 36.9° lagging. Resistor power = I²R = 121 × 16 = 1936 W. Inductor reactive power = I²X_L = 1452 var. Apparent power = 220 × 11 = 2420 VA, and √(1936² + 1452²) = 2420, previewing Topic 2.

**Example 3 — Resonance.** L = 10 mH, C = 70 μF. Resonant frequency f_0 = 1/(2π√(LC)) = 1/(2π√(7×10^{-7})) ≈ 190 Hz, near the third harmonic of 60 Hz (180 Hz). A capacitor bank and supply inductance resonating there can amplify third-harmonic currents from non-linear loads; detuning reactors shift resonance away.

## Exercises

1. Find peak voltage for 220 V and 380 V RMS sine supplies. Find RMS for a sine peaking at 400 V.
2. Series circuit R = 8 Ω, X_C = 6 Ω (capacitive), supply 127 V. Find impedance magnitude, current, phase, and element voltages. Check phasor sum.
3. Inductor 50 mH at 60 Hz and 180 Hz: find reactance at both frequencies. Capacitor 40 μF: reactance at both.
4. Waveform: fundamental 220 V RMS, 3rd harmonic 15 V, 5th 8 V. Find total RMS and voltage THD.
5. Resistor 48.4 Ω on 220 V RMS. Find current, power, peak current. Energy consumed in 5 hours?
6. Series resonance: L = 25 mH. Find C for resonance at 60 Hz, and at 300 Hz.

## Solutions

1. Peaks: 311 V and 537 V. RMS = 400/√2 ≈ 283 V.
2. |Z| = 10 Ω, I = 12.7 A, phase arctan(6/8) ≈ 36.9° leading. V_R = 101.6 V, V_C = 76.2 V; √(101.6² + 76.2²) = 127 V. Correct.
3. X_L(60) = 2π×60×0.05 ≈ 18.8 Ω; X_L(180) ≈ 56.5 Ω. X_C(60) = 1/(2π×60×40×10^{-6}) ≈ 66.3 Ω; X_C(180) ≈ 22.1 Ω.
4. Total RMS = √(220² + 15² + 8²) ≈ 220.7 V. THD = √(225 + 64)/220 = 17/220 ≈ 7.7 percent.
5. I = 220/48.4 ≈ 4.55 A; P = 220 × 4.55 ≈ 1000 W; peak current ≈ 6.43 A. Energy in 5 h = 5 kWh.
6. C = 1/((2πf)²L). At 60 Hz: 1/((377)² × 0.025) ≈ 281 μF. At 300 Hz: about 11.3 μF.

## Essay prompts

1. Derive RMS value from heating, relate peak, RMS, and rectified average, and explain meter errors under distorted waveforms. Why are nameplates RMS while insulation cares about peak?
2. Phasors turn AC circuit analysis into algebra. Explain impedance, phase, geometric addition, and resonance, with a worked series-circuit example.
