# Topic 6 — Neutral Currents, Imbalance, and Sequence Thinking

The neutral conductor is where imbalance becomes visible. Balanced three-phase currents sum to zero in the neutral; unbalanced loads, harmonic currents, and faults do not. Neutral sizing, broken-neutral hazards, and voltage displacement are safety and equipment-protection topics that follow directly from phasor addition. This topic quantifies neutral current and introduces symmetrical components as the language for imbalance.

## Neutral current from imbalance

Neutral current is the phasor sum of phase currents: I_N = −(I_a + I_b + I_c) depending on sign convention, magnitude from vector addition at 120°. Equal resistive loads of 20 A per phase: neutral zero. Loads 20, 10, 10 A in phase with respective voltages: phasor sum magnitude is 10 A (the excess of phase A). Loads on one phase only, 30 A: neutral carries full 30 A return. Single-phase loads distributed carelessly can overload neutrals even when no phase conductor exceeds rating, especially where neutral was reduced assuming balance.

Harmonic currents worsen neutral loading. Triplen harmonics — 3rd, 9th, 15th — are in phase in all three phases (120° × 3 = 360°), so they add arithmetically in the neutral rather than cancelling. Office loads rich in third harmonic can drive neutral current above phase current: phase currents 100 A fundamental plus 40 A third harmonic give phase RMS √(100² + 40²) ≈ 108 A, neutral third-harmonic current 3 × 40 = 120 A. Neutral overheating in commercial buildings is a documented failure mode; full-size or oversized neutrals and harmonic mitigation are design responses.

## Broken neutral and voltage displacement

If the neutral breaks in a wye system with unbalanced single-phase loads, load neutral point shifts: lightly loaded phases see overvoltage, heavily loaded phases undervoltage. Example: 127 V phases, loads 1 kW on phase A (resistance about 16 Ω) and 100 W on phase B (about 161 Ω), neutral open, loads in series across 220 V line voltage. Voltage divides by resistance: phase B load receives 220 × 161/(177) ≈ 200 V, destroying 127 V equipment, while phase A receives about 20 V. Broken-neutral protection, sound neutral connections, and never fusing or switching neutral alone are installation rules with this arithmetic behind them. Three-phase motors and balanced loads tolerate neutral loss better; single-phase loads do not.

Voltage imbalance from source impedance follows similar displacement logic at smaller scale. Negative-sequence voltage drives disproportionate motor current; derating curves reduce motor output under imbalance, and protection relays trip on negative-sequence current.

## Symmetrical components

Any unbalanced three-phase set decomposes into positive-sequence (balanced ABC), negative-sequence (balanced ACB), and zero-sequence (all in phase) components. Positive sequence does useful work in motors; negative sequence creates reverse torque and heating; zero sequence flows only where neutral or earth paths exist and drives neutral current: I_N = 3 I_0. The decomposition turns imbalance analysis into three balanced problems, the foundation of fault calculation and protection relaying. Earth faults involve zero-sequence networks and earthing arrangements; single-phase faults, phase-to-phase faults, and three-phase faults have distinct sequence connections and current magnitudes that protection must detect.

Inverter control uses sequence thinking too: unbalanced grid voltage requires controllers to manage positive and negative sequence currents, deciding whether to inject balanced current into unbalanced voltage or support each phase. Grid codes specify behaviour during unbalanced faults.

Earthing of the neutral — solid, impedance, resonant, or isolated — decides earth-fault current magnitude and overvoltage behaviour across whole networks. Solid earthing gives large fault currents and fast tripping; impedance earthing limits damage and step potentials; isolated systems ride through first earth faults with alarms. Low-voltage Brazilian distribution commonly uses earthed neutral with protective conductor arrangements defined by standards; the choice propagates into protection settings everywhere downstream.

Imbalance also arises from generation: single-phase rooftop systems clustered on one phase raise that phase voltage and neutral current, limiting hosting capacity. Utilities monitor phase allocation of new connections and may require three-phase inverters above size thresholds. Balanced design is therefore a network-planning discipline as penetration grows, not only a building-wiring detail.

Measurement of neutral current belongs in load surveys. A clamp reading on the neutral, compared with phase currents and harmonic spectrum, diagnoses imbalance versus triplen loading in minutes and directs remedies: redistribute loads, filter harmonics, oversize neutral, or all three.

