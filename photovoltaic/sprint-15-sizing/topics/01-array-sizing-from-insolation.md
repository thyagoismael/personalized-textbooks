# Topic 1 — Array Sizing from Insolation

Array sizing answers one question: how many peak watts (Wp) of modules must be installed so that, at a stated site and in a stated design period, the system delivers a stated daily energy? The inputs are a load energy, a solar resource, and a loss allowance. Everything else — module count, roof area, inverter size, battery size — follows from those three. Sizing is therefore arithmetic with stated assumptions, not guesswork, and a defensible design shows its inputs so another person can reproduce or challenge them.

The solar resource for sizing is expressed as **peak sun hours** (PSH): the daily insolation in kWh/m² divided by 1 kW/m², giving an equivalent number of hours at standard test irradiance. A site receiving 5.0 kWh/m²/day has 5.0 PSH/day. A 1 kWp array ideally produces 1 kW × 5.0 h = 5.0 kWh/day before losses. Real systems deliver less. The ratio of actual AC energy to that ideal is the **performance ratio** (PR), typically 0.70–0.85 for a well-designed grid-connected rooftop system in a warm climate, lower with heavy shading, poor ventilation, or battery round-trip losses. The core sizing relation is:

E_day = P_array × PSH × PR

where E_day is in kWh/day, P_array in kWp, and PSH in h/day. Rearranged, P_array = E_day / (PSH × PR). For a household using 12 kWh/day, at 5.0 PSH and PR = 0.78, P_array = 12 / (5.0 × 0.78) = 12 / 3.90 = 3.08 kWp. With 550 Wp modules that is 3.08 / 0.55 = 5.6 modules, rounded up to 6 modules, or 3.30 kWp installed. Rounding is always to whole modules, and usually upward, because 5 modules (2.75 kWp) would deliver only 2.75 × 5.0 × 0.78 = 10.7 kWh/day on the design average — a built-in 11% shortfall.

Which PSH value belongs in the formula depends on the promise being made. An annual-average PSH sizes for annual energy balance, appropriate for grid-connected systems where the grid absorbs seasonal variation: summer surplus offsets winter deficit on the bill, subject to the local compensation rules. A worst-month PSH sizes for the hardest month, appropriate off-grid, where there is no grid to borrow from and a December shortfall is a blackout, not a larger bill. The difference is large. Suppose annual PSH is 5.2 but the worst month is 3.8. Sizing 10 kWh/day at PR 0.75 gives 10 / (5.2 × 0.75) = 2.56 kWp on the annual figure, but 10 / (3.8 × 0.75) = 3.51 kWp on the worst-month figure — 37% more array. Neither is "correct" in isolation; each answers a different design question, and confusing them is a common cause of off-grid disappointment.

Area follows from module efficiency. At 21% efficiency, 1 kWp needs 1 / (1 kW/m² × 0.21) = 4.76 m² of module. The 3.30 kWp array above needs about 15.7 m² of modules, and roughly 18–20 m² of usable roof once gaps, setbacks, and access paths are included. Checking area early prevents designing a system that cannot physically fit. Conversely, a fixed area caps the array: 25 m² of usable roof at 4.76 m²/kWp, allowing 15% for gaps, holds about 25 × 0.85 / 4.76 = 4.46 kWp, whatever the load calculation wanted.

Two refinements matter. First, PR is not a constant of nature; it is built up from itemised losses (Topic 2), and using a borrowed PR from a different climate or architecture silently imports its assumptions. A battery system charging and discharging daily might have an effective PR near 0.65 where a grid system has 0.80, so the same load needs 0.80/0.65 = 1.23 times the array. Second, degradation: modules typically lose roughly 0.4–0.6% of output per year after the first year, so a system sized exactly to today's load delivers about 10% less in year 20 (0.995^20 ≈ 0.90). Designs that must still meet the load late in life either oversize initially by that factor or state plainly that output will fall.

Finally, sizing to energy is not sizing to power. A 3.3 kWp array does not supply 3.3 kW at every moment: at 08:00 with 300 W/m² irradiance it supplies roughly 3.3 × 0.30 × 0.85 ≈ 0.84 kW. Loads that must run at a specific time need either grid support, storage, or load shifting. Energy sizing sets the daily total; the architecture decides when that energy is available.

A worked sensitivity check shows how much the inputs matter. Take the 12 kWh/day household: at PSH 5.0 and PR 0.78 the requirement was 3.08 kWp. If the true PSH for the chosen tilt and azimuth is 4.6 rather than 5.0 — an 8% resource error, easily made by using horizontal-surface data for a tilted plane or ignoring a neighbour's tree — the requirement becomes 12 / (4.6 × 0.78) = 3.34 kWp, one module more. If PR is really 0.72 because the roof is poorly ventilated and dusty, the requirement at PSH 5.0 becomes 12 / (5.0 × 0.72) = 3.33 kWp. Errors in either input propagate one-for-one into array size, which is why site data and an honest loss budget are worth more than a third decimal place in the division. It also explains the value of a stated margin: adding one module (0.55 kWp on a 3.3 kWp system, +17%) covers the combined plausible error in PSH and PR, at a cost that is usually a small fraction of total system price because mounting, inverter and labour are already paid for. The opposite error — sizing to a hoped-for load reduction that never happens — is equally common: if the household actually uses 14 kWh/day rather than the audited 12, the 3.30 kWp array delivering about 12.9 kWh/day covers 92% of consumption, and the shortfall appears on every bill. Load audit quality (PV-014) therefore bounds sizing quality; no formula repairs a wrong input. Finally, record the design basis in writing: load, PSH source and period, PR build-up, module count, and expected daily and annual energy. That one paragraph is what commissioning (PV-017) later verifies against, and what distinguishes a design from a sales estimate.

