# Topic 5 — Three-Phase Systems: Wye, Delta, and Power

Three-phase power is the backbone of generation, transmission, and industrial supply because it delivers constant instantaneous power with balanced loads, uses conductor material efficiently, and creates rotating magnetic fields that make simple, rugged motors possible. Three sinusoids separated by 120° share a neutral in wye connection or form a loop in delta. The √3 relations between line and phase quantities, and the √3 in the power formula, follow from phasor geometry and must become reflexes.

## Wye and delta connections

In wye (star, Y), each phase winding or load connects between a line conductor and common neutral. Phase voltage V_{ph} is line-to-neutral; line voltage V_L between two lines is the phasor difference of two phase voltages 120° apart, magnitude √3 V_{ph}. Line current equals phase current. In delta (Δ), phases connect line-to-line in a triangle. Phase voltage equals line voltage; line current is √3 times phase current. Balanced three-phase power either way is

$$ P = √3 V_L I_L cos φ = 3 V_{ph} I_{ph} cos φ $$

with φ the phase angle between phase voltage and phase current. Reactive and apparent power follow with sin φ and magnitude respectively: Q = √3 V_L I_L sin φ, S = √3 V_L I_L.

Brazilian low-voltage three-phase is commonly 220/380 V (phase/line) or 127/220 V depending on region. A motor nameplated 380 V delta / 660 V wye, or 220 V delta / 380 V wye, illustrates dual-voltage connection: the same windings reconnected for different supplies, with star-delta starting reducing inrush current by applying wye connection during acceleration.

## Why three phases win

Instantaneous power in balanced three-phase load is constant, not pulsating at twice frequency as single-phase. Motors produce smooth torque; generators experience constant mechanical load; DC supplies rectified from three phases ripple less. Conductor economy: transmitting given power at given line voltage and power factor, three-phase uses three conductors carrying I = P/(√3 V_L cos φ), against single-phase two conductors carrying P/(V cos φ). For equal total conductor material and losses, three-phase transmits more power or over longer distance. Rotating field: three windings displaced 120° in space fed by currents 120° apart in time produce a field rotating at synchronous speed, the basis of induction and synchronous machines without commutators or starting capacitors.

Phase sequence — the order in which phases peak, ABC or ACB — decides motor rotation direction. Swapping any two lines reverses rotation. Phase-sequence meters and inverter settings verify order before connecting rotation-sensitive loads such as pumps and compressors.

## Balanced and unbalanced operation

Balanced loads draw equal currents 120° apart; neutral current sums to zero and neutral conductor can be smaller in some industrial designs, though harmonic currents change that conclusion (Topic 6). Unbalanced single-phase loads on a three-phase supply draw neutral current and cause voltage imbalance through source impedance. Motors suffer disproportionately: small voltage imbalance creates large current imbalance and heating, because negative-sequence impedance is low. Standards limit voltage unbalance to a few percent; distributing single-phase loads evenly across phases is design work with measurable consequences.

Three-phase inverters inject balanced currents by control, or deliberately unbalanced currents to support phases independently in some hybrid designs with per-phase backup. Utility rules limit imbalance from single-phase generators on three-phase networks, capping single-phase inverter size or requiring three-phase connection above thresholds.

## Measurement

Three-phase power measurement uses two wattmeters in three-wire systems (Aron connection) or three in four-wire systems; modern meters sample all phases. Current transformers scale large currents for metering and protection, with ratio and phase errors specified by accuracy class. Energy metering for distributed generation records import and export separately, the basis of net-metering compensation in Brazil.

Transformer connections use wye and delta combinations — Dyn, Yyn, and others — to manage neutral availability, harmonic circulation, fault levels, and phase shift between voltage levels. Delta windings trap triplen harmonic currents internally, protecting upstream networks at the cost of winding heating that design must accommodate. Vector group notation on nameplates encodes connection and phase displacement, essential when paralleling transformers or coordinating protection.

Fault levels in three-phase systems depend on connection and earthing: three-phase faults draw maximum current, single-phase-to-earth faults depend on neutral earthing impedance, and protection must detect the minimum fault while withstanding the maximum. Switchgear ratings, cable thermal withstand, and arc-flash assessment all start from fault-current calculations that sequence networks organise.