Shared neutrals in multi-wire branch circuits demand simultaneous disconnection and careful identification, because opening a shared neutral under load creates the displacement hazard in miniature. Standards govern these arrangements; awareness of the mechanism explains rules that otherwise look arbitrary, and why neutral conductors are never fused alone.

Neutral-current alarms in switchboards convert a silent overheating mechanism into scheduled maintenance, cheap insurance in harmonic-rich buildings.

Load redistribution is usually the cheapest imbalance remedy: moving single-phase circuits among phases at the panel, guided by measured phase and neutral currents across a representative week, costs labour only and reduces neutral loading, voltage imbalance, and losses simultaneously. Generation allocation follows the same logic when single-phase inverters connect.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** Neutral carries little current and can be thin, fused, or shared casually. Imbalance and triplen harmonics can make neutral the most loaded conductor, and a broken neutral imposes destructive overvoltage on lightly loaded phases. Neutral integrity is a protection function.

## Worked examples

**Example 1 — Neutral phasor sum.** Resistive phase currents: A 24 A, B 12 A, C 12 A, each in phase with its phase voltage. Phasor sum: B and C combine to −12 A along A axis (since cos 120° components), total = 24 − 12 = 12 A neutral current. Balance would need A reduced or B/C raised by 12 A total.

**Example 2 — Triplen neutral overload.** Phase fundamental 80 A, third harmonic 32 A (40 percent), fifth 12 A. Phase RMS = √(80² + 32² + 12²) ≈ 87 A. Neutral: fundamental cancels if balanced, fifth (negative sequence) cancels, third adds: 96 A. Neutral exceeds phase current despite balanced fundamentals.

**Example 3 — Broken neutral division.** Loads: phase A 2 kW at 127 V (R ≈ 8.1 Ω), phase B 200 W (R ≈ 80.6 Ω), neutral open across 220 V. Current = 220/88.7 ≈ 2.48 A. Voltage on B load = 2.48 × 80.6 ≈ 200 V; on A load ≈ 20 V. The small load is destroyed by overvoltage.

## Exercises

1. Resistive phase currents A 30 A, B 30 A, C 0 A. Find neutral current magnitude by phasor addition.
2. Balanced phases: fundamental 60 A, third harmonic 24 A each phase. Phase RMS current and neutral current?
3. Broken neutral: loads 500 W and 50 W rated 127 V on two phases, series across 220 V. Find resistances, current, voltage on each.
4. Single-phase loads on 127/220 V system: phase A 3 kW, B 1 kW, C 1 kW resistive. Phase currents and neutral current?
5. Zero-sequence current I_0 = 8 A. Neutral current? Which fault types involve zero sequence?
6. Motor voltage imbalance 3 percent; negative-sequence current roughly 5–10 times imbalance percentage of rated. Estimate range and consequence.

## Solutions

1. Phasors 30∠0° + 30∠−120° = 30 − 15 − j26 = 15 − j26, magnitude 30 A. Neutral carries 30 A.
2. Phase RMS = √(60² + 24²) ≈ 64.6 A. Neutral = 3 × 24 = 72 A, exceeding phase RMS.
3. R_500 = 127²/500 ≈ 32.3 Ω; R_50 ≈ 323 Ω. Current = 220/355 ≈ 0.62 A. Voltage on 50 W load ≈ 200 V; on 500 W load ≈ 20 V.
4. Currents: A 23.6 A, B 7.9 A, C 7.9 A. Neutral = excess phasor ≈ 15.7 A by symmetry (23.6 − 7.9). Accept phasor calculation.
5. I_N = 3 × 8 = 24 A. Earth faults (single-phase-to-earth, double-phase-to-earth) involve zero sequence where return paths exist.
6. Negative-sequence current about 15–30 percent of rated, causing rotor heating, torque pulsation, derating or trip.

## Essay prompts

1. Neutral current from imbalance and triplen harmonics: phasor arithmetic, conductor sizing, and building failure modes. Why can neutral exceed phase current?
2. Broken neutral voltage displacement and symmetrical components: explain hazard, protection rules, and how sequence decomposition organises imbalance and fault analysis.
