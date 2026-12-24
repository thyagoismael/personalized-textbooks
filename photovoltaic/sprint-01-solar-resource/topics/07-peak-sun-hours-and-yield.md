# Topic 7 — Peak Sun Hours and First Yield Estimates

**Peak sun hours** (PSH) is the most used and most abused number in practical photovoltaics. It is defined as daily insolation divided by 1 kW/m²: PSH = H/(1 kW/m²), so a day delivering 5.2 kWh/m² has 5.2 peak sun hours. The name invites the image of 5.2 hours of full-strength Sun, and energetically that image is exact: the day's total energy equals what 5.2 hours at 1000 W/m² would deliver. But the actual day may have had eleven hours of varying irradiance peaking at 950 W/m², or a cloudy morning and a brilliant afternoon. PSH is an energy unit in disguise — numerically equal to kWh/m² per day — and it inherits all the qualifications of insolation: plane, period, and whether it is a mean, a worst month, or a single day. Used with those qualifications, it is the fastest route from resource to yield; used without them, it produces confident nonsense.

The first yield estimate for an array of rated power P (kWp) is E ≈ P × PSH × PR, where PR is the performance ratio, typically 0.75–0.85 for a well-built grid-connected system, lower for off-grid systems with battery round-trip losses. A 5 kWp array at a site with annual-mean PSH of 5.0 (in the plane of the array) and PR = 0.80 yields about 5 × 5.0 × 0.80 = 20 kWh per day, or 7300 kWh per year. The specific yield, annual energy per kilowatt-peak, is 1460 kWh/kWp in this example; values range from under 900 kWh/kWp in cloudy high-latitude sites to over 2000 kWh/kWp in arid low-latitude ones. Specific yield is the single best comparator of sites and designs, because it folds resource, orientation and losses into one number with units that cancel the system size.

Monthly variation is where design decisions live. A site may average 5.0 PSH annually while ranging from 6.2 in the best month to 3.8 in the worst, on a horizontal surface; tilting toward the equator compresses that range by favouring the low winter Sun. For a grid-connected system with net metering, where surplus in one month offsets deficit in another (generic Brazilian compensation rules are treated in a later sprint), the annual mean is nearly sufficient. For an off-grid system, the worst month sizes the array and the battery: a load of 10 kWh per day with worst-month PSH of 3.8 and PR of 0.70 (including battery losses) needs P = 10/(3.8 × 0.70) = 3.76 kWp, whereas sizing on the annual mean of 5.0 would give 2.86 kWp and fail every winter. The ratio between worst-month and annual-mean PSH is thus a direct cost driver off-grid, and it grows with latitude and with seasonal cloudiness, such as a rainy season coinciding with winter.

Variability operates on every timescale. Within a day, clouds cause irradiance ramps of hundreds of watts per square metre in seconds, which inverters and grids must ride through. Between days, daily insolation at a typical site has a standard deviation of 25–40% of the mean, with sequences of poor days during rainy spells. Between years, annual insolation varies by roughly ±3–6% around the long-term mean in most climates. Design language reflects this: P50 yield is the median expectation, exceeded in half of years; P90 yield, exceeded in 90% of years, is used where lenders require conservative revenue. A system quoted at P50 = 7300 kWh per year might have P90 ≈ 6900 kWh per year. Confusing a single good year, or a satellite record's best year, with the long-term mean overstates revenue by several percent — small compared with orientation errors, large compared with project margins.

Temperature quietly taxes the yield, and it belongs in any first estimate even before the detailed treatment in PV-004. Module power falls by roughly 0.34–0.40% per degree Celsius of cell temperature above 25 °C for crystalline silicon. Cells in full Sun run 20–30 °C above ambient, so at 30 °C ambient and 1000 W/m², cell temperature near 55–60 °C costs about 10–13% of nameplate power at that moment. Hot climates therefore have a double character: more insolation, but a lower performance ratio. A site with PSH 6.0 and PR 0.76 yields the same specific energy as a cooler site with PSH 5.7 and PR 0.80. Comparing sites by PSH alone, without temperature, misranks them.

