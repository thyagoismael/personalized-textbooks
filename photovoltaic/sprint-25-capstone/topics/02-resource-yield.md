# Topic 2 — Solar Resource and Energy Yield Estimate

Topic 1 fixed the demand: 10.0 kWh/day, 4.0 kWh at night, 2.55 kW coincident peak excluding the shower. This topic fixes the supply side of the ledger: how much energy a kilowatt-peak of array actually delivers at this generic site, month by month, after every loss between sunlight and the load. The output is a specific yield — kilowatt-hours per kilowatt-peak per day — with an uncertainty band, because every later sizing and economic number multiplies it.

## Peak sun hours and performance ratio

Peak sun hours (PSH) compress a day's irradiance into equivalent hours at 1000 W/m². The stated case assumes 5.0 PSH/day annual average on the tilted plane and 4.0 PSH/day in the worst month. These are plane-of-array figures: tilt near latitude, azimuth roughly equator-facing (north-facing in most of Brazil), no significant shading. A real design takes them from a solar resource database for the coordinates and tilt, checks the monthly profile rather than only the annual mean, and verifies shading on site — a chimney or water tank shadow across one string at 15:00 is a yield loss no database knows about.

Not all of that irradiance becomes usable AC energy. The performance ratio (PR) bundles losses: module temperature above 25 °C (cells at 60–65 °C on a hot roof lose roughly 12–14 percent against nameplate at a −0.34 percent/°C power coefficient), inverter conversion (2–4 percent), cable losses (1 percent), soiling (2–5 percent depending on cleaning and dust), mismatch and availability (1–3 percent). A well-built small system achieves PR ≈ 0.75–0.82; this design uses PR = 0.75, deliberately conservative, and Topic 7 will test economics at PR = 0.70 and 0.80. Daily AC yield per kilowatt-peak is then

$$ Y = PSH \times PR = 5.0 \times 0.75 = 3.75 \text{ kWh/kWp/day} $$

annual average, and 4.0 × 0.75 = 3.0 kWh/kWp/day in the worst month. Annual specific yield is 3.75 × 365 ≈ 1370 kWh/kWp/year — a plausible generic figure for a good Brazilian site, and a number to sanity-check any vendor claim against: a promise of 1800 kWh/kWp/year at this resource implies PR ≈ 0.99, which is not engineering but advertising.

## Monthly profile and the worst-month question

Annual averages hide the design-relevant variation. If PSH ranges from 4.0 (worst month) to 5.8 (best), a system sized to average consumption exports heavily in summer and imports in winter; the grid absorbs the difference, and economics depends on export credit rules. An off-grid system, by contrast, must survive the worst month, sizing the array roughly 5.0/4.0 = 25 percent larger and curtailing summer surplus. The stated case is grid-connected with backup, so the array is sized near the annual balance with a worst-month check: Topic 3 will choose 3.3 kWp, yielding 3.3 × 3.75 ≈ 12.4 kWh/day average and 3.3 × 3.0 ≈ 9.9 kWh/day in the worst month — almost exactly the 10.0 kWh load even then, with the grid covering cloudy sequences. That near-coincidence is a consequence of the round numbers, and the design should say so rather than presenting it as optimisation.

Cloudy-sequence risk is separate from monthly averages. Three consecutive days at 1.5 PSH deliver 3.3 × 1.5 × 0.75 ≈ 3.7 kWh/day against 10 kWh load; no reasonable rooftop battery bridges that, and the grid (or a generator, in off-grid designs) is the honest answer. Backup duration claims must specify the weather assumption, or they are unfalsifiable.

## Degradation, soiling, and availability over life

Modules degrade, typically around 0.5 percent per year for modern crystalline silicon after initial settling. Over 15 years output falls to about 0.995¹⁴ ≈ 93 percent of first-year yield in year 15; lifetime energy is roughly 7 percent below fifteen times the first year. Economics that ignore degradation overstate revenue by that amount. Soiling is a maintenance variable: in dusty environments with no rain for months, losses can exceed 5 percent and cleaning pays; in rainy climates rain does the work. Availability — inverter downtime awaiting repair, grid outages during which a grid-tie system cannot export — takes another 1–2 percent in honest accounting. Each factor is small; multiplied together they are the difference between a brochure and a design.

Temperature deserves its own line because it couples resource and loss: the sunniest hours are the hottest, so peak power rarely reaches nameplate even under 1000 W/m². Cell temperature near 65 °C with a −0.34 percent/°C coefficient means about 13.6 percent below nameplate at solar noon on a hot day. Ventilation behind modules (roof-parallel mounting with an air gap versus flush) moves this by several percent and is a mounting-design decision, revisited in Topic 6.

## Uncertainty statement

The yield estimate carries uncertainty from resource data (±5 percent between databases and years), PR assumptions (±5 percent), shading surprises, and degradation spread. Combined, first-year yield uncertainty of ±8–10 percent is realistic for a careful small-system estimate. The design response is not false precision but sensitivity analysis: size components to discrete available ratings anyway (modules come in 550 Wp units, not continuous kilowatts), and test economics at yield ±10 percent. A design that only works at the central estimate does not work.

