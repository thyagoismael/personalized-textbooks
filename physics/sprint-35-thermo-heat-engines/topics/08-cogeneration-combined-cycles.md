# Topic 8 — Cogeneration, Combined Cycles, and Engineering Trade-Offs

A gas turbine exhausts gas at 600 °C. Throwing that heat away is legal and common, but it is throwing away fuel already paid for. Two strategies recover value. A **combined cycle** stacks a steam plant under the gas turbine, making more electricity from the same fuel. **Cogeneration**, also called combined heat and power (CHP), sells or uses the rejected heat itself for buildings, factories, or desalination. Both are applications of one principle from Topic 7: extract work at the highest temperature first, then use what remains at its own grade.

Definitions. A **gas turbine** (Brayton cycle) compresses air, burns fuel at roughly constant pressure, expands hot gas through a turbine, and exhausts still-hot gas. Simple-cycle efficiency is 0.35 to 0.42. A **heat-recovery steam generator** (HRSG) is a boiler heated by turbine exhaust instead of a flame. **Total fuel utilisation** in cogeneration counts electricity plus useful heat over fuel heat; it can exceed 0.80 without violating anything, because heat and work are different grades of energy and the denominator counts fuel once. Confusing total utilisation with electrical efficiency is the standard sales trick in this field; keep them separate.

## Combined cycle arithmetic

Fuel heat 100 units enters a gas turbine at η = 0.40: electricity 40, exhaust heat 60 at about 600 °C. The HRSG and steam cycle convert exhaust heat at η_steam = 0.33 relative to heat delivered to steam: additional electricity 0.33 × 60 = 19.8. Total electricity 59.8, overall η ≈ 0.60. Modern plants reach 0.60 to 0.64, the highest electrical efficiency of any fossil plant. The general formula for two stacked engines, where the second feeds on the first's rejection, is:

$$η_{total} = η_1 + (1 - η_1) η_2$$

Check the limit: if both stages were Carnot engines between 1800 K, 900 K, and 300 K, η_1 = 0.50, η_2 = 0.667, total = 0.50 + 0.50 × 0.667 = 0.833, exactly the single Carnot value 1 − 300/1800. Stacking approaches the overall ceiling; it never exceeds it. Real stages fall short at each level, and the formula shows where: improving the topping gas turbine helps twice, once directly and once by leaving hotter exhaust, while the bottoming steam cycle works with whatever temperature remains. **Organic Rankine cycles** use refrigerants instead of water as bottoming fluid for lower-temperature sources, 100–300 °C industrial waste heat or geothermal brine, at η of 0.10 to 0.20 — worthwhile when heat is free and continuous.

## Cogeneration arithmetic and its trap

A factory needs 10 MW electricity and 15 MW process steam. Separate supply: grid electricity from a 0.42 plant needs 23.8 MW fuel; a boiler at 0.90 needs 16.7 MW fuel; total 40.5 MW. Cogeneration: a gas turbine or engine generates 10 MW at η_electric = 0.35, burning 28.6 MW fuel and rejecting 18.6 MW, of which 15 MW is recovered as useful steam. Total fuel 28.6 MW against 40.5 MW separate, a 29% saving. Total utilisation = (10 + 15)/28.6 = 0.87. Both numbers are honest; they answer different questions. The trap is quoting 0.87 as if it were electrical efficiency, or building cogeneration where heat demand is seasonal or distant. Heat is expensive to transport: steam pipes lose energy and money with distance, so cogeneration belongs where heat load sits beside the plant, all year — refineries, paper mills, hospitals, district heating in cold cities, sugar and ethanol mills in Brazil burning bagasse for process steam and exporting surplus electricity, a textbook cogeneration industry.

The decision variables are ratios and timing. **Heat-to-power ratio** of demand must roughly match what the machine produces. If heat demand vanishes in summer, the plant either dumps heat, losing its advantage, or shuts down. Electricity travels far cheaply; heat does not. Fuel price, electricity price, carbon cost, reliability value, and capital cost complete the trade-off. Thermodynamics sets the menu; economics and load shape choose the dish.

