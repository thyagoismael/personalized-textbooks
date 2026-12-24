# Topic 4 — Output Filtering and Harmonics

Between bridge and load sits a filter, and between inverter and grid sits a regulatory limit on distortion. Filtering converts pulsed bridge voltage into clean sine voltage or current; harmonics quantify what remains. This topic covers LC and LCL filters, resonance, total harmonic distortion, and the interaction between inverter output impedance and loads or grid.

## LC filter for voltage-source inverters

The standard off-grid output filter is series inductance L and shunt capacitance C, cutoff frequency f_c = 1/(2π√(LC)). With L = 1 mH and C = 10 μF, f_c = 1/(2π√(10^{-8})) ≈ 1.6 kHz, comfortably above 60 Hz and below a 20 kHz carrier. At mains frequency the inductor drops little voltage: reactance 2π × 60 × 0.001 ≈ 0.38 Ω, dropping 7.6 V at 20 A, which control compensates by raising modulation index. The capacitor draws reactive current: 2π × 60 × 10 μF × 220 V ≈ 0.83 A, a standing load the bridge supplies. Larger C improves filtering but increases reactive current and no-load loss; larger L improves filtering but drops voltage and stores energy that resonates.

Resonance is the filter's hazard. At f_c, impedance peaks and ringing amplifies disturbances; non-linear loads injecting harmonic current near resonance produce disproportionate voltage distortion. Damping — a resistor in series with the capacitor, or active damping in control — sacrifices a little efficiency for stability. Filter design balances attenuation, voltage drop, reactive current, resonance damping, size, and cost, and interacts with control-loop bandwidth, which must stay below resonance or actively manage it.

## LCL filter for grid-tie inverters

Grid-tie inverters control current into a stiff grid. An LCL filter — inverter-side inductor, shunt capacitor, grid-side inductor — attenuates switching ripple far more effectively per total inductance than a single L, because attenuation rises as frequency cubed above resonance. Resonance frequency must sit between ten times mains frequency and half the switching frequency, and grid inductance variation shifts it, demanding robust damping, often active. Grid codes limit current distortion: total harmonic distortion commonly below 5 percent, with individual harmonic limits, measured at rated power. At low power, percentage distortion rises as fixed ripple and measurement noise loom larger, which codes accommodate with absolute limits.

Harmonic currents matter beyond compliance: they heat transformers and neutral conductors (triplen harmonics add in neutrals, next sprint), interfere with communications, and can resonate with power-factor-correction capacitors in buildings. Inverter harmonic performance is therefore a grid-compatibility property, tested in certification.

## Distortion metrics

Total harmonic distortion compares harmonic RMS with fundamental RMS:

$$ THD = √(Σ_{n≥2} V_n²) / V_1 $$

A waveform with 3rd harmonic 3 percent, 5th 2 percent, 7th 1 percent has THD = √(9 + 4 + 1) ≈ 3.7 percent. Crest factor, peak divided by RMS, is √2 ≈ 1.414 for sine; modified-sine and clipped waveforms differ, affecting loads with peak-sensitive rectifiers. Voltage THD describes what loads receive; current THD describes what non-linear loads or inverters inject. A stiff grid holds voltage THD low despite current distortion; a small off-grid inverter's voltage distorts under the same load because its output impedance is higher. Specifying one without the other misleads.

Non-linear loads — rectifiers, LED drivers, variable-speed drives — draw current in pulses near voltage peaks, crest factors of 2–3. The inverter must supply peak currents well above RMS-based expectations without voltage collapse; surge and peak-current ratings, not only continuous watts, decide compatibility. Output impedance shaping in control (virtual impedance) can share load among parallel inverters and damp resonances.

## Electromagnetic interference

Switching edges generate conducted and radiated interference from kilohertz to megahertz. Filters on DC and AC ports, shielded enclosures, layout discipline, and common-mode chokes keep emissions within regulatory limits and protect radio reception, medical devices, and communications. Long unshielded array cables act as antennas; routing positive and negative together minimises loop area. Interference complaints near installations usually trace to installation geometry as much as inverter design.

Measurement practice completes the picture. Harmonic analysers sample voltage and current, compute spectra over defined windows, and report individual harmonics, THD, and total demand distortion referenced to maximum demand current rather than instantaneous fundamental. The distinction matters at light load, where percentage THD looks alarming while absolute harmonic current is trivial. Standards define measurement windows, grouping, and limits together; quoting a THD number without its reference and load condition repeats the nameplate error found throughout this course.

