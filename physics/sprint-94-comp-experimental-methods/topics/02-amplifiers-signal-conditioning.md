# Topic 2 — Amplifiers and Signal Conditioning

Sensor outputs are rarely convenient. They may be microvolts riding on volts of offset, currents of nanoamperes, resistances changing by parts per million, or signals buried in interference from power wiring and nearby equipment. **Signal conditioning** is everything done between sensor and recorder to make the signal measurable: amplification, filtering, impedance conversion, isolation, linearisation, and conversion between current and voltage. Done well, it is invisible. Done badly, it manufactures artefacts that no later analysis can distinguish from physics.

## Gain, bandwidth, and saturation

An amplifier multiplies its input by a **gain** G, so that output equals G times input, within limits. Gain is often quoted in decibels: for voltages, gain in decibels is 20 log10(G). A gain of 100 is 40 dB; a gain of 1000 is 60 dB. The output cannot exceed the supply rails, usually a volt or two inside them. An amplifier with ±10 V supplies and gain 1000 saturates for inputs beyond about ±9 mV. Saturation is not a gentle error: the output clips, recovery may take time, and a clipped waveform can masquerade as a physical plateau.

$$ G(dB) = 20 log10(Vout / Vin) $$

Gain and bandwidth trade against each other. For a simple amplifier the product of gain and bandwidth is roughly constant, the **gain-bandwidth product**. A device with 10 MHz gain-bandwidth product gives bandwidth near 10 kHz at gain 1000, or 100 kHz at gain 100. Demanding both high gain and high speed from one stage invites disappointment; cascaded stages, each with moderate gain, are the standard remedy. The required bandwidth should come from the signal: amplifying a slowly varying temperature with a megahertz of bandwidth admits noise and interference for no benefit.

**Slew rate**, the maximum rate of change of output voltage, limits large fast signals even when small-signal bandwidth suffices. A sine wave of amplitude A and frequency f demands maximum slope 2πfA. A 5.0 V amplitude sine at 100 kHz needs 2π × 10⁵ × 5.0 ≈ 3.1 × 10⁶ V per second, or 3.1 V per microsecond. An amplifier slower than that distorts the waveform into triangles, a signature easily mistaken for a property of the source.

## Operational amplifiers and feedback

The **operational amplifier**, or op-amp, is the workhorse of conditioning. With negative feedback, its behaviour is set mainly by external components rather than by the imperfect device inside. Two ideal rules suffice for most analysis: the inputs draw negligible current, and feedback drives the voltage difference between inputs nearly to zero. A non-inverting amplifier then has gain 1 + Rf/R1, set by a resistor ratio. An inverting amplifier has gain −Rf/Rin. A voltage follower, gain exactly one, converts a high-impedance source to a low-impedance output that can drive cables and loads without loading the sensor.

Real op-amps depart from the ideal in ways that matter at small signals. **Input offset voltage**, often tens of microvolts to millivolts, appears as a false input signal and is multiplied by gain. **Input bias current** flowing through source resistance creates another offset. **Input voltage noise**, quoted in nanovolts per root hertz, sets a floor: 10 nV per root hertz over 10 kHz bandwidth gives about 10 × √10000 = 1000 nV, or 1.0 μV, of noise referred to the input. Drift of offset with temperature limits slow, precise measurements and motivates chopper or auto-zero amplifiers, periodic re-zeroing, or alternating-current coupling where the signal permits.

## Differential signals, bridges, and common-mode rejection

Many sensors are best read differentially: the signal is the difference between two wires, while interference couples equally into both. An **instrumentation amplifier** amplifies the difference and rejects the common part. The quality of rejection is the **common-mode rejection ratio**, CMRR, the ratio of differential gain to common-mode gain, usually in decibels. A CMRR of 100 dB means a 1.0 V common-mode disturbance appears as 10 μV referred to the input, since 100 dB in voltage is a factor of 10⁵. Twisted-pair wiring helps by making interference couple equally; shielding helps by intercepting it; neither substitutes for a differential input when the source itself floats at a different potential from the recorder.

The **Wheatstone bridge** turns small resistance changes into differential voltages. Four resistors form two dividers; when balanced, the difference is zero. A strain gauge changing by a fraction δR/R in one arm of a bridge excited by Vex produces approximately Vex × (δR/R)/4. With 5.0 V excitation and a fractional change of 0.0010, the output is about 1.25 mV — small, but free of the large standing voltage a single divider would produce, and with temperature effects cancelling if a matching dummy gauge occupies another arm. Bridges are the standard front end for strain, pressure, and resistance thermometry for exactly this reason.

## Filtering, grounding, and shielding

A **filter** passes some frequencies and attenuates others. A simple resistor-capacitor low-pass filter has cutoff frequency fc = 1/(2πRC), above which response falls progressively. Low-pass filtering before digitisation is mandatory, as Topic 5 explains, and filtering generally should remove what cannot be signal: power-line interference at 50 or 60 Hz and its harmonics, radio-frequency pickup, and amplifier noise beyond the signal bandwidth. A notch filter can remove a narrow interference line while passing nearby signal frequencies. High-pass filtering removes drift and offset but also removes genuine slow signal; alternating-current coupling a slowly varying phenomenon destroys the measurement.

$$ fc = 1 / (2πRC) $$

