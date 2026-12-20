# 4. Heat Capacity, Specific Heat, and Calorimetry

A cast-iron pan and an aluminium pan of the same mass go on the same burner. The aluminium heats faster and cools faster; the iron is slow to heat and holds its temperature when cold food lands in it. A litre of water takes stubbornly long to boil. These are not quirks. Each material demands a different amount of energy per degree, and that demand is measurable, tabulable, and decisive for cooking, engines, buildings, and whether a coastal city has mild nights.

## Definitions

**Heat capacity** C of a particular object is energy required per unit temperature rise, under stated conditions:

$$C = Q/ΔT$$

Units J/K. It belongs to the object: a bigger pan has bigger C. **Specific heat capacity** c is per unit mass:

$$c = C/m, \qquad Q = m c ΔT$$

Units J/(kg·K). It belongs to the material, approximately, at a given temperature and phase. For gases, constant-pressure and constant-volume values differ, c_p and c_v, because expanding gas does work; later sprints handle that. For solids and liquids the difference is small and one c usually suffices.

Water's c ≈ 4186 J/(kg·K) is exceptionally large. That is why water is a superb coolant and heat store, why oceans moderate climate, and why boiling a kettle costs noticeable electricity. The old calorie was defined through water: 1 cal raises 1 g water by 1 °C, so 1 cal = 4.186 J. Food Calories are kilocalories.

| Material | c, J/(kg·K) |
|---|---|
| Water (liquid) | 4186 |
| Ice | about 2100 |
| Steam | about 2000 |
| Cooking oil | about 2000 |
| Aluminium | 900 |
| Glass | 840 |
| Iron / steel | 450 |
| Copper | 385 |
| Lead | 130 |
| Air at constant pressure | about 1005 |

Values vary slightly with temperature and alloy. Use table values for estimates and say so; precision work measures the actual sample.

## Worked example 1: heating water and iron

Heat 0.50 kg water from 20 °C to 80 °C, ΔT = 60 K: Q = 0.50 × 4186 × 60 = 125,580 J, about 126 kJ. At 1500 W with no losses, time = 125,580/1500 ≈ 84 s. Real kettle, longer: container, losses, imperfect coupling.

Heat 0.50 kg iron through the same 60 K: Q = 0.50 × 450 × 60 = 13,500 J, about one ninth as much. Same mass, same ΔT, very different energy. Conversely, give both 13,500 J: iron rises 60 K, water rises 13,500/(0.50×4186) ≈ 6.4 K. Specific heat is thermal inertia per kilogram.

Check units: kg × J/(kg·K) × K = J. Check scale: 126 kJ is 0.035 kWh, since 1 kWh = 3.6 MJ. Boiling water is cheap in money, expensive in waiting, because power, not energy, is limited.

## Calorimetry: energy bookkeeping in isolation

**Calorimetry** measures heat transfers by temperature changes in a controlled, insulated system. Principle: in an isolated system with no work, total internal energy is constant, so energy lost by hot parts equals energy gained by cold parts:

$$Σ m_i c_i (T_f − T_i) = 0$$

Solving gives final equilibrium temperature as the heat-capacity-weighted average already used in Topic 2:

$$T_f = Σ C_i T_i / Σ C_i, \qquad C_i = m_i c_i$$

This holds when no phase change occurs and c values are roughly constant. Topic 5 adds phase-change terms. A real **calorimeter** is an insulated container whose own heat capacity must be included; ignoring the cup is a standard student error and a real laboratory correction.

## Worked example 2: mixing water, then a hot metal

Mix 0.20 kg water at 80 °C with 0.30 kg water at 20 °C. Same c cancels: T_f = (0.20×80 + 0.30×20)/0.50 = (16 + 6)/0.50 = 44 °C. Note it is not 50 °C; the larger cold mass wins. Weighted average must lie between endpoints, closer to the larger heat capacity. Both checks pass.

Now drop 0.10 kg copper at 200 °C, c = 385, into 0.50 kg water at 20 °C in a calorimeter of heat capacity 50 J/K initially at 20 °C. Heat capacities: copper 38.5 J/K, water 2093 J/K, calorimeter 50 J/K. T_f = (38.5×200 + 2093×20 + 50×20)/(38.5+2093+50) = (7700 + 41,860 + 1000)/2181.5 ≈ 23.2 °C. The impressive 200 °C metal warms half a litre of water by only about 3 degrees. Temperature impresses; heat capacity decides.

Reverse the experiment to measure unknown c: heat a metal sample, drop it in known water, measure T_f, solve for c_metal. That is how school calorimetry identifies metals, and how industry measures materials when tables are not trusted. Errors come from heat loss during transfer, incomplete equilibration, and thermometer perturbation, Topic 2.

## Worked example 3: thermal storage

