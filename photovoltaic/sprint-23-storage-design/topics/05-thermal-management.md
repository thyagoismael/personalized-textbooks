# Topic 5 — Thermal Management, Derating, and Temperature Limits

Temperature governs battery life, capability, and safety. Cold restricts charge acceptance and available power; heat accelerates ageing and, in the limit, enables thermal runaway. Thermal design — enclosure, ventilation or cooling, heating where climate demands, sensor placement, and derating curves — keeps cells inside their allowed window across seasons and duty. This topic quantifies heat generation, steady and transient temperature rise, and derating, so that nameplate ratings are read at the temperature where they will actually operate.

## Heat generation and removal

Losses become heat: I²R in cells and connections, converter losses in the inverter, bleed resistors in balancing. A battery cycling at 5 kW with 95% efficiency dissipates roughly 250 W in the pack and electronics. Steady temperature rise is power times thermal resistance to ambient: 250 W through 0.06 K/W is a 15 K rise, so a 35 °C room means 50 °C cells — accelerated ageing territory for most chemistries. Transiently, pack thermal mass buys time: 80 kg at specific heat near 900 J/(kg·K) absorbing 250 W adiabatically warms about 12 K per hour. Both calculations belong in design: steady state for normal duty, transient for cooling failure and alarm response time.

## Derating and operating windows

Manufacturers specify charge and discharge limits as functions of temperature: reduced charge current when cold (lithium plating risk below freezing for many lithium chemistries), reduced power and accelerated ageing when hot, shutdown beyond limits. Derating arithmetic converts ambient conditions into available power: a system rated 8 kW at 25 °C derating 3%/°C delivers about 5.6 kW at 35 °C in a teaching model. Siting is thermal design: shade, ventilation, clearance, and avoiding heat sources are worth kilowatts. Sensor placement matters equally — a sensor on the enclosure wall does not know the hottest cell, and BMS limits act on measured, not actual, extremes.

## Ageing and safety margins

Calendar and cycle ageing rates roughly double per 10 K for many battery chemistries as a teaching rule, so chronic heat is a life cost that belongs in economics (Topic 8): a battery at 35 °C average may age twice as fast as at 25 °C. At the extreme, thermal runaway — self-heating decomposition — is chemistry- and design-dependent, mitigated by cell quality, BMS protection, spacing, barriers, venting, and siting (Topic 8). The designer's thermal duties are mundane and decisive: keep cells in window, derate honestly, alarm on cooling failure, and never let enclosure convenience override cell temperature. Batteries installed in hot roof spaces or sealed sun-baked boxes are being aged by design.

## Quantitative toolkit

- Steady rise ΔT = P_loss × R_thermal; transient ΔT ≈ P·t/(m·c).
- Loss heat ≈ throughput power × (1 − efficiency) at the operating point.
- Derated power = rating × [1 − rate × (T − T_rated)] in a linear teaching model.
- Ageing roughly doubles per 10 K (teaching rule; chemistry-specific in reality).
- Cold charging limits protect lithium cells from plating; heat limits protect life and safety.

## Judgement, limits, and trade-offs

Thermal management trades enclosure cost, fan or liquid-cooling complexity, and siting constraints against life and available power. Passive ventilation suffices for modest duty in mild rooms; sealed outdoor enclosures in hot climates need active cooling whose own failure must be alarmed. Heating for cold climates consumes energy to protect charge acceptance. The optimum is climate- and duty-specific, and the expensive error is ignoring temperature entirely: nameplate capacity and life are quoted at reference conditions that hot installations never see.

> **Misconception:** Batteries prefer warmth because capacity looks higher when warm. Apparent capacity rises slightly with temperature while ageing accelerates sharply and safety margin shrinks. The optimum is the manufacturer's window, typically near room temperature, not the warmest available corner.

## Checks before you trust a number

- What cell temperature results from steady losses at worst-case ambient?
- What power remains after derating at summer temperature?
- How fast does the pack heat if cooling fails, and what alarms?
- Are temperature sensors placed to see the hottest cells?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how thermal management, derating, and temperature limits interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A battery enclosure dissipates 100 W of losses. Thermal resistance to ambient is 0.08 K/W. Find steady temperature rise. Separately, if cooling failed and the 50 kg pack (specific heat about 900 J/(kg·K)) absorbed all loss heat for 2 h, estimate its temperature rise.

