# Topic 1 — Storage Design Requirements: Power, Energy, and Duty

Storage design starts by separating power from energy. Kilowatts decide what loads can run and how fast the battery charges; kilowatt-hours decide for how long. A system can have ample energy and fail on a motor-start surge, or ample power and empty in an hour. This topic defines the requirement set — usable energy, continuous and peak power, charge rate, autonomy, cycle duty, temperature range, and reserve policy — before any chemistry or product is chosen. Batteries and electrochemistry are assumed from PV-007; here they become a designed system.

## Energy requirement

Usable energy is nominal capacity times depth-of-discharge window times discharge efficiency, further reduced by temperature and ageing allowances. A 10 kWh nominal battery used between 10% and 90% SOC at 92% discharge efficiency delivers about 7.4 kWh AC when new. Requirement comes from the load energy to be covered: critical loads averaging 400 W for 12 hours need 4.8 kWh usable, before reserve. Autonomy targets must name the load set and the recharge assumption — solar recharge during an outage changes the requirement fundamentally versus battery-only autonomy. Design to a stated worst case with stated probability, not to an unexamined 'two days' slogan: two days of what load, starting at what SOC, with what solar input?

## Power requirement

Continuous discharge power must cover simultaneous critical loads; peak power must cover motor starting and other surges for their duration; charge power determines recovery time between outages or solar windows. C-rate links power to capacity: discharging a 10 kWh battery at 5 kW is 0.5C, a rate many lithium iron phosphate systems sustain and lead-acid systems dislike. Inverter rating, battery discharge limit, and BMS current limit form a chain — the smallest governs. Sizing energy without checking the power chain produces systems that trip on the refrigerator start they were bought to survive. Nameplate surge ratings need duration and temperature conditions before they mean anything.

## Duty and reserve policy

Daily cycling for self-consumption, occasional backup, and seasonal storage are different duties with different degradation and economics. Cycle count per year times depth of discharge sets throughput and life consumption (Topic 8); calendar ageing proceeds regardless. Reserve policy — holding SOC high against outages versus cycling deeply for daily value — trades backup readiness against arbitrage/self-consumption earnings, and should be explicit and adjustable, for example by storm forecast or season. The requirement document that results — usable kWh, continuous/peak kW, charge kW, autonomy scenario, cycles/year, temperature range, reserve — is the specification against which every product claim is then tested.

## Quantitative toolkit

- Usable AC energy ≈ nominal kWh × DoD window × discharge efficiency × ageing/temperature allowance.
- Autonomy hours = usable kWh ÷ mean critical load kW.
- C-rate = power (kW) ÷ nominal energy (kWh); 5 kW from 10 kWh = 0.5C.
- Power chain: min(inverter rating, battery limit, BMS limit) governs continuous and peak separately.
- Requirement states load set, starting SOC, recharge assumption, cycles/year, and reserve policy.

## Judgement, limits, and trade-offs

Oversizing energy buys autonomy and gentler cycling at capital cost and calendar-ageing waste; oversizing power buys surge headroom rarely used. Undersizing either fails the stated purpose in the first real outage. The optimum follows the requirement's probability structure: cover the common outage fully, degrade gracefully in the rare long one by load shedding, rather than sizing for the worst imaginable week. Graceful degradation — prioritised load tiers — is usually cheaper than capacity and should be designed, not improvised in the dark.

> **Misconception:** Battery size is one number. A '10 kWh battery' says nothing about usable energy, discharge power, surge capability, charge rate, or life at the intended duty. Every one of those can be the binding constraint, and each must appear in the requirement and the product check.

## Checks before you trust a number

- What usable AC energy is required, for which loads, over what scenario?
- What continuous and peak power, including motor surges, must the chain deliver?
- What charge power and recovery time are required?
- What cycle duty and reserve policy govern life and readiness?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A battery has nominal capacity 7 kWh. Design depth of discharge is 85% and discharge-path efficiency 88%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 7.9 kWh usable.

Usable = 7 × 0.85 × 0.88 ≈ 5.2 kWh. For 7.9 kWh usable, nominal = 7.9/(0.85 × 0.88) ≈ 10.5 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.

**Example 2.** Usable stored energy is 16 kWh and critical loads average 400 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.

Autonomy = 16 kWh/0.4 kW = 40 h ≈ 1.67 days. For 24 h, mean load must be at most 16/24 ≈ 0.67 kW = 666.7 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.

**Example 3.** A battery bank is rated 175 Ah. It is discharged at 0.2C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.

Current = 0.2 × 175 Ah = 35 A. Ideal full-discharge time = 1/0.2 = 5 h. At 80% DoD only 0.80 × 175 = 140 Ah is used, taking 4 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.

## Exercises

1. Critical loads are: lighting 80 W for 6 h/day, refrigerator (mean) 140 W for 24 h/day, router and phones 30 W for 24 h/day, fan 90 W for 8 h/day. Usable battery energy is 6 kWh with no recharge. Find daily critical energy and autonomy in days.
2. A hybrid inverter charges at 6 kW into a battery needing 22 kWh stored, with charging efficiency 92%. Estimate recharge time and energy drawn from the source.
3. An inverter/battery system rated 8 kW at 25 °C derates by 2% of rating per °C above 25 °C in this teaching model. Find available power at 40 °C ambient.
4. A 14 kWh battery is rated for 6,000 cycles at 80% depth of discharge and costs a generic R$ 56,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
5. Charging takes 16 kWh valued at R$ 0.55/kWh. Round-trip efficiency is 82% and discharged energy is valued at R$ 1.1/kWh. Find discharged energy, gross margin per cycle, and the break-even price ratio.
6. A pack uses 12 lithium iron phosphate cells in series (nominal 3.2 V each) and 1 such strings in parallel; each cell is 125 Ah. Find nominal pack voltage, capacity, and energy. (Design arithmetic only; building packs from loose cells is not a casual project.)

## Solutions

1. Daily energy = 0.48 + 3.36 + 0.72 + 0.72 ≈ 5.28 kWh/day. Autonomy = 6/5.28 ≈ 1.1 days. Mean powers, not nameplate peaks, set energy autonomy; peaks separately size the inverter and discharge rate.
2. Stored-energy rate = 6 × 0.92 = 5.5 kW. Time ≈ 22/5.5 ≈ 4 h. Energy drawn = 22/0.92 ≈ 23.9 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.
3. Excess temperature = 40 − 25 = 15 °C. Derating = 2% × 15 = 30%. Available ≈ 8 × 0.7 ≈ 5.6 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
4. Throughput ≈ 14 × 0.8 × 6,000 = 67,200 kWh. Capital cost per throughput kWh ≈ 56,000/67,200 ≈ R$ 0.83/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
5. Discharged = 16 × 0.82 = 13.1 kWh. Margin = 13.1 × 1.1 − 16 × 0.55 ≈ R$ 5.63. Break-even requires p_out/p_in > 1/efficiency = 1.22; here the ratio is 2. Degradation cost per cycle must also be subtracted before calling arbitrage profitable.
6. Voltage = 12 × 3.2 = 38.4 V. Capacity = 1 × 125 = 125 Ah. Energy = 38.4 × 125/1000 ≈ 4.8 kWh. Series sets voltage, parallel sets ampere-hours; energy is the product either way, and every series cell needs monitoring because the weakest cell limits the string.

## Essay prompts

1. Write a complete storage requirement for a stated house: energy, power, autonomy scenario, duty, reserve. Defend each number.
2. Show how load tiering changes required capacity for a 24-hour autonomy target, with energy budgets.
