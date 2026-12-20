# Topic 6 — Heat Pumps

A resistance heater turns 1 kWh of electricity into exactly 1 kWh of heat. A heat pump delivering the same warmth may use only a third as much electricity, because it does not convert electricity into heat; it uses electricity to move heat from outside air, ground, or water into the building. In a cold climate this is the difference between an affordable winter and a ruinous one. In Brazil the same machine, run in reverse, is the air conditioner; many split units already contain a reversing valve and can heat on cold nights in the South or in high-altitude towns.

Definitions. For heating, the useful output is heat delivered to the warm space, Q_h, so the **heating coefficient of performance** is:

$$COP_H = Q_h/W = (Q_c + W)/W = COP_R + 1$$

That final identity is exact for the same machine between the same reservoirs: heating COP exceeds refrigeration COP by exactly 1, because the work input itself ends up as part of the delivered heat. The Carnot ceiling is:

$$COP_{H,Carnot} = T_h/(T_h - T_c)$$

House at 293 K, outside at 273 K: ceiling = 293/20 = 14.7. Real air-source heat pumps achieve COP 3 to 4.5 in mild weather, falling toward 2 in severe cold as lift grows and frost forms on the outdoor coil. Even COP 2 halves the electricity of resistance heating. **Ground-source** (geothermal) heat pumps exchange heat with soil or groundwater near 283–288 K year-round, avoiding the worst lift and frost, at the cost of drilling or burying loop pipes.

## Why the advantage shrinks in cold weather

Two effects compound. First, the ceiling itself falls: at outside 253 K (−20 °C), ceiling = 293/40 = 7.3, half the mild-weather value. Second, the building loses heat faster exactly when the machine is weakest, because heat loss is proportional to indoor–outdoor difference. Designers therefore size heat pumps for a chosen outdoor temperature and add auxiliary resistance or gas heat for the coldest days, accepting lower efficiency for a few percent of hours rather than buying an oversized machine. **Defrost cycles** also cost: moisture freezes on the outdoor coil, blocking airflow; the machine periodically reverses to melt it, spending energy and briefly cooling the house.

The comparison that matters is against alternatives. Resistance heating: COP exactly 1. Gas boiler: efficiency 0.85 to 0.95, heat out over fuel heat in. Heat pump at COP 3 using electricity generated at 40% efficiency from gas: overall fuel-to-heat ratio = 0.40 × 3 = 1.2, still beating the boiler's 0.9. With electricity from hydro, wind, or solar, the heat pump's advantage in emissions is larger. In Brazil, where much electricity is hydroelectric, a heat pump heating water can beat both resistance showers and gas on running cost when COP stays high, though equipment cost and installation decide many real cases. **Heat-pump water heaters** heat a tank at COP 2.5 to 3.5, dumping cool air that is a bonus in a hot laundry room and a penalty in a cold one.

Industrial heat pumps apply the same idea at larger scale and higher temperature: recovering waste heat at 40 °C and delivering process heat or district heating at 80–90 °C, with COP 3 to 5 depending on lift. The rule is universal: small lift, high COP; the machine is a lever on temperature difference, and the lever shortens as the difference grows.

> **Misconception:** "COP 4 means 400% efficiency, so heat pumps create energy." Delivered heat Q_h = Q_c extracted from outside plus W. Three quarters of the delivered heat was already outside; the pump moved it. Energy is conserved exactly, and the second law is satisfied because work pays for moving heat uphill.

> **Misconception:** "Heat pumps stop working when it is cold because there is no heat outside." Air at −10 °C still contains enormous thermal energy; absolute zero is −273 °C. Performance degrades because lift grows, not because heat vanishes. Machines rated for severe cold operate at −25 °C, at reduced COP and capacity.

## Worked checks

**Check 1 — house heating.** A house loses 10 kW at outside 273 K, inside 293 K. Carnot COP 14.7, minimum power 0.68 kW. A real unit at COP 3.5 draws 2.86 kW and extracts 7.14 kW from outside air. Resistance heating would draw the full 10 kW. Saving: 7.14 kW, exactly the heat moved rather than made.

**Check 2 — COP_R plus one.** A machine cooling with COP_R = 2.8 between given reservoirs heats with COP_H = 3.8 between the same reservoirs. If a brochure quotes cooling COP 2.8 and heating COP 4.5 at the same temperatures, one number is wrong or conditions differ. This identity is a fast audit.

**Check 3 — seasonal cost.** A house needs 15,000 kWh of heat per winter. Resistance: 15,000 kWh electricity. Heat pump at seasonal average COP 3.0: 5000 kWh. At R$ 0.90 per kWh, bills are R$ 13,500 versus R$ 4500. The R$ 9000 annual saving is what pays for equipment, drilling, and installation; where winters are mild and heat demand small, the same arithmetic may never repay the capital.

