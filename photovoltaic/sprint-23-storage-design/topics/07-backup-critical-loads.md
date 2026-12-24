# Topic 7 — Backup Design and Critical-Load Prioritisation

Backup design decides, in advance and in writing, which loads survive an outage, for how long, and what is shed when energy runs short. The alternative — everything connected, battery empty by midnight — is also a decision, made by default. This topic builds critical-load budgets, tiering, and autonomy scenarios, including solar recharge during extended outages. Transfer switching and island wiring are professional work; the energy budgeting that sizes them is the designer's and owner's shared arithmetic.

## Critical-load budget

List candidate loads with mean power (not nameplate peak), hours per day, surge requirements, and consequence of loss. Refrigerator mean 100 W over 24 hours is 2.4 kWh/day — often the largest critical load — while lighting, router, and phone charging together may be under 1 kWh/day. Medical, water-pumping, heating/cooling, and work loads dominate where present and must be named explicitly. Peak and surge powers size the inverter chain; mean powers and hours size energy. Confusing the two columns is the standard backup-design error: a 2,000 W kettle used for three minutes is a power problem, not an energy problem, and usually belongs in the shed tier.

## Tiering and autonomy scenarios

Tier 1 loads run always; Tier 2 run while SOC and forecast allow; Tier 3 never runs on battery. Autonomy is computed per tier set: usable energy divided by tier mean load, with solar recharge scenarios for multi-day outages — a system generating 15 kWh on a clear day against 4 kWh critical load is energy-positive indefinitely in sun and battery-limited only through nights and cloudy stretches. State scenarios: overnight outage, 24-hour outage with average sun, three cloudy days. Reserve policy (Topic 1) connects daily cycling to backup readiness: a battery cycled to empty by evening self-consumption has no backup to give, whatever its nameplate.

## Testing and human factors

Backup that has never been tested is a hypothesis. Commissioning and periodic tests transfer critical loads under realistic conditions, verify motor starting, alarms, and SOC behaviour, and rehearse owner actions: what to switch off, how to read SOC, when to expect exhaustion. Labels on critical circuits and a one-page outage card convert design into behaviour under stress. After each real outage, log duration, loads, minimum SOC, and lessons; revise tiers and reserve accordingly. The human system — occupants who understand the tiers — is part of backup capacity, and untrained occupants with a kettle and a heater can defeat any battery.

## Quantitative toolkit

- Daily critical energy = Σ mean power × hours/day per load; peaks size power separately.
- Autonomy = usable kWh ÷ mean tier load; add solar recharge per scenario.
- Tier loads: always, conditional on SOC/forecast, never on battery.
- Reserve floor trades daily cycling earnings against outage readiness.
- Test transfer under load; label circuits; one-page outage card; log every real outage.

## Judgement, limits, and trade-offs

Backup capacity trades capital against outage consequence. Sizing for the longest imaginable outage strands expensive capacity; sizing for the common overnight outage with graceful tier shedding covers most risk at a fraction of cost. Consequence matters: a home office, medical device, or water supply justifies capacity that entertainment loads do not. The honest design states which outage it covers and which it does not, so owners buy knowingly rather than discovering limits in the dark.

> **Misconception:** Backup means the whole house runs normally. Whole-house backup through extended outages requires very large storage and power; practical systems prioritise critical loads and shed the rest. Promising normal life on a small battery sets up the midnight failure this topic exists to prevent.

## Checks before you trust a number

- What are Tier 1/2/3 loads with mean powers, hours, and surges?
- What autonomy results per scenario, including solar recharge?
- What reserve floor protects backup against daily cycling?
- When was transfer last tested under load, and do occupants know the tiers?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how backup design and critical-load prioritisation interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** Critical loads are: lighting 120 W for 8 h/day, refrigerator (mean) 120 W for 24 h/day, router and phones 30 W for 24 h/day, fan 50 W for 8 h/day. Usable battery energy is 4 kWh with no recharge. Find daily critical energy and autonomy in days.

Daily energy = 0.96 + 2.88 + 0.72 + 0.4 ≈ 4.96 kWh/day. Autonomy = 4/4.96 ≈ 0.8 days. Mean powers, not nameplate peaks, set energy autonomy; peaks separately size the inverter and discharge rate.

**Example 2.** Usable stored energy is 12 kWh and critical loads average 600 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.

Autonomy = 12 kWh/0.6 kW = 20 h ≈ 0.83 days. For 24 h, mean load must be at most 12/24 ≈ 0.5 kW = 500 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.

**Example 3.** A battery has nominal capacity 15 kWh. Design depth of discharge is 80% and discharge-path efficiency 88%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 15.8 kWh usable.

Usable = 15 × 0.8 × 0.88 ≈ 10.6 kWh. For 15.8 kWh usable, nominal = 15.8/(0.8 × 0.88) ≈ 22.5 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.

## Exercises

1. A battery bank is rated 200 Ah. It is discharged at 1C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.
2. A hybrid inverter charges at 7 kW into a battery needing 24 kWh stored, with charging efficiency 94%. Estimate recharge time and energy drawn from the source.
3. Charging takes 16 kWh valued at R$ 0.7/kWh. Round-trip efficiency is 82% and discharged energy is valued at R$ 1.2/kWh. Find discharged energy, gross margin per cycle, and the break-even price ratio.
4. An inverter/battery system rated 3 kW at 25 °C derates by 2% of rating per °C above 25 °C in this teaching model. Find available power at 50 °C ambient.
5. A 18 kWh battery is rated for 5,000 cycles at 70% depth of discharge and costs a generic R$ 18,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
6. A 260 Ah bank discharges at 15 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.2 A then persists for 24 h; find the resulting SOC error if never recalibrated.

## Solutions

1. Current = 1 × 200 Ah = 200 A. Ideal full-discharge time = 1/1 = 1 h. At 80% DoD only 0.80 × 200 = 160 Ah is used, taking 0.8 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.
2. Stored-energy rate = 7 × 0.94 = 6.6 kW. Time ≈ 24/6.6 ≈ 3.6 h. Energy drawn = 24/0.94 ≈ 25.5 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.
3. Discharged = 16 × 0.82 = 13.1 kWh. Margin = 13.1 × 1.2 − 16 × 0.7 ≈ R$ 4.54. Break-even requires p_out/p_in > 1/efficiency = 1.22; here the ratio is 1.71. Degradation cost per cycle must also be subtracted before calling arbitrage profitable.
4. Excess temperature = 50 − 25 = 25 °C. Derating = 2% × 25 = 50%. Available ≈ 3 × 0.5 ≈ 1.5 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.
5. Throughput ≈ 18 × 0.7 × 5,000 = 63,000 kWh. Capital cost per throughput kWh ≈ 18,000/63,000 ≈ R$ 0.29/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
6. Charge removed = 15 × 2 = 30 Ah, i.e. 12% of capacity, so SOC falls by about 12 percentage points. Bias error = 0.2 A × 24 h = 4.8 Ah ≈ 1.8% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

## Essay prompts

1. Design tiered backup for a stated house and outage scenarios, with energy budgets and reserve policy.
2. Analyse a failed backup: battery empty by midnight. Reconstruct causes from load, reserve, and human factors, and redesign.
