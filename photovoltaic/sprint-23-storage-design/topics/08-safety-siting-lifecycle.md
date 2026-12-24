# Topic 8 — Storage Safety, Siting, Degradation Economics, and End of Life

Stored energy is useful because it is concentrated, and hazardous for the same reason. Storage safety combines chemistry choice, certified equipment, BMS protection, siting, clearances, ventilation, fire considerations, and end-of-life handling. This topic sets siting principles and lifecycle economics — throughput cost, calendar ageing, replacement timing — and closes the sprint. It does not teach opening sealed batteries, building packs from loose cells, or defeating protections; those are outside owner and casual-designer competence.

## Siting and installation principles

Site batteries where temperature stays in window (Topic 5), clear of ignition sources and escape-route obstruction, with manufacturer clearances, ventilation as specified, protection from flood, impact, and unauthorised access, and labelling for emergency services. Garages, utility rooms, and outdoor enclosures each impose conditions; current local rules and manufacturer instructions govern specifics and must be checked, not assumed from generic text. Cable runs, protection devices, isolation, and earthing are professional installation work. Chemistry matters to siting: lithium iron phosphate is generally more thermally stable than higher-energy lithium chemistries, lead-acid brings acid and hydrogen ventilation considerations — generic distinctions that inform, but never replace, certified product instructions and current regulation.

## Degradation economics

Battery life is consumed by throughput and time. Throughput cost per kWh = capital cost divided by lifetime discharged energy: a R$ 30,000 battery delivering 10 kWh usable over 4,000 cycles discharges 40,000 kWh, a capital throughput cost of R$ 0.75/kWh before efficiency losses and financing. Any daily-cycling value — self-consumption gain, arbitrage margin — must exceed throughput cost plus losses to earn anything. Calendar ageing caps the cycles actually harvested: a backup battery cycling rarely may age out with throughput unused, raising true cost per delivered kWh and arguing for smaller capacity or shared duty. Replacement timing follows SOH against requirement (Topic 3): replace when usable energy or power no longer meets the stated duty, not by calendar superstition.

## End of life and responsibility

End-of-life batteries are hazardous waste streams with recycling routes that recover materials and must be used under current rules; damaged, swollen, or overheating batteries need professional handling and isolation advice, never household disposal or continued use. Second-life use of vehicle batteries in stationary roles is an engineered, tested, certified activity, not a casual reuse of unknown packs. Records — chemistry, capacity, installation date, SOH history, fault log — follow the battery to its recycler or next owner. Planning disposal cost and route at purchase, as with modules in PV-022, prevents tomorrow's abandoned energy store in a garage corner.

## Quantitative toolkit

- Throughput cost/kWh = capital cost ÷ (usable kWh/cycle × cycles achieved).
- Daily-cycling value must exceed throughput cost plus round-trip losses.
- Calendar ageing can strand cycle life; rare-cycling backup raises true cost per delivered kWh.
- Siting: temperature window, clearances, ventilation, flood/impact/access protection, labelling — per manufacturer and current rules.
- Damaged/swollen/overheating battery: stop use, isolate per professional advice, never household disposal.

## Judgement, limits, and trade-offs

Safety and lifecycle spending trade against capacity bought. Certified equipment, correct siting, ventilation, and monitoring consume budget that could buy kilowatt-hours; skipping them buys energy with unpriced risk. Lifecycle honesty similarly reduces apparent returns: throughput cost often exceeds naive arbitrage margins, correctly killing cycling schemes that wear batteries for pennies. The mature design spends first on safety and requirement fit, then on capacity, and cycles only when value clears full cost.

> **Misconception:** A battery is a passive box that can sit anywhere and cycle for free once bought. Siting determines temperature, ageing, and fire consequence; cycling consumes finite throughput life at a computable cost per kilowatt-hour. Both belong in design and economics from the first sketch.

## Checks before you trust a number

- Does siting meet manufacturer clearances, ventilation, temperature, and current local rules?
- What throughput cost per kWh follows from capital, usable energy, and realistic cycles?
- Does cycling value clear throughput cost plus losses?
- What are SOH-based replacement trigger and end-of-life route?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how storage safety, siting, degradation economics, and end of life interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A 19 kWh battery is rated for 2,000 cycles at 90% depth of discharge and costs a generic R$ 34,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.

