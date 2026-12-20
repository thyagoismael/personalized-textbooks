# Topic 7 — Real Engines Versus Ideal Limits: Where the Losses Go

Every ideal cycle in this sprint overpromises. Otto at r = 10 promises 0.60; the car delivers 0.30. Carnot between steam and condenser promises 0.62; the plant delivers 0.42. A fridge ceiling promises COP 9; the kitchen machine gives 2.5. The gap is not one loss but a stack of them, and engineering is the discipline of finding which layer of the stack is worth paying to shrink. This topic names the layers and puts numbers on each.

Definitions. **Irreversibility** is any process that generates entropy: friction, turbulence, heat flow across a finite temperature difference, unrestrained expansion, mixing, chemical reaction far from equilibrium. **Exergy** (availability) is the maximum useful work obtainable from a system or stream as it comes to equilibrium with the environment; irreversibility destroys exergy at a rate T_0 × S_gen, where T_0 is environment temperature and S_gen is entropy generated. Energy is conserved; exergy is not. That sentence is the whole theory of losses.

## The loss stack in a car engine

Start with fuel heat 100 units. The air-standard Otto ceiling at r = 10 allows 60 units of work. Real indicated work — work done by gas on pistons, from the pressure–volume diagram — is lower, perhaps 38 units, because burning takes time while the piston moves, heat leaks to cylinder walls and coolant, exhaust opens before expansion finishes (blowdown loss), and γ of hot gas is below 1.4. Then **pumping loss**: pushing exhaust out and drawing mixture in against a throttle costs several units, worse at part load. Then **mechanical friction**: piston rings, bearings, valve train, oil pump, alternator, water pump. What remains at the crankshaft, **brake work**, is about 30 units at a good operating point, less in city driving. The other 70 units leave as exhaust heat (about 30), coolant heat (about 30), and radiation, unburnt fuel, and friction heat (about 10). Percentages vary; the structure does not.

Note the order of attack. Raising compression attacks the ceiling itself. Better combustion chambers and injection attack indicated losses. Variable valve timing and downsizing attack pumping loss. Low-viscosity oil, roller followers, and electric accessories attack friction. Hybridisation attacks the operating point, letting the engine run only where its stack is thinnest, or not at all. Each technology in a modern engine maps to a named loss; none repeals Carnot.

## The loss stack in a power plant and a fridge

A steam plant burning fuel at flame temperature near 2000 K to make steam at 850 K destroys enormous exergy in the boiler, before the turbine sees anything. Energy accounting calls the boiler 90% efficient because 90% of fuel heat reaches steam. Exergy accounting is harsher: heat at 850 K against a 300 K environment carries exergy fraction 1 − 300/850 = 0.65, so even perfect transfer downgrades the fuel's work potential by a third. This is why combined cycles (Topic 8) put a gas turbine first: extract work at high temperature before making steam with the exhaust. Turbine blade friction, leakage, condenser temperature gap, and cooling-water pumping take their smaller shares afterward.

A refrigerator's stack: compressor motor and mechanical losses, throttling instead of expansion work, heat-exchanger gaps forcing extra lift, fan power, defrost, and heat leak through insulation and door seals. The throttling valve alone can waste 20–30% of potential performance compared with a reversible expansion, accepted because small expanders cost and fail. Large industrial systems sometimes justify expanders or ejectors; a domestic fridge does not.

Finite rate is the common root. Reversible processes are infinitely slow. Any machine delivering useful power in finite size must push heat across temperature gaps, move fluids at speed, and burn fuel in finite time. The design question is never "how do we reach the ceiling" but "where does the next real spent on loss reduction buy the most lifetime fuel saving". A power station running 8000 hours a year justifies exotic alloys for one efficiency point. A standby generator running 20 hours a year does not justify anything beyond starting reliably.

> **Misconception:** "Waste heat is energy destroyed, so recovering all of it would make efficiency 100%." Energy is not destroyed; its exergy is partly destroyed and the rest leaves at low temperature. Exhaust heat at 600 K still carries exergy fraction 1 − 300/600 = 0.50 relative to its heat, worth recovering. Coolant heat at 360 K carries fraction 0.17. Condenser heat at 310 K carries 0.03. Recovery value depends on temperature, not just joules. Counting joules without temperature is the first-law-only error.

> **Misconception:** "Friction is the main reason engines fall short of Carnot." In many machines friction is a minor layer. Combustion irreversibility, heat transfer across gaps, throttling, and mean-temperature effects usually dominate. Blaming friction leads to polishing bearings while the boiler destroys a third of the exergy upstream.

## Worked checks

**Check 1 — exergy destroyed.** Heat 1000 J flows from 600 K to 300 K across a wall. Entropy generated = 1000/300 − 1000/600 = 3.33 − 1.67 = 1.67 J/K. Exergy destroyed = T_0 S_gen = 300 × 1.67 = 500 J. Indeed heat at 600 K could have made 500 J of work via Carnot; heat at 300 K can make none against a 300 K environment. The wall destroyed exactly the work potential.

**Check 2 — grading a plant.** Fuel heat 100 MW, electric output 42 MW, environment 300 K, steam 850 K. Carnot ceiling from steam temperature: 0.647, but mean addition temperature is lower, and combustion downgrade happened before steam existed. Second-law efficiency against fuel exergy (roughly equal to fuel heat for this estimate) is 0.42. The honest statement: 58 MW of exergy destroyed or rejected, mostly in combustion and boiler heat transfer, then condenser rejection.

