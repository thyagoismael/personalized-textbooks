# Topic 5 — Energy Stored in a Capacitor, and Energy Density

A charged capacitor bank in a pulsed-power laboratory is treated like a loaded weapon: barriers, discharge sticks, warning lights. A 10 mF bank at 1000 V stores 5000 J, comparable to a rifle bullet's kinetic energy, releasable in microseconds. The same physics at smaller scale fires a camera flash, welds studs, forms metal with magnetic pulses, and keeps a computer's memory alive through a power flicker. This topic computes that stored energy three equivalent ways, locates it in the electric field, and uses it to find the force between plates. Energy methods will then do work in Topic 7 that force calculations cannot easily do.

## Derivation: charging against a rising voltage

Charge a capacitor gradually. When charge q already sits on the plates, the voltage is v = q/C. Moving the next small charge dq from the negative plate to the positive plate requires work dW = v dq = (q/C) dq. Integrate from q = 0 to q = Q:

$$ U = \int_0^Q (q/C)\,dq = Q^2/(2C) $$

Using Q = CV, three equivalent forms:

$$ U = Q^2/(2C) = \tfrac{1}{2} QV = \tfrac{1}{2} C V^2 $$

The factor ½ is the average voltage during charging: voltage rises linearly from 0 to V, so average is V/2, and work is Q times average voltage. Forget the ½ and every energy answer doubles. Choose the form matching what is fixed: Q fixed (isolated capacitor, geometry changing) use Q²/(2C); V fixed (battery connected) use ½CV². Choosing wrongly in a changing-geometry problem reverses conclusions, as Topic 7 shows.

> **Misconception:** "The battery does work QV charging the capacitor, so stored energy is QV." A fixed-voltage battery does do work QV. Only half is stored; the other half becomes heat in the charging resistor (or radiation and spark energy), regardless of the resistance value. Smaller resistance means larger current for shorter time; the integral of I²R over the charging transient is ½CV² either way. Energy conservation is satisfied; the naive identification of battery work with stored energy is what fails.

That result surprises everyone once. It also has a practical face: charging capacitor banks through resistors wastes half the energy as heat. Switch-mode chargers that ramp voltage gradually avoid most of that loss, which is why efficient flash and defibrillator chargers are switching converters, not a battery and a resistor.

## Energy density: energy lives in the field

For parallel plates, C = ε₀A/d and V = Ed, so U = ½(ε₀A/d)(Ed)² = ½ε₀E² × (Ad). The factor Ad is the volume between plates. Energy per unit volume, the **energy density** u, is

$$ u = \tfrac{1}{2} \varepsilon_0 E^2 \qquad \text{(vacuum)} $$

This is a general result, not only for plates: wherever an electric field E exists in vacuum, energy density ½ε₀E² is stored there, and total energy is the volume integral of u. It resolves the bookkeeping question of where capacitor energy is: not "on the charges" in any useful local sense, but in the field occupying the gap (and fringing region). When the capacitor discharges, the field collapses and its energy flows out through the circuit.

Numbers discipline intuition. In air at breakdown, E = 3.0 × 10⁶ V/m, u = ½ × 8.85 × 10⁻¹² × 9.0 × 10¹² ≈ 40 J/m³. Forty joules in a cubic metre of maximally stressed air. A litre of it holds 0.040 J. Electrostatic energy density is low compared with chemical fuels (petrol is about 3 × 10¹⁰ J/m³) or even a stretched spring. Capacitors win on power — release speed — not on energy per volume. Supercapacitors and dielectrics improve u by raising permittivity and breakdown field (u_max = ½κ ε₀E_max², Topic 7), but the gap to chemistry remains orders of magnitude. Anyone selling a capacitor as a petrol replacement owes you this calculation.

## Force between plates from energy

Opposite plates attract. Find the force by energy: at fixed Q (isolated), U = Q²/(2C) = Q²d/(2ε₀A). Increasing separation by dd increases U, so an external agent must do work F dd = dU, giving attraction magnitude

