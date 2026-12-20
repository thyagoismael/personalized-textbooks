# Topic 2 — Resistance, Resistivity, and Ohm's Law

Take a 20 m roll of copper wire, cross-section 1.5 mm², the size used in house lighting circuits. Connect a 12 V battery across its ends. How much current flows? Not infinite current, and not zero: the wire itself resists. This topic turns that resistance into a number you can compute from the material and the geometry, before you ever build the circuit. That predictability is the difference between wiring by trial and wiring by design.

## Voltage first, briefly

**Voltage**, or potential difference, between two points is the energy transferred per unit charge moving between them. One volt is one joule per coulomb: 1 V = 1 J/C. If 2 C of charge falls through a potential drop of 12 V, it gives up 24 J, which becomes heat, light, motion, or stored energy depending on the device. Voltage is always between two points. Saying "the voltage at this wire" is shorthand for voltage relative to some reference, usually ground or the other terminal. Current flows through things; voltage appears across things. Keeping that grammar straight prevents a large class of errors.

## Ohm's law and resistance

For many materials at fixed temperature, the current through a device is proportional to the voltage across it:

$$ V = IR $$

**Resistance** R is the ratio V/I, measured in ohms, Ω, where 1 Ω = 1 V/A. A resistor is a component built to have a specified, stable R. **Ohm's law** is the statement that R is constant, independent of V and I. It is not a law of nature like charge conservation. It is an empirical property of metals and many other materials over a useful range. A diode, an LED, a gas discharge, and a hot filament all violate it: their V–I curve bends. For those, R = V/I still defines a ratio at one operating point, but the ratio changes when the point changes, so predicting current from voltage requires the whole curve, not one number.

**Worked example 1 — the roll of wire.** Copper has resistivity (defined below) ρ = 1.68 × 10⁻⁸ Ω·m. For L = 20 m and A = 1.5 × 10⁻⁶ m², R = ρL/A = (1.68 × 10⁻⁸ × 20)/(1.5 × 10⁻⁶) = 0.224 Ω. Across 12 V, I = V/R = 12/0.224 ≈ 54 A. That is a large current; the wire would heat fast. The check matters: 54 A through 1.5 mm² is J = 36 A/mm², far above the few A/mm² used in house wiring. The calculation is right and the experiment is a bad idea. Numbers first, then judgement.

## Resistivity: material versus geometry

**Resistivity** ρ (Greek rho) is a property of the material, not of the particular piece. Resistance of a uniform conductor is:

$$ R = \rho L/A $$

Longer wire, more resistance, in proportion. Thicker wire, less resistance, in inverse proportion to area. Resistivity units: Ω·m. Typical values at 20 °C:

| Material | ρ (Ω·m) | Use |
|---|---|---|
| Silver | 1.59 × 10⁻⁸ | best conductor, expensive |
| Copper | 1.68 × 10⁻⁸ | wiring standard |
| Aluminium | 2.82 × 10⁻⁸ | overhead lines, lighter |
| Iron | 9.7 × 10⁻⁸ | poor conductor |
| Nichrome | 1.1 × 10⁻⁶ | heating elements |
| Glass | about 10¹⁰–10¹⁴ | insulator |
| Rubber | about 10¹³ | insulation |

The spread is the point. Conductors and insulators differ by more than twenty orders of magnitude. Nichrome's resistivity is about 65 times copper's, which is exactly why a short nichrome coil can be a heater while a copper coil of the same size would be nearly a short circuit.

**Worked example 2 — voltage drop in a cable.** A 20 m copper cable of 1.5 mm² (R = 0.224 Ω, from above) feeds a load drawing 10 A. The drop along the cable is V = IR = 10 × 0.224 = 2.24 V. If the supply is 12 V, the load sees about 9.8 V, and the cable dissipates P = VI = 2.24 × 10 ≈ 22 W as heat spread along its length. Units check: A × Ω = A × (V/A) = V. Limiting case: as A grows, R and the drop shrink toward zero, which is why low-voltage, high-current systems need fat cables. A 2.24 V drop is a nuisance at 220 V and a disaster at 12 V. This is the quantitative reason power is transmitted at high voltage and low current.

Note the return wire. A real circuit is a loop: current goes out and comes back. If the 20 m is the one-way distance, the loop contains 40 m of wire and the resistance doubles. Forgetting the return path is the most common cable-sizing error.

## Temperature dependence

For metals, resistivity rises with temperature, roughly linearly over moderate ranges:

$$ R = R_0[1 + \alpha(T - T_0)] $$

α (alpha) is the temperature coefficient, about 3.9 × 10⁻³ per kelvin for copper. A copper winding at 70 °C instead of 20 °C has R larger by a factor 1 + 0.0039 × 50 ≈ 1.20, twenty percent more. That matters for motor windings, transformer losses, and precision measurement. It also gives a thermometer: measure R, infer T. Semiconductors go the other way: their resistance falls as temperature rises, which is why a thermistor sensor and a copper winding behave oppositely. A tungsten lamp filament is extreme: hot resistance is roughly ten times cold resistance, so switch-on current surges, then settles. That surge is why incandescent bulbs often die at the moment of switching on.