Other trade-offs recur across this sprint. Efficiency versus power density: aircraft and vehicles pay for kilograms. Efficiency versus capital: peak-load plants run few hours, so cheap and inefficient beats expensive and efficient. Efficiency versus flexibility: a plant that starts in ten minutes serves a grid with solar ramps better than a slightly more efficient plant that needs a day. Efficiency versus emissions and water: air-cooled condensers save water and lose efficiency; carbon capture consumes 20–30% of plant output, a thermodynamic tax paid for emissions. There is no single optimum, only optima under stated constraints. Stating constraints honestly is most of engineering judgment.

> **Misconception:** "Cogeneration at 87% total utilisation beats a combined cycle at 60%, so combined cycles are obsolete." The 87% counts low-temperature heat as equal to electricity. If the customer needs only electricity, cogeneration delivers 35% electrical efficiency and dumps the rest. Compare like with like: electrical efficiency for power, total utilisation only when heat is genuinely used, at the time and place produced.

> **Misconception:** "Waste-heat recovery is always worth it because the heat is free." The heat is free; the exchangers, pipes, pumps, maintenance, and downtime are not. Low-temperature, intermittent, or distant heat often fails the economic test even though recovery is thermodynamically possible. Free fuel does not mean free plant.

## Worked checks

**Check 1 — combined cycle.** Gas turbine η_1 = 0.42, steam bottoming η_2 = 0.35 on exhaust heat. Total = 0.42 + 0.58 × 0.35 = 0.623. Fuel 100 MW gives 62.3 MW electricity, rejecting 37.7 MW, mostly at the steam condenser near ambient. Compare simple steam plant at 0.42: same fuel, 42 MW. The combined cycle's advantage is the high topping temperature of gas-turbine combustion, near 1500–1700 K at turbine inlet, harvested before steam making.

**Check 2 — cogeneration versus separate.** Worked above: 28.6 MW fuel cogeneration versus 40.5 MW separate for 10 MW electric plus 15 MW heat. Primary energy saving = (40.5 − 28.6)/40.5 = 29%. If heat demand drops to 5 MW in summer and excess is dumped, cogeneration fuel stays 28.6 MW for 10 MW electric plus 5 MW heat, while separate supply needs 23.8 + 5.6 = 29.4 MW. Saving nearly vanishes. Load shape decides.

**Check 3 — bagasse mill.** A sugar mill burns bagasse, generating 30 MW electricity for itself and export, plus 70 MW process steam, from 125 MW fuel heat. Total utilisation = 100/125 = 0.80. Electrical efficiency alone = 30/125 = 0.24, unimpressive until the steam's value is counted. Both figures must be reported.

**Check 4 — bottoming waste heat.** Industrial exhaust offers 20 MW heat at 350 °C. Organic Rankine at η = 0.18 gives 3.6 MW electricity. At 8000 h/year that is 28,800 MWh. Whether it pays depends on electricity price against equipment cost, not on the heat being "free".

## Calculation exercises

1. A combined cycle has η_1 = 0.38 and η_2 = 0.32. Find total efficiency and electricity from 300 MW fuel heat. Compare with a simple steam plant at 0.40 on the same fuel.
2. Two Carnot stages operate 1600 K to 800 K and 800 K to 300 K. Compute each efficiency and total via the stacking formula. Verify against single Carnot 1600 K to 300 K.
3. A hospital needs 4 MW electricity and 6 MW heat, continuously. Separate: grid plant η = 0.45, boiler η = 0.92. Cogeneration: η_electric = 0.36, recoverable heat fraction 0.50 of fuel. Find fuel use in both schemes and percentage saving. Check whether recovered heat meets demand.
4. In exercise 3, summer heat demand falls to 2 MW. Recompute separate fuel and cogeneration fuel (machine still makes 4 MW electric, excess heat dumped). Does cogeneration still save fuel?
5. A plant reports total utilisation 0.85, electrical efficiency 0.30, fuel heat 200 MW. Find electricity, useful heat, and rejected heat. What would a combined cycle at 0.60 deliver from the same fuel, and when is each plant the right choice?
6. Waste heat of 50 MW at 250 °C feeds an organic Rankine cycle at η = 0.15, running 7000 h/year. Find power, annual electricity, and value at R$ 0.60 per kWh.
7. A peak-load plant runs 400 h/year; a base-load plant runs 8000 h/year. Both are 500 MW. Efficiency upgrade from 0.38 to 0.42 costs the same for each. Find annual fuel-heat saving for each and state which plant should get the upgrade.
8. Carbon capture consumes 25% of a combined cycle's gross output. Gross η = 0.60 on 400 MW fuel. Find gross power, capture consumption, net power, net η.