Filter components age. Capacitor capacitance falls and equivalent series resistance rises with temperature and time, shifting cutoff and damping; inductor insulation degrades under thermal cycling. A filter meeting distortion limits at commissioning may drift out of specification years later, which is why periodic power-quality measurement belongs in maintenance of larger installations, and why capacitor quality is a lifetime specification, not only an initial-performance one.

Common-mode filtering is a separate path: capacitance from array and cables to earth carries switching-frequency leakage currents that residual-current devices may interpret as faults. Chokes, shielding, topology choices that hold common-mode voltage constant, and leakage-current monitoring manage the problem. Filter design therefore has differential-mode and common-mode halves, each with its own components, limits, and failure modes.

> **Misconception:** Filtering is a passive afterthought and THD below 5 percent guarantees compatibility. Filter resonance can amplify distortion, grid inductance moves LCL resonance, non-linear loads distort small inverters' voltage regardless of no-load THD, and peak-current capability decides whether loads start. Waveform quality is a system property measured under load, not a no-load datasheet ornament.

## Worked examples

**Example 1 — LC design check.** L = 0.6 mH, C = 15 μF. f_c = 1/(2π√(0.6×10^{-3} × 15×10^{-6})) = 1/(2π × 9.49×10^{-5}) ≈ 1.68 kHz. Inductor reactance at 60 Hz ≈ 0.23 Ω; at 25 A drop ≈ 5.7 V. Capacitor current at 220 V ≈ 2π × 60 × 15×10^{-6} × 220 ≈ 1.24 A reactive.

**Example 2 — THD calculation.** Harmonics: 3rd 4 percent, 5th 3 percent, 7th 2 percent, 11th 1 percent. THD = √(16 + 9 + 4 + 1) = √30 ≈ 5.5 percent, exceeding a 5 percent limit despite each harmonic looking small. Reducing the 3rd to 2 percent gives √(4 + 9 + 4 + 1) ≈ 4.2 percent.

**Example 3 — Peak current demand.** A 2 kW load with crest factor 2.5 at 220 V: RMS current ≈ 9.1 A (unity power factor assumed), peak ≈ 22.7 A. A sine load of same power peaks at 12.9 A. The inverter's peak-current and control design must handle the higher figure without clipping voltage peaks, or waveform distortion feeds back into the load.

## Exercises

1. Find cutoff frequency for L = 2 mH, C = 8 μF. Is it suitable between 60 Hz and 16 kHz carrier? Comment on margins.
2. Capacitor 20 μF at 220 V, 60 Hz: find reactive current and reactive power. Inductor 1.5 mH at 30 A: voltage drop at 60 Hz.
3. Harmonics 3rd 2.5 percent, 5th 2 percent, 7th 1.5 percent, 9th 0.5 percent. Find THD.
4. Voltage THD 3 percent, fundamental 127 V. Find harmonic RMS voltage. If a non-linear load raises THD to 8 percent, harmonic voltage?
5. Load 1.5 kW, crest factor 3, voltage 220 V. Estimate RMS and peak current at unity power factor.
6. LCL resonance must lie between 600 Hz and 8 kHz for 60 Hz grid and 16 kHz switching. A design resonates at 2.5 kHz on a stiff grid; grid inductance doubles effective grid-side inductance, lowering resonance by about √2. New resonance and acceptability?

## Solutions

1. f_c = 1/(2π√(2×10^{-3} × 8×10^{-6})) = 1/(2π × 1.26×10^{-4}) ≈ 1.26 kHz. Suitable: about 21 times mains, about one-thirteenth of carrier.
2. I_C = 2π × 60 × 20×10^{-6} × 220 ≈ 1.66 A; Q ≈ 365 var. Inductor reactance ≈ 0.57 Ω; drop at 30 A ≈ 17 V, large enough to need control compensation and to question inductor size.
3. THD = √(6.25 + 4 + 2.25 + 0.25) = √12.75 ≈ 3.6 percent.
4. Harmonic voltage = 0.03 × 127 ≈ 3.8 V; at 8 percent, about 10.2 V.
5. RMS current ≈ 1500/220 ≈ 6.8 A; peak ≈ 20.5 A.
6. New resonance ≈ 2.5/√2 ≈ 1.77 kHz, still inside the allowed band; damping and control robustness must cover the range.

## Essay prompts

1. Design reasoning for LC and LCL filters: cutoff placement, voltage drop, reactive current, resonance and damping, grid-inductance variation. Include a numerical design check.
2. Harmonics as a system property: THD definitions, voltage versus current distortion, non-linear loads, crest factor, and grid-code limits. Why does no-load THD mislead?
