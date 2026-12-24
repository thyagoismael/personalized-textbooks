# Topic 6 — Energy Flows, Curtailment and Export Limiting

Architecture becomes concrete in hourly energy flows. The same hardware produces different economics and network effects depending on when energy moves: self-consumed at noon, stored for evening, exported, or curtailed. Export limiting, dynamic tariffs, and flexible loads add control layers that reshape flows without changing panels. This topic formalises flow accounting so that claims about savings, independence, and grid impact can be checked against metered quantities rather than brochure percentages.

## Flow accounting identities

For each interval, generation plus import plus battery discharge equals load plus export plus battery charge plus losses. Summed over a year, identities constrain every claim: self-consumption, self-sufficiency, battery throughput, curtailed energy, and losses must reconcile. Monitoring that reports only generation and import cannot verify battery dispatch or curtailment. Interval data at 5–60 minute resolution reveals coincidence that daily totals hide: a system exporting 10 kWh at noon and importing 10 kWh at night is not 'net zero' in tariff, voltage, or battery terms. Flow accounting is the audit trail of architecture; without it, optimisation is guesswork.

## Export limiting and zero-export

Export limits cap injection at a set power, enforced by measuring grid flow and curtailing inverter or diverting to battery/load. Reasons include hosting-capacity constraints, connection rules, and tariff structures penalising export. A zero-export system with large array wastes potential generation once load and battery saturate; sizing must then target daytime load, not roof area. Dynamic export limits, varying with network conditions, host more capacity than fixed limits but require communications and fail-safe behaviour. Curtailment energy should be estimated and reported: a system curtailing 15 percent of potential generation for a connection limit may still be rational, but the owner should know the figure before purchase.

## Flexible loads as virtual storage

Water heating, pool pumping, vehicle charging, refrigeration pre-cooling, and building thermal mass can absorb surplus on command, storing energy as service. A 200 litre water tank heated 30 K stores about 7 kWh thermal (200 kg × 4.186 kJ/kg·K × 30 K / 3600 ≈ 7.0 kWh), comparable to a battery at a fraction of cost, if hot water demand follows. Vehicle charging at 7 kW absorbs a full rooftop surplus while the vehicle is home. Control by surplus measurement — diverting proportionally as generation varies — maximises self-consumption without battery degradation. Flexible load is often the cheapest first storage; batteries then handle the residual evening shift and backup.

## Tariffs and dispatch signals

Time-of-use tariffs, demand charges, and export compensation jointly define optimal dispatch, which may conflict with self-consumption maximisation. Under high evening prices, storing noon surplus for evening beats exporting even at round-trip loss. Under generous export compensation, cycling a battery destroys value. Demand charges reward peak shaving only if battery discharge reliably coincides with billing peak, requiring reserve and forecasting. Dispatch programmed for yesterday's tariff silently loses money under today's; settings review is part of ownership. Architecture evaluation must state tariff assumptions with the same care as irradiance assumptions, and sensitivity-test both.

Interval identity and derived metrics:

$$ E_{pv} + E_{import} + E_{batt,dis} = E_{load} + E_{export} + E_{batt,ch} + E_{losses} $$

$$ curtailed\ fraction = E_{curtailed}/E_{pv,potential},     battery\ throughput\ cycles = E_{dis,total}/E_{usable} $$

Example audit: generation potential 10,000 kWh, curtailed 800, generated 9,200; self-consumed directly 3,500, battery charged 2,500, exported 3,200 (sum 9,200, reconciled). Battery delivered 2,200 (round-trip 88 percent). Load 11,000; import = load − direct − battery delivered = 11,000 − 3,500 − 2,200 = 5,300 kWh. Every figure cross-checks; a report that cannot reconcile to this identity is incomplete.

## Quantitative checks and limits

Quantitative work on hourly energy flow between array, load, battery, and grid should always carry its assumptions in the open. The calculation above assumes interval metering of generation, load, battery, and grid flows. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move hourly energy flow between array, load, battery, and grid by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

> **Misconception:** Net annual energy — generation minus load — describes a system's economics and grid impact. Gross flows by time determine tariff value, voltage rise, battery wear, and curtailment. Two systems with identical net energy can differ by thousands of reais and opposite network effects.

## Worked examples

**Example 1 — Reconciling a year.** Potential generation 12,000 kWh, curtailment 5 percent, so generated 11400 kWh. Direct self-consumption 4,500, battery charge 3,000, export therefore 3900 kWh. Battery round-trip 88 percent delivers 2640 kWh. Load 13,000 kWh; import = 13,000 − 4,500 − 2,640 = 5860 kWh. The identity closes; any missing term would appear as imbalance.

**Example 2 — Water tank as storage.** Heating 250 litres by 25 K stores 250 × 4.186 × 25/3600 ≈ 7.3 kWh thermal. If that displaces electric water heating at R$0.90/kWh on 250 days/year, value ≈ 1635 reais/year, with no battery degradation. Tank losses and demand timing reduce the ideal; the scale still rivals small batteries.

**Example 3 — Export limit cost.** Unlimited system would export peaks to 6 kW; limit is 3 kW. Estimated curtailed energy from duration curve: 600 kWh/year. At export value R$0.45/kWh, annual cost R$270. If the limit instead enables connection a year earlier or avoids network upgrade costing far more, curtailment is the rational price — quantified, not lamented.

## Exercises

1. Generated 8,000 kWh: direct self-consumption 3,200, battery charge 1,800. Find export. Battery round-trip 90 percent; load 9,500 kWh. Find import.
2. Potential generation 9,500 kWh, curtailed 950 kWh. Find generated energy and curtailed fraction.
3. Water tank 180 litres heated 35 K. Find stored thermal energy in kWh.
4. Battery usable 10 kWh, annual discharge throughput 2,800 kWh. Find equivalent full cycles per year.
5. Export limit curtails 450 kWh/year valued at R$0.50/kWh. Find annual cost. Battery diversion could absorb 70 percent of curtailed energy at 88 percent round-trip; find delivered energy.
6. State the interval flow identity and name two claims it can audit.

## Solutions

1. Export = 8000 − 3200 − 1800 = 3000 kWh. Battery delivered = 1620 kWh. Import = 9500 − 3200 − 1620 = 4680 kWh.
2. Generated = 8550 kWh. Curtailed fraction = 950/9500 = 10 percent.
3. E = 180 × 4.186 × 35/3600 ≈ 7.3 kWh thermal.
4. Equivalent full cycles = 2800/10 = 280 per year.
5. Annual curtailment cost = 450 × 0.50 = R$225. Diverted charge = 0.70 × 450 = 315 kWh; delivered = 315 × 0.88 ≈ 277 kWh.
6. Generation + import + battery discharge = load + export + battery charge + losses, per interval. It audits self-consumption claims, battery savings claims, curtailment estimates, and monitoring completeness (any two).

## Essay prompts

1. Flow accounting as audit: derive the interval identity and show how self-consumption, curtailment, battery throughput, and import must reconcile over a year.
2. Flexible loads versus batteries for surplus absorption: water heating, vehicle charging, thermal mass, control strategies, and limits. Include storage-energy calculations.
