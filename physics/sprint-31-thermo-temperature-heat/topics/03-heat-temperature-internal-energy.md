# 3. Heat, Temperature, and Internal Energy

A spark from a grinder lands on your arm. It may be above 1000 °C, yet it usually does not burn you deeply. A mug of coffee at 70 °C spilled on the same arm does. The spark wins on temperature and loses on stored energy. Everyday speech calls both "heat" and then gets confused. Thermodynamics separates three ideas: temperature, internal energy, and heat. Keeping them apart is the single most valuable habit in this sprint.

## Internal energy: what a system has

**Internal energy**, symbol U, is the total microscopic energy inside a system: kinetic energy of molecules moving, rotating, and vibrating, plus potential energy of their interactions, plus chemical and nuclear contributions if those change. It excludes bulk kinetic energy of the whole object moving and bulk potential energy from its height. A flying hot brick has kinetic energy as a brick; its U is about its insides.

U is a state function and is **extensive**: double the amount of material at the same temperature and pressure, and U roughly doubles. Absolute U is rarely needed; changes ΔU are what measurements give. Reference zeros are chosen for convenience, for example liquid water at 0 °C in steam tables. Only differences drive predictions.

Temperature, by contrast, is intensive and does not measure U. Two systems at the same temperature can have wildly different U because of mass, composition, or phase. Ice and water both at 0 °C differ in U by the latent heat of fusion, Topic 5: melting takes energy with no temperature rise at all. That one fact kills any definition of temperature as stored energy.

## Heat: energy in transit

**Heat**, symbol Q, is energy transferred between systems because of a temperature difference. Heat is not contained in a body. A body contains internal energy; heat describes a transfer across its boundary during a process. Saying "the water contains 500 kJ of heat" is loose speech. Precise speech: "the water's internal energy increased by 500 kJ; 500 kJ was transferred as heat from the burner, neglecting losses."

Sign convention in this sprint and the first-law sprint: Q is positive when energy enters the system as heat, W is positive when work is done by the system, and ΔU = Q − W. Other books use W done on the system and write ΔU = Q + W. Both are correct if declared; mixing them mid-problem is not. Here, declare once and stay: **ΔU = Q − W, W by the system**.

**Work** is the other energy-transfer channel: organised macroscopic force through displacement, such as a piston compressing gas, a shaft turning, or electrical work from a resistor. Microscopically, heat transfer is disorganised molecular exchange across a boundary driven by temperature difference; work is organised. A resistor inside a tank converts electrical work into internal energy of water. From the water's boundary, if the resistor is inside the system, energy arrived as electrical work, not heat, even though the water simply warms. Boundaries decide labels; energy accounting must still balance.

## Worked example 1: spark versus coffee

Estimate a 1 mg iron spark, m = 1.0×10⁻⁶ kg, c ≈ 450 J/(kg·K), cooling from 1000 °C to skin 35 °C, ΔT ≈ 965 K. Energy released ≈ m c ΔT = 10⁻⁶ × 450 × 965 ≈ 0.43 J. Now 0.25 kg coffee, c ≈ 4186, cooling from 70 °C to 35 °C: Q ≈ 0.25 × 4186 × 35 ≈ 36,600 J. The coffee carries roughly 85,000 times more transferable energy. Temperature predicted the spark was "hotter"; energy predicts the burn. Both numbers are needed, for different questions.

Check magnitudes: heating 0.25 kg water by 35 K at 1000 W would take about 37 s ignoring losses. Plausible for a kettle. The spark's 0.43 J is what a 1 W source delivers in under half a second. Sanity checks like this catch factor-of-1000 mass errors.

## How temperature relates to internal energy

For many simple systems, adding energy at constant volume raises temperature: ΔU ≈ C_V ΔT, where C_V is heat capacity at constant volume. But the relation is material- and phase-dependent, and during phase change ΔU changes at constant T. For an ideal gas, U depends only on temperature, a special simplicity exploited in later sprints. For real liquids and solids, U also depends weakly on volume and pressure.

Microscopically, temperature tracks the average kinetic part in equilibrium. Internal energy includes potential energy of stretched bonds and separated molecules. Steam at 100 °C has much higher U per kilogram than liquid water at 100 °C because molecules have been pulled apart against attraction, not because they move proportionally faster. That is why condensing steam scalds so effectively: it delivers latent energy on top of cooling.

## Worked example 2: same warming, different channels

One litre of water, about 1 kg, warms from 20 °C to 60 °C in a well-insulated tank. ΔU ≈ m c ΔT = 1 × 4186 × 40 ≈ 167,000 J = 167 kJ. Case A: a gas flame heats the tank from outside; about 167 kJ crossed as heat, plus losses to air. Case B: an immersion resistor powered from the mains does it; about 167 kJ crossed as electrical work. Case C: a paddle wheel driven by a falling weight stirs it, Joule's famous experiment; mechanical work becomes internal energy. Final state is the same, ΔU is the same, but Q and W differ. That is exactly what it means for U to be a state function and Q, W to be process quantities. No measurement on the final water alone can tell you which route was taken.

