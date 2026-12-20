# Topic 8 — Measuring Instruments and Household Wiring Safety

A multimeter has two probes and a dial, and using it wrong can destroy the meter, the circuit, or you. An ammeter connected across a battery is a short circuit. A voltmeter connected in series stops the circuit. These are not arbitrary rules to memorise; they follow from what each instrument is inside: a sensitive current meter plus resistors, arranged two ways. This topic derives both arrangements, quantifies how meters disturb the circuits they measure, and then applies the same physics to house wiring: breakers, earthing, residual-current devices, and why 220 V through a wet body is a medical emergency while 220 V in a cable is routine.

## The galvanometer movement

The classic analogue movement, a **galvanometer**, deflects in proportion to current through its coil. A typical movement needs 1.0 mA full-scale and has coil resistance 100 Ω, so full-scale voltage across it is only 0.10 V. Everything else is resistors added around this sensitive core. Digital meters differ inside, but the terminal behaviour you must respect is the same: a voltmeter should draw almost no current, an ammeter should drop almost no voltage.

## Voltmeter: series multiplier, connected in parallel

To measure up to 10 V with that movement, add a series **multiplier** resistor so that 10 V total drives exactly 1.0 mA: total resistance 10/0.001 = 10,000 Ω, so series resistor 10,000 − 100 = 9900 Ω. The voltmeter is connected **in parallel** with the element, across the two points whose voltage difference you want. Its total resistance, here 10 kΩ, is its loading on the circuit: it draws V/10 kΩ from the measured node. Good voltmeters have high resistance; a digital meter typically presents 10 MΩ, drawing 1.2 µA at 12 V, negligible in most circuits but not in high-impedance sensor nodes.

**Worked example 1 — loading error.** A divider of 1.0 MΩ + 1.0 MΩ across 10 V should give 5.0 V at the midpoint. Measure with a 10 MΩ digital meter: the meter parallels the lower 1.0 MΩ, giving (1.0 × 10)/(11) = 0.909 MΩ. Total 1.909 MΩ, midpoint voltage 10 × 0.909/1.909 = 4.76 V. Error about −4.8%. With an old 10 kΩ analogue voltmeter on this circuit the reading would collapse toward zero; the meter becomes the circuit. Rule: meter resistance should be at least 100 times the resistance it bridges for errors under about 1%. Check before trusting a reading in high-resistance circuits.

## Ammeter: parallel shunt, connected in series

To measure up to 1.0 A with the same movement, add a parallel **shunt** resistor that carries almost all the current. At full scale the movement has 0.10 V across it and carries 1.0 mA, so the shunt must carry 0.999 A at 0.10 V: R_shunt = 0.10/0.999 ≈ 0.100 Ω. The ammeter is connected **in series**: break the path and insert it, so the circuit current flows through it. Its total resistance is about 0.10 Ω, dropping 0.10 V at full scale, the **burden voltage**. In a 5 V circuit that burden is 2% and can matter; in a 220 V circuit it is nothing.

> **Misconception:** "A meter just observes; connecting it does not change the circuit." Every meter is a circuit element. A voltmeter is a resistor in parallel; an ammeter is a resistor in series. Usually the disturbance is designed to be small, but in high-resistance or low-voltage circuits it dominates. The reading is the truth about the circuit with the meter attached. Your job is to make those two circuits nearly identical, or correct for the difference.

Never connect an ammeter (or a meter set to current or resistance) across a voltage source. Its resistance is near zero; that is a short circuit, Topic 3, limited only by source internal resistance and the meter's fuse, if it has one. Resistance ranges inject their own test current and must only be used on unpowered, isolated components. Voltage ranges are the safe default: start high, work down.

## Household wiring: the physics of not dying

Brazilian homes are supplied at 127 V or 220 V AC depending on region, 60 Hz. AC analysis comes in a later sprint; the safety physics here uses magnitudes and the DC ideas you own. Three protective ideas, each addressing a different failure.

**Overcurrent protection.** A circuit breaker or fuse in series with the supply opens the circuit when current exceeds its rating, for example 16 A. At 220 V that circuit can deliver up to about 220 × 16 = 3520 W to loads in parallel. The breaker's job is mainly to protect the wiring from overheating and fire when a fault or overload draws excess current, not primarily to protect people: 16 A is hundreds of times a lethal body current. Wire size, breaker rating, and load must match: a breaker too large for thin wire lets the wire become the fuse, inside a wall.

**Earthing (grounding).** Exposed metal cases connect to earth. If a live conductor faults to the case, fault current flows through the earth path, large enough to trip the breaker fast, and the case stays near earth potential meanwhile. Without earthing, the case sits at 220 V waiting for a person to provide the path.

**Residual-current device**, RCD, in Brazil DR (diferencial residual). It compares current leaving on the live conductor with current returning on neutral. In a healthy circuit they are equal, junction rule. If some current leaks through a person or faulty insulation to earth, the difference trips the device, typically at 30 mA, within tens of milliseconds. The RCD is the device that actually protects people against shock; the breaker protects wires against fire. They are complements, not substitutes.

How dangerous is contact? Body resistance varies enormously: dry skin can be 100 kΩ or more, giving 220/100,000 = 2.2 mA, a tingle; wet or broken skin can be near 1 kΩ, giving 220 mA through the body, which can cause ventricular fibrillation and death. Path matters: hand-to-hand or hand-to-foot crosses the chest. Duration matters: RCDs exist to cut duration. Treat every conductor as live until you have measured otherwise with a meter you trust, on the correct range. Capacitors, Topic 7, keep charge after unplugging; measure before touching.