> **Misconception:** "A 3 kWp system produces 3 kW." Peak watts are a rating at 1,000 W/m² and 25 °C cell temperature, conditions rarely met on a hot roof. Instantaneous output scales with irradiance and falls with temperature; the useful sizing quantity is daily energy, P × PSH × PR, not the nameplate power. A related error is sizing an off-grid system on annual-average sun and then blaming the modules for winter shortfalls that the arithmetic predicted.

## Worked examples

**Example 1 — Grid-connected rooftop.** Load 15 kWh/day, PSH 5.4, PR 0.80. P = 15 / (5.4 × 0.80) = 15 / 4.32 = 3.47 kWp. Modules of 550 Wp: 3.47 / 0.55 = 6.3, so 7 modules = 3.85 kWp. Expected average delivery: 3.85 × 5.4 × 0.80 = 16.6 kWh/day, about 11% above load — headroom that absorbs degradation and load growth, or could be trimmed if budget dominates.

**Example 2 — Off-grid worst month.** Load 4.0 kWh/day, worst-month PSH 3.6, PR 0.68 (battery losses included). P = 4.0 / (3.6 × 0.68) = 4.0 / 2.448 = 1.63 kWp, so 3 × 550 Wp = 1.65 kWp. In the best month, PSH 6.0, the same array could deliver 1.65 × 6.0 × 0.68 = 6.7 kWh/day; the surplus is curtailed once batteries are full unless extra loads are scheduled then.

**Example 3 — Area-limited design.** Usable roof 20 m², modules 21% efficient, 15% lost to gaps and setbacks. Maximum array = 20 × 0.85 × 0.21 × 1 kW/m² = 3.57 kWp. At PSH 5.0 and PR 0.78, delivery = 3.57 × 5.0 × 0.78 = 13.9 kWh/day. If the load is 18 kWh/day, the roof covers 77% of it; the honest design states that fraction rather than promising full offset.

## Exercises

1. A load is 9 kWh/day, PSH = 4.8, PR = 0.76. Find required kWp and the number of 450 Wp modules, rounding up. What daily energy will the rounded array deliver?
2. A 5.5 kWp array operates at PSH 5.6 with PR 0.79. Find average daily and annual (365-day) energy.
3. Annual PSH is 5.5, worst-month PSH is 4.0, load 6 kWh/day, PR 0.72. Size the array both ways and give the percentage difference.
4. Modules are 20.5% efficient. How much module area does a 4.4 kWp array need? If gaps add 18%, how much roof?
5. A system must still deliver 10 kWh/day in year 20. Degradation is 0.5%/year. PSH 5.0, PR 0.78. What initial kWp is required?
6. At 09:00 irradiance is 450 W/m² and temperature/derating factor is 0.88. What power does a 4.0 kWp array deliver? A 2 kW load runs then; how much comes from elsewhere?

## Solutions

1. P = 9 / (4.8 × 0.76) = 9 / 3.648 = 2.47 kWp. Modules: 2.47 / 0.45 = 5.5, so 6 modules = 2.70 kWp. Delivery = 2.70 × 4.8 × 0.76 = 9.85 kWh/day.
2. Daily = 5.5 × 5.6 × 0.79 = 24.3 kWh/day. Annual = 24.3 × 365 ≈ 8,880 kWh/year.
3. Annual: 6 / (5.5 × 0.72) = 1.52 kWp. Worst month: 6 / (4.0 × 0.72) = 2.08 kWp. Difference = 2.08/1.52 − 1 = 37% more array for worst-month sizing.
4. Area = 4.4 / 0.205 = 21.5 m² of module. With gaps: 21.5 × 1.18 = 25.3 m² of roof.
5. Year-20 factor 0.995^20 ≈ 0.905. Required initial delivery = 10 / 0.905 = 11.05 kWh/day. P = 11.05 / (5.0 × 0.78) = 2.83 kWp.
6. Power = 4.0 × 0.45 × 0.88 = 1.58 kW. The remaining 2.00 − 1.58 = 0.42 kW must come from grid or battery at that moment.

## Essay prompts

1. Explain why annual-average sizing is defensible for a grid-connected system but dangerous off-grid, using numbers for a site where worst-month PSH is 70% of the annual average. What design promise does each choice make?
2. A client asks for "a 5 kW system" without stating a load. List the questions that convert that request into a sizeable design, and explain what each answer changes in the arithmetic.