Throughput ≈ 19 × 0.9 × 2,000 = 34,200 kWh. Capital cost per throughput kWh ≈ 34,000/34,200 ≈ R$ 0.99/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.

**Example 2.** Charging takes 10 kWh valued at R$ 0.55/kWh. Round-trip efficiency is 82% and discharged energy is valued at R$ 1/kWh. Find discharged energy, gross margin per cycle, and the break-even price ratio.

Discharged = 10 × 0.82 = 8.2 kWh. Margin = 8.2 × 1 − 10 × 0.55 ≈ R$ 2.7. Break-even requires p_out/p_in > 1/efficiency = 1.22; here the ratio is 1.82. Degradation cost per cycle must also be subtracted before calling arbitrage profitable.

**Example 3.** A battery enclosure dissipates 500 W of losses. Thermal resistance to ambient is 0.03 K/W. Find steady temperature rise. Separately, if cooling failed and the 110 kg pack (specific heat about 900 J/(kg·K)) absorbed all loss heat for 2 h, estimate its temperature rise.

Steady rise = P × R_th = 500 × 0.03 = 15 K above ambient. Adiabatic rise = Pt/(mc) = 500 × 7200/(110 × 900) ≈ 36.4 K in 2 h. Thermal design must satisfy both: steady-state cooling for normal losses and enough time/mass/alarm margin for cooling failures.

## Exercises

1. An inverter/battery system rated 6 kW at 25 °C derates by 1% of rating per °C above 25 °C in this teaching model. Find available power at 55 °C ambient.
2. A battery has nominal capacity 16 kWh. Design depth of discharge is 85% and discharge-path efficiency 90%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 18.4 kWh usable.
3. Usable stored energy is 8 kWh and critical loads average 400 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.
4. A passive balancer bleeds a lithium iron phosphate cell at 3.2 V through 70 Ω. Find bleed current and resistor power. How long to remove 0.3 Ah of excess charge at that current, approximately?
5. A 280 Ah bank discharges at 15 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.1 A then persists for 24 h; find the resulting SOC error if never recalibrated.
6. Critical loads are: lighting 60 W for 4 h/day, refrigerator (mean) 100 W for 24 h/day, router and phones 30 W for 24 h/day, fan 50 W for 4 h/day. Usable battery energy is 8 kWh with no recharge. Find daily critical energy and autonomy in days.

## Solutions

1. Excess temperature = 55 − 25 = 30 °C. Derating = 1% × 30 = 30%. Available ≈ 6 × 0.7 ≈ 4.2 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
2. Usable = 16 × 0.85 × 0.9 ≈ 12.2 kWh. For 18.4 kWh usable, nominal = 18.4/(0.85 × 0.9) ≈ 24 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.
3. Autonomy = 8 kWh/0.4 kW = 20 h ≈ 0.83 days. For 24 h, mean load must be at most 8/24 ≈ 0.33 kW = 333.3 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.
4. I = V/R = 3.2/70 ≈ 46 mA. P = V²/R ≈ 0.15 W, released as heat inside the pack. Time ≈ 0.3 Ah/0.046 A ≈ 6.6 h. Passive balancing is slow and wasteful but simple; it corrects small divergences near top of charge, it cannot rescue a badly mismatched pack quickly.
5. Charge removed = 15 × 2 = 30 Ah, i.e. 11% of capacity, so SOC falls by about 11 percentage points. Bias error = 0.1 A × 24 h = 2.4 Ah ≈ 0.9% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.
6. Daily energy = 0.24 + 2.4 + 0.72 + 0.2 ≈ 3.56 kWh/day. Autonomy = 8/3.56 ≈ 2.2 days. Mean powers, not nameplate peaks, set energy autonomy; peaks separately size the inverter and discharge rate.

## Essay prompts

1. Site a battery for a stated house and climate, justifying location, clearances, ventilation, and labelling against generic principles and checks required.
2. Evaluate daily cycling economics with throughput cost, losses, and calendar ageing. When does cycling earn, and when does it merely wear?