A worked sizing ties the pieces together. A building uses 450 kWh per month, about 15 kWh per day. Site plane-of-array PSH averages 5.3 annually. With PR = 0.80, required array P = 15/(5.3 × 0.80) = 3.54 kWp, so about 3.6 kWp — for example seven 550 W modules giving 3.85 kWp, yielding about 3.85 × 5.3 × 0.80 = 16.3 kWh per day on annual average, roughly 490 kWh per month, with seasonal swing around that mean. Every number in that chain is an assumption that later sprints refine: PSH from data sources (Topic 8), PR from a loss budget, module count from voltage windows (PV-005). The discipline is to state each assumption so a reviewer can challenge the weakest one, rather than to present a single unchallengeable answer.

A final distinction protects against a common sales error: peak sun hours in the plane of the array differ from horizontal peak sun hours, and the difference is the transposition gain or loss of Topic 5. A tilted equator-facing array at latitude 25 degrees may collect 5 to 10 percent more annual insolation than the horizontal surface, concentrated in winter, while a shallow east-facing roof may collect less than horizontal in winter and more on summer mornings. Quoting horizontal PSH for a tilted array understates yield; quoting optimally tilted PSH for a constrained roof overstates it. Every PSH figure in a proposal should therefore carry its plane, and every yield estimate should show whether PSH, performance ratio, or both were adjusted to reach the promised energy. Reviewers who force that decomposition catch most inflated estimates before money is committed, because optimism usually hides in whichever factor is left unstated.

> **Misconception:** Peak sun hours are the hours of daylight, or the hours the Sun is strong. They are daily insolation in units of 1 kW/m² — an energy total — and a 12-hour day commonly contains only 4–6 peak sun hours.

## Worked examples

1. **Yield from PSH.** P = 8 kWp, PSH = 4.6, PR = 0.79. E = 8 × 4.6 × 0.79 = 29.1 kWh per day; annual ≈ 29.1 × 365 = 10,620 kWh; specific yield = 10,620/8 = 1328 kWh/kWp.
2. **Worst-month sizing.** Load 6 kWh per day, worst-month PSH 3.5, PR 0.70. P = 6/(3.5 × 0.70) = 2.45 kWp.
3. **Temperature tax.** Cell temperature 58 °C, coefficient −0.38%/°C. Loss = (58 − 25) × 0.38% = 12.5% below nameplate at that irradiance.

## Exercises

1. Daily insolation is 4.35 kWh/m². State PSH. A 3 kWp array with PR 0.78: find daily energy.
2. A 10 kWp system yields 14,600 kWh in a year. Find specific yield and implied mean daily PSH × PR product.
3. Load 12 kWh per day; annual PSH 5.4, worst-month PSH 4.0, PR 0.80 grid-connected and 0.68 off-grid. Size the array both ways and compare.
4. Cell temperature 63 °C, coefficient −0.36%/°C. Find power of a 550 W module at 1000 W/m², ignoring other losses.
5. P50 annual yield is 9000 kWh; interannual standard deviation is 4.5%. Estimate P90 using P90 ≈ P50 × (1 − 1.28 × 0.045).
6. Monthly consumption 600 kWh in a 30-day month; PSH 5.0, PR 0.80. Find array size in kWp.

## Solutions

1. PSH = 4.35 h. E = 3 × 4.35 × 0.78 = 10.2 kWh.
2. Specific yield = 1460 kWh/kWp. Daily energy per kWp = 4.0 kWh, so PSH × PR = 4.0 (e.g. PSH 5.0, PR 0.80).
3. Grid: P = 12/(5.4 × 0.80) = 2.78 kWp. Off-grid: P = 12/(4.0 × 0.68) = 4.41 kWp, about 59% larger.
4. Loss = (63 − 25) × 0.36% = 13.7%. Power = 550 × 0.863 = 475 W.
5. P90 ≈ 9000 × (1 − 0.0576) = 9000 × 0.942 = 8480 kWh.
6. Daily load = 20 kWh. P = 20/(5.0 × 0.80) = 5.0 kWp.

## Essay prompts

1. Explain peak sun hours, specific yield and performance ratio as a chain from resource to revenue, stating what each hides and what each reveals.
2. Why does worst-month sizing dominate off-grid design while annual-mean sizing suffices for net-metered grid systems? Include variability, storage losses and the cost of failure in each case.