$$ F = Q^2/(2\varepsilon_0 A) = \tfrac{1}{2}\varepsilon_0 A E^2 = uA $$

The last form says the attractive pressure between plates equals the energy density u, in pascals (J/m³ = N/m²). Note the factor ½ relative to naive Q × E_total: each plate sits in the field of the other plate only, which is σ/(2ε₀), half the total field between them. A charge does not exert force on itself. Both derivations agree; the energy route is harder to get wrong.

Example: plates A = 0.010 m², E = 1.0 × 10⁶ V/m. u = ½ × 8.85 × 10⁻¹² × 10¹² ≈ 4.4 J/m³. F = uA ≈ 0.044 N, about the weight of 4.5 grams. Electrostatic forces at laboratory scale are small unless area or field is large — which is why electrostatic motors are micro-scale devices (MEMS) where small gaps give large fields at low voltage, and why dust attraction, though weak, still wins against gravity for tiny particles whose weight is smaller still.

## Comparing storage technologies honestly

A 100 μF flash capacitor at 300 V stores U = ½ × 100 × 10⁻⁶ × 90,000 = 4.5 J. A defibrillator storing 200 J might use 100 μF at 2000 V: ½ × 10⁻⁴ × 4.0 × 10⁶ = 200 J. Voltage is the lever: U grows as V², so high-voltage design dominates pulsed power, with insulation as the price. A phone battery stores roughly 10 Wh = 36,000 J. A 1 F supercapacitor at 2.7 V stores ½ × 2.7² ≈ 3.6 J, ten thousand times less. Capacitors bridge milliseconds to seconds; batteries bridge hours. Confusing those roles is a category error this topic's numbers prevent.

Safety follows from the same formula. Even after equipment is unplugged, a capacitor holds U until discharged. Service procedure: discharge through a resistor (not a screwdriver short, which can damage plates and weld tips), then verify with a meter. Dielectric absorption (Topic 6) can make a discharged capacitor regain some voltage, so large banks are stored with shorting straps.

## Worked checks

**Check 1 — three forms agree.** C = 10 μF, V = 100 V. Q = 1.0 mC. U = ½CV² = ½ × 10 × 10⁻⁶ × 10,000 = 0.050 J. Also ½QV = ½ × 0.0010 × 100 = 0.050 J. Also Q²/(2C) = 10⁻⁶/(2.0 × 10⁻⁵) = 0.050 J. Three routes, one answer.

**Check 2 — energy density route.** Plates A = 0.020 m², d = 1.0 mm, V = 1000 V. E = 10⁶ V/m, u ≈ 4.4 J/m³, volume = 2.0 × 10⁻⁵ m³, U = u × volume ≈ 8.9 × 10⁻⁵ J. Direct: C = ε₀A/d ≈ 1.77 × 10⁻¹⁰ F, U = ½CV² = ½ × 1.77 × 10⁻¹⁰ × 10⁶ ≈ 8.9 × 10⁻⁵ J. Agreement confirms u = ½ε₀E² and the plate formula are the same physics.

**Check 3 — sharing loss.** Topic 1's sharing: C₁ = 10 pF at 100 V, U_initial = ½ × 10 × 10⁻¹² × 10,000 = 5.0 × 10⁻⁸ J. After connecting 30 pF uncharged, V = 25 V, total C = 40 pF, U_final = ½ × 40 × 10⁻¹² × 625 = 1.25 × 10⁻⁸ J. Three quarters of the energy became heat/radiation in the connection. Charge was conserved; energy was not, because the process is irreversible. No resistance value changes the total loss, only its duration.

## Calculation exercises

