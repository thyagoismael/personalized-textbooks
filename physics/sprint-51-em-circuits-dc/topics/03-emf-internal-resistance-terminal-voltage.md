# Topic 3 — EMF, Internal Resistance, and Terminal Voltage

Crank a car engine and the dashboard lights dim. The battery reads about 12.6 V with everything off, yet during cranking its terminal voltage can fall near 9–10 V. The battery did not suddenly become a 9 V battery. Something inside it drops voltage when large current flows. That something is internal resistance, and modelling it turns a battery from an idealised voltage label into a device you can calculate with: starting, charging, short circuits, and why a weak battery fails under load while testing fine at rest.

## EMF: energy per charge supplied by the source

**Electromotive force**, EMF, written in many books as a script E; in this sprint we write it as ε (epsilon). EMF is the energy per unit charge that a source supplies, converting chemical, mechanical, or light energy into electrical energy. Unit: volt, J/C, same as voltage, but it is not a force and it is not exactly a terminal voltage. A 12 V battery ideally does 12 J of work on each coulomb it pushes through itself from its negative terminal to its positive terminal, inside the battery.

An ideal source would maintain terminal voltage equal to ε at any current. Real sources do not. The standard model is an ideal EMF ε in series with an **internal resistance** r, representing the electrolyte, plates, contacts, and chemistry that oppose current inside the source itself. Everything outside, the load, is R. The loop current is then:

$$ I = \varepsilon/(R + r) $$

The **terminal voltage** V_t, the voltage actually available at the terminals, is what remains after the internal drop:

$$ V_t = \varepsilon - Ir = IR $$

Both forms say the same thing. With no current drawn, I = 0 and V_t = ε: open-circuit voltage equals EMF. That is why a rested battery's voltage tells you its state of charge. Under load, V_t falls below ε by Ir. If current is forced backwards through the source, charging it, the sign flips: V_t = ε + Ir, and the charger must exceed ε to push charge in.

**Worked example 1 — cranking.** A car battery has ε = 12.6 V and r = 0.020 Ω. The starter draws 150 A. Terminal voltage: V_t = 12.6 − 150 × 0.020 = 12.6 − 3.0 = 9.6 V. Power delivered to the starter: P = V_t I = 9.6 × 150 = 1440 W. Power wasted inside the battery: I²r = 150² × 0.020 = 450 W. Total chemical power: εI = 12.6 × 150 = 1890 W, and 1440 + 450 = 1890, so energy balances. Efficiency at this operating point is 1440/1890 ≈ 76%. Checks: units V × A = W. Limiting case r → 0 gives V_t → ε and 100% efficiency, the ideal source. The large internal heating also explains why long cranking damages batteries and why cables and terminals must be clean: extra contact resistance adds to r and steals voltage exactly where current is largest.

## Short circuit and maximum power

If the load resistance is zero, a short circuit, current is limited only by r:

$$ I_sc = \varepsilon/r $$

For the car battery, I_sc = 12.6/0.020 = 630 A. That current heats wires, welds tools to terminals, and can boil electrolyte. A small AA cell with ε = 1.5 V and r = 0.15 Ω gives I_sc = 10 A: enough to make a wire in your pocket dangerously hot, which is why loose cells and keys do not belong together. Internal resistance is the only thing standing between a source and destructive current, and for large batteries it is very small.

A different question: what load extracts maximum power from a source with fixed ε and r? Power to the load is P = I²R = ε²R/(R + r)². This is maximum when R = r, giving P_max = ε²/(4r), terminal voltage ε/2, and efficiency only 50%, because half the power heats the source. Maximum power transfer matters for signals, antennas, and sensors, where the source is weak and you want every microwatt. It is a terrible strategy for power distribution, where efficiency matters and you want R much larger than r, so almost all voltage reaches the load. Knowing which regime you are in is an engineering decision, not a formula to apply blindly.

**Worked example 2 — finding r from two measurements.** A battery reads 12.8 V open-circuit. Connected to a load drawing 5.0 A, terminals read 11.8 V. Then ε = 12.8 V and Ir = 12.8 − 11.8 = 1.0 V, so r = 1.0/5.0 = 0.20 Ω. This two-measurement method is how you test a battery under load. A battery can show a healthy open-circuit voltage and still have large r from age or sulfation; it will run a lamp but fail a starter. Voltage at rest is necessary information, not sufficient.

## Sources are not only batteries

A solar panel, a generator, a bench power supply, and a wall outlet all fit the same model over some range: an EMF behind an effective internal resistance or impedance. A good bench supply has tiny effective r because electronics regulate the output, until current limit kicks in and the model changes abruptly. A solar panel is stranger: its current is roughly fixed by sunlight over much of its range, so the simple ε-plus-r model is only a local approximation near one operating point. The model is a tool with a domain. State the domain when you use it.

