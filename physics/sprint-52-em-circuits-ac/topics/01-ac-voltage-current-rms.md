# 1. AC voltage, AC current, and RMS values

Plug a 5,500 W electric shower into a 220 V outlet in Brazil. The shower heats water as if 220 V were applied steadily. But the outlet voltage is not steady. It rises to about +311 V, falls through zero, reaches about −311 V, and repeats 60 times every second. So why does the label say 220 V, and why does the heating come out right? The answer is the RMS value, the single most useful number in this sprint. Get this topic right and nameplates, breakers, wire heating, and power bills all become readable.

If sine waves and square roots are already easy, skip to the exercises.

## 1.1 What alternating current is

**Direct current (DC)** flows in one direction with (ideally) constant value, like current from a battery. **Alternating current (AC)** reverses direction periodically. The mains supply is AC because AC voltage is easy to raise and lower with transformers (Topic 8), which makes long-distance transmission cheap.

The mains voltage as a function of time is, to good approximation, a **sine wave**:

$$ v(t) = V_p sin(ω t) $$

Here v(t) is the **instantaneous voltage**, the value at time t, in volts. V_p is the **peak voltage** (also called amplitude), the maximum value reached. ω is the **angular frequency**, in radians per second, defined below. The same form describes current: i(t) = I_p sin(ω t + φ), where φ is a **phase angle** that shifts the wave in time. Phase is Topic 2; for now, note only that voltage and current need not peak at the same moment.

**Frequency** f is the number of complete cycles per second, in hertz (Hz). Brazil uses f = 60 Hz. The **period** T is the time for one cycle:

$$ T = 1/f $$

For 60 Hz, T = 1/60 = 0.0167 s = 16.7 ms. One full cycle fits in about one sixtieth of a second. A lamp on AC actually flickers 120 times per second (power peaks twice per cycle), too fast to notice directly, though cheap LED lamps can reveal it.

Angular frequency converts cycles to radians. One cycle is 2π radians, so:

$$ ω = 2π f $$

For 60 Hz, ω = 2π × 60 ≈ 377 rad/s. For 50 Hz (used in much of Europe), ω ≈ 314 rad/s and T = 20.0 ms. Formulas in this sprint use ω because derivatives of sin(ω t) bring down a factor ω cleanly.

## 1.2 Why the average is useless, and RMS is not

The ordinary average of a sine wave over a full cycle is zero: the positive half cancels the negative half. But a resistor heated by AC does not care about sign. Heating power is p = v²/R, and v² is positive on both halves. What matters is the average of the square.

**RMS** stands for **root mean square**: square the signal, take the mean (average) over a cycle, then take the square root. For a sine wave the result is simple:

$$ V_rms = V_p / √2 ≈ 0.707 V_p $$

$$ I_rms = I_p / √2 ≈ 0.707 I_p $$

The physical meaning is exact, not approximate: V_rms is the DC voltage that would deliver the same average heating power to a resistor. A 220 V RMS outlet heats a resistor exactly as a 220 V battery would, even though the instantaneous voltage is almost never 220 V.

Worked example. The shower: 5,500 W at 220 V RMS. Resistance R = V_rms²/P = 220²/5500 = 8.8 Ω. RMS current I_rms = P/V_rms = 5500/220 = 25.0 A. Peak current I_p = 25.0 × √2 ≈ 35.4 A. Peak voltage V_p = 220√2 ≈ 311 V. Check units: V²/W = V²/(V·A) = V/A = Ω. Correct. Check size: 25 A is why showers need thick wire and a dedicated breaker, typically 32 A or more. The peak current of 35 A does not trip a 32 A breaker instantly, because breakers respond to heating, which follows RMS. Limiting case: if the waveform were DC at 220 V, peak and RMS would coincide; the √2 factor is purely a sine-wave fact.

**Peak-to-peak voltage** V_pp is the distance from trough to peak: V_pp = 2V_p. For 220 V RMS mains, V_pp ≈ 622 V. Oscilloscopes usually display peak-to-peak. Multimeters usually display RMS. Confusing the two is a factor of about 2.83 error.

The **rectified average** (average of |v|) for a sine is 2V_p/π ≈ 0.637 V_p. Cheap multimeters measure this and multiply by 1.11 to fake an RMS reading. That trick is correct only for a pure sine wave. On distorted waveforms (dimmer outputs, cheap inverters) such meters lie. A **true-RMS meter** computes the actual square-mean-root and does not lie. This distinction matters when you measure a modified-sine inverter.

For non-sine waves, RMS must be computed from the definition. A square wave switching between +12 V and −12 V has v² = 144 V² always, so V_rms = 12 V, equal to its peak. A sine wave with the same 12 V peak has V_rms = 8.49 V. Into a 6 Ω resistor, the square wave delivers 144/6 = 24 W; the sine delivers 72/6 = 12 W. Same peak, double the power. Waveform shape is not decoration.

