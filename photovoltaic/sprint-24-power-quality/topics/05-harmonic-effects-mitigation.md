# Topic 5 — Harmonic Effects, Neutral Currents, and Mitigation

Knowing a spectrum is not the same as knowing what it breaks. Harmonics cause specific, computable damage: neutral conductors overheating in balanced systems that "should" carry no neutral current, transformers derating far below nameplate, capacitor banks resonating and failing, motors vibrating and heating, and metering and protection misreading the waveform. Each effect has a mechanism and a number. Mitigation likewise is a menu with prices: reduce emission at the load, stiffen the source, filter passively or actively, or reconfigure the system so harmonics cancel. This topic works through effects first, because mitigation chosen without a mechanism is shopping, not engineering.

## Triplen harmonics and the neutral

In a balanced three-phase system the fundamental currents sum to zero in the neutral. Harmonic orders that are multiples of three — 3rd, 9th, 15th, the triplens — do not: the 120° phase shift between phases, multiplied by harmonic order 3, becomes 360°, so triplen components in all three phases are in phase with each other and add arithmetically in the neutral. Balanced single-phase loads each drawing I₁ = 20 A with I₃ = 6 A (30 percent) produce a neutral current of 3 × 6 = 18 A from the 3rd alone, nearly the phase fundamental. Add a 9th of 2 A per phase and the neutral carries √(18² + 6²) ≈ 19.0 A RMS. The phase conductors carry √(20² + 6² + 2² + …) ≈ 21 A. The neutral, historically sized smaller than phases on the assumption of balance, can become the hottest conductor in the building while every phase looks normal. Offices full of single-phase electronics are the classic case; the design responses are full-size or oversized neutrals, triplen-reducing transformer connections (delta windings trap triplens in circulation, at the cost of heating the delta), and loads with active power-factor correction that emit little 3rd harmonic in the first place.

## Transformer and motor heating

Transformer losses split into I²R in windings and eddy-current losses in windings and core. Eddy losses grow roughly with the square of harmonic order, because induced EMF scales with frequency. A spectrum with I₃/I₁ = 0.30, I₅/I₁ = 0.20, I₇/I₁ = 0.10 gives an eddy-loss weighting (the idea behind the K-factor) of (1 + 9×0.09 + 25×0.04 + 49×0.01)/(1 + 0.09 + 0.04 + 0.01) = 3.30/1.14 ≈ 2.9: eddy losses nearly triple relative to a sinusoidal current of the same RMS. The transformer must be derated or built as a K-rated unit with conductors and core designed for the spectrum. Motors suffer similarly: harmonic voltages drive harmonic currents through low leakage impedance, producing extra heating, torque pulsations (5th and 7th harmonics interact to produce 6th-harmonic torque ripple, 360 Hz on a 60 Hz system), and vibration. A motor fed from a distorted mini-grid bus may need derating of order 5–10 percent at 5 percent voltage THD; exact figures come from the manufacturer, not from optimism.

## Resonance: when capacitors amplify

A capacitor bank installed for power-factor correction forms a parallel resonance with source inductance at harmonic order

$$ h_r = \sqrt{\frac{S_{sc}}{Q_c}} $$

where S_sc is short-circuit capacity and Q_c the capacitor rating, in consistent units. With S_sc = 1000 kVA and Q_c = 40 kvar, h_r = √25 = 5: the bank resonates exactly at the 5th harmonic, and a modest 5th-harmonic current can produce a large 5th-harmonic voltage, capacitor overcurrent, blown fuses, and bulged cans. This is not exotic; it is arithmetic that must be checked for every bank step, because switching steps moves Q_c and therefore h_r. The standard cure is a detuned bank: a series reactor, commonly 7 percent of the capacitor reactance, moves the tuning to h = 1/√0.07 ≈ 3.78, below the 5th harmonic, so the branch is inductive at 5th and above and cannot parallel-resonate there. Detuning also raises capacitor voltage by the factor 1/(1 − 0.07) ≈ 1.075, which the capacitor rating must accommodate.

## Mitigation menu, with mechanisms

At the load: active power-factor correction in power supplies (current THD from 70 percent down to under 10 percent is routine), line reactors or DC-link chokes on drives (a 3–5 percent reactor commonly cuts drive current THD from about 80 percent to 35–45 percent), and multi-pulse or active-front-end drives for large loads. At the system level: passive tuned filters (a series LC branch tuned near the 5th or 7th, providing a low-impedance path that diverts that harmonic from the source; cheap per ampere, but fixed, and they interact with network changes), active harmonic filters (a power-electronic current source injecting the negative of the measured harmonic current; flexible, compensates several orders and reactive power, costs more per ampere), and simply stiffening the source — a larger transformer or shorter feeder reduces voltage distortion for the same harmonic current, per Topic 4.

Sizing an active filter is spectrum arithmetic: it must inject the harmonic RMS current, √(ΣI_h²), plus any reactive current assigned to it, combined in quadrature if both duties are simultaneous. A load with I₁ = 100 A and THD_I = 35 percent needs 35 A of harmonic compensation; adding 30 A of reactive support raises the filter rating to √(35² + 30²) ≈ 46 A. Specify the duty completely or the filter saturates on the first hot afternoon.

