# Topic 8 — Diesel/PV Hybrid Mini-Grids and Energy Management

The diesel genset is the mini-grid's original sin and original saviour: dispatchable, stiff, familiar — and thirsty, maintenance-hungry, and inefficient at part load. Adding PV to a diesel mini-grid looks trivial (connect inverters, save fuel) and is not, because the diesel imposes constraints the PV must respect: minimum loading, spinning reserve, synchronisation, and the fact that every kilowatt-hour of solar displaces fuel only if the diesel can actually turn down. Hybrid design is the discipline of making solar energy and a rotating machine share one bus without either ruining the other, under an energy-management system that decides, minute by minute, who generates, who stores, and who waits.

## Diesel operating constraints

A diesel genset has a minimum stable loading, commonly 25–40 percent of rating for sustained operation. Run a 30 kW set below about 9–12 kW for hours and combustion temperatures fall, unburned fuel and carbon foul the engine (wet stacking), oil dilutes, and maintenance intervals shrink. Fuel consumption is also strongly part-load dependent: a set burning 0.28 L/kWh at 75 percent load may burn 0.45 L/kWh or worse at 25 percent load, because fixed losses — friction, auxiliaries, heating the block — are spread over fewer kilowatt-hours. Specific fuel consumption, litres per kilowatt-hour at the operating point, is the number that converts solar energy into money saved, and it must be evaluated at the load the diesel will actually carry after PV is added, not at its happiest point.

Worked scale: a 30 kW genset carrying 20 kW for 8 hours at 0.28 L/kWh burns 20 × 8 × 0.28 ≈ 44.8 L. At a generic delivered diesel price of R$6.00/L that is about R$269 for 160 kWh, or R$1.68/kWh in fuel alone, before maintenance, overhaul reserve, and capital. Remote delivered fuel can cost far more than pump price once transport is included; the delivered price at the tank is the only honest input.

## PV penetration and the minimum-load wall

Instantaneous PV penetration — PV output divided by load at that moment — is the stability-relevant ratio, distinct from annual energy fraction. Consider load 25 kW, diesel minimum 9 kW, PV available 30 kW. The bus can absorb PV only up to load minus diesel minimum: 25 − 9 = 16 kW. The remaining 14 kW of available solar must be curtailed, stored, or dumped, or the diesel must shut down entirely and let batteries form the grid. This minimum-load wall is why naive PV additions show diminishing fuel savings: the first PV kilowatts displace diesel energy one-for-one, later kilowatts increasingly collide with the wall at midday. Annual fuel saved is the integral of min(PV available, load − diesel minimum, storage charge capability) over time — a simulation result, not a multiplication of nameplate by sun hours.

Three architectures manage the wall. In a fuel-saver (PV as negative load), the diesel always runs and forms the grid; PV inverters follow and curtail at the wall. Simple, robust, penetration limited. In a hybrid with storage, batteries absorb midday surplus and the diesel shuts down for hours — diesel-off operation — saving fuel and engine hours, at the cost of battery capital and forming-inverter responsibility (Topics 3 and 7). In a fully renewable design the diesel becomes emergency backup only, sized for rare deficits, and storage plus curtailment carry the system. The right choice is economic: compare the marginal cost of battery capacity against delivered diesel price and the value of reliability, site by site.

## Energy management: the decision layer

The energy-management system (EMS) dispatches sources against load forecast, battery state of charge, fuel price, and constraints. Its decisions are quantitative. Start the diesel when state of charge falls to a threshold chosen so the set runs loaded efficiently (charging batteries at high load factor) rather than idling at minimum; stop it when batteries are full enough that the next start is hours away, respecting minimum run and stop times that protect the engine. Cycle-charging — diesel at its efficient point, surplus into batteries, then off — versus load-following — diesel tracking net load continuously — is the classical strategy choice; cycle-charging usually wins on fuel per kilowatt-hour when battery round-trip efficiency (85–92 percent for lithium systems) exceeds the part-load fuel penalty.

Numbers discipline the choice. Suppose evening energy need is 60 kWh. Load-following at 30 percent load and 0.42 L/kWh burns 25.2 L. Cycle-charging at 75 percent load and 0.27 L/kWh, storing through 90 percent round-trip efficiency, needs 60/0.90 ≈ 66.7 kWh generated, burning 18.0 L. Saving about 7 L per evening, roughly R$43 at R$6/L, or over R$15,000 per year — against battery cycling wear, which must be priced per kilowatt-hour of throughput and entered honestly on the other side.

## Sizing interactions and failure review

Hybrid sizing is a joint optimisation: PV array, battery power and energy, diesel rating, and control thresholds interact through the load profile and solar resource. A larger diesel raises the minimum-load wall and worsens part-load fuel burn but starts bigger motors and charges batteries faster. A larger battery permits longer diesel-off periods and absorbs more midday PV but costs capital and ages by calendar as well as cycles. Sensitivity analysis — delivered fuel price ±50 percent, load growth, battery replacement year — matters more than a single optimum, because every input is uncertain and the system must be robust, not optimal on paper.

Failure review closes the design: diesel fails to start (battery reserve must cover the repair or the load-shed plan), fuel delivery interrupted (tank autonomy in days at expected burn), PV inverter trip at noon (diesel or battery picks up the step, Topic 7), battery at minimum state of charge during a cloudy week (load prioritisation), and control system failure reverting to a safe default — diesel forming, PV curtailed — rather than to darkness. A hybrid that saves fuel in simulation and blacks out in the first cloudy week has optimised the wrong variable.

