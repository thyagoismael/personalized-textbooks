# Topic 5 — Refrigerators and Coefficient of Performance

Open a refrigerator and you feel cold air. The machine did not manufacture cold. It moved heat from inside the box to the kitchen, uphill, from cold to hot, paying work to do it. The coils at the back are warm because they dump both the heat removed from the food and the electrical work the compressor consumed. A **refrigerator** is a heat engine run in reverse: work in, heat extracted from a cold space, larger heat rejected to a warm space.

Definitions. The **coefficient of performance** for refrigeration, COP_R, is what you want divided by what you pay: heat removed from the cold space divided by work input.

$$COP_R = Q_c/W, \qquad Q_h = Q_c + W$$

COP is dimensionless and routinely exceeds 1. A COP of 3 means each joule of electricity moves 3 J of heat out of the box and dumps 4 J into the kitchen. This does not violate energy conservation; heat is moved, not created. It also does not violate the second law, because work input is exactly the price the Clausius statement demands for moving heat from cold to hot.

## The Carnot ceiling for cooling

For a reversible refrigerator between T_c (cold space) and T_h (warm surroundings), Q_h/Q_c = T_h/T_c, giving:

$$COP_{R,Carnot} = T_c/(T_h - T_c)$$

The denominator is the **temperature lift**. Small lift, cheap cooling. A fridge interior at 275 K in a 305 K kitchen: COP_Carnot = 275/30 = 9.2. Real domestic fridges achieve COP near 2 to 3. A freezer at 255 K in the same kitchen: ceiling = 255/50 = 5.1, real COP near 1 to 1.5. Air conditioning cooling a room at 297 K against 308 K outside air: ceiling = 297/11 = 27, real COP 3 to 5. The ceiling is generous when lift is small; real machines fall far below it because of throttling losses, compressor inefficiency, and heat exchangers that need temperature gaps to move heat at useful rates. The refrigerant must be colder than the box to absorb heat and hotter than the kitchen to reject it, so the machine's internal lift is always larger than the box-to-kitchen difference. A 10 K gap at each exchanger turns a 30 K lift into 50 K inside the machine.

## How a real refrigerator works: vapour compression

Nearly all fridges and air conditioners use the **vapour-compression cycle**, the Rankine cycle reversed with a throttle instead of a turbine:

- **Compression.** The compressor squeezes refrigerant vapour to high pressure and temperature. This is where electrical work enters.
- **Condensation.** Hot vapour condenses in the outside coils, rejecting Q_h to the kitchen or outdoor air.
- **Throttling.** Liquid refrigerant passes through a narrow valve or capillary tube. Pressure drops suddenly with no work extracted; temperature falls sharply. Throttling is strongly irreversible — it is the cycle's built-in waste, accepted because a tiny expansion turbine would cost more than it saves at domestic scale.
- **Evaporation.** Cold refrigerant boils in the inside coils, absorbing Q_c from the box. Vapour returns to the compressor.

Refrigerant choice balances boiling point, pressure, toxicity, flammability, and environmental damage. Older CFCs destroyed ozone; their replacements are potent greenhouse gases if leaked; newer options include mildly flammable gases and, in large industrial systems, ammonia, efficient but toxic. The thermodynamics in this topic is independent of which fluid is chosen; the engineering and regulation are not.

Sizing follows the heat leak. Heat flows into a cold box through insulation roughly proportional to area and temperature difference. A fridge removing 100 W average at COP 2.5 draws 40 W average electrical power, about 350 kWh per year. Opening the door, warm food, worn seals, and a hot kitchen all raise the load or the lift. In equatorial heat, a fridge against a sun-heated wall works against a higher T_h and pays for it every hour; shade and ventilation around condenser coils are thermodynamics, not housekeeping superstition.

> **Misconception:** "COP above 1 means efficiency above 100%, so refrigerators break physics." Efficiency and COP measure different things. Efficiency is work out over heat in for an engine. COP is heat moved over work in for a refrigerator. Energy balances exactly: Q_h = Q_c + W. No law is bent.

> **Misconception:** "A fridge with the door open will cool the kitchen." The machine dumps Q_c + W into the kitchen while removing Q_c from air that immediately mixes back. Net effect: the kitchen gains W, the electrical input, as heat. An open fridge is a heater with extra steps. An air conditioner works because its hot side is outside the room.

## Worked checks

**Check 1 — basic account.** A fridge extracts 600 W from its interior at COP 2.0. Power = 600/2.0 = 300 W. Heat dumped = 900 W. If someone measures only 300 W electrical and feels 900 W of warm coils, nothing is wrong.

**Check 2 — freezer versus fridge.** Same kitchen 305 K. Fridge 275 K, ceiling 9.2. Freezer 255 K, ceiling 5.1. Each watt of heat leak into the freezer costs roughly twice the electricity of a watt leaking into the fridge section. Thick freezer insulation and tight seals pay double.