## Calculation exercises

1. A galvanometer: 0.50 mA full-scale, coil 200 Ω. Design a voltmeter for 5.0 V full-scale: find total resistance and series multiplier.
2. Same movement as exercise 1. Design an ammeter for 2.0 A full-scale: find shunt resistance and burden voltage at full scale.
3. A digital voltmeter, 10 MΩ, measures the midpoint of a divider 100 kΩ + 100 kΩ across 12 V. Find true midpoint voltage, measured voltage, and percentage error.
4. An ammeter with resistance 0.20 Ω is inserted in a 6.0 V circuit whose load is 5.8 Ω. Find current with and without the meter, and the percentage change.
5. A 220 V circuit has a 20 A breaker. What maximum total load power does that allow? How many 1100 W heaters is that, and what happens if one more heater is added beyond that number on the same circuit?
6. Estimate body current at 127 V for body resistance 50 kΩ (dry) and 1.0 kΩ (wet). Compare each with a 30 mA RCD trip level and with currents known to be dangerous (above roughly 30–50 mA through the chest sustained is life-threatening).
7. A fault connects 220 V live to an earthed metal case through a fault resistance of 5.0 Ω, earth path resistance negligible. Find fault current and state what the 16 A breaker does. Repeat for fault resistance 100 Ω: what protects then, breaker or RCD, and why?
8. A power-supply capacitor 4700 µF is charged to 160 V and the device is unplugged. Find stored energy. It is discharged through a 1.0 kΩ resistor: find τ and time to fall below 10 V.

## Essay prompts

1. Explain to a shopkeeper, without jargon, why the current meter must be inserted into the wire while the voltage meter touches two points, and why swapping them can destroy the meter.
2. "The breaker protects me from shock." Correct this statement precisely: what does each of breaker, earth, and RCD protect against, and which failure does each one miss?
3. A meter reading is the truth about the circuit with the meter attached. Give two concrete situations, one voltage and one current, where ignoring loading leads to a wrong conclusion, and say how you would detect and correct each.

## Solutions

1. Full-scale coil voltage: 0.00050 × 200 = 0.10 V. Total R for 5.0 V at 0.50 mA: 5.0/0.00050 = 10,000 Ω. Multiplier: 10,000 − 200 = 9800 Ω.
2. Shunt carries 2.0 − 0.0005 ≈ 2.0 A at 0.10 V. R_shunt = 0.10/1.9995 ≈ 0.050 Ω. Burden voltage 0.10 V at full scale.
3. True midpoint 6.0 V. Meter parallels lower 100 kΩ: (100 kΩ × 10 MΩ)/(10.1 MΩ) ≈ 99.0 kΩ. Measured: 12 × 99.0/(100 + 99.0) ≈ 5.97 V. Error about −0.5%. Acceptable here because meter resistance is 100 times the divider resistance.
4. Without meter: I = 6.0/5.8 ≈ 1.034 A. With meter: total 6.0 Ω, I = 1.0 A. Change about −3.3%. The meter's burden voltage is 0.20 V.
5. Maximum power 220 × 20 = 4400 W. Each heater 1100 W draws 5.0 A; four heaters reach 20 A. A third heater on top of two, total 15 A, is fine; a fifth, 25 A, should trip the breaker, correctly, before wiring overheats. (If the question's circuit already has other loads, add them first; the rule is total current.)
6. Dry: 127/50,000 = 2.54 mA, perceptible, below RCD trip. Wet: 127/1000 = 127 mA, far above 30 mA RCD trip and in the lethal range if sustained through the chest. Skin condition changes the answer by a factor of 50; never rely on dry skin.
7. Fault current 220/5.0 = 44 A, well above 16 A; breaker trips quickly, case held near earth meanwhile. With 100 Ω fault: current 2.2 A, breaker does not trip, but 2.2 A leaking to earth is a huge residual current; the RCD trips at 30 mA imbalance. High-resistance faults are exactly the RCD's job.
8. Energy (1/2)CV² = 0.5 × 4700 × 10⁻⁶ × 160² = 0.5 × 0.0047 × 25,600 ≈ 60 J. That is a serious shock and burn hazard. τ = RC = 1000 × 0.0047 = 4.7 s. Time to 10 V: 10 = 160e^(−t/τ), t = τ ln 16 = 4.7 × 2.77 ≈ 13 s. Wait, then measure to confirm; do not trust the calculation alone.

## Summary

A voltmeter is a high resistance in parallel, built with a series multiplier; an ammeter is a low resistance in series, built with a parallel shunt. Both disturb the circuit, by loading or burden, and good measurement keeps or corrects that disturbance. In houses, breakers protect wiring from overcurrent fire, earthing forces fault currents to trip protection and holds cases near earth potential, and a 30 mA RCD protects people by detecting leakage imbalance. Body current at mains voltage ranges from milliamps dry to lethal wet. You can now design basic meter ranges, estimate loading errors, and reason about household protection quantitatively. Forward: AC circuits, where voltage and current oscillate and capacitors and inductors gain frequency-dependent behaviour (node em-circuits-dc, next nodes in the graph).
