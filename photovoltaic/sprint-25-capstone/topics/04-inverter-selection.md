# Topic 4 — Inverter Selection and AC Interface

The array is 3.3 kWp in one string of six 550 Wp modules, operating near 250 V DC at standard conditions, 216 V hot, 311 V open-circuit cold. Coincident household peak excluding the shower is 2.55 kW. This topic selects the inverter that connects those facts: a hybrid (battery-capable, grid-interactive with backup output) unit in the 3 kW class. Inverter selection is a matching exercise across five interfaces — DC input window, AC output and grid code, battery port, backup behaviour, and monitoring — and a failure at any one is a failed design however good the price.

## Power rating and DC/AC ratio

The inverter's continuous AC rating must cover coincident peak on the backup output (2.55 kW) with margin for motor starting and growth, and its DC input must accept the array. A 3 kW continuous unit gives DC/AC ratio 3.3/3.0 = 1.10. Mild DC oversizing is standard: the array reaches nameplate rarely (temperature, Topic 3), so clipping at solar noon on cool bright days is small, while morning, evening, and cloudy output — when energy is more valuable for self-consumption — is harvested better. Ratios of 1.1–1.3 are common in residential design; beyond that, clipping losses and input-current limits need explicit checking.

Surge rating matters for the pump motor: 0.80 kW running, starting at perhaps 5× current for a fraction of a second, an apparent-power surge near 4 kVA. The selected inverter class should specify surge of about 6 kW for a few seconds (generic figure to verify on the chosen datasheet), and the design sequences loads so pump start does not coincide with kitchen peak during outages. If surge proves inadequate, a soft starter on the pump is cheaper than a larger inverter — a trade-off to price, not a surprise to discover at commissioning.

Efficiency is weighted, not peak: a unit peaking at 97.5 percent but poor at 10 percent load wastes the morning and evening shoulders where a 3 kW inverter serving 300 W of load actually lives. European or CEC weighted efficiency near 96–97 percent is a reasonable generic expectation; standby self-consumption of 10–30 W runs 24 hours and belongs in the energy balance — 20 W continuous is 0.48 kWh/day, nearly 5 percent of household consumption, a line item many designs omit.

## Grid interface and protection functions

Grid-connected operation requires anti-islanding protection, voltage and frequency ride-through windows, and reconnection delays per the applicable Brazilian norms and distributor requirements — the design specifies compliance with current requirements and records the settings, rather than inventing thresholds in a textbook. Power-quality functions from PV-024 appear as configuration: volt-var and volt-watt curves if the distributor requires them, export limitation if the connection agreement caps injection, and power-factor settings. The inverter is also a harmonic source: current THD below 5 percent at rated output is a standard expectation, rising in percentage terms at low output while absolute distortion stays small.

The AC interface design includes the backed-up sub-panel: essential circuits (refrigerator, lighting, fans, router/TV, pump) fed from the inverter backup output, non-essential circuits (shower, general kitchen sockets) remaining grid-only. Transfer behaviour — how fast the backup output takes over on grid failure, typically 10–20 ms for hybrid units, fast enough that most electronics ride through — is specified and tested. Neutral and earthing arrangements in island mode must follow the manufacturer's instructions and local rules exactly; this is a safety-critical detail where generic textbook guidance stops and the installation manual and qualified installer govern.

## Battery port matching

Topic 5 sizes storage at about 7.7 kWh nominal, 51.2 V lithium iron phosphate. The inverter battery port must match voltage class (48 V nominal systems), charge/discharge current (2.55 kW peak discharge at 51.2 V and 95 percent efficiency draws about 52 A; charging at 2 kW is about 41 A at the battery), and communication protocol with the battery management system. Closed-loop communication — inverter respecting BMS current limits, state of charge, and alarms — is strongly preferred over voltage-only control. Charge power also interacts with array surplus: midday surplus above load can reach 2 kW, so a battery port limited to 1 kW charging would export or curtail the rest; the selected class should charge at 2 kW or more.

## Alternatives considered and rejected, on record

A pure grid-tie inverter without battery port is cheaper by perhaps R$1500–2500 but fails the brief's backup requirement and strands the storage decision. A 5 kW hybrid covers the shower partially and future growth, at higher cost, higher standby consumption, and worse low-load efficiency for today's 2.55 kW peak; it becomes attractive only if whole-house backup or an air conditioner enters the brief. Microinverters per module solve shading and monitoring granularity but complicate battery integration and backup formation in this architecture. Recording rejected alternatives with reasons, prices, and the brief changes that would revive them is what distinguishes a defensible engineering design from a mere shopping list assembled around a single preferred product: when the owners' priorities change, the dossier shows exactly which decision to revisit.

> **Misconception:** The inverter should match the array nameplate exactly — 3.3 kWp needs a 3.3 kW inverter. Array nameplate is a laboratory condition; real DC power is usually below it, loads have their own peak, and DC/AC ratios of 1.1–1.3 are deliberate design. Matching is done across voltage windows, currents, surge, efficiency curve, and battery port — not by equating two headline numbers.