> **Misconception:** "Resistance is a substance inside the wire that gets used up, so current is smaller after a resistor." No. In a steady series circuit the current is the same everywhere in the loop; charge is not consumed. What the resistor consumes is energy per charge: voltage drops across it, and that energy becomes heat. Current in equals current out; voltage does not.

## Conductance and the microscopic picture

Sometimes the inverse is handy: **conductance** G = 1/R, in siemens (S). Parallel resistors add in conductance, Topic 4. Microscopically, resistance comes from carriers colliding with the lattice, impurities, and defects, losing the directed energy the field gave them. That lost energy is heat in the material. A perfect crystal at absolute zero would have almost no collisions; real copper at room temperature has plenty. Superconductors, where R drops to exactly zero below a critical temperature, are the exception that shows resistance is about scattering, not about electrons being intrinsically slow.

## Calculation exercises

1. A 12 V source is connected across a 6.0 Ω resistor. Find I. How much charge passes in 30 s?
2. A device has 9.0 V across it and draws 0.30 A. What is its resistance at that operating point? If it is ohmic, what current would 15 V produce?
3. Find the resistance of 50 m of copper wire, cross-section 2.5 mm², ρ = 1.68 × 10⁻⁸ Ω·m.
4. A nichrome heating element (ρ = 1.1 × 10⁻⁶ Ω·m) must have R = 10 Ω using wire of cross-section 0.50 mm². What length is needed?
5. A copper wire 10 m long has R = 0.084 Ω. Find its cross-sectional area in mm².
6. A copper coil has R₀ = 100 Ω at 20 °C, α = 3.9 × 10⁻³ K⁻¹. Find R at 60 °C.
7. A diode has these measured points: 0.60 V at 1.0 mA, 0.70 V at 10 mA, 0.80 V at 100 mA. Compute V/I at each point. Is it ohmic? What goes wrong if you use the first point to predict current at 0.80 V?
8. An extension cord has two copper conductors, each 15 m long, 1.0 mm². It feeds a load drawing 8.0 A from a 127 V outlet. Find the total cord resistance, the voltage lost in the cord, and the voltage at the load.

## Essay prompts

1. Explain to a shopkeeper why a long, thin extension cord makes a tool run weakly and gets warm, and why the same cord is less of a problem for a lamp than for a heater.
2. Ohm's law is called a law but is really a material property. What would break in circuit design if every material behaved like a diode? What stays true regardless?
3. Aluminium has higher resistivity than copper yet is used for overhead power lines. Argue the engineering case: which quantities, besides ρ, decide the choice, and how would you compare cost per unit conductance?

## Solutions

1. I = 12/6.0 = 2.0 A. Q = It = 2.0 × 30 = 60 C.
2. R = 9.0/0.30 = 30 Ω. If ohmic, I = 15/30 = 0.50 A.
3. R = (1.68 × 10⁻⁸ × 50)/(2.5 × 10⁻⁶) = 0.336 Ω.
4. L = RA/ρ = (10 × 0.50 × 10⁻⁶)/(1.1 × 10⁻⁶) ≈ 4.5 m.
5. A = ρL/R = (1.68 × 10⁻⁸ × 10)/0.084 = 2.0 × 10⁻⁶ m² = 2.0 mm².
6. ΔT = 40 K. R = 100[1 + 0.0039 × 40] = 100 × 1.156 = 115.6 Ω.
7. V/I: 0.60/0.001 = 600 Ω; 0.70/0.010 = 70 Ω; 0.80/0.100 = 8.0 Ω. Not ohmic; the ratio collapses as voltage rises. Using 600 Ω predicts I = 0.80/600 ≈ 1.3 mA at 0.80 V, while the real current is 100 mA, about 75 times larger.
8. Loop length 30 m. R = (1.68 × 10⁻⁸ × 30)/(1.0 × 10⁻⁶) = 0.504 Ω. Drop: 8.0 × 0.504 ≈ 4.0 V. Load voltage ≈ 127 − 4.0 = 123 V. The cord dissipates about 32 W.

## Summary

Voltage is energy per charge; resistance R = V/I in ohms; Ohm's law says R is constant for ohmic materials at fixed temperature. Geometry and material combine as R = ρL/A, with copper at 1.68 × 10⁻⁸ Ω·m and nichrome about 65 times higher. Resistance rises with temperature in metals, α ≈ 3.9 × 10⁻³ K⁻¹ for copper. You can now size a wire, predict voltage drop including the return path, and recognise non-ohmic behaviour. Forward: Topic 3 puts a real source behind the resistor, with its own internal resistance (node em-circuits-dc).
