# Topic 3 — Power Factor and Its Correction

Power factor is the ratio of real to apparent power, and it has two distinct causes that must not be confused: phase displacement between sinusoidal voltage and current, and waveform distortion from non-linear loads. Capacitors correct the first and can worsen the second. This topic covers displacement correction sizing, capacitor-bank practice, distortion power factor, and inverter-based reactive support.

## Displacement correction

An inductive load drawing P at power factor cos φ1 needs capacitor reactive power

$$ Q_c = P (tan φ1 − tan φ2) $$

to reach target power factor cos φ2. Example: 100 kW at PF 0.75 (φ1 = 41.4°, tan = 0.882) corrected to 0.95 (φ2 = 18.2°, tan = 0.329): Q_c = 100 × 0.553 ≈ 55.3 kvar. Supply current falls in proportion to apparent power: from 133 kVA to 105 kVA, about 21 percent, releasing transformer capacity and cutting cable losses by about 38 percent (current squared). Correction to exactly unity is rarely economic or safe: capacitor steps are discrete, load varies, and overcorrection at light load drives leading power factor, voltage rise, and possible utility penalties. Targets of 0.95–0.98 lagging are typical.

Capacitor sizing in farads follows Q_c = ωC V² for single-phase (per-phase equivalents for three-phase). At 220 V, 60 Hz, 10 kvar needs C = 10 000/(377 × 220²) ≈ 548 μF, a substantial bank of film capacitors with discharge resistors, fusing, and contactors rated for capacitive switching inrush. Banks switch in steps under a power-factor controller measuring load reactive demand; fixed capacitors suit constant loads such as individual motors, switched at motor terminals so correction follows the load.

## Resonance and detuning

Capacitor banks with supply inductance form parallel resonance at harmonic order h ≈ √(S_{sc}/Q_c), where S_{sc} is short-circuit apparent power at the bus. Example: S_{sc} = 5 MVA, Q_c = 200 kvar: h = √25 = 5, resonance at the fifth harmonic, exactly where six-pulse drives inject current. Harmonic currents amplify, capacitors overheat, fuses blow. Detuned banks add series reactors shifting resonance below the lowest significant harmonic (commonly tuned near 189 Hz for 60 Hz systems, below the 3rd harmonic region or between harmonics by design). Harmonic surveys precede bank installation in drive-heavy plants; blind correction is a known failure pattern.

## Distortion power factor

Non-linear loads draw harmonic current even with sinusoidal voltage. True power factor becomes

$$ PF = (I_1/I_{rms}) cos φ_1 = cos φ_1 / √(1 + THD_I²) $$

where φ1 is fundamental displacement. A rectifier load with displacement PF 0.98 and current THD 80 percent has true PF ≈ 0.98/√(1.64) ≈ 0.77. Capacitors cannot correct distortion; they may resonate with it. Remedies are passive harmonic filters tuned to dominant harmonics, active filters injecting cancelling currents, or load equipment with power-factor-corrected front ends drawing sinusoidal current. Modern inverter and drive standards limit harmonic injection at source.

## Inverter reactive support

Grid-tie and hybrid inverters supply or absorb reactive power electronically within current capability, following volt-var curves: absorb reactive power when local voltage is high, supply it when low. This supports voltage regulation on feeders with high solar penetration, replacing some capacitor-bank function with fast, stepless control. Capability is limited by apparent-power rating and active-power priority settings; at full active output, reactive headroom may vanish unless the inverter is oversized or curtails active power. Off-grid inverters supply load reactive power directly, sizing by kVA and peak current as earlier topics established.

Automatic capacitor banks step through combinations to track load, with controllers avoiding hunting by deadbands and time delays, and discharging capacitors before re-energising to limit inrush. Maintenance includes capacitance measurement per step, contactor inspection, fuse checks, and thermography, because a failed step silently reduces correction while the controller compensates with others until capacity runs out. Harmonic duty accelerates capacitor ageing, so banks in distorted networks need harmonic-rated units and detuning.

Active filters and static compensators respond in milliseconds, correcting distortion and imbalance as well as displacement, at higher cost per kvar. Their economics suit plants with rapidly varying loads — welders, cranes, arc furnaces — where stepped capacitors cannot follow and flicker limits bind. Selection among passive, detuned, active, and inverter-based compensation is a load-profile and harmonic-spectrum decision, not a catalogue preference.

