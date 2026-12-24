# Topic 5 — Inverter Topologies: String, Micro, Hybrid, Isolated

Topology is the arrangement of conversion stages, transformers, and connections between array, battery, loads, and grid. It decides efficiency, safety, expandability, shading tolerance, and cost structure. The main families — string inverters, microinverters, power optimisers, battery inverters, and hybrid inverters — are best understood by where maximum-power tracking happens, where isolation happens, and what fails when one unit fails.

## String inverters

A string inverter takes one or more series strings, each on its own MPPT input, boosts to a DC bus, and inverts to grid or loads. Residential units span roughly 1–10 kW single-phase and 5–100 kW three-phase; utility units reach megawatts. Efficiency peaks around 97–98.5 percent. Cost per watt is lowest, installation is one box on a wall, and maintenance is centralised. Weaknesses: string-level tracking means shading or mismatch within a string costs more than module-level electronics would; a single failure stops the whole array; DC string voltage of 200–1000 V demands disciplined installation by qualified professionals.

Transformerless string inverters omit galvanic isolation for efficiency and weight, managing leakage currents and residual-current protection electronically. Isolated designs include a low-frequency transformer (heavy, robust, tolerant of surge) or high-frequency isolated DC–DC stage (lighter, complex). Isolation breaks DC fault paths, permits certain earthing arrangements, and can block DC injection into the grid; its cost is a few percent efficiency or added complexity. Grid codes in many jurisdictions accept certified transformerless units with monitoring; battery inverters for off-grid service often retain transformers for surge capability and isolation.

## Microinverters and optimisers

A microinverter mounts at each module (or pair), converting module DC directly to grid AC, typically 250–500 W per unit. Module-level MPPT maximises harvest under partial shading and mismatch, eliminates high-voltage DC wiring, and confines failures to one module. Costs per watt are higher, electronics live on the hot roof, and replacement requires roof access. Power optimisers are module-level DC–DC converters feeding a string inverter: module-level tracking and monitoring with central inversion, a middle path in cost and architecture, still with rooftop electronics.

Quantitatively, module-level electronics recover shading losses that string systems suffer. In unshaded, uniform arrays the gain may be 0–2 percent, rarely paying for itself; under complex shading with several orientations, gains of 5–20 percent are reported and can dominate the decision. The comparison must be site-specific simulation, not brochure percentages.

## Battery and hybrid inverters

A battery inverter converts battery DC to AC for loads and usually charges the battery from AC (grid or generator) in reverse. Surge rating — power for seconds to start motors — often doubles continuous rating in transformer-based designs. A hybrid inverter combines array MPPT inputs, battery connection, grid connection, and backup output in one unit, managing energy flows among all four ports. Hybrids dominate new residential storage because integration simplifies installation and control: self-consumption, backup reserve, time-of-use arbitrage, and grid-support functions are firmware modes.

AC-coupled storage adds a battery inverter to an existing grid-tie system, charging from AC; DC-coupled hybrids charge battery directly from array DC, avoiding one conversion. Round-trip efficiency favours DC coupling for solar-charged energy; AC coupling favours retrofit flexibility and independent sizing. The architecture sprint develops this comparison; here the topology vocabulary suffices.

## Selection criteria

Selection weighs: array size and shading; grid connection or off-grid duty; battery presence and voltage; surge loads; expandability; monitoring granularity; environment (heat, dust, salt); warranty and service network; and total cost including installation labour. Efficiency differences of 1 percent matter less than correct sizing, shading architecture, and reliability. A topology that cannot expand, cannot start the largest motor, or cannot be serviced locally is wrong however efficient its datasheet peak.

Monitoring granularity follows topology. String systems report per-tracker energy, enough to spot string faults and soiling trends. Module-level systems report per-module production, locating failed modules, shading changes, and connector problems precisely, at the cost of communications complexity and data management. For small residential systems the diagnostic value is convenience; for commercial fleets it is maintenance economics, dispatching crews to identified faults instead of searching roofs.

Warranty structure also differs. String inverters carry 5–12 year warranties with replacement a wall-mounted swap. Microinverters often carry 20–25 year warranties, matching module life, because roof replacement labour is expensive and failure probability per unit must be very low. Comparing topologies on purchase price without warranty, service access, and expected replacement labour understates lifetime cost differences in both directions.