> **Misconception:** Every solar kilowatt-hour generated in a diesel hybrid saves a kilowatt-hour's worth of diesel fuel. Only solar energy that actually displaces diesel generation saves fuel; energy curtailed at the minimum-load wall, or stored and lost in round-trip efficiency, saves less or nothing. Fuel saved is computed at the diesel's operating point after PV, with curtailment integrated over time.

## Worked examples

**Example 1 — Fuel value of PV.** A hybrid's PV delivers 100 kWh/day that genuinely displaces diesel generation at a marginal specific consumption of 0.30 L/kWh. Fuel saved = 30 L/day. At R$6.50/L delivered, that is R$195/day, about R$71,000/year — the revenue line against which PV and battery capital must be justified. If 25 percent of PV energy is curtailed at the wall, effective displacement falls to 75 kWh/day and the saving to about R$53,000/year.

**Example 2 — The wall.** Load 18 kW at noon, diesel 40 kW with 30 percent minimum (12 kW), PV available 35 kW, battery charge capability 10 kW with room available. Absorbable PV = load − diesel minimum + charging = 18 − 12 + 10 = 16 kW. Curtailment = 35 − 16 = 19 kW, over half the available solar. Shutting the diesel down (battery forming) raises absorbable PV to 18 + 10 = 28 kW and cuts curtailment to 7 kW.

**Example 3 — Tank autonomy.** A site burns an average 55 L/day after hybridisation. Usable tank capacity 2000 L gives 2000/55 ≈ 36 days of autonomy. If fuel delivery is monthly with occasional two-week delays, autonomy must exceed about 45 days; either the tank grows to roughly 2500 L usable or the EMS must ration diesel running (deeper battery use, load priorities) when stocks fall.

## Exercises

1. A 50 kW diesel has minimum loading 30 percent. Noon load is 30 kW and PV available is 45 kW, no storage. Find maximum usable PV and curtailed power with the diesel running. Repeat if the diesel shuts down and batteries form the grid with 15 kW charge capability.
2. A genset burns 0.26 L/kWh at 80 percent load and 0.44 L/kWh at 25 percent load. It must deliver 120 kWh. Compare fuel use in the two regimes, and in cycle-charging through a battery of 88 percent round-trip efficiency at the efficient point.
3. PV displaces 80 kWh/day of diesel generation at marginal 0.32 L/kWh; delivered diesel is R$7.00/L. Find annual fuel saving in litres and reais. What PV-plus-battery capital expenditure pays back in 5 years on fuel saving alone, ignoring maintenance?
4. Evening load is 15 kW for 5 hours. Options: diesel load-following at 0.40 L/kWh, or cycle-charge earlier at 0.27 L/kWh through 90 percent round-trip storage. Find fuel for each and the saving per evening at R$6.00/L.
5. A hybrid burns 40 L/day average; the tank holds 1200 L usable and deliveries come every 21 days. Find autonomy and the minimum delivery reliability margin. If a delivery is missed entirely, on what day does the tank empty?
6. Battery throughput wear is priced at R$0.35/kWh discharged. Cycle-charging saves 6 L of diesel per evening at R$6.00/L but cycles 50 kWh through the battery. Is cycle-charging still worthwhile on these numbers?

## Solutions

1. Diesel minimum = 15 kW. Usable PV = 30 − 15 = 15 kW; curtailed = 30 kW. Diesel off: usable = load + charging = 30 + 15 = 45 kW; curtailment zero at this instant, provided battery energy headroom remains.
2. Efficient: 120 × 0.26 = 31.2 L. Part-load: 120 × 0.44 = 52.8 L. Cycle-charging: generate 120/0.88 ≈ 136 kWh at 0.26 L/kWh ≈ 35.5 L — far better than part-load running despite storage losses.
3. Fuel saved = 80 × 0.32 = 25.6 L/day, about 9340 L/year. Value = 25.6 × 7 × 365 ≈ R$65,400/year. Five-year simple payback supports about R$327,000 of capital on fuel alone — before maintenance savings and before discounting, both of which a real appraisal must include.
4. Energy = 75 kWh. Load-following: 75 × 0.40 = 30 L. Cycle-charge: generate 75/0.90 ≈ 83.3 kWh, fuel = 83.3 × 0.27 = 22.5 L. Saving 7.5 L, about R$45 per evening.
5. Autonomy = 1200/40 = 30 days. Against 21-day deliveries the margin is 9 days. A missed delivery means the next arrives at day 42; the tank empties at day 30, twelve days short — rationing or a larger tank is required.
6. Fuel saving value = 6 × 6 = R$36. Wear cost = 50 × 0.35 = R$17.50. Net saving about R$18.50 per evening: still worthwhile, but wear consumes roughly half the gross saving and cannot be omitted.

## Essay prompts

1. Explain the minimum-load wall and why annual fuel savings from PV in a diesel hybrid saturate as array size grows. Compare fuel-saver, storage hybrid with diesel-off operation, and diesel-as-backup architectures for a site with expensive delivered fuel.
2. Design the energy-management policy for a hybrid mini-grid: diesel start/stop thresholds, cycle-charging versus load-following, reserve holding, and failure defaults. Defend each threshold with a number.
