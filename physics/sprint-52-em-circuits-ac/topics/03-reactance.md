# 3. Capacitive and inductive reactance

Connect a 10 µF capacitor across 220 V, 60 Hz mains. Current flows: about 0.83 A, continuously, through a component that is two metal plates separated by insulation. No charge crosses the gap. Yet the wire heats as if carrying 0.83 A, because it does. Connect a 0.1 H coil instead: about 5.8 A flows, limited not by wire resistance but by the coil's own magnetic field fighting every change. Capacitors and inductors oppose AC current in a frequency-dependent way called reactance, and they shift phase by 90°. This topic quantifies both.

Safety note, stated once for the sprint: mains voltage kills. The numbers here are for understanding and for low-voltage bench work with proper isolation. Do not experiment on live mains wiring.

## 3.1 The capacitor under AC

A **capacitor** stores charge: Q = CV, where C is **capacitance** in farads (F), Q charge in coulombs, V voltage. Current is rate of charge flow, i = dQ/dt = C dv/dt. If v = V_p sin(ω t), then i = ω C V_p cos(ω t) = ω C V_p sin(ω t + 90°). Two facts fall out. First, current **leads** voltage by 90°: current is maximum when voltage crosses zero and changing fastest; current is zero when voltage peaks and momentarily stops changing. Second, the ratio of voltage amplitude to current amplitude is:

$$ X_C = 1/(ω C) = 1/(2π f C) $$

X_C is **capacitive reactance**, in ohms. It behaves like resistance for magnitude purposes: V_rms = I_rms X_C. But an ideal capacitor dissipates no average power; it stores energy in its electric field for a quarter cycle and returns it the next quarter. Topic 6 makes this precise.

Worked example. C = 10 µF = 10 × 10⁻⁶ F at 60 Hz: ω = 377 rad/s, X_C = 1/(377 × 10⁻⁵) ≈ 265 Ω. Across 220 V RMS: I_rms = 220/265 ≈ 0.83 A, leading voltage by 90°. Check units: ω C has units (1/s)(C/V) = A/V, so its reciprocal is V/A = Ω. Correct. Limiting cases: as f → 0 (DC), X_C → ∞ — a capacitor blocks steady DC, correct. As f rises, X_C falls: capacitors pass high frequencies easily. That one sentence is the basis of half of filter design (Topic 7).

Real capacitors have losses and voltage limits. A capacitor on AC mains must be rated for AC voltage (peak 311 V on 220 V mains, plus transients) and for the RMS current through it. Motor run capacitors and power-factor correction capacitors (Topic 6) are built for this; a small electrolytic from a DC supply is not.

## 3.2 The inductor under AC

An **inductor** is a coil; current through it creates a magnetic field. **Inductance** L, in henries (H), is defined by v = L di/dt: voltage across the coil is proportional to how fast current changes. If i = I_p sin(ω t), then v = ω L I_p cos(ω t) = ω L I_p sin(ω t + 90°). Voltage leads current by 90°; equivalently, current **lags** voltage by 90°. The amplitude ratio is:

$$ X_L = ω L = 2π f L $$

X_L is **inductive reactance**, in ohms, with V_rms = I_rms X_L. An ideal inductor dissipates no average power; energy oscillates between the source and the magnetic field.

Worked example. L = 0.1 H at 60 Hz: X_L = 377 × 0.1 ≈ 37.7 Ω. Across 220 V RMS (ideal, ignoring winding resistance): I_rms = 220/37.7 ≈ 5.83 A, lagging 90°. Limiting cases: DC steady state, f = 0, X_L = 0 — an ideal inductor is a short to DC, correct. High frequency: X_L large — inductors block high frequencies. Opposite of capacitors. Memory hook used by electricians: ELI the ICE man — in an inductor (L), voltage (E) leads current (I); in a capacitor (C), current (I) leads voltage (E).

Real coils have winding resistance, which dissipates power and reduces the phase shift below 90°. A motor winding is resistance and inductance together; Topic 4 handles the combination. Iron-core inductors also saturate: push current too high and inductance collapses, current spikes. That failure mode matters in power supplies and motors.

## 3.3 Reactance table and frequency behavior

| Component | X at 60 Hz | X at 1 kHz | Trend |
|---|---|---|---|
| C = 10 µF | 265 Ω | 15.9 Ω | falls as 1/f |
| C = 100 µF | 26.5 Ω | 1.59 Ω | falls as 1/f |
| L = 0.1 H | 37.7 Ω | 628 Ω | rises as f |
| L = 10 mH | 3.77 Ω | 62.8 Ω | rises as f |

