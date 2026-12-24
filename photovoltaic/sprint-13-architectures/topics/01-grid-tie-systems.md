# Topic 1 — Grid-Tie Systems

A grid-tie (grid-connected, on-grid) photovoltaic system generates in parallel with the utility network, consuming locally what it can and exporting surplus, importing whenever generation falls short. It has no battery in its basic form and provides no power during a grid outage. In exchange it is the simplest, cheapest, and most efficient architecture per kilowatt-hour generated: the grid acts as an effectively infinite sink and source, absorbing variability that storage would otherwise have to handle. Most rooftop systems in Brazil are grid-tie, operating under distributed-generation compensation rules treated generically in a later sprint.

## Energy flows and self-consumption

At any instant, generation P_pv splits into self-consumption and export; load P_load is met by generation plus import. Over a day, energy quantities follow by integration. The self-consumption fraction — generated energy used on site divided by total generation — depends on coincidence between solar profile and load profile: a house empty at midday may self-consume only 30 percent of a large system's output, while a daytime commercial load may reach 90 percent. Self-sufficiency, the fraction of load met by photovoltaics, is a different ratio with a different denominator; confusing the two inflates claims. Where exported energy is compensated at less than import price, self-consumption has higher value per kilowatt-hour, and sizing, orientation, and load shifting optimise for coincidence rather than maximum generation.

## The inverter as grid citizen

A grid-tie inverter is grid-following: it synchronises to grid voltage and frequency, injects current at controlled power factor, and must disconnect when the grid fails or leaves permitted windows — anti-islanding protection that keeps line workers safe and prevents out-of-phase reconnection. Grid codes also require ride-through of brief disturbances, volt-var and volt-watt response, and limits on harmonic distortion and DC injection. Maximum power point tracking on the DC side and current control on the AC side are independent loops meeting at the DC link. Efficiency peaks near rated power, typically 96–98 percent for modern units, falling at low load; annual weighted efficiency, not peak, enters yield calculations.

## Sizing logic without storage

Without storage, array size is bounded by roof, budget, connection/hosting capacity, and the value of exported energy. Oversizing relative to daytime load exports more at compensation value; undersizing leaves import at full tariff. The marginal kilowatt-peak is justified while its expected annual energy, valued at the blend of self-consumption and export prices it will actually achieve, repays its cost within the chosen horizon. DC/AC ratio above 1 — array peak power exceeding inverter rating — clips rare midday peaks but raises morning, afternoon, and cloudy-day output per inverter cost; ratios of 1.1–1.3 are common. Clipping loss must be estimated from irradiance distribution, not assumed zero or catastrophic.

## What grid-tie cannot do

A basic grid-tie system provides no backup: during an outage it disconnects, however bright the sun. It does not reduce peak demand charges unless generation coincides with the billing peak. It does not island, form voltage, or start motors independently. Customers who expect outage power from a grid-tie system have bought the wrong architecture, a misunderstanding installers must correct before sale, in writing. Where backup matters, hybrid architecture with battery and a backed-up loads panel is the answer, at higher cost and complexity. Architecture selection begins with the service required — energy saving, backup, autonomy — not with equipment preference.

The instantaneous and energy balances are:

$$ P_{load} = P_{pv,self} + P_{import},     P_{pv} = P_{pv,self} + P_{export} $$

$$ self-consumption = E_{pv,self}/E_{pv},     self-sufficiency = E_{pv,self}/E_{load} $$

Example: generation 30 kWh/day, load 25 kWh/day, self-consumed 12 kWh. Self-consumption is 12/30 = 40 percent; self-sufficiency is 12/25 = 48 percent; export is 18 kWh and import 13 kWh. Net energy over the day is 5 kWh exported, yet the meter records large flows both ways. Any analysis using only net energy misses tariff, voltage-rise, and sizing effects that depend on the gross flows.

## Quantitative checks and limits