**Check 3 — part-load penalty.** A petrol engine at full load: brake η = 0.34. At quarter load, throttling and fixed friction reduce brake η to 0.20. Delivering 15 kW then needs fuel heat 75 kW instead of 44 kW at full-load efficiency. A hybrid or smaller engine running nearer full load captures much of that difference, which is why city fuel consumption improves so much with hybridisation.

**Check 4 — where to spend.** Two upgrades each save 1 MW of fuel heat in a plant running 8000 h/year: annual saving 8000 MWh thermal. In a standby unit running 50 h/year, the same upgrade saves 50 MWh. Identical thermodynamics, utterly different economics. Duty cycle decides.

## Calculation exercises

1. Fuel heat 100 units enters a car engine: indicated work 38, pumping loss 4, friction and accessories 5. Find brake work and brake efficiency. Where did the other units go, in categories?
2. Heat 2000 J flows from 800 K to 400 K. Find entropy generated and exergy destroyed with T_0 = 300 K. How much work could the heat have made at 800 K, and at 400 K?
3. Exhaust gas carries 30 kW of heat at 650 K; coolant carries 30 kW at 360 K; environment 300 K. Find exergy rate of each stream, approximated as heat × (1 − T_0/T). Which recovery project deserves priority?
4. A plant takes 250 MW fuel heat, delivers 105 MW electricity. Find η, rejected plus destroyed total, and cooling load if 130 MW leaves via condenser. Account for the remaining 15 MW in words.
5. A fridge ceiling COP is 9.0; real COP 2.7. It extracts 540 W. Find real power, minimum power, and extra power due to irreversibility. Annual extra electricity if it runs continuously.
6. An engine's brake efficiency is 0.33 at full load and 0.19 at the light load where it spends most time, delivering 20 kW. Find fuel heat rate in both cases and hourly saving from operating at the better point (as a hybrid would arrange).
7. Throttling in a fridge wastes performance: with an ideal expander COP would be 3.4 instead of 2.7, extracting 540 W. Find power in both cases and annual saving. Why is the expander usually rejected in domestic fridges?
8. Upgrade A raises plant η from 0.42 to 0.43 at 500 MW output, running 7500 h/year. Find fuel-heat saving per year in MWh. Upgrade B does the same for a 500 kW standby set running 60 h/year. Compare.

## Essay prompts

1. "Energy is conserved, so waste heat is not really wasted." Attack this using exergy and temperature, with one numerical example.
2. Rank the loss layers in a car engine, a steam plant, and a domestic fridge. Why does the dominant loss differ, and what design response does each dominance produce?
3. A minister proposes mandating Carnot efficiency for all new engines. Explain what is wrong with the proposal and what a sane standard would regulate instead.

## Solutions

1. Brake work = 38 − 4 − 5 = 29 units, brake η = 0.29. Remaining 71 units: exhaust heat, coolant heat, radiation, unburnt fuel, and the pumping and friction losses themselves ending as heat. Indicated shortfall from the 60-unit Otto ceiling (22 units) is combustion timing, wall heat loss, blowdown, and real-gas γ.
2. S_gen = 2000/400 − 2000/800 = 5.0 − 2.5 = 2.5 J/K. Exergy destroyed = 300 × 2.5 = 750 J. Work potential at 800 K: 2000 × (1 − 300/800) = 1250 J. At 400 K: 2000 × (1 − 300/400) = 500 J. Difference 750 J, matching.
3. Exhaust exergy = 30 × (1 − 300/650) = 30 × 0.538 = 16.2 kW. Coolant exergy = 30 × (1 − 300/360) = 30 × 0.167 = 5.0 kW. Exhaust recovery first; equal joules, triple the work potential.
4. η = 105/250 = 0.42. Non-electric total = 145 MW. Condenser takes 130 MW; remaining 15 MW leaves via stack gas, radiation, auxiliary drives, and generator losses. Energy balances: 105 + 130 + 15 = 250 MW.
5. Real power = 540/2.7 = 200 W. Minimum = 540/9.0 = 60 W. Extra = 140 W. Annual extra = 0.140 × 8760 = 1226 kWh. Irreversibility is a continuous tax.
6. Light load fuel = 20/0.19 = 105 kW. Better point: 20/0.33 = 60.6 kW. Saving 44.7 kW of fuel heat, about 4.5 litres of petrol per hour at 34 MJ/L (44.7 × 3600/34,000 = 4.7 L/h). Operating point is a first-order loss.
7. With expander: 540/3.4 = 159 W. Current: 200 W. Saving 41 W, annual 0.041 × 8760 = 359 kWh. Rejected domestically because a small two-phase expander adds cost, seals, and failure modes worth more than the saving at household electricity prices and fridge lifetimes; large systems may justify it.
8. Plant fuel before = 500/0.42 = 1190 MW; after = 500/0.43 = 1163 MW; saving 27.7 MW × 7500 h = 207,800 MWh thermal per year. Standby: fuel saving rate = 0.5/0.42 − 0.5/0.43 = 0.0277 MW; × 60 h = 1.66 MWh per year. Same point of efficiency, 125,000 times the annual value. Duty cycle is destiny.

## Summary

Real machines fall below ideal ceilings through a stack of irreversibilities: combustion and boiler downgrade, finite temperature gaps, throttling, pumping, friction, and bad operating points. Exergy, destroyed at T_0 S_gen, prices each layer by work potential, not joules. You can now audit a machine layer by layer and decide where improvement money belongs. Forward: Topic 8 combines cycles and uses rejected heat instead of discarding it (node thermo-heat-engines).
