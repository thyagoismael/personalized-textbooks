# Topic 3 — Sine-Wave PWM and Modulation Index

Sine-wave pulse-width modulation (SPWM) makes a bridge of on–off switches produce a smooth sinusoid. The trick is timescale separation: switches commutate thousands of times per mains cycle, duty cycle follows a sine reference, and an output filter averages the pulses. The load sees the average, which is sinusoidal, while switches see only on and off states and stay efficient. This topic quantifies modulation index, carrier frequency, harmonics, and overmodulation.

## How SPWM works

A sinusoidal reference at output frequency (50 or 60 Hz) is compared with a triangular carrier at switching frequency (commonly 8–32 kHz). When reference exceeds carrier, the leg output is high; otherwise low. The resulting pulse widths vary sinusoidally, and local average voltage follows the reference. The modulation index m is reference amplitude divided by carrier amplitude; for m ≤ 1 (linear region), fundamental output peak voltage is m × V_{bus} for a full bridge with bipolar switching. Output RMS is therefore m V_{bus}/√2. A 380 V bus at m = 0.82 gives peak 312 V, RMS 220 V. Control adjusts m to regulate output voltage against bus variation and load.

Carrier frequency relative to fundamental — the frequency ratio — decides harmonic placement. Harmonics cluster around multiples of carrier frequency, far above mains frequency, where a small LC filter removes them easily. Higher carrier frequency eases filtering and reduces audible noise (above 16–20 kHz, switching whine leaves human hearing) but raises switching loss. Silicon-carbide devices permit 32–64 kHz carriers with acceptable loss, shrinking magnetics.

## Harmonics and filtering

Ideal SPWM output contains fundamental plus sidebands around carrier multiples; low-order harmonics (3rd, 5th, 7th) are ideally absent, unlike square waves. Real inverters add small low-order distortion from dead time, device voltage drops, and DC-bus ripple. Total harmonic distortion (THD) of voltage below 3 percent is typical for quality pure-sine inverters; grid codes commonly require current THD below 5 percent for grid-tie units. The output LC filter — series inductor, shunt capacitor — attenuates carrier-frequency components; its cutoff sits between mains frequency and carrier, often 500 Hz–2 kHz, and must be damped to avoid resonance with load or grid impedance.

Filter inductor current ripple follows from volt-seconds: ripple amplitude roughly V_{bus}/(4 L f_{sw}) order of magnitude for bipolar switching. With V_{bus} = 380 V, L = 1 mH, f = 20 kHz, ripple ≈ 380/(4 × 0.001 × 20 000) ≈ 4.8 A peak-to-peak, significant beside a 20 A load current and a design driver for inductor size and capacitor ripple rating. Unipolar switching effectively doubles ripple frequency and halves amplitude, easing the filter.

## Overmodulation and six-step

Raising m beyond 1 enters overmodulation: pulses drop out near sine peaks, fundamental grows more slowly than m, and low-order harmonics appear. At the limit, output becomes square wave (six-step in three-phase), fundamental peak 4/π × V_{bus} ≈ 1.27 V_{bus} for full bridge, 27 percent more voltage than linear SPWM maximum. Motor drives exploit overmodulation for extra voltage at high speed, accepting harmonics. Grid inverters stay linear for waveform quality, sizing bus voltage with margin instead.

Space-vector modulation, standard in three-phase inverters, uses the bridge's eight switch states optimally and achieves about 15 percent more fundamental voltage than simple SPWM from the same bus (peak phase voltage V_{bus}/√3 instead of V_{bus}/2), with lower harmonic distortion. Third-harmonic injection achieves a similar gain in single-phase and three-phase references. These refinements matter because bus voltage headroom costs semiconductor rating and capacitor voltage class.

## Control loops

Output voltage regulation closes a loop around modulation index, correcting bus sag and load steps within cycles. Grid-tie inverters instead control output current, injecting a sinusoidal current synchronised to grid voltage; the grid sets voltage. Current control bandwidth, phase-locked loop behaviour, and anti-islanding detection (Topic 8) define grid interaction quality. Off-grid inverters regulate voltage and frequency themselves and must handle motor-start surges, non-linear loads drawing peaked current, and short circuits with controlled current limiting rather than collapse.

Sampling strategy matters at the margins. Regular sampling, updating duty cycle once per carrier period, introduces small phase lag that control compensates. Synchronous modulation, locking carrier to a fixed multiple of fundamental, prevents subharmonic beat patterns at low frequency ratios, important in motor drives at variable speed. Grid inverters at fixed 50 or 60 Hz rarely face that constraint, but acoustic noise management sometimes spreads carrier frequency deliberately, trading tonal whine for broadband noise.

