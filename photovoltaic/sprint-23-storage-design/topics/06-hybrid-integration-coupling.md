# Topic 6 — Hybrid Inverter Integration and AC/DC Coupling

A hybrid system joins photovoltaic array, battery, grid, and loads through power electronics that must decide, moment by moment, where energy flows. AC-coupled and DC-coupled architectures differ in conversion paths, retrofit suitability, backup behaviour, and efficiency. This topic compares them quantitatively, defines operating modes and reserve management, and states integration requirements — BMS communication, current limits, transfer equipment — that separate a designed system from assembled components. Grid-connection rules from PV-019 apply throughout; backup islanding is engineered, never accidental.

## Coupling architectures

In DC coupling, array and battery share a DC bus through charge control and one inverter: solar charging the battery avoids DC-to-AC-to-DC conversions, suiting new installations with daily cycling. In AC coupling, a grid-tie PV inverter and a separate battery inverter meet on the AC side: retrofits keep existing PV, components are modular, but solar-to-battery energy converts twice, losing a few percent each way. Round-trip efficiency from solar to stored to load might be near 85–90% DC-coupled versus 80–86% AC-coupled in generic teaching terms — measure, do not assume, for real products. Backup behaviour differs too: AC-coupled systems must form a local grid to keep the PV inverter running during outage and curtail it when the battery is full, typically by frequency shifting; DC-coupled hybrids control charging directly.

## Modes and energy management

Operating modes include self-consumption (charge from surplus, discharge to load), backup reserve (hold SOC against outage), time-of-use arbitrage where tariffs reward it, and grid-support functions where approved. Mode logic must respect BMS dynamic limits, reserve floors, charge windows, and export limits simultaneously. Round-trip losses and degradation cost per cycle (Topic 8) decide whether arbitrage or deep daily cycling earns anything: shifting energy worth a tariff gap smaller than losses plus degradation destroys value while wearing the battery. Energy management settings are economic decisions implemented in firmware; owners should know which mode is active and why, and designers should document settings as part of commissioning.

## Integration requirements

Integration checklist: battery-inverter communication verified with dynamic limits obeyed; charge/discharge power chain checked (Topic 1); transfer equipment rated and approved for backup loads, with neutral/earthing arrangements correct in island mode by professional design; protection and labelling updated; grid-connection approval covering the battery and export behaviour; monitoring showing flows, SOC, and alarms. Island-mode earthing and fault protection are professional design territory with real hazards if improvised. A hybrid system is a small power station with multiple sources and modes; commissioning tests each mode, including outage transfer under load, before it is trusted.

## Quantitative toolkit

- Conversion count prices coupling: each conversion loses a few percent; solar→battery→load paths differ AC vs DC.
- Round-trip efficiency = energy delivered ÷ energy taken in, over a full cycle at stated power.
- Arbitrage margin per cycle must exceed losses plus degradation cost per throughput kWh.
- Power chain and BMS dynamic limits govern charge/discharge in every mode.
- Backup requires transfer equipment and island-capable inverter; grid-tie alone gives no backup.

## Judgement, limits, and trade-offs

DC coupling optimises efficiency and integration for new systems at the cost of component lock-in; AC coupling optimises retrofit flexibility and modularity at conversion losses. Mode choices trade daily earnings against backup readiness and battery life. The correct architecture follows the duty: daily self-consumption cycling rewards efficiency, rare backup rewards readiness and simplicity, arbitrage rewards round-trip efficiency and low degradation cost. Buying architecture before duty repeats Topic 1's error at system level.

> **Misconception:** Adding a battery to a grid-tie system automatically provides backup power. Without an island-capable inverter, transfer equipment, critical-load wiring, and approved configuration, an outage still shuts everything down — anti-islanding sees to that. Backup is a designed mode, not a side effect of storage.

## Checks before you trust a number

- Which coupling suits this duty and existing equipment, with conversion losses counted?
- What modes are configured, with what reserve and limits?
- Does the inverter obey BMS dynamic limits in every mode?
- Has outage transfer been tested under load, with earthing/protection professionally designed?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how hybrid inverter integration and ac/dc coupling interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** Charging takes 8 kWh valued at R$ 0.4/kWh. Round-trip efficiency is 90% and discharged energy is valued at R$ 1.2/kWh. Find discharged energy, gross margin per cycle, and the break-even price ratio.

Discharged = 8 × 0.9 = 7.2 kWh. Margin = 7.2 × 1.2 − 8 × 0.4 ≈ R$ 5.44. Break-even requires p_out/p_in > 1/efficiency = 1.11; here the ratio is 3. Degradation cost per cycle must also be subtracted before calling arbitrage profitable.

**Example 2.** A hybrid inverter charges at 2 kW into a battery needing 20 kWh stored, with charging efficiency 94%. Estimate recharge time and energy drawn from the source.

Stored-energy rate = 2 × 0.94 = 1.9 kW. Time ≈ 20/1.9 ≈ 10.6 h. Energy drawn = 20/0.94 ≈ 21.3 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.

**Example 3.** A battery has nominal capacity 10 kWh. Design depth of discharge is 85% and discharge-path efficiency 90%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 11.5 kWh usable.

Usable = 10 × 0.85 × 0.9 ≈ 7.7 kWh. For 11.5 kWh usable, nominal = 11.5/(0.85 × 0.9) ≈ 15 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.

## Exercises

1. Usable stored energy is 6 kWh and critical loads average 400 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.
2. Critical loads are: lighting 40 W for 6 h/day, refrigerator (mean) 120 W for 24 h/day, router and phones 35 W for 24 h/day, fan 90 W for 6 h/day. Usable battery energy is 10 kWh with no recharge. Find daily critical energy and autonomy in days.
3. A battery bank is rated 50 Ah. It is discharged at 0.7C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
4. An inverter/battery system rated 10 kW at 25 °C derates by 1% of rating per °C above 25 °C in this teaching model. Find available power at 55 °C ambient.
5. A 13 kWh battery is rated for 2,000 cycles at 80% depth of discharge and costs a generic R$ 58,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
6. A 140 Ah bank discharges at 15 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.3 A then persists for 24 h; find the resulting SOC error if never recalibrated.

## Solutions

1. Autonomy = 6 kWh/0.4 kW = 15 h ≈ 0.62 days. For 24 h, mean load must be at most 6/24 ≈ 0.25 kW = 250 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.
2. Daily energy = 0.24 + 2.88 + 0.84 + 0.54 ≈ 4.5 kWh/day. Autonomy = 10/4.5 ≈ 2.2 days. Mean powers, not nameplate peaks, set energy autonomy; peaks separately size the inverter and discharge rate.
3. Current = 0.7 × 50 Ah = 35 A. Ideal full-discharge time = 1/0.7 = 1.4 h. At 80% DoD only 0.80 × 50 = 40 Ah is used, taking 1.1 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.
4. Excess temperature = 55 − 25 = 30 °C. Derating = 1% × 30 = 30%. Available ≈ 10 × 0.7 ≈ 7 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
5. Throughput ≈ 13 × 0.8 × 2,000 = 20,800 kWh. Capital cost per throughput kWh ≈ 58,000/20,800 ≈ R$ 2.79/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
6. Charge removed = 15 × 2 = 30 Ah, i.e. 21% of capacity, so SOC falls by about 21 percentage points. Bias error = 0.3 A × 24 h = 7.2 Ah ≈ 5.1% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

## Essay prompts

1. Compare AC and DC coupling for new-build daily cycling and for retrofit backup, with efficiency and cost reasoning.
2. Design mode logic balancing self-consumption, reserve, and degradation cost for a stated tariff and outage risk.