A 200 litre water tank, 200 kg, stores energy by warming from 30 °C to 60 °C: Q = 200 × 4186 × 30 ≈ 25.1 MJ = 7.0 kWh of thermal energy. That is a meaningful household store: a solar collector heating a tank by day for evening showers. Compare a 200 kg concrete block, c ≈ 880: Q = 200×880×30 ≈ 5.3 MJ, under one quarter as much. Mass for mass, water wins storage; concrete wins by being the building structure already, with no tank, leaks, or freezing risk. Engineering is trade-offs with numbers attached.

> **Misconception:** "Metal feels colder than wood, so metal has lower temperature or much higher specific heat." In the same room both are at room temperature. Metal conducts energy from your hand faster, Topic 8, so skin cools faster. Aluminium's c is higher than iron's, yet both feel cold compared with wood, whose c per kilogram is actually fairly high but conductivity is low. Touch reports heat flow, not temperature or c alone.

## Limits of Q = m c ΔT

The formula assumes no phase change, no chemical reaction, roughly constant c, and defined conditions. Over hundreds of degrees c drifts; precision work integrates c(T) dT. Gases need c_p or c_v specified. Evaporation, radiation loss, and stirring work can contaminate calorimetry. None of this invalidates the model; it defines its domain. State assumptions, estimate corrections, and check whether they matter for the decision at hand.

Also distinguish power from energy. A 2000 W heater delivers 2000 J each second. Temperature rise rate is dT/dt = P/(m c) when losses are negligible. Doubling mass halves heating rate at fixed power. Many "weak heater" complaints are really large thermal mass plus losses.

## Exercises

1. Find Q to heat 2.0 kg water from 25 °C to 100 °C. Time at 2000 W, no losses?
2. A 0.80 kg aluminium pan, c = 900, rises from 20 °C to 180 °C. Find Q. Same mass iron pan, c = 450: Q?
3. Mix 0.40 kg water at 90 °C with 0.60 kg water at 10 °C. Find T_f.
4. A 0.050 kg metal at 100 °C dropped into 0.200 kg water at 20 °C gives T_f = 24 °C, calorimeter negligible. Find c of metal. Which table metal is plausible?
5. A 1200 W heater heats 1.5 kg oil, c = 2000, for 2.0 minutes with 15% loss. Find ΔT.
6. How much water at 80 °C must mix with 1.0 kg water at 20 °C to get 40 °C? Solve, do not guess.
7. A 500 kg concrete wall section, c = 880, cools 5 K overnight. Energy released? Compare with 100 kg water cooling 5 K.
8. An electric shower heats water flowing at 0.050 kg/s from 24 °C to 40 °C. Find required power, no losses. What flow is possible at 5500 W for the same ΔT?

## Solutions

1. Q = 2.0×4186×75 = 627,900 J ≈ 628 kJ. Time = 627,900/2000 ≈ 314 s, about 5.2 minutes.
2. Aluminium: 0.80×900×160 = 115,200 J. Iron: 0.80×450×160 = 57,600 J. Half the energy, though iron pans are usually heavier in practice.
3. T_f = (0.40×90 + 0.60×10)/1.0 = 42 °C.
4. Water gains 0.200×4186×4 = 3349 J. Metal loses 0.050×c×76 = 3.8c. So c ≈ 3349/3.8 ≈ 881 J/(kg·K), close to aluminium, 900.
5. Delivered energy = 1200×120×0.85 = 122,400 J. ΔT = 122,400/(1.5×2000) = 40.8 K.
6. Let m be hot mass: (80m + 20×1.0)/(m+1.0) = 40, so 80m+20 = 40m+40, 40m = 20, m = 0.50 kg. Check: weighted average of 80 and 20 with masses 0.5 and 1.0 is 40. Correct.
7. Concrete: 500×880×5 = 2.20 MJ. Water: 100×4186×5 ≈ 2.09 MJ. Five times the concrete mass stores about the same as the water.
8. Power = mass flow × c × ΔT = 0.050×4186×16 ≈ 3349 W. At 5500 W, flow = 5500/(4186×16) ≈ 0.082 kg/s, about 4.9 litres per minute.

## Essay prompts

1. Why do coastal cities have milder temperature swings than inland deserts? Use specific heat, mass involved, and heat transfer, with one estimate.
2. Explain how calorimetry can identify an unknown metal, and list three error sources with the direction each biases the result.
3. Water is an excellent coolant and store but a poor choice in some places. Argue both sides for a house, a car engine, and an electronics enclosure.

## Summary

Heat capacity C is per object, specific heat c per kilogram, and Q = m c ΔT for warming without phase change. In isolated mixing, final temperature is the heat-capacity-weighted average. Water's large c dominates cooking, cooling, climate, and storage estimates. Power sets rate; energy sets total rise.

What you can now do: compute heating energy and time, solve mixing problems including the container, and measure an unknown specific heat on paper.

Forward link: Topic 5 adds phase change, where energy flows with no temperature change at all (thermo-temperature-heat).
