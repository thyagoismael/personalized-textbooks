# Topic 3 — State of Charge and State of Health Estimation

State of charge (SOC) is the battery's fuel gauge; state of health (SOH) is its remaining capacity and power capability relative to new. Neither is directly measurable: both are estimated from current, voltage, temperature, and models, with errors that matter for autonomy promises and protection margins. This topic quantifies coulomb counting drift, open-circuit voltage methods and their chemistry dependence, and SOH tracking, so that displayed percentages are read with appropriate trust.

## Coulomb counting and drift

Integrating current over time tracks charge throughput: SOC changes by ampere-hours divided by capacity. The method is precise short-term and drifts long-term through sensor bias, gain error, self-discharge, and capacity uncertainty. A 0.2 A bias on a 200 Ah bank accumulates 4.8 Ah/day, about 2.4% SOC error daily if uncorrected. Recalibration at known states — full charge termination, or rested voltage where chemistry permits — bounds drift. Capacity in the denominator is itself the SOH estimate, coupling the two estimations: as the battery ages, the same ampere-hours are a larger SOC swing. Good BMS design manages this coupling explicitly; naive counters display confident percentages that wander from truth.

## Voltage-based estimation

Rested open-circuit voltage maps to SOC through the chemistry's OCV curve. Lead-acid and many lithium chemistries have usable slopes; lithium iron phosphate has a famously flat mid-range curve, where voltage changes little between roughly 20% and 80% SOC, making mid-range voltage nearly uninformative and coulomb counting primary, anchored at the steep ends. Under load, terminal voltage includes internal-resistance drop, so voltage-based SOC needs current and resistance compensation. Temperature shifts both OCV and resistance. The estimation lesson generalises: know your chemistry's curve before trusting any gauge, and treat mid-range LFP voltage readings as weak evidence.

## SOH: capacity and resistance

SOH has two faces: capacity fade (ampere-hours available) and resistance growth (power capability and efficiency). A battery can retain capacity yet fail surge loads through resistance, or deliver power yet empty early. SOH estimation compares measured charge between known SOC anchors with nominal capacity, and tracks resistance from voltage response to current steps. End-of-life definitions — commonly 80% capacity in generic teaching terms — are conventions tied to application: a backup battery at 75% SOH may still meet a reduced requirement, while a daily-cycling battery at 85% may already be uneconomic. Report SOH with its method and conditions; a bare percentage conceals both.

## Quantitative toolkit

- ΔSOC = ampere-hours throughput ÷ current capacity (Ah), sign by direction.
- Sensor bias b accumulates b × 24 Ah/day of SOC error until recalibration.
- LFP OCV is flat mid-range: voltage is weak SOC evidence there; anchor at steep ends.
- SOH_capacity = measured Ah between anchors ÷ nominal Ah; SOH_power tracks resistance growth.
- Displayed SOC is an estimate with error bounds; autonomy planning needs margin.

## Judgement, limits, and trade-offs

Estimation accuracy trades sensor cost, model complexity, and recalibration opportunities against usable window width. Conservative SOC margins protect the battery and the autonomy promise but strand capacity; aggressive windows extract energy on the strength of estimates that may drift. The optimum tightens as estimation improves, which is why BMS quality (Topic 2) converts directly into usable kilowatt-hours. Owners should know their system's recalibration behaviour — for example, whether regular full charges are needed to keep the gauge honest — and schedule duty accordingly.

> **Misconception:** The SOC percentage is a measurement like voltage. It is a model output integrating current, capacity assumptions, and corrections, with drift between anchors. Two systems displaying 50% may hold materially different energy; autonomy promises need margin for estimation error.

## Checks before you trust a number

- How does this BMS estimate SOC, and when does it recalibrate?
- What sensor bias and drift accumulate between anchors?
- How is SOH defined and measured — capacity, resistance, or both?
- What SOC margin protects the autonomy requirement against estimation error?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how state of charge and state of health estimation interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A 220 Ah bank discharges at 15 A for 1 h. Find charge removed and SOC change. A current-sensor bias of 0.3 A then persists for 24 h; find the resulting SOC error if never recalibrated.

Charge removed = 15 × 1 = 15 Ah, i.e. 7% of capacity, so SOC falls by about 7 percentage points. Bias error = 0.3 A × 24 h = 7.2 Ah ≈ 3.3% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

**Example 2.** A battery has nominal capacity 12 kWh. Design depth of discharge is 95% and discharge-path efficiency 96%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 16.4 kWh usable.

Usable = 12 × 0.95 × 0.96 ≈ 10.9 kWh. For 16.4 kWh usable, nominal = 16.4/(0.95 × 0.96) ≈ 18 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.

**Example 3.** Usable stored energy is 4 kWh and critical loads average 500 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.

Autonomy = 4 kWh/0.5 kW = 8 h ≈ 0.33 days. For 24 h, mean load must be at most 4/24 ≈ 0.17 kW = 166.7 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.

## Exercises

1. A battery bank is rated 50 Ah. It is discharged at 0.2C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
2. A passive balancer bleeds a lithium iron phosphate cell at 3.6 V through 100 Ω. Find bleed current and resistor power. How long to remove 0.1 Ah of excess charge at that current, approximately?
3. A 18 kWh battery is rated for 5,000 cycles at 80% depth of discharge and costs a generic R$ 32,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
4. A hybrid inverter charges at 7 kW into a battery needing 14 kWh stored, with charging efficiency 92%. Estimate recharge time and energy drawn from the source.
5. Critical loads are: lighting 60 W for 8 h/day, refrigerator (mean) 140 W for 24 h/day, router and phones 35 W for 24 h/day, fan 50 W for 8 h/day. Usable battery energy is 4 kWh with no recharge. Find daily critical energy and autonomy in days.
6. An inverter/battery system rated 7 kW at 25 °C derates by 1% of rating per °C above 25 °C in this teaching model. Find available power at 50 °C ambient.

## Solutions

1. Current = 0.2 × 50 Ah = 10 A. Ideal full-discharge time = 1/0.2 = 5 h. At 80% DoD only 0.80 × 50 = 40 Ah is used, taking 4 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.
2. I = V/R = 3.6/100 ≈ 36 mA. P = V²/R ≈ 0.13 W, released as heat inside the pack. Time ≈ 0.1 Ah/0.036 A ≈ 2.8 h. Passive balancing is slow and wasteful but simple; it corrects small divergences near top of charge, it cannot rescue a badly mismatched pack quickly.
3. Throughput ≈ 18 × 0.8 × 5,000 = 72,000 kWh. Capital cost per throughput kWh ≈ 32,000/72,000 ≈ R$ 0.44/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
4. Stored-energy rate = 7 × 0.92 = 6.4 kW. Time ≈ 14/6.4 ≈ 2.2 h. Energy drawn = 14/0.92 ≈ 15.2 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.
5. Daily energy = 0.48 + 3.36 + 0.84 + 0.4 ≈ 5.08 kWh/day. Autonomy = 4/5.08 ≈ 0.8 days. Mean powers, not nameplate peaks, set energy autonomy; peaks separately size the inverter and discharge rate.
6. Excess temperature = 50 − 25 = 25 °C. Derating = 1% × 25 = 25%. Available ≈ 7 × 0.75 ≈ 5.2 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.

## Essay prompts

1. Quantify coulomb-counting drift for a stated bank and sensor, and design a recalibration regime.
2. Compare SOC estimation across lead-acid and lithium iron phosphate, using OCV curve shape.