Steady rise = P × R_th = 100 × 0.08 = 8 K above ambient. Adiabatic rise = Pt/(mc) = 100 × 7200/(50 × 900) ≈ 16 K in 2 h. Thermal design must satisfy both: steady-state cooling for normal losses and enough time/mass/alarm margin for cooling failures.

**Example 2.** An inverter/battery system rated 7 kW at 25 °C derates by 2% of rating per °C above 25 °C in this teaching model. Find available power at 55 °C ambient.

Excess temperature = 55 − 25 = 30 °C. Derating = 2% × 30 = 60%. Available ≈ 7 × 0.4 ≈ 2.8 kW. Nameplate power is conditional on temperature; a hot enclosure silently converts a correctly sized system into an undersized one.

**Example 3.** A battery bank is rated 250 Ah. It is discharged at 0.7C. Find discharge current and ideal time to full discharge; then state why usable time at a design DoD of 80% is shorter.

Current = 0.7 × 250 Ah = 175 A. Ideal full-discharge time = 1/0.7 = 1.4 h. At 80% DoD only 0.80 × 250 = 200 Ah is used, taking 1.1 h at that current, before efficiency and rate-capacity effects. C-rate normalises current to size, letting small and large banks be compared fairly.

## Exercises

1. A passive balancer bleeds a lithium iron phosphate cell at 3.2 V through 30 Ω. Find bleed current and resistor power. How long to remove 0.1 Ah of excess charge at that current, approximately?
2. A battery has nominal capacity 8 kWh. Design depth of discharge is 80% and discharge-path efficiency 94%. Find usable AC energy per full cycle and the nominal capacity needed to deliver 9 kWh usable.
3. A hybrid inverter charges at 5 kW into a battery needing 18 kWh stored, with charging efficiency 88%. Estimate recharge time and energy drawn from the source.
4. A 8 kWh battery is rated for 4,000 cycles at 80% depth of discharge and costs a generic R$ 24,000. Estimate lifetime discharged throughput and capital cost per throughput kWh, ignoring efficiency and calendar ageing.
5. Usable stored energy is 16 kWh and critical loads average 500 W. Find autonomy in hours and days, and the average load that would stretch autonomy to 24 h.
6. A 180 Ah bank discharges at 40 A for 2 h. Find charge removed and SOC change. A current-sensor bias of 0.2 A then persists for 24 h; find the resulting SOC error if never recalibrated.

## Solutions

1. I = V/R = 3.2/30 ≈ 106.7 mA. P = V²/R ≈ 0.34 W, released as heat inside the pack. Time ≈ 0.1 Ah/0.107 A ≈ 0.9 h. Passive balancing is slow and wasteful but simple; it corrects small divergences near top of charge, it cannot rescue a badly mismatched pack quickly.
2. Usable = 8 × 0.8 × 0.94 ≈ 6 kWh. For 9 kWh usable, nominal = 9/(0.8 × 0.94) ≈ 12 kWh. Nameplate kilowatt-hours are not delivered kilowatt-hours; DoD window, efficiency, temperature, and ageing all take their share.
3. Stored-energy rate = 5 × 0.88 = 4.4 kW. Time ≈ 18/4.4 ≈ 4.1 h. Energy drawn = 18/0.88 ≈ 20.5 kWh. Near full charge, current tapers for many chemistries, so the last portion takes longer than this constant-power estimate.
4. Throughput ≈ 8 × 0.8 × 4,000 = 25,600 kWh. Capital cost per throughput kWh ≈ 24,000/25,600 ≈ R$ 0.94/kWh. This is the degradation cost that arbitrage and backup valuations must beat; calendar ageing can end life before cycle throughput is reached, raising the true figure.
5. Autonomy = 16 kWh/0.5 kW = 32 h ≈ 1.33 days. For 24 h, mean load must be at most 16/24 ≈ 0.67 kW = 666.7 W. Autonomy is an energy budget divided by discipline: shedding loads extends it as surely as buying capacity.
6. Charge removed = 40 × 2 = 80 Ah, i.e. 44% of capacity, so SOC falls by about 44 percentage points. Bias error = 0.2 A × 24 h = 4.8 Ah ≈ 2.7% of capacity per day. Coulomb counting drifts; periodic recalibration at known states (full charge, rested open-circuit voltage where the chemistry permits) bounds the error.

## Essay prompts

1. Thermal design for a stated battery and room: losses, steady and transient rise, derating, and cooling choice.
2. Explain cold-charge limits and hot-ageing with numbers, and site a battery for a hot climate.