Fire and rapid-shutdown requirements increasingly shape topology. Module-level electronics can reduce array voltage to safe levels on shutdown, a requirement in some jurisdictions for rooftop systems and a safety benefit firefighters value. String systems add rapid-shutdown devices per module or string to achieve the same, narrowing the architectural gap. Regulation, not only energy yield, now drives topology choice in several markets.

Aesthetics and planning constraints occasionally decide: visible wall equipment, roof penetrations, and cable routes matter to owners and regulators, and topology choices that hide electronics at modules or centralise them in utility spaces solve different problems.

End-of-life planning differs too: central inverters are replaced as units, module electronics are replaced with roof work, and recyclers handle both streams differently.

> **Misconception:** Microinverters are always superior because they track every module, and transformerless means unsafe. In unshaded arrays module-level gain is small against higher cost and rooftop service burden; certified transformerless inverters meet safety codes through monitoring and protection design. Topology superiority is conditional on site, shading, service access, and duty.

## Worked examples

**Example 1 — Shading gain estimate.** Array 5 kW, annual yield 7500 kWh with string inverter. Complex shading costs an estimated 8 percent recoverable by module-level electronics: 600 kWh/year. At a teaching value of R$ 0.90/kWh, gain is R$ 540/year. If microinverters cost R$ 4000 more installed, simple payback is about 7.4 years before reliability differences — marginal, and sensitive to the shading estimate.

**Example 2 — Surge sizing.** Loads: refrigerator compressor running 150 W, starting surge 900 W; pump running 750 W, surge 3000 W; other loads 500 W. Worst credible coincident surge ≈ 900 + 3000 + 500 = 4400 W if both start together, or about 3650 W if refrigerator already running. A 3 kW continuous inverter needs surge rating above roughly 4.4 kW for seconds, or load management to stagger starts.

**Example 3 — Conversion path efficiency.** DC-coupled hybrid: array to battery through MPPT 0.97, battery round-trip 0.95, inverter 0.96: overall ≈ 0.885. AC-coupled: array inverter 0.97, battery charger 0.95, battery 0.95, battery inverter 0.96: ≈ 0.84. The extra conversion costs about 4–5 percent of stored solar energy.

## Exercises

1. A 6 kW array yields 9000 kWh/year. Module-level electronics recover 3 percent. Find extra energy and annual value at R$ 0.85/kWh.
2. Battery inverter continuous 5 kW, surge 10 kW for 5 s. Loads running total 3.5 kW; a motor starts adding 5 kW surge. Does it start? What if running loads are 4.5 kW?
3. Compare stored-energy efficiency: DC-coupled factors 0.97, 0.95, 0.96 versus AC-coupled 0.97, 0.94, 0.95, 0.96.
4. String inverter efficiency 98 percent, microinverter 96.5 percent, same array unshaded yielding 8000 kWh at module terminals. Find AC energy each and difference.
5. A hybrid inverter has array input 8 kW, battery charge limit 5 kW, AC output 6 kW. Array produces 7.5 kW, loads 2 kW. How much can charge the battery, and what happens to the rest?
6. List topology choice for: (a) unshaded 400 kW commercial roof; (b) house with four roof orientations and chimney shading, no battery; (c) off-grid house with battery and large pump. Justify each in one sentence.

## Solutions

1. Extra = 270 kWh/year; value ≈ R$ 230/year.
2. Total surge demand 8.5 kW, within 10 kW surge: starts. At 4.5 kW running, demand 9.5 kW, still within surge but with little margin and thermal limits on repetition.
3. DC-coupled ≈ 0.885. AC-coupled ≈ 0.97 × 0.94 × 0.95 × 0.96 ≈ 0.832. Difference about 5 percentage points.
4. String: 7840 kWh. Micro: 7720 kWh. Difference 120 kWh/year in favour of string when unshaded, before shading recovery.
5. Surplus over loads is 5.5 kW; battery accepts 5 kW; remaining 0.5 kW is exported if permitted or curtailed.
6. (a) String inverters, lowest cost per watt, uniform array. (b) Microinverters or optimisers, module-level tracking across orientations and shading. (c) Battery/hybrid inverter with high surge rating, sized to pump starting.

## Essay prompts

1. Compare string, microinverter, optimiser, and hybrid topologies across tracking granularity, isolation, failure modes, expandability, and cost. Build a site-dependent selection method.
2. AC-coupled versus DC-coupled storage: conversion paths, retrofit logic, sizing independence, and efficiency. Quantify with a stated system.
