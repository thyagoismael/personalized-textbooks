# Practical Project — PHYS-045 A Foil Capacitor Charged by a Battery

This project is optional interest and embodiment only. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and it is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Build a parallel-plate capacitor from aluminium foil and plastic or paper dielectric, charge it from a small battery, and measure how capacitance depends on plate area, separation, and dielectric material. You will also practise safe discharge until it becomes habit.

## Physics used

Capacitance is C = Q/V. For parallel plates, C = κε0A/d, where A is overlapping area, d is separation, ε0 = 8.85 × 10^-12 F/m, and κ is the dielectric constant, about 1 for air, roughly 2 to 3 for plastic film and paper, higher for some ceramics. Stored energy is U = (1/2)CV^2. Inserting a dielectric while isolated raises C and lowers V at fixed Q; while connected to a battery, V stays fixed and Q rises. A homemade foil capacitor will have tiny capacitance, typically nanofarads, so effects are measurable with a meter but will not light a lamp for long.

## Materials

Foil, plastic sheet or document sleeve, paper, cardboard, tape, wires with clips, two AA cells or one 9 V battery, a 1 kΩ to 10 kΩ resistor, and a multimeter with capacitance range if possible. Borrow the meter; cheap ones cost R$25 to R$60.

## Estimated cost and time

Cost: R$0 to R$10 excluding a borrowed meter. Time: 90 minutes to two hours, including building two or three variants and measuring each carefully.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY: AA cells or one 9 V battery. Absolutely NO live mains, no adapters, and no mains capacitors ever; appliance capacitors can kill. Discharge procedure: after every charging, connect the resistor across the plates for several seconds, then verify near-zero voltage with the meter before handling. Never short with a screwdriver as a habit. Static from plastic adds stray charge, so discharge before each measurement. Keep foil from eyes; stop if anything warms.

## Steps

1. Cut two foil plates about 20 cm by 20 cm. Tape each to cardboard backing, leaving a foil tab for clip connection. Cut plastic dielectric slightly larger than the plates so edges cannot touch.
2. Assemble plate, dielectric, plate, pressing out air bubbles. Measure overlapping area and estimate dielectric thickness; plastic film may be near 0.05 mm, paper near 0.1 mm per sheet.
3. Predict capacitance from C = κε0A/d with κ = 2.5 for plastic. Write the prediction before measuring.
4. If the meter has a capacitance range, discharge the capacitor through the resistor, verify near-zero volts, then measure capacitance directly. Record the value and meter range.
5. Charge from the battery for ten seconds, disconnect, and measure voltage immediately, then every ten seconds, to see leakage and meter loading drain it. Discharge through the resistor afterward.
6. Vary one thing at a time: halve the overlap area, add a second dielectric sheet to double d, and swap plastic for dry paper. Predict each change, discharge safely, then measure.
7. Test dielectric insertion: charge with paper partly inserted, disconnect, then slide it fully in or out while watching voltage if the meter responds fast enough. Discharge before handling.
8. Compute stored charge Q = CV and energy U = (1/2)CV^2 at battery voltage for your best capacitor, and compare with the energy in the battery.

## What to observe and record

Record dimensions, dielectric, predicted and measured C, voltage decay, air gaps, and humidity. Log every discharge verification.

## Expected results

With A = 0.04 m^2, d = 0.05 mm, and κ = 2.5, predicted C is about 18 nF; real values may land between 2 and 30 nF because air gaps increase effective d. Halving overlap should roughly halve C. Doubling dielectric thickness should roughly halve C. Dry paper and plastic of similar thickness should give values within a factor of about two. Charged to 9 V, an 18 nF capacitor holds Q ≈ 160 nC and U ≈ 0.73 μJ, which is why it cannot power anything visibly for long. Voltage after disconnecting will fall over seconds to minutes through leakage and the meter itself.

## Troubleshooting

If capacitance reads near zero, check clip contact on foil tabs, meter range, and that plates do not touch at edges, which shorts the device. If readings drift upward with handling, static charge or body capacitance is interfering; discharge, keep hands away, and use clips. If voltage collapses instantly, the dielectric has a pinhole or foil edges meet; use larger dielectric margins. If measured C is far below prediction, air gaps dominate; press plates flat under a book and remeasure.

## Harder variation

Connect two homemade capacitors in series and parallel, predict equivalent capacitance, and verify with the meter. Then charge one, disconnect it, connect it to an identical uncharged one, and measure the shared voltage, testing charge conservation and the energy loss paradox quantitatively.