> **Misconception:** A 3.3 kWp array produces 3.3 kW whenever the sun shines, so daily energy is 3.3 kW times daylight hours. Nameplate power occurs only at 1000 W/m² and 25 °C cell temperature; real yield is PSH × PR per kilowatt-peak — here 3.75 kWh/kWp/day, not 3.3 kW × 11 h. Confusing power with energy is the most expensive arithmetic error in photovoltaics.

## Worked examples

**Example 1 — Specific yield.** PSH = 5.0, PR = 0.75: yield = 3.75 kWh/kWp/day, about 1370 kWh/kWp/year. A 3.3 kWp array generates 3.3 × 1370 ≈ 4520 kWh in year one (Topic 3 refines to 4517 with exact figures).

**Example 2 — Vendor claim check.** A proposal promises 6000 kWh/year from 3.3 kWp at this site. Implied specific yield = 6000/3.3 ≈ 1818 kWh/kWp/year, implying PR = 1818/(5.0 × 365) ≈ 1.00. Impossible after temperature and inverter losses; the proposal is rejected on arithmetic alone, before price is discussed.

**Example 3 — Worst month and cloudy sequence.** Worst month: 3.3 kWp × 4.0 PSH × 0.75 = 9.9 kWh/day versus 10.0 load — near balance. A three-day cloudy spell at 1.5 PSH: 3.7 kWh/day generation, deficit 6.3 kWh/day, 19 kWh over the spell. The battery (about 6.9 kWh usable, Topic 5) covers essential loads through part of it; the grid covers the rest. Both statements belong in the design, not only the first.

## Exercises

1. A variant site has PSH = 4.6 average, 3.5 worst month, PR = 0.76. Find specific yield per kWp per day (average and worst month) and per year.
2. What array size (kWp) balances a 10.0 kWh/day load on annual average at the case resource (5.0 PSH, PR 0.75)? What size balances it in the worst month (4.0 PSH)? Comment on the difference for grid-connected versus off-grid design.
3. A vendor claims PR = 0.88 for a roof-parallel system in a hot climate. Itemise a loss budget (temperature, inverter, cables, soiling, mismatch/availability) and assess the claim.
4. First-year yield is 4517 kWh. With 0.5 percent annual degradation, find year-10 and year-15 yield, and total 15-year energy. Compare with 15 × first year.
5. Shading from a water tank cuts plane-of-array irradiance by 8 percent in the worst month only. Recompute worst-month daily yield for 3.3 kWp and the monthly energy shortfall against 10.0 kWh/day load.
6. Yield uncertainty is ±10 percent. For 3.3 kWp at the case resource, give the first-year generation range and the corresponding range of grid import if consumption is 3650 kWh/year and all generation offsets consumption (ignore export credit differences for this exercise).

## Solutions

1. Average: 4.6 × 0.76 ≈ 3.50 kWh/kWp/day. Worst month: 3.5 × 0.76 = 2.66 kWh/kWp/day. Annual: 3.50 × 365 ≈ 1277 kWh/kWp/year.
2. Average balance: 10.0/(5.0 × 0.75) = 2.67 kWp. Worst-month balance: 10.0/(4.0 × 0.75) = 3.33 kWp, 25 percent larger. Grid-connected design can size near the average and let the grid absorb seasonality; off-grid must size near the worst month and curtail summer surplus, or accept winter deficits.
3. Temperature at 65 °C cells: about −13.6 percent alone, capping PR near 0.86 before any other loss. Inverter −3 percent, cables −1 percent, soiling −3 percent, mismatch/availability −2 percent multiply to roughly 0.86 × 0.97 × 0.99 × 0.97 × 0.98 ≈ 0.78. PR = 0.88 is not credible for hot roof-parallel mounting; it would require cool, ventilated, clean, premium equipment and still strain the temperature term.
4. Year 10: 4517 × 0.995⁹ ≈ 4318 kWh. Year 15: 4517 × 0.995¹⁴ ≈ 4211 kWh. Fifteen-year total ≈ 4517 × Σ0.995ⁿ (n = 0…14) ≈ 4517 × 14.48 ≈ 65,400 kWh, versus 67,755 kWh without degradation — about 3.5 percent less over the period (the year-15 annual shortfall is about 6.8 percent).
5. Effective worst-month PSH = 4.0 × 0.92 = 3.68. Yield = 3.3 × 3.68 × 0.75 ≈ 9.11 kWh/day. Shortfall versus load = 0.89 kWh/day, about 27 kWh over a 30-day month, imported from the grid.
6. Generation range: 4517 × 0.9 ≈ 4065 kWh to 4517 × 1.1 ≈ 4969 kWh. Net import = 3650 − generation: from −1319 kWh (net export) to −415 kWh — net exporter across the band in energy terms, though timing and export credit still determine the bill.

## Essay prompts

1. Performance ratio is where optimism hides. Build a loss budget for the stated case from first principles, defend PR = 0.75, and state what measurements after commissioning would confirm or refute it.
2. Annual-average sizing versus worst-month sizing is a values decision disguised as arithmetic. Argue both for the stated case, including export credit, backup expectations, and cloudy-sequence risk.