## Essay prompts

1. Explain combined cycle and cogeneration to a mayor choosing a plant for a city with cold winters and a hospital district. Include when each wins and the numbers you would demand.
2. "Total utilisation 90%" appears in a vendor brochure. Write the audit: definitions, questions, and the calculation that reveals whether fuel is actually saved.
3. Efficiency is one objective among power density, capital cost, flexibility, water, and emissions. Pick two machines from this sprint and show how the ranking flips when the objective changes.

## Solutions

1. Total = 0.38 + 0.62 × 0.32 = 0.578. Electricity = 0.578 × 300 = 173 MW. Simple steam: 120 MW. Combined cycle delivers 44% more electricity from the same fuel.
2. η_1 = 1 − 800/1600 = 0.50. η_2 = 1 − 300/800 = 0.625. Total = 0.50 + 0.50 × 0.625 = 0.8125. Single Carnot: 1 − 300/1600 = 0.8125. Exact agreement; stacking cannot beat the overall ceiling.
3. Separate fuel = 4/0.45 + 6/0.92 = 8.89 + 6.52 = 15.41 MW. Cogeneration fuel = 4/0.36 = 11.11 MW. Recovered heat = 0.50 × 11.11 = 5.56 MW, slightly short of 6 MW demand; a small supplementary boiler burning about 0.48 MW fuel covers the gap, total about 11.6 MW. Saving about (15.41 − 11.6)/15.41 = 25%. Stating the shortfall is part of honest accounting.
4. Separate: 8.89 + 2/0.92 = 8.89 + 2.17 = 11.06 MW. Cogeneration: 11.11 MW fuel, dumping excess heat. Cogeneration now uses slightly more fuel. Seasonal heat demand can erase the entire advantage.
5. Electricity = 60 MW. Useful heat = 0.85 × 200 − 60 = 110 MW. Rejected = 200 − 170 = 30 MW. Combined cycle: 120 MW electricity, no useful heat. Cogeneration wins where 110 MW heat is used on site continuously; combined cycle wins where only electricity is wanted.
6. Power = 0.15 × 50 = 7.5 MW. Annual = 7.5 × 7000 = 52,500 MWh = 52.5 × 10⁶ kWh. Value = 52.5 × 10⁶ × 0.60 = R$ 31.5 million per year, before operating costs. That revenue is what equipment must beat.
7. Fuel saving rate at 500 MW: 500/0.38 − 500/0.42 = 1316 − 1190 = 125 MW thermal. Base-load annual saving = 125 × 8000 = 1,000,000 MWh thermal. Peak-load: 125 × 400 = 50,000 MWh. Same upgrade, twenty times the value in base load. Upgrade the base-load plant; keep the peaker cheap.
8. Gross power = 0.60 × 400 = 240 MW. Capture consumes 0.25 × 240 = 60 MW. Net = 180 MW. Net η = 180/400 = 0.45. Capture returns the plant to simple-steam efficiency while removing most CO₂; that trade is the policy question, stated in numbers.

## Summary

Combined cycles stack engines, η_total = η_1 + (1 − η_1)η_2, reaching about 0.60 electrical efficiency. Cogeneration uses rejected heat directly, reaching total utilisation above 0.80 when heat demand is local and continuous. You can now compute both, audit utilisation claims, and weigh efficiency against capital, flexibility, and load shape. Forward: phase transitions and real fluids next (node thermo-phase-transitions), where steam tables get their foundation.
