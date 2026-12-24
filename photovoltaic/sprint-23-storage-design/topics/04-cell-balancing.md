# Topic 4 — Cell Balancing: Passive, Active, and Mismatch

Series cells diverge. Small differences in capacity, self-discharge, resistance, and temperature accumulate until the weakest cell limits charge and discharge for the whole string, stranding capacity in stronger cells and stressing the weak one. Balancing — moving or bleeding charge to realign cells — recovers usable capacity and slows divergence. This topic quantifies passive bleeding, active transfer, and the mismatch limits beyond which balancing cannot rescue a pack.

## Why imbalance grows

In a series string every cell passes the same ampere-hours, but cells differ in capacity: a 98 Ah cell in a 100 Ah string swings through a wider SOC range each cycle, reaching voltage limits first at both ends. Self-discharge differences shift cells during rest; temperature gradients age cells at different rates; resistance differences heat cells unevenly. Imbalance is therefore not a defect but a certainty to be managed. Usable string capacity is set by the limiting cell in each direction, so a few percent of divergence strands a few percent of pack energy and concentrates stress where the pack is weakest — a positive feedback that balancing exists to break.

## Passive balancing arithmetic

Passive balancing bleeds high cells through resistors, typically near top of charge where voltage differences become visible — especially important for flat-OCV chemistries. Bleeding a 3.4 V cell through 47 Ω draws about 72 mA and dissipates about 0.25 W as heat; removing 0.3 Ah of excess takes roughly four hours. Passive balancing is simple, cheap, and slow: it corrects small divergences over many charge cycles and cannot fix a badly mismatched or failing cell. Bleed current, balancing threshold, and whether balancing runs only during charging determine effectiveness. Heat from many bleed resistors inside a sealed pack is a thermal design input, not a detail.

## Active balancing and mismatch limits

Active balancing transfers charge from high to low cells through capacitors, inductors, or converters, at currents from hundreds of milliamperes to amperes, wasting less energy and working across more of the SOC range. Cost and complexity rise, and transfer efficiency and fault modes enter the design. Neither method creates capacity: a cell that has genuinely lost 20% capacity limits the string regardless of balancing, and balancing current must exceed divergence rate to hold alignment. Diagnosis distinguishes imbalance (recoverable by balancing, cells healthy) from degradation (capacity gone) by whether alignment restores usable capacity. Replacing one cell in an aged string creates fresh mismatch; pack-level decisions usually dominate cell-level heroics.

## Quantitative toolkit

- Usable string capacity is limited by the extreme cell in each direction.
- Passive bleed current I = V_cell/R; power V²/R becomes pack heat.
- Balancing time ≈ excess Ah ÷ bleed current; passive correction is hours to days.
- Balancing must outpace divergence rate from self-discharge and capacity spread.
- Balancing realigns SOC; it cannot restore lost capacity in a degraded cell.

## Judgement, limits, and trade-offs

Balancing capability trades cost, heat, and complexity against usable capacity and life. Passive systems suit well-matched cells and regular full charges that give balancing time to work; active systems suit larger divergence, partial-state-of-charge duty where top-balancing rarely occurs, and packs where stranded capacity is expensive. Duty matters: a backup battery held at full charge balances often, a daily-cycling battery rarely reaching full may drift unless balancing works mid-range. Specify balancing against the actual duty, not the datasheet headline.

> **Misconception:** Balancing makes all cells equal and restores a weak pack to full capacity. It aligns state of charge within limits set by the weakest cell's true capacity and by balancing current and time. A degraded cell remains degraded; balancing only stops divergence from making things worse.

## Checks before you trust a number

- What balancing type, current, and SOC range does this BMS provide?
- Does the duty cycle give passive balancing time at top of charge?
- Is observed capacity loss imbalance or degradation — what test distinguishes them?
- Where does bleed heat go in the thermal design?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A passive balancer bleeds a lithium iron phosphate cell at 3.6 V through 50 Ω. Find bleed current and resistor power. How long to remove 0.3 Ah of excess charge at that current, approximately?