PV inverters enter this picture twice. As emitters, modern units are clean at rated power but current THD percentage rises at low output (the absolute harmonic current falls more slowly than fundamental), so a 5 percent THD specification at full power may be 10 percent at 10 percent power while contributing little absolute distortion. As mitigators, some inverters offer harmonic compensation or reactive support as configured functions — useful, but only within the same P² + Q² ≤ S² circle and current limits as everything else in this sprint.

> **Misconception:** Adding capacitor banks fixes power factor, full stop. Capacitors correct displacement factor only, leave distortion untouched, and can resonate with source inductance at a harmonic frequency, amplifying the very distortion they were meant to ignore. Every bank needs a resonance check at every switching step.

## Worked examples

**Example 1 — Neutral current.** Balanced phases each carry I₁ = 30 A, I₃ = 9 A, I₅ = 5 A, I₉ = 1.5 A. Phase RMS = √(900 + 81 + 25 + 2.25) ≈ 31.8 A. Neutral carries only triplens, tripled: 3rd contributes 27 A, 9th contributes 4.5 A, total √(27² + 4.5²) ≈ 27.4 A. The neutral carries 86 percent of phase current in a perfectly balanced system.

**Example 2 — Resonance check.** A point of connection has S_sc = 800 kVA. A proposed bank is 50 kvar in two 25 kvar steps. Step 1: h_r = √(800/25) ≈ 5.66. Step 2 (both in): h_r = √(800/50) = 4.0. Neither sits exactly on the 5th, but step 1 at 5.66 is close enough to amplify 5th and 7th somewhat; detuned reactors or a different step size are warranted. Had the bank been a single 32 kvar unit, h_r = √25 = 5.0 exactly — the worst choice.

**Example 3 — Active filter sizing.** A workshop load draws I₁ = 80 A, THD_I = 40 percent, displacement factor 0.90. Harmonic current = 0.40 × 80 = 32 A. Reactive current at fundamental = I₁ sin φ₁ = 80 × √(1 − 0.81) ≈ 80 × 0.436 ≈ 34.9 A. Full compensation of both needs √(32² + 34.9²) ≈ 47.3 A of filter rating; harmonic-only compensation needs 32 A and leaves displacement to capacitors (detuned, per above).

## Exercises

1. Balanced phases each draw I₁ = 25 A with I₃ = 10 A and I₉ = 2 A. Find phase RMS current and neutral RMS current.
2. A spectrum has I₃/I₁ = 0.40, I₅/I₁ = 0.15. Compute the eddy-loss weighting (1 + Σh²(I_h/I₁)²)/(1 + Σ(I_h/I₁)²) and state the implication for a standard transformer.
3. S_sc = 600 kVA at a bus. Find h_r for capacitor banks of 24 kvar and 60 kvar. Which is more dangerous if the load emits strong 5th harmonic, and why?
4. A detuned bank uses a 5.67 percent reactor. Find its tuning harmonic order and the capacitor voltage rise factor.
5. A load draws I₁ = 50 A, THD_I = 30 percent. Size an active filter for harmonic compensation only, then for harmonics plus 20 A of reactive support.
6. A drive's current THD falls from 80 percent to 40 percent when a line reactor is added, at I₁ = 40 A. Find harmonic RMS current before and after, and the reduction in I² heating in the supply cable.

## Solutions

1. Phase RMS = √(625 + 100 + 4) = √729 = 27 A. Neutral: 3rd gives 30 A, 9th gives 6 A, total √(900 + 36) ≈ 30.6 A — larger than the phase current.
2. Numerator: 1 + 9×0.16 + 25×0.0225 = 1 + 1.44 + 0.5625 ≈ 3.00. Denominator: 1 + 0.16 + 0.0225 ≈ 1.18. Weighting ≈ 2.54. Eddy losses are about two and a half times the sinusoidal value at the same RMS current; the transformer needs derating or a K-rating matched to the spectrum.
3. h_r = √(600/24) = √25 = 5.0 for 24 kvar — exactly on the 5th harmonic, the dangerous case. For 60 kvar, h_r = √10 ≈ 3.16, below the 5th; 5th-harmonic amplification is not expected from parallel resonance, though the 3rd deserves a check.
4. Tuning order h = 1/√0.0567 ≈ 4.20. Voltage rise factor = 1/(1 − 0.0567) ≈ 1.060, so capacitors see about 6 percent above bus voltage and must be rated accordingly.
5. Harmonic current = 0.30 × 50 = 15 A. With 20 A reactive added in quadrature: √(225 + 400) = 25 A rating.
6. Before: 0.80 × 40 = 32 A harmonic; total RMS = √(1600 + 1024) ≈ 51.2 A. After: 16 A harmonic; total RMS = √(1600 + 256) ≈ 43.1 A. I² heating ratio = 2624/1856 ≈ 1.41, so the reactor cuts cable heating by about 29 percent.

## Essay prompts

1. A building's neutral conductor overheats while phase currents are balanced and within rating. Develop the diagnosis quantitatively, then compare three remedies — oversized neutral, delta-connected transformer, load-level correction — on cost, losses, and what each does to the rest of the system.
2. Compare passive tuned filters, detuned capacitor banks, and active filters for a mini-grid with growing nonlinear load. Address resonance risk, behaviour as the network changes, losses, and failure modes.