## Worked examples

**Example 1 — Clipping estimate.** Array 3.3 kWp, inverter 3.0 kW AC, efficiency 97 percent: DC power at clipping threshold ≈ 3.0/0.97 ≈ 3.09 kW, i.e. 94 percent of nameplate. Cell temperature losses alone keep output below this except on cool, bright, windy middays. Annual clipping loss at ratio 1.10 is typically under 1 percent — acceptable, and stated as an assumption inside PR.

**Example 2 — Standby consumption.** Inverter self-consumption 20 W continuous: 0.48 kWh/day, 175 kWh/year. At R$0.90/kWh that is about R$158/year — comparable to a module's annual export revenue. A unit with 10 W standby saves half that; standby belongs on the comparison table beside peak efficiency.

**Example 3 — Battery discharge current.** Backup peak 2.55 kW AC, inverter efficiency 95 percent at that load, battery 51.2 V nominal falling to about 48 V near empty: current = 2550/(0.95 × 48) ≈ 56 A worst case. Battery cables, fuse, and BMS continuous rating must exceed this with margin — a 100 A-class BMS and appropriately sized cables, checked in Topic 6.

## Exercises

1. A variant array is 4.4 kWp with a 3.6 kW inverter. Find DC/AC ratio and the DC power at clipping threshold (efficiency 97 percent), as a percentage of nameplate. Comment on likely clipping.
2. Coincident backup peak rises to 3.4 kW after adding a freezer and office loads. Assess the 3 kW inverter choice and state two remedies with their consequences.
3. Inverter A: weighted efficiency 96.5 percent, standby 25 W. Inverter B: 96.0 percent, standby 8 W. Annual throughput 4500 kWh. Compare annual losses and choose, stating assumptions.
4. Battery charging is limited to 1.2 kW by a smaller inverter port. Midday surplus is 2.0 kW for 3 hours. How much energy exports or curtails that could have been stored, and what is it worth at the case prices if stored energy later displaces imports?
5. The pump starts at 5× its 0.80 kW running power, power factor 0.4 during starting. Estimate starting apparent power and compare with a 6 kW surge rating. What if kitchen load of 0.8 kW is already running on backup?
6. Export limitation is set to 2.0 kW by the distributor. Array generation peaks at 3.0 kW AC with household load 0.6 kW and battery full. How much power is curtailed, and what design changes reduce the loss?

## Solutions

1. Ratio = 4.4/3.6 ≈ 1.22. Clipping DC threshold = 3.6/0.97 ≈ 3.71 kW, 84 percent of nameplate. Clipping occurs on bright cool middays; annual loss perhaps 1–3 percent, usually acceptable and partly offset by better shoulder harvest.
2. The 3 kW unit is undersized for 3.4 kW continuous backup peak; it will overload-trip or shed during outages. Remedies: move some loads off the backup panel (free, reduces resilience), or select a 4–5 kW hybrid (cost, standby, low-load efficiency penalties), or add load management that sheds non-essential backup loads automatically. State which loads are truly essential first.
3. Throughput losses: A loses 3.5 percent of 4500 ≈ 158 kWh; B loses 4.0 percent ≈ 180 kWh. Standby: A 25 W × 8760 h = 219 kWh/year; B 8 W × 8760 ≈ 70 kWh/year. Totals: A ≈ 377 kWh, B ≈ 250 kWh. B wins by about 127 kWh/year despite lower weighted efficiency — standby dominates at this scale. (Assumes standby draw additional to throughput losses; datasheet definitions must be checked.)
4. Surplus above charge limit = 0.8 kW for 3 h = 2.4 kWh exported at R$0.55 instead of stored and later displacing R$0.90 imports (less round-trip loss, say 90 percent: 2.16 kWh × 0.90 ≈ R$1.94 versus export R$1.32). Opportunity cost about R$0.62/day on such days — small daily, material over years, and an argument for adequate charge power.
5. Starting apparent power ≈ 5 × 0.80/0.4? Careful: running apparent power at pf 0.8 is 1.0 kVA; starting current 5× rated gives about 5 kVA surge. Within a 6 kW/6 kVA-class surge rating alone; with 0.8 kW kitchen load already running, total approaches 5.8 kVA — marginal. Sequence the pump or fit a soft starter; verify surge duration against motor start time.
6. Generation 3.0 kW, load 0.6, export cap 2.0: usable = 2.6 kW, curtailment 0.4 kW at that instant. Reduce loss by charging storage (keep headroom before noon), shifting deferrable loads to midday, or accepting curtailment if hours are few — quantify annual curtailed energy before buying hardware to save it.

## Essay prompts

1. Justify the 3 kW hybrid inverter against a cheaper grid-tie unit and a larger 5 kW hybrid, across backup requirement, efficiency curve, standby, surge, battery port, and growth. State what change in the brief would reverse each comparison.
2. The inverter is where grid codes, protection, and power quality meet the household. Explain anti-islanding, ride-through, volt-var/volt-watt, and export limitation as configured functions, and what the design dossier must record about them.