Grounding errors are the most common cause of mysterious interference. If sensor, amplifier, and recorder each connect to earth at different points, small potential differences drive currents through signal leads, adding hum and offsets: a **ground loop**. The remedies are a single grounding point, differential signalling, and **isolation**, in which signal crosses a barrier by light, magnetism, or capacitance with no conducting path. Shielding intercepts electric-field coupling; a conductive enclosure around sensitive circuitry, with cables shielded and shields terminated correctly, can reduce pickup by orders of magnitude. Magnetic coupling is fought with twisted pairs, small loop area, distance, and orientation. Every decibel of interference prevented by wiring is a decibel the amplifier and software do not have to handle.

Isolation deserves emphasis because it solves two problems at once. An isolation amplifier or isolated converter breaks the conducting path between sensor and recorder, so ground-potential differences cannot drive current through signal leads, and hazardous or merely inconvenient common-mode voltages stay on their own side of the barrier. The barrier is rated in volts and has capacitance, so fast common-mode transients still couple across it to some degree; isolation is a specification with limits, not magic. Where isolation is impractical, careful single-point grounding and differential signalling achieve much of the same end at lower cost.

> **Misconception:** More gain always improves a measurement, and filtering in software can clean anything. Gain amplifies offset, drift, and in-band noise together with signal, and pushes the output toward saturation. Software filtering cannot undo clipping, cannot separate interference that overlaps the signal band, and cannot recover a signal lost to aliasing. Conditioning must be designed from the sensor outward: know the signal size, bandwidth, source impedance, and interference environment first, then choose gain and filtering to match.

## Worked examples

**Example 1 — Gain and saturation.** A thermocouple signal of 4.1 mV, corresponding to about 100 K at 41 μV per kelvin, is amplified by gain 1000. The output would be 4.1 V, within ±10 V supplies. Gain 5000 would demand 20.5 V and saturate. The usable temperature span at gain 1000 is roughly ±9 V divided by 41 mV per 100 K at the output, about ±220 K, before clipping.

**Example 2 — Bridge output.** A pressure sensor bridge with 10 V excitation has full-scale fractional resistance change 0.0020 in one arm. Full-scale output ≈ 10 × 0.0020/4 = 5.0 mV. To reach 5.0 V for a recorder requires gain 1000, or 60 dB. An input offset of 20 μV in the amplifier then contributes 20 mV at the output, 0.40 percent of full scale, which may or may not be acceptable.

**Example 3 — Common-mode rejection.** A differential signal of 1.0 mV rides on 2.0 V of common-mode hum. An instrumentation amplifier with CMRR 120 dB, a voltage factor of 10⁶, refers the hum to the input as 2.0/10⁶ = 2.0 μV, which is 0.20 percent of the signal. With CMRR of only 80 dB, a factor of 10⁴, the referred hum is 200 μV, a 20 percent error. The specification that matters is rarely the headline gain.

## Exercises

1. Express gains of 10, 50, and 2000 in decibels.
2. An amplifier with gain-bandwidth product 5.0 MHz is used at gain 500. Estimate its bandwidth. What gain gives 100 kHz bandwidth?
3. A resistor-capacitor low-pass filter uses R = 10 kΩ and C = 0.16 μF. Find its cutoff frequency.
4. A non-inverting amplifier uses Rf = 99 kΩ and R1 = 1.0 kΩ. What is the gain? What output follows from a 30 mV input, and what input would saturate ±12 V supplies, assuming saturation at ±10.5 V?
5. Input noise is 5.0 nV per root hertz. Estimate input-referred noise over bandwidths of 100 Hz and 100 kHz, and comment on the value of restricting bandwidth.
6. A bridge excited at 5.0 V has one arm changing fractionally by 4.0 × 10⁻⁴. Estimate the output, and the gain needed to reach 2.0 V.

### Solutions

1. 20 log10(10) = 20 dB. 20 log10(50) ≈ 34 dB. 20 log10(2000) ≈ 66 dB.
2. Bandwidth ≈ 5.0 MHz/500 = 10 kHz. For 100 kHz, gain ≈ 5.0 MHz/100 kHz = 50.
3. fc = 1/(2π × 10000 × 0.16 × 10⁻⁶) = 1/(0.01005) ≈ 99 Hz, about 100 Hz.
4. Gain = 1 + 99/1.0 = 100. Output from 30 mV is 3.0 V. Saturation input ≈ 10.5/100 = 0.105 V, or 105 mV.
5. Noise scales as the square root of bandwidth: 5.0 × √100 = 50 nV over 100 Hz; 5.0 × √100000 ≈ 1580 nV, about 1.6 μV, over 100 kHz. Restricting bandwidth to what the signal needs is free noise reduction.
6. Output ≈ 5.0 × 4.0 × 10⁻⁴/4 = 5.0 × 10⁻⁴ V, or 0.50 mV. Gain to 2.0 V is 2.0/0.00050 = 4000, about 72 dB, best split across stages.

## Essay prompts

1. Design the conditioning chain for a microvolt-level sensor in an electrically noisy room: discuss gain distribution, differential measurement, filtering, grounding, and shielding, and identify which error each choice controls.
2. Feedback makes amplifiers predictable despite imperfect components. Explain the two ideal op-amp rules, derive one standard gain formula, and discuss three non-ideal properties that limit small-signal measurement.
