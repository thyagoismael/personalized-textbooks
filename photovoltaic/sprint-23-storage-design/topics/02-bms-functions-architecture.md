# Topic 2 — Battery Management Systems: Functions and Architecture

A battery management system (BMS) is the battery's protective and accounting layer: it monitors cell voltages, pack current, and temperatures; estimates state of charge and health; balances cells; enforces charge and discharge limits; and disconnects the pack when limits are violated. Without it, a lithium pack is an unmonitored energy store whose weakest cell decides failure. This topic maps BMS functions and architecture so that product claims can be evaluated. It does not teach building packs from loose cells or modifying sealed batteries, neither of which is a casual project.

## Monitoring and protection

Series cells share current but not capacity, resistance, or temperature, so their voltages diverge; the BMS watches each cell (or parallel group) and acts on extremes, not averages. Protection functions include over-voltage and under-voltage per cell, over-current, short-circuit, over- and under-temperature for charge and discharge, and pre-charge control for capacitive loads. Actuation is by contactors or semiconductor switches sized for pack current and fault energy, coordinated with fusing. Protection thresholds come from cell datasheets and are not user tuning parameters: widening them to extract capacity trades safety margin for energy at an exchange rate set by failure consequences. A BMS that reports only pack voltage is not managing cells.

## Estimation and communication

The BMS estimates SOC and SOH (Topic 3), computes allowed charge/discharge currents as functions of SOC and temperature, and communicates limits to the inverter or charger, which must obey them. This conversation — typically over a data link with defined protocol — is where hybrid integration succeeds or fails: an inverter ignoring BMS current limits, or a BMS disconnecting without warning under load, converts protection into outage or damage. Logging of extremes, cycle counts, and fault history supports warranty and diagnosis. When evaluating products, ask what the BMS measures per cell, what it communicates, what it logs, and what happens on communication loss — fail-safe behaviour is a design feature, not an afterthought.

## Architecture choices

Centralised BMS suits compact packs; distributed architectures place monitoring boards per module, suiting larger and serviceable systems. Passive versus active balancing is Topic 4. Redundancy, isolation monitoring, and contactor weld detection appear as voltage and energy scale up. For household systems the practical choice is usually an integrated, certified battery with internal BMS and listed inverter compatibility, versus component assembly whose integration risk the owner inherits. The economics of Topic 8 must include that risk honestly: a cheaper pack without credible BMS, certification, or support is not the same product at a lower price.

## Quantitative toolkit

- BMS acts on extreme cell voltage/temperature, not pack averages.
- Protection: per-cell over/under-voltage, over-current, short-circuit, temperature limits, pre-charge.
- Dynamic current limits f(SOC, temperature) communicated to inverter/charger, which must obey.
- Ask: per-cell sensing? balancing type/current? logging? fail-safe on communication loss?
- Thresholds come from cell datasheets; they are not capacity-extraction tuning knobs.

## Judgement, limits, and trade-offs

BMS sophistication trades cost against safety, life, and usable capacity. Better estimation and balancing safely widen the usable SOC window; better logging shortens diagnosis; certified integration costs more and transfers risk to a warrantor. The false economy is the opaque pack: unknown sensing, unknown thresholds, no logs, no support. Because the BMS decides when the battery refuses to work, its quality is experienced as reliability itself, and should be budgeted as such.

> **Misconception:** The BMS is an optional accessory for lithium batteries, or merely a fuel gauge. It is the protective system that keeps every cell inside safe limits and the accountant that makes SOC meaningful. Operating a lithium pack without a functioning BMS is operating without protection, whatever the pack voltage reads.

## Checks before you trust a number