Digital control made these strategies firmware rather than hardware. The same bridge can implement SPWM, space-vector, discontinuous modulation that clamps one leg per sector to cut switching loss by a third, or model-predictive control choosing switch states by optimisation. Product differentiation increasingly lives in firmware quality: efficiency maps, harmonic performance, grid-support functions, and fault ride-through are software achievements on standard hardware.

Grid-current control adds a further requirement: injected current must remain sinusoidal while grid voltage itself contains harmonics and background distortion. Controllers use resonant terms tuned to harmonic frequencies, feedforward of grid voltage, and phase-locked loops robust to notches and unbalance. Weak grids, where inverter current significantly moves local voltage, stress these loops and can provoke oscillation between neighbouring inverters; grid-impedance estimation and adaptive gains are active areas of product development.

> **Misconception:** Higher switching frequency is always better, and modulation index above 1 simply gives more clean voltage. Switching loss rises with frequency, heating devices and eroding efficiency; overmodulation buys voltage with harmonic distortion. Design chooses the lowest frequency meeting filter, acoustic, and control needs, and sizes bus voltage to stay in the linear region.

## Worked examples

**Example 1 — Modulation index.** Bus 400 V, desired output 220 V RMS (311 V peak). m = 311/400 ≈ 0.78. If bus sags to 340 V under load, m must rise to 0.91 to hold output, still linear. At bus 300 V, required m = 1.04: overmodulation or output droop follows, so low-battery operation limits output before cutoff.

**Example 2 — Filter attenuation.** LC filter cutoff 1 kHz, carrier 20 kHz. Second-order attenuation above cutoff scales as (f_c/f)² = (1/20)² = 1/400, about −52 dB. Carrier sideband voltage of, say, 100 V RMS before filtering becomes about 0.25 V after, negligible beside 220 V fundamental.

**Example 3 — Space-vector gain.** Three-phase bus 700 V. SPWM maximum phase peak = 350 V, line-to-line RMS = √3 × 350/√2 ≈ 429 V. Space-vector maximum phase peak = 700/√3 ≈ 404 V, line-to-line RMS ≈ 495 V. The 15 percent gain can decide whether a 480 V grid connection is reachable from a given bus.

## Exercises

1. Bus 360 V, output 127 V RMS. Find modulation index. Bus falls to 300 V; find new m and comment.
2. Carrier frequency 16 kHz, fundamental 60 Hz. Find frequency ratio and approximate location of first harmonic cluster.
3. Filter inductor 0.8 mH, bus 380 V, switching 25 kHz. Estimate ripple current peak-to-peak using V/(4Lf).
4. Overmodulation to square wave from 350 V bus (full bridge): find fundamental peak and RMS, compare with linear SPWM maximum RMS.
5. Voltage THD is 2.5 percent at 220 V fundamental. Find total harmonic RMS voltage. Current THD 4 percent at 20 A fundamental: harmonic RMS current?
6. Three-phase bus 650 V with space-vector modulation: find maximum line-to-line RMS voltage. Repeat for simple SPWM.

## Solutions

1. Peak = 180 V; m = 180/360 = 0.50. At 300 V bus, m = 0.60, still comfortably linear.
2. Ratio ≈ 267. First cluster near 16 kHz, sidebands spaced by multiples of 60 Hz around it.
3. Ripple ≈ 380/(4 × 0.0008 × 25 000) = 380/80 ≈ 4.8 A peak-to-peak.
4. Fundamental peak = 4 × 350/π ≈ 446 V, RMS ≈ 315 V. Linear SPWM maximum RMS = 350/√2 ≈ 247 V. Square-wave fundamental is 27 percent higher, with heavy harmonics.
5. Harmonic voltage ≈ 0.025 × 220 = 5.5 V RMS. Harmonic current ≈ 0.04 × 20 = 0.8 A RMS.
6. Space-vector phase peak = 650/√3 ≈ 375 V; line RMS = √3 × 375/√2 ≈ 460 V. SPWM phase peak 325 V; line RMS ≈ 398 V.

## Essay prompts

1. Explain SPWM, modulation index, harmonic placement, and filtering quantitatively. How do carrier frequency, dead time, and device technology trade against each other?
2. Overmodulation, third-harmonic injection, and space-vector modulation all extract more fundamental voltage from a bus. Compare mechanisms, gains, and harmonic costs, and where each belongs.
