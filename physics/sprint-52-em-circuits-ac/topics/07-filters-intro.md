# 7. Filters: low-pass, high-pass, and cutoff frequency

A tweeter in a loudspeaker must receive high frequencies and be protected from bass, which would destroy it. A woofer must receive bass and ignore treble. A power supply must pass DC and reject 120 Hz ripple. A sensor cable picks up 60 Hz hum that must be removed before measurement. All four are the same job: pass some frequencies, attenuate others. A **filter** is a circuit that does this, and the simplest filters are one resistor and one capacitor — a voltage divider whose ratio depends on frequency because X_C does.

## 7.1 The RC low-pass filter

Connect input across a series resistor R and capacitor C; take output across the capacitor. This is a **low-pass filter**: low frequencies pass, high frequencies are attenuated. Reason from Topic 3: at low frequency X_C is huge, so nearly all input voltage appears across the capacitor (the output). At high frequency X_C shrinks toward zero, the capacitor nearly shorts the output, and output falls.

The **cutoff frequency** f_c (also called corner or −3 dB frequency) is where X_C = R:

$$ f_c = 1/(2π RC) $$

The **gain** H is output voltage divided by input voltage (phasor ratio; magnitude here):

$$ |H(f)| = 1/√(1 + (f/f_c)²) (low-pass) $$

At f = f_c: |H| = 1/√2 ≈ 0.707. Output power (into a fixed load) is half, since power scales with voltage squared. At f = 10f_c: |H| = 1/√(101) ≈ 0.0995, about one tenth. At f = 0.1f_c: |H| ≈ 0.995, essentially full pass. Phase also shifts: output lags input, by 45° at f_c, approaching 90° far above. Phase matters in feedback systems; here, magnitude is the main story.

Worked example. R = 1.6 kΩ, C = 0.1 µF: f_c = 1/(2π × 1600 × 10⁻⁷) ≈ 995 Hz, about 1 kHz. Feed 1 V RMS at 100 Hz: |H| ≈ 0.995, output about 0.995 V. At 1 kHz: 0.707 V. At 10 kHz: about 0.0995 V. Check units: RC is seconds (Ω·F = (V/A)(A·s/V) = s), so 1/(RC) is 1/s, and dividing by 2π converts rad/s to Hz. Correct. Limiting cases: f → 0, gain 1 (capacitor open, no drop across R if output draws no current); f → ∞, gain 0. Both match the physical picture.

That last condition matters: the formulas assume the output draws negligible current (high-impedance load, e.g. an amplifier input). Load the output with a low resistance and it forms another divider, shifting gain and f_c. Real filter design accounts for source and load impedance; cascaded passive sections interact. Buffer amplifiers between sections exist precisely to prevent this.

## 7.2 The RC high-pass filter

Swap the components: capacitor in series, output across the resistor. This is a **high-pass filter**. At low frequency X_C is huge and drops nearly all the voltage, leaving little across R. At high frequency X_C → 0 and output approaches input. Same cutoff formula, f_c = 1/(2π RC), and:

$$ |H(f)| = (f/f_c)/√(1 + (f/f_c)²) (high-pass) $$

At f = f_c: |H| = 0.707 again. At f = 0.1f_c: |H| ≈ 0.0995. At f = 10f_c: |H| ≈ 0.995. Mirror image of low-pass. Output leads input in phase, 45° at f_c.

Worked example. Block mains hum from a sensor signal while passing audio above 1 kHz: choose f_c = 500 Hz with R = 2 kΩ. Then C = 1/(2π × 500 × 2000) ≈ 0.159 µF. At 60 Hz, f/f_c = 0.12, gain ≈ 0.12/√(1+0.0144) ≈ 0.119: hum reduced to about 12% — helpful, not total. A single RC section rolls off slowly. That slowness is quantified next.

Inductors make filters too. An RL low-pass (series L, output across R) has f_c = R/(2π L). For R = 50 Ω and f_c = 1 kHz, L = 50/(2π × 1000) ≈ 7.96 mH. Speaker crossovers traditionally use inductors for the woofer path because they handle amperes of current; small-signal electronics prefers RC and active filters because inductors are bulky and pick up magnetic interference.

## 7.3 Decibels and rolloff

Filter gains span huge ranges, so engineers use the **decibel (dB)**: for voltage ratios, gain_dB = 20log _10|H|. Memorize anchors: |H| = 1 is 0 dB; 0.707 is −3 dB (the cutoff definition); 0.5 is −6 dB; 0.1 is −20 dB; 0.01 is −40 dB.

Far from cutoff, a single RC section's gain falls proportional to 1/f (low-pass): each factor of 10 in frequency (a **decade**) costs 20 dB. This is **−20 dB/decade rolloff**, also −6 dB per octave (factor of 2). Two cascaded sections (with buffering) give −40 dB/decade. Filter "order" is the number of reactive components; order n rolls off at -20n dB/decade. The hum example: one section at 60 Hz with f_c = 500 Hz gave only about −18 dB. Serious hum rejection uses higher order, notch filters tuned to 60 Hz (resonance, Topic 5), or better grounding and shielding so the hum never enters.

