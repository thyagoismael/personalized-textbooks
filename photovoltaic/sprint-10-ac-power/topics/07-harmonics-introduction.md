# Topic 7 — Harmonics: Sources, Effects, and Limits

Harmonics are sinusoidal components at integer multiples of fundamental frequency. They arise wherever current or voltage is distorted by non-linear loads or switching converters, and they propagate through networks, heating equipment, disturbing communications, and resonating with capacitors. Fourier analysis, met in the physics course, is the tool; power engineering adds sources, sequence behaviour, limits, and mitigation.

## Sources

Rectifiers draw current in pulses near voltage peaks: single-phase diode bridges produce odd harmonics (3rd, 5th, 7th…), three-phase six-pulse bridges produce 5th, 7th, 11th, 13th (orders 6k ± 1). Variable-speed drives, LED drivers, computer supplies, chargers, and arc furnaces are major sources; modern equipment with active power-factor correction draws near-sinusoidal current and largely removes itself from the list. Inverters inject small switching-frequency sidebands plus low-order harmonics from dead time and control imperfections, limited by certification. Magnetic saturation in transformers under overvoltage or DC bias generates odd harmonics, notably third.

Harmonic order determines sequence: orders 3k are zero-sequence (triplen, add in neutral), 3k + 1 positive-sequence (7th, 13th), 3k − 1 negative-sequence (5th, 11th). Negative-sequence harmonics create reverse torque in motors; zero-sequence overload neutrals and delta windings circulate triplen currents internally, heating transformers.

## Effects

Heating is primary: harmonic currents add I²R loss, and skin and proximity effects raise effective resistance at higher frequencies; transformer eddy losses scale roughly with harmonic order squared, requiring derating (K-factor) for harmonic-rich loads. Motors suffer additional heating and torque pulsation. Capacitors draw harmonic current proportional to order (reactance falls), overheating and resonating with supply inductance. Neutral overload from triplens was quantified in Topic 6. Voltage distortion at the point of common coupling affects all connected equipment: zero-crossing shifts disturb timing and control, peak flattening reduces rectifier DC bus voltage, and protective relays may misoperate if not harmonic-aware.

Resonance amplifies specific harmonics when capacitor banks and network inductance align, as in Topic 3. Mitigation hierarchy: reduce at source (active PFC, multipulse rectifiers, active front ends), filter (passive tuned branches, active filters), detune capacitor banks, oversize neutrals and transformers, and separate sensitive loads. Measurement follows standards defining harmonic grouping, windows, and percentile assessment, because distortion varies with load and time.

## Limits and compatibility

Grid codes and standards limit voltage distortion at supply terminals (commonly THD below 5–8 percent depending on voltage level) and harmonic current emission from equipment, with individual order limits. Inverter certification limits current THD, commonly below 5 percent at rated power. Compatibility levels ensure equipment immunity exceeds expected disturbance. In Brazil, ANEEL distribution procedures (PRODIST) set power-quality indicators including voltage distortion reference values; utility connection requirements apply them to distributed generation. Exact limits are regulatory parameters to verify for a given connection, not constants of nature.

Total demand distortion (TDD) references harmonic current to maximum demand current rather than instantaneous fundamental, preventing light-load percentages from appearing catastrophic. Short-circuit ratio at the coupling point decides how much harmonic current a stiff or weak network tolerates for given voltage distortion: weak networks distort more per ampere injected.

Interharmonics and supraharmonics extend the spectrum: converter switching sidebands, arc furnaces, and cycloconverters produce non-integer components, and modern electronics emit distortion in the 2–150 kHz range that interferes with metering, communications, and sensitive equipment. Standards and measurement methods are evolving to cover these ranges as inverter penetration rises. The Fourier framework remains; the frequency span widens.

Harmonic power flow can identify sources: harmonic active power direction indicates whether a customer emits or absorbs a given order, though network resonance complicates attribution. Responsibility allocation between utility background distortion and customer emission uses measurements at the coupling point against compatibility levels, sometimes with the customer disconnected. Engineering evidence, not assertion, settles such disputes.

Mitigation economics compare source reduction at equipment purchase, filtering at plant level, and network reinforcement. Active front ends and power-factor-corrected supplies have made clean current cheap at manufacture; retrofitting filters to legacy drives costs more per ampere corrected. Procurement specifications for harmonic emission are therefore the cheapest harmonic policy available.