I = V/R = 3.6/50 ≈ 72 mA. P = V²/R ≈ 0.26 W, released as heat inside the pack. Time ≈ 0.3 Ah/0.072 A ≈ 4.2 h. Passive balancing is slow and wasteful but simple; it corrects small divergences near top of charge, it cannot rescue a badly mismatched pack quickly.

**Example 2.** A 140 Ah bank discharges at 20 A for 1 h. Find charge removed and SOC change. A current-sensor bias of 0.1 A then persists for 24 h; find the resulting SOC error if never recalibrated.

Charge removed = 20 × 1 = 20 Ah, i.e. 14% of capacity, so SOC falls by about 14 percentage points. Bias error = 0.1 A × 24 h = 2.4 Ah ≈ 1.7% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

**Example 3.** A pack uses 8 lithium iron phosphate cells in series (nominal 3.2 V each) and 2 such strings in parallel; each cell is 100 Ah. Find nominal pack voltage, capacity, and energy. (Design arithmetic only; building packs from loose cells is not a casual project.)

Voltage = 8 × 3.2 = 25.6 V. Capacity = 2 × 100 = 200 Ah. Energy = 25.6 × 200/1000 ≈ 5.1 kWh. Series sets voltage, parallel sets ampere-hours; energy is the product either way, and every series cell needs monitoring because the weakest cell limits the string.

## Exercises

1. A battery enclosure dissipates 450 W of losses. Thermal resistance to ambient is 0.06 K/W. Find steady temperature rise. Separately, if cooling failed and the 90 kg pack (specific heat about 900 J/(kg·K)) absorbed all loss heat for 2 h, estimate its temperature rise.
2. A battery has nominal capacity 20 kWh. Design depth of discharge is 80% and discharge-path efficiency 96%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 23 kWh usable.
3. A battery bank is rated 275 Ah. It is discharged at 0.7C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
4. A 7 kWh battery is rated for 4,000 cycles at 90% depth of discharge and costs a generic R$ 44,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
5. An inverter/battery system rated 9 kW at 25 °C derates by 2% of rating per °C above 25 °C in this teaching model. Find available power at 55 °C ambient.
6. A hybrid inverter charges at 4 kW into a battery needing 10 kWh stored, with charging efficiency 92%. Estimate recharge time and energy drawn from the source.

## Solutions

1. Steady rise = P × R_th = 450 × 0.06 = 27 K above ambient. Adiabatic rise = Pt/(mc) = 450 × 7200/(90 × 900) ≈ 40 K in 2 h. Thermal design must satisfy both: steady-state cooling for normal losses and enough time/mass/alarm margin for cooling failures.
2. Usable = 20 × 0.8 × 0.96 ≈ 15.4 kWh. For 23 kWh usable, nominal = 23/(0.8 × 0.96) ≈ 30 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.
3. Current = 0.7 × 275 Ah = 192.5 A. Ideal full-discharge time = 1/0.7 = 1.4 h. At 80% DoD only 0.80 × 275 = 220 Ah is used, taking 1.1 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.
4. Throughput ≈ 7 × 0.9 × 4,000 = 25,200 kWh. Capital cost per throughput kWh ≈ 44,000/25,200 ≈ R$ 1.75/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
5. Excess temperature = 55 − 25 = 30 °C. Derating = 2% × 30 = 60%. Available ≈ 9 × 0.4 ≈ 3.6 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
6. Stored-energy rate = 4 × 0.92 = 3.7 kW. Time ≈ 10/3.7 ≈ 2.7 h. Energy drawn = 10/0.92 ≈ 10.9 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.

## Essay prompts

1. Quantify passive balancing for a stated pack: bleed current, heat, correction time, and duty required.
2. Compare passive and active balancing for backup versus daily-cycling duty, with mismatch limits.