1. A 47 μF capacitor is charged to 25 V. Find Q and U.
2. A capacitor stores 2.0 J at 400 V. Find C and Q.
3. A 1.0 nF capacitor carries Q = 2.0 μC. Find V and U, using the Q-form.
4. Flash capacitor: 120 μF at 330 V. Find U and Q. If discharge takes 1.0 ms, estimate average power during discharge.
5. Defibrillator: need U = 150 J with C = 80 μF. Find required V.
6. Plates A = 0.050 m², d = 2.0 mm, V = 2000 V in air. Find E, u, U by density, and check with ½CV².
7. Isolated parallel plates, fixed Q: separation doubles. State factors for C, V, U, and plate attraction force F. Who does work, and where does it go?
8. A supercapacitor bank: ten 100 F, 2.7 V cells in series. Find bank capacitance, maximum voltage, and stored energy at full voltage. Compare energy with a 10 Wh phone battery.

## Essay prompts

1. Explain the missing half in resistor charging: battery work QV, stored ½QV. Where is the rest, why does resistance value not change the total, and how do efficient chargers avoid the loss?
2. "Energy is stored on the plates." Argue for the field picture using u = ½ε₀E², fringing fields, and discharge. What prediction does the field picture make that the plate picture does not?
3. A vendor claims a capacitor device will replace a car fuel tank. Refute or qualify with energy-density numbers: petrol about 3 × 10¹⁰ J/m³, air-gap capacitor at breakdown about 40 J/m³. What roles remain for capacitors in vehicles?

## Solutions

1. Q = 47 × 10⁻⁶ × 25 ≈ 1.2 mC. U = ½ × 47 × 10⁻⁶ × 625 ≈ 0.015 J.
2. C = 2U/V² = 4.0/160,000 = 2.5 × 10⁻⁵ F = 25 μF. Q = CV = 10 mC. Check ½QV = ½ × 0.010 × 400 = 2.0 J.
3. V = Q/C = 2.0 × 10⁻⁶/1.0 × 10⁻⁹ = 2000 V. U = Q²/(2C) = 4.0 × 10⁻¹²/(2.0 × 10⁻⁹) = 2.0 × 10⁻³ J.
4. U = ½ × 120 × 10⁻⁶ × 330² ≈ 6.5 J. Q = 120 × 10⁻⁶ × 330 ≈ 40 mC. Average power ≈ 6.5 J/0.0010 s = 6500 W during the flash. Peak power is higher; charging power was watts. That ratio is the device's purpose.
5. V = √(2U/C) = √(300/(80 × 10⁻⁶)) = √(3.75 × 10⁶) ≈ 1900 V.
6. E = 2000/0.0020 = 1.0 × 10⁶ V/m. u = ½ε₀E² ≈ 4.4 J/m³. Volume = 0.050 × 0.0020 = 1.0 × 10⁻⁴ m³. U ≈ 4.4 × 10⁻⁴ J. Check: C = ε₀A/d ≈ 2.2 × 10⁻¹⁰ F; ½CV² = ½ × 2.2 × 10⁻¹⁰ × 4.0 × 10⁶ ≈ 4.4 × 10⁻⁴ J.
7. C halves, V doubles, U = Q²/(2C) doubles. F = Q²/(2ε₀A) unchanged (Q, A fixed). External agent pulling plates apart does work; it becomes field energy in the larger gap volume at unchanged u.
8. Series: C_bank = 100/10 = 10 F, V_max = 27 V. U = ½ × 10 × 27² ≈ 3600 J = 1.0 Wh. Phone battery 10 Wh = 36,000 J, ten times more, in far less volume. Capacitors complement batteries; they do not replace them for bulk energy.

## Summary

Stored energy is U = Q²/(2C) = ½QV = ½CV², the ½ coming from charging against rising voltage. Battery work through a resistor is QV, half lost as heat. Energy resides in the field with density u = ½ε₀E² in vacuum, and plate attraction pressure equals u. Electrostatic energy density is small; capacitors deliver power, not bulk energy. You can now compute stored energy in any form, use density and volume, and derive plate force without factor-of-two errors. Forward: Topic 6 fills the gap with a dielectric, where polarisation changes C, E, and u in ways that must be tracked at fixed Q or fixed V.