Baseline measurement before adding large non-linear loads or capacitor banks protects both owner and utility: pre-existing distortion documented, predicted resonance checked, and post-installation measurement compared against limits. Harmonic engineering is cheapest when it starts before equipment is purchased.

Simulation tools model harmonic load flow and resonance scans across capacitor steps and network configurations, identifying dangerous combinations before installation.

Equipment immunity matters alongside emission: control power supplies, relays, and medical or laboratory instruments specify distortion tolerance, and sensitive loads may need dedicated clean supplies, isolation transformers, or uninterruptible power systems even in compliant networks. Compatibility is a two-sided contract between emission limits and immunity levels, and failures occur when either side is assumed rather than verified.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** Harmonics are a minor waveform cosmetic issue, and THD percentage alone describes severity. Harmonic currents heat transformers and neutrals, resonate with capacitors, disturb motors and relays, and their impact depends on order, sequence, network impedance, and absolute magnitude. Order-by-order spectrum, not a single percentage, drives engineering decisions.

## Worked examples

**Example 1 — Spectrum and THD.** Current fundamental 100 A; harmonics: 3rd 25 A, 5th 18 A, 7th 10 A, 11th 5 A. THD_I = √(625 + 324 + 100 + 25)/100 = √1074/100 ≈ 32.8 percent. RMS current = √(100² + 1074) ≈ 105.2 A. Extra heating from RMS alone is about 11 percent, before frequency-dependent resistance.

**Example 2 — Capacitor harmonic current.** Capacitor bank draws 50 A fundamental. Fifth-harmonic voltage is 4 percent of fundamental; capacitor reactance at 5th is one fifth, so harmonic current = 50 × 0.04 × 5 = 10 A. Total RMS = √(2500 + 100) ≈ 51 A, modest here, but near resonance amplification multiplies harmonic voltage and current severely.

**Example 3 — Transformer derating intuition.** Load current THD 40 percent dominated by 5th harmonic. Eddy-loss factor scales with Σ(I_h/I_1)² h²: fundamental term 1, fifth term 0.16 × 25 = 4, total about 5 times fundamental eddy loss at same fundamental current. Transformer must derate or be K-rated for such load.

## Exercises

1. Fundamental 50 A; harmonics 3rd 15 A, 5th 10 A, 7th 6 A. Find THD and RMS current.
2. Classify harmonics 3, 5, 7, 9, 11, 13 by sequence. Which add in neutral?
3. Capacitor fundamental current 80 A; 7th harmonic voltage 3 percent. Harmonic capacitor current and total RMS?
4. Voltage THD limit 5 percent at 220 V. Maximum harmonic RMS voltage? Fundamental current distortion causing it depends on what network property?
5. Six-pulse drive fundamental 120 A, 5th harmonic 24 A, 7th 14 A. THD? Neutral current if balanced three-wire?
6. TDD: maximum demand fundamental 200 A, present fundamental 80 A, harmonic RMS 16 A. Find THD_I now and TDD. Which better represents network impact?

## Solutions

1. Harmonic RMS = √(225 + 100 + 36) = 19 A. THD = 38 percent. RMS current = √(2500 + 361) ≈ 53.5 A.
2. 3rd zero, 5th negative, 7th positive, 9th zero, 11th negative, 13th positive. Triplens 3rd and 9th add in neutral.
3. I_7 = 80 × 0.03 × 7 = 16.8 A. RMS = √(6400 + 282) ≈ 81.7 A.
4. Harmonic voltage max = 11 V RMS. Current-to-voltage distortion conversion depends on network harmonic impedance (short-circuit strength and resonance).
5. THD = √(576 + 196)/120 = 27.8/120 ≈ 23.2 percent. Three-wire balanced: no neutral, triplens absent; neutral current zero.
6. THD_I = 16/80 = 20 percent. TDD = 16/200 = 8 percent. TDD better represents impact relative to network capacity and demand.

## Essay prompts

1. Harmonic sources, orders, and sequences: explain rectifier spectra, triplen neutral addition, negative-sequence motor effects, and resonance with capacitor banks.
2. Limits and mitigation: THD versus TDD, voltage versus current distortion, source reduction, filtering, detuning, and equipment derating. Include a numerical spectrum analysis.