Verify one entry: C = 100 µF at 60 Hz, X_C = 1/(377 × 10⁻⁴) ≈ 26.5 Ω. Yes. At 1 kHz, ω = 6283, X_C = 1/(6283 × 10⁻⁴) ≈ 1.59 Ω. Frequency up by 16.7, reactance down by 16.7. The table is the formulas, nothing more.

Design questions invert the formulas. Want X_C = 100 Ω at 60 Hz? C = 1/(377 × 100) ≈ 26.5 µF. Want X_L = 100 Ω at 60 Hz? L = 100/377 ≈ 0.265 H — a physically large coil at mains frequency. This asymmetry is real engineering: at 60 Hz, capacitors give hundreds of ohms in a small can; inductors giving hundreds of ohms are heavy iron. At radio frequencies the situation reverses and both become small.

> **Misconception:** "A capacitor in an AC circuit is just a resistor that does not get hot, so I can replace a dropping resistor with a capacitor anywhere." Partly true for magnitude, false in general. The capacitor shifts phase 90°, so voltages elsewhere in the circuit change differently than with a resistor (Topic 4). It also passes transients and high-frequency noise that a resistor would limit, and it fails differently — often short-circuit. Capacitive droppers exist in cheap LED lamps and are a known shock and reliability hazard when misapplied.

## Summary

Capacitor: X_C = 1/(2π f C), current leads voltage 90°, blocks DC, passes high frequencies. Inductor: X_L = 2π f L, current lags voltage 90°, passes DC, blocks high frequencies. Reactance is in ohms and sets current magnitude, but ideal reactances dissipate no average power.

**What you can now do:** compute X_C and X_L at any frequency; find the C or L for a target reactance; state phase lead/lag for each component; predict qualitatively how a circuit's behavior changes with frequency.

**Used later in:** Topic 4 (impedance), Topic 5 (resonance, where X_L = X_C), Topic 7 (filters), and motor/power-supply nodes.

## Calculation exercises

1. Find X_C for C = 47 µF at 60 Hz, and the RMS current if connected across 220 V (ideal).
2. Find X_L for L = 0.5 H at 60 Hz, and RMS current across 220 V (ideal).
3. Find X_C for C = 1 µF at 60 Hz and at 1 kHz.
4. Find X_L for L = 10 mH at 60 Hz and at 1 kHz.
5. What capacitance gives X_C = 100 Ω at 60 Hz? What inductance gives X_L = 100 Ω at 60 Hz?
6. A 2.2 µF capacitor is across 127 V, 60 Hz. Find reactance and RMS current. State the phase.
7. A 200 mH inductor is across 127 V, 50 Hz. Find reactance and RMS current (ideal). State the phase.
8. At what frequency does a 0.05 H inductor have the same reactance magnitude as a 20 µF capacitor? (Set X_L = X_C and solve.)

## Solutions

1. X_C = 1/(377 × 47 × 10⁻⁶) ≈ **56.4 Ω**. I = 220/56.4 ≈ **3.90 A**, leading.
2. X_L = 377 × 0.5 ≈ **188 Ω**. I = 220/188 ≈ **1.17 A**, lagging.
3. 60 Hz: 1/(377 × 10⁻⁶) ≈ **2,653 Ω**. 1 kHz: 1/(6283 × 10⁻⁶) ≈ **159 Ω**. Ratio 16.7, matching frequency ratio.
4. 60 Hz: 377 × 0.01 ≈ **3.77 Ω**. 1 kHz: 6283 × 0.01 ≈ **62.8 Ω**.
5. C = 1/(377 × 100) ≈ **26.5 µF**. L = 100/377 ≈ **0.265 H**. Same ohms, very different physical size at 60 Hz.
6. X_C = 1/(377 × 2.2 × 10⁻⁶) ≈ **1,206 Ω**. I = 127/1206 ≈ **0.105 A**. Current **leads** voltage by 90°.
7. ω = 314 rad/s. X_L = 314 × 0.2 ≈ **62.8 Ω**. I = 127/62.8 ≈ **2.02 A**. Current **lags** voltage by 90°.
8. ω L = 1/(ω C) gives ω = 1/√(LC) = 1/√{0.05 × 20 × 10⁻⁶} = 1/√{10⁻⁶} = 1000 rad/s. f = 1000/(2π) ≈ **159 Hz**. This is the resonance condition of Topic 5.

## Essay prompts

1. Explain to a shopkeeper how current can flow in the wires connected to a capacitor when no charge crosses the gap between its plates. What is actually moving, and where?
2. A capacitor blocks DC but passes AC; an inductor passes DC but blocks high-frequency AC. Explain both from i = C dv/dt and v = L di/dt in words, without just quoting the reactance formulas.
3. Why are mains-frequency inductors of a few hundred ohms large and heavy, while capacitors of the same reactance are small? What changes at 100 kHz?
