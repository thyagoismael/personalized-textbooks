# Topic 1 — Electric Current and Drift Velocity

A phone charger marked 5 V, 2 A is plugged in for one hour. How much charge passes through the cable? The answer is not small. Current is charge per unit time, so 2 A for 3600 s moves 7200 coulombs. Yet no single electron travels from the charger to the phone in that hour. Electrons in a copper wire drift extremely slowly, typically fractions of a millimetre per second. The lamp still lights at once when you close a switch. Resolving that apparent contradiction is the first real idea in circuits: charge flow, carrier motion, and signal speed are three different things.

## Current: charge per unit time

**Electric current** I is the rate at which electric charge crosses a chosen surface, for example a cross-section of a wire:

$$ I = dQ/dt $$

Q is charge in coulombs (C), t is time in seconds (s), and I is in amperes (A), where 1 A = 1 C/s. For a steady current, I = Q/t, so Q = It. Direct current, DC, means the direction does not reverse; the magnitude may still change, as it will in an RC circuit in Topic 7.

By convention, the direction of current is the direction in which positive charge would move. In a metal wire the mobile carriers are electrons, each with charge −e, where e = 1.602 × 10⁻¹⁹ C is the elementary charge magnitude. Electrons therefore drift opposite to the conventional current direction. This is a historical convention, kept because circuit laws do not care which sign you picture, as long as you are consistent. In a salt solution both positive and negative ions move, in opposite directions, and both contribute to current in the same conventional sense.

A useful scale: 1 C is a large amount of charge for electrostatics, but an ordinary current moves coulombs every second because the number of carriers is enormous. One coulomb corresponds to 1/(1.602 × 10⁻¹⁹) ≈ 6.24 × 10¹⁸ electrons. The charger above moves 7200 C in an hour, about 4.49 × 10²² electrons' worth of charge crossing each cross-section of the cable. That does not mean 4.49 × 10²² distinct electrons entered the phone and stayed there. Charge circulates around a closed loop; the phone does not accumulate coulombs. If it did, its voltage would rise to absurd values almost instantly.

## Current density

Current alone does not say how crowded the flow is. **Current density** J is current per unit cross-sectional area:

$$ J = I/A $$

with A in square metres, so J is in A/m². Electricians often quote A/mm² because wire sizes are given in mm². Since 1 mm² = 10⁻⁶ m², a current density of 2 A/mm² equals 2 × 10⁶ A/m². Heating in a wire depends strongly on J: squeeze the same current through a thinner wire and each cubic metre of metal must get rid of more heat. That is why wire thickness, not only total current, decides whether a cable runs warm.

## Drift velocity

Inside a metal, electrons are not sitting still waiting for a battery. They move randomly at speeds of order 10⁶ m/s, colliding constantly, with zero average velocity when no field is applied. An applied electric field adds a tiny average drift on top of that random motion. The **drift velocity** v_d is that average velocity of the carriers along the wire.

The relation between current and drift velocity comes from counting. Let n be the number of mobile carriers per cubic metre, each with charge magnitude e, moving at average speed v_d through a wire of cross-section A. In time dt, carriers within a distance v_d dt of a cross-section pass through it. That volume is A v_d dt, containing n A v_d dt carriers, carrying charge dQ = n e A v_d dt. Therefore:

$$ I = n e A v_d, \qquad v_d = I/(n e A) $$

For copper, n ≈ 8.5 × 10²⁸ m⁻³, roughly one mobile electron per atom. This huge n is why v_d is so small: even a modest current is shared among an astronomical number of carriers.

**Worked example 1 — drift speed in house wiring.** A copper wire of cross-section 1.5 mm² carries 3.0 A. Then A = 1.5 × 10⁻⁶ m² and

v_d = 3.0 / [(8.5 × 10²⁸)(1.602 × 10⁻¹⁹)(1.5 × 10⁻⁶)] = 3.0/(2.04 × 10⁴) ≈ 1.47 × 10⁻⁴ m/s.

That is 0.147 mm/s. An electron would need about 10/(1.47 × 10⁻⁴) ≈ 68,000 s, roughly 19 hours, to drift 10 m. Check the units: n e A has units (1/m³)(C)(m²) = C/m, and I divided by C/m gives (C/s)/(C/m) = m/s. Correct. Limiting case: doubling A at fixed I halves v_d, because the same charge flow is spread over twice the area. Doubling I at fixed A doubles v_d.

> **Misconception:** "When I switch on a lamp, electrons race from the switch to the lamp at near light speed, carrying the energy." No. The electrons were already everywhere in the wire. Closing the switch lets an electromagnetic field pattern establish itself around the circuit at a large fraction of the speed of light, and electrons everywhere start drifting almost at once. The energy is transported by the fields, not by the kinetic energy of drifting electrons, which is negligible. Drift is slow; the signal is fast.