> **Misconception:** "220 V mains means the voltage is 220 V, give or take a little." No. It swings between +311 V and −311 V and passes through zero 120 times per second. 220 V is a heating-equivalent value. Insulation, capacitor voltage ratings, and semiconductor breakdown see the 311 V peak, not 220 V. A capacitor rated 250 V DC on a 220 V AC line is under-rated and can fail.

## 1.3 Reading nameplates

In Brazil, common nominal voltages are 127 V and 220 V RMS, both at 60 Hz. Households there may have either or both. A dual-voltage appliance has a selector switch; setting it wrong on 220 V with the switch at 127 V roughly quadruples heating power (P ∝ V² for a fixed resistance: (220/127)² ≈ 3.0, actually triple — compute it, do not guess: 220/127 = 1.73, squared is 3.0). That is how appliances burn.

Current ratings on breakers, fuses, wires, and outlets are RMS values. A 20 A outlet means 20 A RMS continuously, with peaks near 28 A. Wire heating is I_rms² R_wire, so RMS current alone sets the fire risk.

Worked example. A 1,000 W heater on 127 V: R = 127²/1000 ≈ 16.1 Ω, I_rms = 1000/127 ≈ 7.87 A, I_p ≈ 11.1 A, V_p = 127√2 ≈ 180 V. Check: V_p/I_p = 180/11.1 ≈ 16.2 Ω, matching R within rounding. For a resistor, peak and RMS ratios agree because voltage and current are in phase and both scale by √2.

## Summary

AC mains is a sine wave, 60 Hz in Brazil, period 16.7 ms, ω ≈ 377 rad/s. RMS is the heating-equivalent DC value; for a sine, V_rms = V_p/√2. 220 V RMS means 311 V peak, 622 V peak-to-peak. Ratings for heating and current are RMS; insulation sees peaks.

**What you can now do:** convert between peak, peak-to-peak, and RMS for sine waves; compute resistor power and current from RMS values; explain why a 25 A RMS shower current peaks at 35 A without tripping its breaker; spot when a cheap meter will misread.

**Used later in:** every topic of this sprint, and in em-circuits-dc comparisons, power electronics, and any node involving motors or the grid.

## Calculation exercises

1. A 127 V RMS outlet: find peak and peak-to-peak voltage.
2. For 50 Hz mains, find period and angular frequency. Repeat for 60 Hz.
3. A current is i(t) = 10 sin(377t) A. Find peak, RMS, and frequency.
4. A 1,000 W heater runs on 127 V RMS. Find its resistance, RMS current, and peak current.
5. A square wave switches between +12 V and −12 V across a 6 Ω resistor. Find RMS voltage and power. Compare with a sine wave of 12 V peak across the same resistor.
6. A voltage is v(t) = 170 sin(377t) V. Find RMS voltage and frequency. Which nominal mains does this resemble?
7. A 5,500 W shower runs for 10 minutes. Find energy in kilowatt-hours and in joules.
8. An appliance with fixed resistance designed for 127 V is plugged into 220 V. By what factor do current and power increase?

## Solutions

1. V_p = 127√2 ≈ **180 V**. V_pp = 2 × 180 ≈ **359 V**.
2. 50 Hz: T = 1/50 = **20.0 ms**, ω = 2π × 50 ≈ **314 rad/s**. 60 Hz: T ≈ **16.7 ms**, ω ≈ **377 rad/s**.
3. Peak **10 A**. RMS = 10/√2 ≈ **7.07 A**. ω = 377 = 2π f, so f ≈ **60 Hz**.
4. R = 127²/1000 ≈ **16.1 Ω**. I_rms = 1000/127 ≈ **7.87 A**. I_p = 7.87√2 ≈ **11.1 A**.
5. Square: V_rms = **12 V**, P = 144/6 = **24 W**. Sine: V_rms = 12/√2 ≈ 8.49 V, P = 72/6 = **12 W**. Same peak, half the power.
6. V_rms = 170/√2 ≈ **120 V**. f = 377/(2π) ≈ **60 Hz**. This resembles 120 V / 60 Hz mains (USA nominal), close to Brazil's 127 V.
7. Energy = 5.5 kW × (10/60) h ≈ **0.917 kWh**. In joules: 5500 × 600 = 3.3 × 10⁶ J. Check: 1 kWh = 3.6 × 10⁶ J, and 0.917 × 3.6 × 10⁶ ≈ 3.3 × 10⁶ J. Consistent.
8. Current scales with voltage: 220/127 ≈ **1.73×**. Power scales with voltage squared: 1.73² ≈ **3.0×**. Triple power in a device built for one times is a fire risk, not a small error.

## Essay prompts

1. Explain to a shopkeeper, without formulas, why the outlet labeled 220 V actually reaches 311 V, and why his 220 V lamp is not being cheated or overdriven.
2. A cheap inverter advertises "220 V output" but produces a square wave with 220 V peak. What RMS voltage and heating power does a resistive load actually get, relative to real mains? What would break if the inverter instead produced 220 V RMS square wave and fed a device whose insulation was designed for 311 V peak?
3. Why does a breaker rated 32 A not trip on a shower whose current peaks at 35 A every cycle? Answer using heating, and state what quantity the breaker effectively measures.