**Check 3 — air conditioner sizing.** A room gains heat at 3.5 kW on a hot afternoon (about 12,000 BTU/h, a common split-unit size in Brazil). At COP 3.2, electrical draw = 3.5/3.2 = 1.09 kW. Over 8 hours, 8.7 kWh. Halving heat gain with shading and insulation halves both unit size and bill; COP improvements and load reduction multiply.

**Check 4 — making ice.** Freezing 1 kg of water already at 0 °C requires removing 334 kJ of latent heat. At COP 1.5 in the freezer, electrical energy = 334/1.5 = 223 kJ = 0.062 kWh. Small, but the freezer must also remove heat leaking in during the hours freezing takes.

## Calculation exercises

1. A refrigerator extracts 450 W at COP 2.5. Find electrical power and heat dumped to the kitchen.
2. Find Carnot COP for a fridge at 276 K in a 300 K kitchen, and for a freezer at 253 K in the same kitchen. Real COPs are 2.4 and 1.2; find each as a fraction of its ceiling.
3. An air conditioner removes 5.0 kW from a room, drawing 1.6 kW. Find COP and heat rejected outside. Outside is 310 K, room 296 K; find Carnot ceiling and fraction achieved.
4. A cold store at 260 K leaks heat at 8 kW. Its COP is 1.8. Find power draw, heat rejected, and electricity use in 24 h. What happens to each if insulation halves the leak?
5. Kitchen temperature rises from 300 K to 312 K while fridge interior stays 275 K. Find Carnot COP in both cases and the percentage fall. Why do fridge bills rise in summer even if the door stays shut?
6. A refrigerator COP is 3.0 and it dumps 1200 W to the kitchen. Find work input and heat extracted.
7. To freeze 5 kg of water at 0 °C in a freezer with COP 1.4: find heat to remove, electrical energy in kWh, and time if the machine extracts heat at 150 W.
8. An inventor claims a refrigerator between 260 K and 300 K with COP 8, extracting 800 W with 100 W input. Check against Carnot and give a verdict.

## Essay prompts

1. Explain why an open refrigerator heats a kitchen, accounting for every joule, and why a split air conditioner does not heat the room it cools.
2. Why is real COP so far below Carnot COP for domestic fridges, while large industrial chillers get closer? Discuss throttling, exchanger gaps, compressor size, and cost.
3. A supermarket must choose between thicker freezer insulation and a higher-COP refrigeration plant. Frame the decision as thermodynamics plus money: what quantities decide it?

## Solutions

1. Power = 450/2.5 = 180 W. Dumped = 450 + 180 = 630 W.
2. Fridge ceiling = 276/24 = 11.5; real fraction = 2.4/11.5 = 0.21. Freezer ceiling = 253/47 = 5.38; fraction = 1.2/5.38 = 0.22. Similar fractions; the freezer's lower COP mainly reflects larger lift.
3. COP = 5.0/1.6 = 3.125. Rejected = 6.6 kW. Carnot = 296/(310 − 296) = 21.1. Fraction = 3.125/21.1 = 0.148. Small lift makes the ceiling huge and the fraction look poor; exchanger gaps dominate.
4. Power = 8/1.8 = 4.44 kW. Rejected = 12.44 kW. Daily electricity = 4.44 × 24 = 107 kWh. Halving the leak halves power and electricity: 2.22 kW and 53 kWh per day, with rejected heat 4 + 2.22 = 6.22 kW.
5. At 300 K: COP_Carnot = 275/25 = 11.0. At 312 K: 275/37 = 7.43. Fall = 32%. Larger lift means more work per joule removed, and heat leak also grows with temperature difference; both effects raise the bill.
6. Q_h = Q_c + W and Q_c = 3W, so 4W = 1200 W, W = 300 W, Q_c = 900 W.
7. Heat to remove = 5 × 334 = 1670 kJ. Electrical = 1670/1.4 = 1193 kJ = 0.33 kWh. Time at 150 W extraction = 1,670,000/150 = 11,100 s, about 3.1 hours.
8. Carnot COP = 260/40 = 6.5. Claimed 8 exceeds the ceiling: impossible. Either temperatures, heat extraction, or power input is mismeasured, or there is a hidden input.

## Summary

A refrigerator moves heat uphill at a price: COP_R = Q_c/W, ceiling T_c/(T_h − T_c), with Q_h = Q_c + W always. Vapour compression with throttling is the practical cycle; lift and heat leak set the bill. You can now size cooling, audit COP claims, and explain why cold is moved, not made. Forward: Topic 6 runs the same machine for heating, where the useful output is Q_h (node thermo-heat-engines).