Think of a hose already full of water. Open the tap and water comes out the far end almost immediately, although a particular water molecule takes a long time to travel the hose. Pressure travels fast; molecules travel slowly. The analogy is imperfect — electric energy travels mainly in the field outside the wire, not inside it — but it separates signal speed from carrier speed correctly.

## What current does not tell you

Current says nothing by itself about energy. A 2 A current at 5 V delivers 10 W; the same 2 A at 220 V delivers 440 W. Voltage, Topic 2 and 3, supplies the energy-per-charge part. Current also says nothing about safety by itself: 30 mA through a human chest can be lethal, while 100 A in a thick busbar is routine engineering. Path, voltage, duration, and where the heat goes all matter. Keep the quantities separate; most circuit errors come from merging them.

One more definition used constantly: a battery capacity quoted in ampere-hours, Ah, is a charge, not an energy. 1 Ah = 3600 C. A 2 Ah cell can in principle supply 0.5 A for 4 h, or 2 A for 1 h, ignoring losses and voltage sag. Multiply by voltage to get energy: 2 Ah at 12 V is about 24 Wh. Confusing Ah with Wh is a standard way to misjudge how long a battery will run a load.

## Calculation exercises

1. A steady current of 0.50 A flows for 20 minutes. How much charge passes a point in the wire? How many electrons is that?
2. Charge of 36 C passes a cross-section in 4.0 s, moving left to right as positive charge would. What is the current and its conventional direction? Which way do electrons in a metal wire drift?
3. A copper wire of cross-section 2.5 mm² carries 5.0 A. Using n = 8.5 × 10²⁸ m⁻³, find the drift velocity in mm/s.
4. A cable carries 10 A through a cross-section of 4.0 mm². Find J in A/mm² and in A/m².
5. Electrons drift at 0.20 mm/s along a 5.0 m wire. How long does one electron take to travel the length? Compare with the time for an electromagnetic signal at 2.0 × 10⁸ m/s to cover 5.0 m.
6. A wire of cross-section 1.0 mm² carries 1.2 A and the measured drift velocity is 8.8 × 10⁻⁵ m/s. Find n, the carrier density.
7. A battery is rated 3.0 Ah. How much charge is that in coulombs? How long can it ideally supply a 0.40 A load?
8. Two copper wires carry the same current. Wire B has twice the diameter of wire A. By what factor do their current densities and drift velocities differ?

## Essay prompts

1. Explain to a shopkeeper why the light comes on instantly even though electrons drift slower than a snail. Do not use the word "signal" without explaining it.
2. "Current is used up by the lamp." Attack or defend this sentence. What exactly is smaller after the lamp than before it, if anything?
3. A 12 V, 2 Ah battery and a 6 V, 4 Ah battery have the same stored energy, roughly. What practical differences remain between them for running a load? What would break if you treated Ah alone as "how much electricity" a battery holds?

## Solutions

1. t = 1200 s, Q = It = 0.50 × 1200 = 600 C. Electrons: 600/(1.602 × 10⁻¹⁹) ≈ 3.75 × 10²¹.
2. I = 36/4.0 = 9.0 A, conventional direction left to right. Electrons drift right to left.
3. v_d = 5.0/[(8.5 × 10²⁸)(1.602 × 10⁻¹⁹)(2.5 × 10⁻⁶)] = 5.0/(3.40 × 10⁴) ≈ 1.47 × 10⁻⁴ m/s = 0.147 mm/s. Same as the worked example: current and area both grew, ratio unchanged.
4. J = 10/4.0 = 2.5 A/mm² = 2.5 × 10⁶ A/m².
5. Drift time: 5.0/(2.0 × 10⁻⁴) = 25,000 s ≈ 6.9 h. Signal time: 5.0/(2.0 × 10⁸) = 2.5 × 10⁻⁸ s, 25 ns. Ratio about 10¹².
6. n = I/(e A v_d) = 1.2/[(1.602 × 10⁻¹⁹)(1.0 × 10⁻⁶)(8.8 × 10⁻⁵)] ≈ 8.5 × 10²⁸ m⁻³, matching copper.
7. Q = 3.0 × 3600 = 10,800 C. Time = 3.0 Ah/0.40 A = 7.5 h, ideally.
8. Diameter doubled means area multiplied by 4. At fixed I, J and v_d in wire B are one quarter of those in wire A.

## Summary

Current is charge per unit time, I = dQ/dt, measured in amperes; conventional direction is opposite to electron drift in metals. Current density J = I/A measures crowding and controls heating. Drift velocity v_d = I/(neA) is tiny in copper, about 0.15 mm/s in a typical wire, because n is enormous; the fast thing in a circuit is the field, not the carriers. You can now compute charge from current and time, convert Ah to coulombs, and estimate drift speeds and densities. Forward: Topic 2 adds voltage and resistance, which decide how much current a given source actually pushes through a wire (node em-circuits-dc).