Utility incentives align through power-factor charges and capacity release: correction that frees transformer capacity defers network investment, which is why requirements near 0.92 exist for larger consumers. Residential correction gadgets promising bill savings usually fail physics: domestic billing is active energy, and small plug-in capacitors correct little, save almost nothing, and can resonate or overcorrect.

Commissioning verifies correction under real load variation: controller steps operate in sequence, power factor stays in target band without leading excursions, capacitor currents and temperatures are within rating, and harmonic spectrum has not worsened through resonance. A week of logged power factor and voltage proves more than a single spot reading at full load, because light-load overcorrection and resonance appear at different operating points.

Capacitor cans fail gradually by capacitance loss or abruptly by fuse operation; step-current monitoring detects both before correction silently disappears.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** Power factor is always a phase angle and capacitors always fix it. Distortion power factor from harmonic current is a separate mechanism; capacitors correct displacement only and can resonate with harmonics. Measuring displacement, distortion, and harmonic spectrum separately precedes choosing correction equipment.

## Worked examples

**Example 1 — Correction sizing.** Load 250 kW at PF 0.78 to target 0.96. tan φ1: φ1 = 38.7°, tan ≈ 0.802. φ2 = 16.3°, tan ≈ 0.292. Q_c = 250 × 0.510 ≈ 127.5 kvar. Apparent power falls from 321 kVA to 260 kVA, releasing 61 kVA of transformer capacity.

**Example 2 — Resonance check.** Bus short-circuit power 8 MVA, proposed bank 320 kvar. h = √(8000/320) = √25 = 5. Resonance at 5th harmonic: detuned reactors required, or bank size changed to move resonance away from dominant harmonics.

**Example 3 — Distortion PF.** LED lighting load: displacement PF 0.95, current THD 60 percent. True PF = 0.95/√(1.36) ≈ 0.81. Supply current is 1/0.81 ≈ 1.23 times the unity-PF current for the same watts, heating cables and neutrals despite good displacement.

## Exercises

1. Load 80 kW at PF 0.72, target 0.95. Find capacitor kvar, apparent power before and after.
2. Single-phase capacitor for 5 kvar at 220 V, 60 Hz: find capacitance. At 127 V for same kvar?
3. Bus S_{sc} = 12 MVA, bank 300 kvar. Find resonant harmonic order. Bank 480 kvar: order? Which is more dangerous with 5th/7th harmonic loads?
4. Load displacement PF 0.90, current THD 40 percent. Find true PF. THD 100 percent: true PF?
5. Motor 30 kW at PF 0.80 full load, PF 0.55 at quarter load (7.5 kW). Fixed capacitor sized for full-load correction to 0.95: find kvar, then net reactive at quarter load and resulting PF sign.
6. Inverter 8 kVA at full 8 kW active output is asked for 3 kvar volt-var support. Options and resulting active power if current limit governs?

## Solutions

1. φ1 = 43.9°, tan ≈ 0.964; φ2 = 18.2°, tan ≈ 0.329. Q_c = 80 × 0.635 ≈ 50.8 kvar. S before = 111 kVA; after = 84.2 kVA.
2. C = 5000/(377 × 48 400) ≈ 274 μF. At 127 V: C = 5000/(377 × 16 129) ≈ 822 μF. Lower voltage needs far more capacitance for same kvar.
3. h = √(12 000/300) = √40 ≈ 6.3. At 480 kvar: h = √25 = 5, resonant with 5th harmonic: more dangerous.
4. True PF = 0.90/√1.16 ≈ 0.836. At THD 100 percent: 0.90/√2 ≈ 0.636.
5. Full load: tan φ1 = 0.75, tan φ2 = 0.329; Q_c = 30 × 0.421 ≈ 12.6 kvar. Quarter load reactive: φ = 56.6°, tan ≈ 1.52, Q_load ≈ 11.4 kvar. Net Q = 11.4 − 12.6 = −1.2 kvar, leading PF: overcorrected at light load, the case for switched steps.
6. No reactive headroom at full active power. Curtail active to √(64 − 9) ≈ 7.42 kW to supply 3 kvar within 8 kVA, or oversize inverter.

## Essay prompts

1. Size displacement correction quantitatively, including target choice, step switching, light-load overcorrection, and resonance with supply inductance. When are detuned banks mandatory?
2. Displacement versus distortion power factor: mechanisms, measurement, and remedies. How do inverter volt-var functions change the correction landscape?