**Check 4 — water heating.** Heating 200 litres of water from 20 °C to 55 °C needs 200 × 4186 × 35 = 29.3 MJ = 8.14 kWh of heat. Resistance element: 8.14 kWh electricity. Heat pump at COP 3: 2.71 kWh. A family doing this daily saves about 1980 kWh per year.

## Calculation exercises

1. A heat pump delivers 12 kW of heat at COP_H 4.0. Find electrical power and heat extracted from outside.
2. Inside 295 K, outside 275 K. Find Carnot heating COP and minimum power to deliver 9 kW. A real unit draws 2.7 kW; find its COP and fraction of ceiling.
3. A machine has COP_R = 2.6 cooling a room. What is its COP_H between the same reservoirs? It draws 1.2 kW; find cooling rate and heating rate in the two modes.
4. Outside falls from 280 K to 255 K, house stays 293 K. Find Carnot COP at both and percentage fall. Heat loss is proportional to temperature difference; by what factor does heat loss grow?
5. A house needs 8 kW of heat. Compare electricity draw: resistance; heat pump COP 3.2; heat pump COP 2.0 in severe cold. Then compare primary fuel if electricity comes from a 38% efficient gas plant and the alternative is a 92% efficient gas boiler.
6. Heat-pump water heater, COP 3.0, heats 150 kg of water from 18 °C to 50 °C daily. Find daily electricity, annual electricity, and saving versus resistance.
7. An industrial heat pump recovers heat at 313 K and delivers at 353 K, COP_H = 4.0, delivering 2 MW. Find power, recovered heat rate, Carnot ceiling, fraction achieved.
8. A vendor claims COP_H = 6.0 delivering heat at 330 K from a source at 270 K. Check against Carnot. What source temperature would make COP 6.0 exactly the Carnot ceiling for delivery at 330 K?

## Essay prompts

1. Explain to a homeowner why a heat pump beats a resistance heater without creating energy, and why its advantage shrinks on the coldest nights precisely when heat is needed most.
2. Brazil has abundant hydroelectricity and hot climate in most regions. Where do heat pumps make sense there — water heating, southern winters, industry, pool heating — and where do they not? Argue with COP and load size.
3. Compare heating a house with a gas boiler, resistance electricity from a gas-fired grid, and a heat pump on the same grid. Use numbers and state when each wins on fuel use.

## Solutions

1. Power = 12/4.0 = 3.0 kW. Extracted = 12 − 3 = 9.0 kW.
2. Carnot = 295/20 = 14.75. Minimum power = 9/14.75 = 0.61 kW. Real COP = 9/2.7 = 3.33. Fraction = 3.33/14.75 = 0.226.
3. COP_H = 3.6. Cooling rate = 2.6 × 1.2 = 3.12 kW. Heating rate = 3.6 × 1.2 = 4.32 kW. Difference is the 1.2 kW work input.
4. At 280 K: 293/13 = 22.5. At 255 K: 293/38 = 7.71. Fall = 66%. Heat loss factor = 38/13 = 2.92. Load nearly triples while ceiling falls by two thirds; hence auxiliary heat.
5. Resistance: 8 kW. COP 3.2: 2.5 kW. COP 2.0: 4.0 kW. Primary fuel via grid at COP 3.2: electricity 2.5 kW needs fuel 2.5/0.38 = 6.58 kW, versus boiler fuel 8/0.92 = 8.70 kW. Heat pump wins on fuel. At COP 2.0: fuel = 4.0/0.38 = 10.5 kW, worse than the boiler. Breakeven COP = 0.92/0.38 = 2.42.
6. Heat needed = 150 × 4186 × 32 = 20.1 MJ = 5.58 kWh. Electricity at COP 3: 1.86 kWh/day, 679 kWh/year. Resistance would use 2037 kWh/year. Saving about 1358 kWh/year.
7. Power = 2/4.0 = 0.50 MW. Recovered = 1.50 MW. Carnot = 353/(353 − 313) = 8.83. Fraction = 4.0/8.83 = 0.45, good for an industrial machine with careful exchangers.
8. Carnot = 330/(330 − 270) = 5.5. Claim 6.0 exceeds ceiling: impossible at those temperatures. For ceiling 6.0: 6 = 330/(330 − T_c) gives 330 − T_c = 55, T_c = 275 K. Even then a real machine would fall below.

## Summary

A heat pump delivers Q_h = Q_c + W with COP_H = Q_h/W = COP_R + 1 and Carnot ceiling T_h/(T_h − T_c). Small lift means large COP; severe cold attacks both COP and capacity while load rises. You can now compare heat pumps with resistance and boiler heating on electricity, fuel, and cost. Forward: Topic 7 gathers all losses that separate real machines from these ceilings (node thermo-heat-engines).