Time check: a 1500 W resistor ideally needs 167,000/1500 ≈ 112 s, under two minutes. A real kettle taking longer is losing energy to its walls and air, or heating more water. Energy accounting turns "the kettle is slow" into a measurable loss estimate.

> **Misconception:** "Objects contain heat, cold objects contain cold, and rubbing hands creates heat from nothing." Objects contain internal energy. Cold is not a substance; a cold object has lower temperature and usually lower U than the same object warm. Rubbing hands converts mechanical work into internal energy of skin; total energy is conserved, organised motion becomes disorganised microscopic motion. The first law will make this accounting exact.

## Adiabatic, isothermal, and other process words

An **adiabatic** process has Q = 0: no heat transfer, ideally perfect insulation or a process too fast for transfer. Temperature can still change if work is done, as in compressing air in a bicycle pump, which warms. An **isothermal** process holds T constant; heat may flow to compensate work, as in slow gas expansion in contact with a reservoir. A **thermal reservoir** is a system so large its temperature barely changes when it exchanges the energies of interest: the ocean for a ship's discharge, room air for a cup of coffee, approximately.

These words describe processes and boundaries, not substances. Insulation slows heat transfer; it does not create a different kind of energy. A vacuum flask keeps coffee hot by reducing conduction, convection, and radiation, Topic 8, so Q stays small for hours.

## Exercises

1. A system receives Q = 500 J as heat and does W = 200 J of work. Find ΔU with this sprint's convention. State what changes if work were done on it instead.
2. Estimate energy released by 0.50 kg water cooling 80 °C to 30 °C. Compare with a 2 g iron nail cooling 600 °C to 30 °C, c = 450.
3. A 1000 W heater runs 3.0 minutes into 2.0 kg water in perfect insulation. Find energy delivered and ΔT. Why does a real tank rise less?
4. Classify as state function or process quantity: T, U, Q, W, pressure, volume. One line each.
5. Ice and water at 0 °C: which has higher U per kilogram, and does heat flow between them in equilibrium? Explain.
6. Compressing air in a pump raises its temperature with little heat transfer. Name the process type and the energy channel responsible.
7. A brick of mass 2 kg falls 5 m and lands inelastically, all kinetic energy becoming internal energy of brick and ground. Estimate total ΔU and, if half went into the brick (c = 840), its ΔT. Use g = 9.81.
8. A room at 30 °C contains about 50 kg of air, c ≈ 1000 J/(kg·K). Estimate ΔU to cool the air alone to 24 °C. Why does an air conditioner remove far more energy than this in an afternoon?

## Solutions

1. ΔU = Q − W = 500 − 200 = 300 J. If 200 J work were done on the system, W = −200 J in this convention and ΔU = 700 J.
2. Water: 0.50×4186×50 ≈ 104,700 J. Nail: 0.002×450×570 ≈ 513 J. Water releases about 200 times more despite lower temperature.
3. Energy = 1000×180 = 180,000 J. ΔT = 180,000/(2.0×4186) ≈ 21.5 K. Real tank loses energy to walls and air and heats the container itself.
4. State: T, U, pressure, volume. Process: Q, W. State depends only on current condition; process depends on path.
5. Water has higher U per kilogram by latent heat of fusion, about 334 kJ/kg. No net heat flows; temperatures are equal. Stored energy differs, transfer tendency does not.
6. Approximately adiabatic compression. Work done on the gas increases U and temperature; Q ≈ 0.
7. m g h = 2×9.81×5 ≈ 98 J total. Half, 49 J, into brick: ΔT = 49/(2×840) ≈ 0.029 K. Mechanical energy of everyday falls is thermally tiny.
8. ΔU ≈ 50×1000×6 = 300,000 J = 300 kJ, negative for cooling. The air conditioner also fights continuous heat leak through walls, windows, people, and appliances, and removes latent energy condensing humidity. It maintains a steady state, not a one-off cooling.

## Essay prompts

1. Explain to a shopkeeper why steam at 100 °C scalds worse than water at 100 °C, using U, T, and Q correctly.
2. "Heat is contained in hot objects." Refute it with the resistor, flame, and paddle-wheel routes to the same final state.
3. Why can temperature stay constant while internal energy changes? Give two physical examples and say where the energy goes microscopically.

## Summary

Internal energy U is stored microscopic energy, extensive and a state function. Temperature is intensive and governs transfer direction. Heat Q and work W are process transfers, with ΔU = Q − W in this sprint's convention. Equal temperature does not mean equal U, and high temperature does not mean large stored energy.

What you can now do: classify quantities correctly, estimate stored versus transferred energy, and avoid the spark-versus-coffee confusion.

Forward link: Topic 4 quantifies warming with heat capacity and calorimetry (thermo-temperature-heat).