A useful habit with net export and self-consumption fraction is to test the limiting cases before trusting a detailed model. When net export and self-consumption fraction tends toward zero, the result should approach no generation and full import; when it becomes large, export value and hosting capacity should bind. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: kilowatt-hours per day for a house. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on net export and self-consumption fraction should always carry its assumptions in the open. The calculation above assumes no storage and grid available except where outage is stated. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A grid-tie system keeps the house powered during blackouts because the panels still generate. Anti-islanding protection disconnects it precisely then, by design and by standard. Backup requires a hybrid inverter, battery, and separated critical-loads circuits; panels alone provide none.

## Worked examples

**Example 1 — Self-consumption arithmetic.** Generation 24 kWh, load 20 kWh, export 14 kWh. Self-consumed = 24 − 14 = 10 kWh. Self-consumption fraction = 10/24 ≈ 42 percent. Import = 20 − 10 = 10 kWh. Self-sufficiency = 10/20 = 50 percent. Four numbers, four different questions; a proposal quoting only one is incomplete.

**Example 2 — DC/AC ratio and clipping scale.** Array 6.5 kWp, inverter 5 kW AC, DC/AC ratio 1.30. At solar noon with array delivering 92 percent of nameplate DC (temperature and irradiance), DC power ≈ 5.98 kW; after 97 percent inverter efficiency, available AC ≈ 5.80 kW, clipped to 5 kW. Clipping occurs only near peak conditions; annual clipped energy is typically a small percentage, estimated from hourly simulation, while the larger array gains energy in all non-peak hours.

**Example 3 — Value blend.** Self-consumed energy valued at R$0.90/kWh avoided import, export compensated at R$0.45/kWh (generic teaching values). With self-consumption 40 percent, average value per generated kWh = 0.4 × 0.90 + 0.6 × 0.45 = R$0.63. Raising self-consumption to 70 percent by load shifting gives 0.7 × 0.90 + 0.3 × 0.45 = R$0.765, a 21 percent value increase without generating one extra kilowatt-hour.

## Exercises

1. Generation 18 kWh, load 22 kWh, import 12 kWh. Find self-consumed energy, export, self-consumption fraction, and self-sufficiency.
2. Array 8 kWp, inverter 6 kW. Find DC/AC ratio. At 90 percent DC output and 97 percent efficiency, find available AC power and clipping amount.
3. Self-consumption 55 percent, import value R$1.00/kWh, export value R$0.40/kWh. Find average value per generated kWh.
4. A house load peaks at 19:00; photovoltaic generation at that hour is near zero. State the effect on demand charges and on self-consumption, in two sentences.
5. Annual generation 9,000 kWh, self-consumption 35 percent. Find exported and self-consumed energy.
6. Inverter weighted efficiency 96.5 percent, array DC energy 10,000 kWh/year before inverter. Estimate AC energy and inverter loss.

## Solutions

1. Self-consumed = load − import = 22 − 12 = 10 kWh. Export = 18 − 10 = 8 kWh. Self-consumption = 10/18 ≈ 56 percent. Self-sufficiency = 10/22 ≈ 45 percent.
2. Ratio = 8/6 ≈ 1.33. Available AC = 8 × 0.90 × 0.97 ≈ 6.98 kW; clipping ≈ 0.98 kW at that instant.
3. Average value = 0.55 × 1.00 + 0.45 × 0.40 = R$0.73/kWh.
4. Generation does not coincide with the evening peak, so peak demand and any demand charge are barely reduced. Self-consumption depends on daytime load; evening-heavy profiles export at midday and import at night, lowering self-consumption fraction.
5. Self-consumed = 0.35 × 9000 = 3150 kWh. Exported = 5850 kWh.
6. AC energy ≈ 0.965 × 10,000 = 9650 kWh. Loss ≈ 350 kWh/year as heat in the inverter.

## Essay prompts

1. Grid-tie architecture: energy flows, self-consumption versus self-sufficiency, inverter grid functions, sizing logic, and what the architecture cannot do. Include numbers.
2. When exported energy is worth less than imported energy, how do sizing, orientation, DC/AC ratio, and load shifting change? Develop with a value-blend calculation.