Inverter three-phase output quality includes phase balance under unbalanced load or grid voltage, per-phase current limits in hybrid backup mode, and behaviour when one phase is heavily loaded. Specifications should state whether rated power is available per phase independently or only balanced, a distinction that decides whole-home backup success.

Phase rotation and balance checks belong in commissioning of every three-phase installation: rotation meter or inverter indication, phase voltages and currents under load, neutral current, and thermal inspection of terminations. Ten minutes of measurement prevents reversed pumps, overloaded phases, and hot neutrals that otherwise announce themselves as failures.

Unbalanced three-phase inverter backup deserves explicit specification: per-phase rating, neutral current capability, and behaviour with single-phase motor loads decide real usefulness.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** Three-phase power is simply three single-phase systems and the √3 is a fudge factor. Constant instantaneous power, rotating fields, and conductor economy are emergent properties of 120° displacement; √3 is exact phasor geometry. Treating phases independently misses neutral behaviour, imbalance effects, and motor physics.

## Worked examples

**Example 1 — Motor supply.** Motor 15 kW shaft, efficiency 90 percent, power factor 0.85, supply 380 V three-phase. Electrical input = 16.7 kW. Line current = 16 700/(√3 × 380 × 0.85) ≈ 29.8 A. Apparent power ≈ 19.6 kVA.

**Example 2 — Wye/delta currents.** Balanced load impedance per phase 22 Ω resistive. Wye on 380 V line: phase voltage 220 V, phase/line current 10 A, power = 3 × 220 × 10 = 6.6 kW. Same impedances in delta on 380 V: phase voltage 380 V, phase current 17.3 A, line current 30 A, power = 3 × 380 × 17.3 ≈ 19.7 kW, three times wye power. Connection choice is a power and current decision.

**Example 3 — Conductor comparison.** Transmit 30 kW at power factor 0.95. Single-phase 220 V: I ≈ 143 A in two conductors. Three-phase 380 V: I = 30 000/(√3 × 380 × 0.95) ≈ 48 A in three conductors. Total conductor ampacity burden falls from 286 A-conductors to 144, roughly half, before neutral considerations.

## Exercises

1. Balanced load 24 kW at PF 0.88, 380 V three-phase. Find line current, apparent and reactive power.
2. Wye load phase voltage 127 V, phase current 20 A, PF 0.9. Find line voltage, line current, total power.
3. Delta load line voltage 220 V, phase impedance 11 Ω resistive. Find phase current, line current, total power.
4. Same three 33 Ω resistors: power in wye on 380 V line, then delta on 380 V line. Ratio?
5. Transmit 18 kW PF 0.92: current single-phase 220 V versus three-phase 380 V.
6. Voltage imbalance: phase voltages 220, 214, 226 V. Average and maximum deviation percentage. Why do motors object?

## Solutions

1. S = 24/0.88 ≈ 27.3 kVA. I = 27 300/(√3 × 380) ≈ 41.4 A. Q = √(27.3² − 24²) ≈ 13.0 kvar.
2. Line voltage = 127√3 ≈ 220 V. Line current = phase current = 20 A. P = 3 × 127 × 20 × 0.9 ≈ 6.86 kW.
3. Phase current = 220/11 = 20 A. Line current = 20√3 ≈ 34.6 A. Power = 3 × 220 × 20 = 13.2 kW.
4. Wye: phase voltage 220 V, current 6.67 A, power = 3 × 220 × 6.67 ≈ 4.4 kW. Delta: phase voltage 380 V, phase current 11.5 A, power ≈ 13.2 kW. Ratio 3.
5. Single-phase I = 18 000/(220 × 0.92) ≈ 88.9 A. Three-phase I = 18 000/(√3 × 380 × 0.92) ≈ 29.7 A.
6. Average 220 V; deviations 0, −2.7, +2.7 percent. Negative-sequence currents several times the voltage imbalance percentage heat motor windings and reduce torque.

## Essay prompts

1. Derive √3 line/phase relations and three-phase power from phasor geometry. Why do balanced three-phase systems deliver constant instantaneous power and rotating fields?
2. Wye versus delta in distribution, motors, and inverter connection: voltages, currents, neutral availability, starting methods, and imbalance behaviour.