> **Misconception:** "A 12 V battery always puts 12 V on whatever is connected to it." No. 12 V is approximately its EMF, the open-circuit value. Terminal voltage is ε − Ir and depends on the current the load draws. Heavy load, lower terminal voltage. Short circuit, terminal voltage near zero while current is maximum. The label is a starting point for calculation, not a guarantee.

## Charging, signs, and energy bookkeeping

When charging, current enters the positive terminal. The charger voltage must exceed ε by Ir plus any cable drops. Energy flow reverses: electrical energy becomes chemical energy, minus I²r heating. The same bookkeeping works in every case if you are careful with signs: power supplied by the EMF is εI with I defined in the discharging direction; power dissipated in any resistance is I²R, always positive, always heat. If your energy balance does not close, you have made an arithmetic or sign error. Use that as a routine check, as in worked example 1.

Aging raises r and lowers usable ε under load. Cold raises r too, which is why a marginal battery fails on the coldest morning, exactly when the engine oil is thickest and the starter needs most current. Two effects compound. Good troubleshooting separates them: measure open-circuit voltage, measure voltage under a known load, compute r, compare with the value the job requires.

## Calculation exercises

1. A source with ε = 9.0 V and r = 1.0 Ω feeds R = 8.0 Ω. Find I and V_t.
2. A battery ε = 12 V, r = 0.50 Ω delivers 4.0 A. Find V_t, power to the load, and power wasted internally.
3. Open-circuit voltage is 12.8 V. Under a 5.0 A load the terminals read 11.8 V. Find r. What terminal voltage would a 20 A load produce, if r stays constant?
4. A source ε = 12 V, r = 2.0 Ω. Find the load R for maximum power transfer, that maximum power, and the efficiency then.
5. A charger at 14.4 V is connected to a battery ε = 12.0 V, r = 0.10 Ω, neglecting cable resistance. Find the charging current and the internal heating power. Why is this current a problem in practice?
6. An AA cell: ε = 1.5 V, r = 0.15 Ω. Find short-circuit current. Find V_t and I when connected to R = 1.35 Ω.
7. A load R = 11.5 Ω is fed by ε = 12 V, r = 0.50 Ω. Find I, V_t, and efficiency. Compare with exercise 4: why is efficiency high here but power not maximal?
8. Two identical batteries, each ε = 6.0 V, r = 0.30 Ω, are connected in series aiding, feeding R = 5.4 Ω. Find total ε, total r, I, and V_t of the combination. (Series sources add EMFs and internal resistances.)

## Essay prompts

1. A battery tests 12.6 V at rest but the car will not crank. Explain to the owner, with the internal-resistance model, what test you would do next and what result would condemn the battery versus the cables.
2. Maximum power transfer wastes half the power inside the source. Give one situation where that trade is correct and one where it would be incompetent. What quantity decides?
3. "Internal resistance" is a model, not a little resistor you can find inside the battery. What does the model capture correctly, and where would you expect it to fail for a real electrochemical cell?

## Solutions

1. I = 9.0/(8.0 + 1.0) = 1.0 A. V_t = IR = 8.0 V. Check: ε − Ir = 9.0 − 1.0 = 8.0 V.
2. V_t = 12 − 4.0 × 0.50 = 10 V. Load power = V_t I = 40 W. Internal: I²r = 16 × 0.50 = 8.0 W. Total εI = 48 W. Balances.
3. r = (12.8 − 11.8)/5.0 = 0.20 Ω. At 20 A: V_t = 12.8 − 20 × 0.20 = 8.8 V.
4. R = r = 2.0 Ω. I = 12/4.0 = 3.0 A. P_max = I²R = 9.0 × 2.0 = 18 W. Also ε²/(4r) = 144/8 = 18 W. Efficiency 50%.
5. Charging current = (14.4 − 12.0)/0.10 = 24 A. Heating I²r = 576 × 0.10 ≈ 58 W inside the battery. In practice that current is far too high for a small battery: gassing, heat, plate damage. Real chargers limit current; the simple model shows why they must.
6. I_sc = 1.5/0.15 = 10 A. With R = 1.35 Ω: I = 1.5/1.50 = 1.0 A, V_t = 1.35 V.
7. I = 12/12.0 = 1.0 A. V_t = 11.5 V. Load power 11.5 W, total 12 W, efficiency ≈ 96%. Here R is much larger than r, so little voltage is lost internally; but current is small, so total power is below the maximum possible. Efficiency and maximum power are different goals.
8. Total ε = 12 V, total r = 0.60 Ω. I = 12/(5.4 + 0.60) = 2.0 A. V_t = IR = 10.8 V.

## Summary

EMF ε is energy per charge supplied by a source. A real source is modelled as ε in series with internal resistance r, giving I = ε/(R + r) and terminal voltage V_t = ε − Ir. Open-circuit voltage equals ε; short-circuit current is ε/r; maximum load power occurs at R = r with 50% efficiency. You can now predict voltage sag under load, measure r from two readings, and judge charging and starting problems quantitatively. Forward: Topic 4 combines loads in series and parallel, which sets the R that this source sees (node em-circuits-dc).