Combining low-pass and high-pass gives a **band-pass** filter (passes a middle band — radio tuning, Topic 5, is a resonant band-pass) or, reversed, a **band-stop/notch**. The vocabulary is now complete enough to read a datasheet.

> **Misconception:** "Cutoff frequency is a wall: below f_c everything passes, above it nothing does." No. At f_c itself gain is already 0.707 (−3 dB), and one decade above, a single RC low-pass still passes about 10% of voltage. Filters are slopes, not walls. Designing as if they were walls is how 60 Hz hum survives a "500 Hz high-pass" and ruins a measurement.

One more practical case ties this topic to the mains. A simple RC snubber or a motor's run capacitor network is, in effect, a filter interacting with inductance. And the input stage of many cheap power supplies is a low-pass structure whose job is to keep switching noise from escaping back into the mains wiring, where it would interfere with radios and other equipment. Electromagnetic compatibility rules exist because every fast-switching device is a small radio transmitter unless filtered. When you see a capacitor directly across the mains input of a device (an X capacitor, safety-rated for that position), filtering interference is usually its job.

Component tolerance also matters. A capacitor marked 0.1 µF may be ±10% or ±20%; the cutoff moves inversely. For hum rejection or audio, that spread is acceptable. For a measurement instrument or a tuned circuit, it is not, and precision components or calibration are required. State the tolerance your design can survive before choosing parts; the formula gives a nominal value, not a guarantee.

## Summary

RC low-pass: output across C, |H| = 1/√(1+(f/f_c)²). RC high-pass: output across R, |H| = (f/f_c)/√(1+(f/f_c)²). Both: f_c = 1/(2π RC), gain 0.707 (−3 dB) at f_c, rolloff 20 dB/decade per order. Loading changes the response; buffers prevent interaction.

**What you can now do:** design an RC filter for a target f_c; compute gain in ratio and dB at any frequency; choose component values from a required f_c; explain why single-section filters reject interference only partially.

**Used later in:** signal processing, audio crossovers, power-supply ripple filtering, sensor front-ends, and control systems (a filter is a transfer function).

## Calculation exercises

1. RC low-pass: R = 10 kΩ, C = 10 nF. Find f_c.
2. RC filter: R = 1 kΩ, C = 1 µF. Find f_c. Is this plausible for audio or for power-supply ripple?
3. Low-pass with f_c = 1 kHz, input 2 V RMS. Find output at 1 kHz, 10 kHz, and 100 Hz.
4. Express gains 0.707, 0.5, 0.1, 0.01 in dB.
5. Design a high-pass with f_c = 500 Hz using R = 2 kΩ. Find C. Find gain at 60 Hz.
6. RL low-pass: R = 50 Ω, target f_c = 1 kHz. Find L.
7. Low-pass f_c = 1 kHz. Find gain at 2 kHz in ratio and dB.
8. Two buffered RC low-pass sections, each f_c = 1 kHz. Find overall gain at 10 kHz in ratio and dB. Compare with one section.

## Solutions

1. f_c = 1/(2π × 10⁴ × 10⁻⁸) ≈ **1,592 Hz**.
2. f_c = 1/(2π × 1000 × 10⁻⁶) ≈ **159 Hz**. Plausible for ripple/hum region work, low for audio treble.
3. At f_c: 2 × 0.707 ≈ **1.41 V**. At 10f_c: 2 × 0.0995 ≈ **0.199 V**. At 0.1f_c: 2 × 0.995 ≈ **1.99 V**.
4. 20log _10(0.707) ≈ **−3 dB**; 0.5 → **−6 dB**; 0.1 → **−20 dB**; 0.01 → **−40 dB**.
5. C = 1/(2π × 500 × 2000) ≈ **0.159 µF**. At 60 Hz, f/f_c = 0.12, gain ≈ 0.12/√(1.0144) ≈ **0.119** (about −18.5 dB). Hum reduced, not eliminated.
6. L = R/(2π f_c) = 50/(6283) ≈ **7.96 mH**.
7. f/f_c = 2: gain = 1/√(1+4) = 1/√(5) ≈ **0.447**, which is 20log _10(0.447) ≈ **−7.0 dB**.
8. One section at 10f_c: gain 0.0995, −20 dB. Two sections: gain 0.0995² ≈ **0.0099**, about **−40 dB**. Order doubles rolloff slope.

## Essay prompts

1. Explain to a shopkeeper why a loudspeaker needs a crossover filter, and what physically happens to a tweeter fed full-range bass at high volume.
2. Your sensor measurement is contaminated by 60 Hz hum. Compare three defenses — high-pass filter, notch filter, shielding/grounding — in effectiveness and side effects. Which attacks the cause and which the symptom?
3. Why does loading a passive RC filter with a low-resistance load change its cutoff? Answer with the voltage-divider picture, and state how a buffer amplifier fixes it.