- Does the BMS sense every series cell/group and multiple temperatures?
- What dynamic limits does it communicate, and does the inverter obey them?
- What is logged, and what happens on communication loss?
- Is the battery-inverter combination certified and supported as a system?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how battery management systems: functions and architecture interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A pack uses 12 lithium iron phosphate cells in series (nominal 3.2 V each) and 1 such strings in parallel; each cell is 150 Ah. Find nominal pack voltage, capacity, and energy. (Design arithmetic only; building packs from loose cells is not a casual project.)

Voltage = 12 × 3.2 = 38.4 V. Capacity = 1 × 150 = 150 Ah. Energy = 38.4 × 150/1000 ≈ 5.8 kWh. Series sets voltage, parallel sets ampere-hours; energy is the product either way, and every series cell needs monitoring because the weakest cell limits the string.

**Example 2.** A passive balancer bleeds a lithium iron phosphate cell at 3.2 V through 60 Ω. Find bleed current and resistor power. How long to remove 0.4 Ah of excess charge at that current, approximately?

I = V/R = 3.2/60 ≈ 53 mA. P = V²/R ≈ 0.17 W, released as heat inside the pack. Time ≈ 0.4 Ah/0.053 A ≈ 7.5 h. Passive balancing is slow and wasteful but simple; it corrects small divergences near top of charge, it cannot rescue a badly mismatched pack quickly.

**Example 3.** A 200 Ah bank discharges at 40 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.1 A then persists for 24 h; find the resulting SOC error if never recalibrated.

Charge removed = 40 × 2 = 80 Ah, i.e. 40% of capacity, so SOC falls by about 40 percentage points. Bias error = 0.1 A × 24 h = 2.4 Ah ≈ 1.2% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

## Exercises

1. A battery bank is rated 300 Ah. It is discharged at 0.8C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
2. An inverter/battery system rated 7 kW at 25 °C derates by 1% of rating per °C above 25 °C in this teaching model. Find available power at 45 °C ambient.
3. A battery has nominal capacity 20 kWh. Design depth of discharge is 85% and discharge-path efficiency 88%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 22.4 kWh usable.
4. A battery enclosure dissipates 250 W of losses. Thermal resistance to ambient is 0.07 K/W. Find steady temperature rise. Separately, if cooling failed and the 80 kg pack (specific heat about 900 J/(kg·K)) absorbed all loss heat for 2 h, estimate its temperature rise.
5. A hybrid inverter charges at 7 kW into a battery needing 24 kWh stored, with charging efficiency 94%. Estimate recharge time and energy drawn from the source.
6. Usable stored energy is 10 kWh and critical loads average 600 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.

## Solutions

1. Current = 0.8 × 300 Ah = 240 A. Ideal full-discharge time = 1/0.8 = 1.2 h. At 80% DoD only 0.80 × 300 = 240 Ah is used, taking 1 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.
2. Excess temperature = 45 − 25 = 20 °C. Derating = 1% × 20 = 20%. Available ≈ 7 × 0.8 ≈ 5.6 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
3. Usable = 20 × 0.85 × 0.88 ≈ 15 kWh. For 22.4 kWh usable, nominal = 22.4/(0.85 × 0.88) ≈ 30 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.
4. Steady rise = P × R_th = 250 × 0.07 = 17.5 K above ambient. Adiabatic rise = Pt/(mc) = 250 × 7200/(80 × 900) ≈ 25 K in 2 h. Thermal design must satisfy both: steady-state cooling for normal losses and enough time/mass/alarm margin for cooling failures.
5. Stored-energy rate = 7 × 0.94 = 6.6 kW. Time ≈ 24/6.6 ≈ 3.6 h. Energy drawn = 24/0.94 ≈ 25.5 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.
6. Autonomy = 10 kWh/0.6 kW = 16.7 h ≈ 0.69 days. For 24 h, mean load must be at most 10/24 ≈ 0.42 kW = 416.7 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.

## Essay prompts

1. Map BMS functions to failure modes: for each function, what failure does it prevent and what happens without it?
2. Evaluate two hypothetical battery products from BMS evidence alone. What questions decide the purchase?
