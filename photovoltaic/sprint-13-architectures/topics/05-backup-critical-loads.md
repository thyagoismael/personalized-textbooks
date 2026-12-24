# Topic 5 — Backup and Critical Loads

Backup design is load triage under energy scarcity. During an outage, every watt-hour is budgeted: critical loads are those whose loss causes harm, danger, or serious cost — refrigeration of food or medicine, lighting, communications, water pumping, medical devices — separated onto a backed-up panel. Non-critical loads remain on the grid-only panel. The separation, made in wiring before any outage, is what allows a modest battery to provide long endurance. Attempting to back up everything with a small system backs up nothing reliably.

## Auditing critical loads

Each candidate load needs running power, duty cycle or daily energy, surge (starting) power, and tolerance for interruption. A refrigerator may draw 120 W running, 40 percent duty, about 1.15 kWh/day, with compressor surge near 800 W. A router draws 10 W continuously, 0.24 kWh/day, no surge. Lighting LED totals perhaps 60 W for evening hours. Summing average power gives endurance; summing coincident surge against inverter surge rating gives startability; summing daily energy against battery plus expected array generation gives multi-day sustainability. Nameplate power alone misleads for cycling loads; measurement over days, as in the load-audit sprint, is the reliable source.

## Transfer and panel arrangement

Backed-up circuits are rewired to a critical-loads panel fed through the hybrid inverter's backup output or an automatic transfer switch. Transfer time ranges from near-instantaneous (online/UPS-like hybrid outputs) to a fraction of a second or seconds; sensitive electronics may reboot on slower transfers. Neutral and earthing arrangements in island mode must maintain fault protection: the inverter or transfer equipment establishes the neutral-earth bond appropriate to island operation, a detail for qualified design. Manual transfer with generator interlock is the lower-cost alternative where automatic backup is not required. In all cases, backfeeding the grid from a backup source must be impossible by interlocked design, not by user memory.

## Endurance management during outage

Endurance extends by load discipline: defer pumping and heating to solar hours, run refrigerator efficiently with doors closed, dim lighting, charge devices at midday. State-of-charge display and low-battery alarms inform decisions; automatic load shedding by priority relays formalises them. Multi-day outage planning balances battery reserve against weather forecast: a full battery at dusk is worth more than exported energy that afternoon. Systems that normally cycle deeply for bill savings should switch to reserve mode when storms threaten, if settings allow. Backup is therefore an operating procedure as well as hardware; households that have rehearsed it — knowing which panel, which loads, what the displays mean — extract far more service from the same equipment.

## Sizing the backup promise honestly

A backup specification states: critical loads list with watts and watt-hours, inverter continuous and surge ratings, usable battery energy, expected endurance without sun, expected daily array contribution in outage season, and transfer time. Anything vaguer — 'backs up the house' — is marketing. Cost scales steeply with endurance and with inclusion of thermal loads; the honest conversation prices each added load. Medical or life-safety loads require redundancy thinking beyond a single hybrid inverter: uninterruptible supply for the device itself, alarm on failure, and a plan for extended outage that does not depend on one battery. Architecture serves the load audit; it cannot substitute for it.

Endurance and surge checks:

$$ hours ≈ E_{usable}/P_{avg,critical},     P_{surge,coincident} ≤ P_{inverter,surge},     E_{day,crit} ≤ E_{array,day,outage} + E_{battery,draw} $$

Example critical panel: refrigerator average 50 W, lighting 40 W evening-weighted, router and devices 25 W, pump intermittent average 30 W; total average about 145 W. Usable battery 8 kWh gives roughly 55 hours without sun. Daily critical energy about 3.5 kWh; a 4 kWp array in poor weather yielding 2.5 peak-sun-hours at performance ratio 0.7 generates about 7 kWh/day, sustaining the panel indefinitely in energy terms while weather holds. Power, energy, and surge each pass or fail separately.

## Quantitative checks and limits

A useful habit with critical load power, energy, and surge demand is to test the limiting cases before trusting a detailed model. When critical load power, energy, and surge demand tends toward zero, the result should approach no critical load and indefinite endurance; when it becomes large, thermal loads and surge coincidence should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: hundreds of watts average, days of endurance. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on critical load power, energy, and surge demand should always carry its assumptions in the open. The calculation above assumes measured or stated critical-load average power and duty. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** Backup capacity is the battery's kilowatt-hours alone. Endurance needs average critical power, startability needs surge rating, multi-day survival needs daily array energy versus critical daily energy, and usability needs transfer behaviour and panel separation. One number cannot promise backup.

## Worked examples

**Example 1 — Critical panel endurance.** Usable battery 10 kWh. Critical average load: refrigerator 55 W, lights 35 W, communications 20 W, miscellaneous 40 W; total 150 W. Endurance without sun ≈ 10/0.150 ≈ 67 h, about 2.8 days. Adding a 1 kW heater continuously would cut endurance to 8.7 h. Thermal loads dominate every backup budget they enter.

**Example 2 — Surge coincidence.** Inverter surge rating 7 kW for 5 s, continuous 5 kW. Loads: pump starting 3.2 kW, refrigerator starting 0.9 kW, base 0.6 kW. Worst coincidence 4.7 kW, within surge rating. If a 2 kW air conditioner also starts, total 6.7 kW, still within surge but continuous load afterward must remain below 5 kW. Staggering starts by delay relays removes the coincidence risk cheaply.

**Example 3 — Daily sustainability.** Critical energy 4.2 kWh/day. Array 5 kWp, outage-season peak sun hours 3.0, performance ratio 0.72: generation ≈ 5 × 3.0 × 0.72 = 10.8 kWh/day, exceeding critical demand by 6.6 kWh/day for battery recharging. In a storm week at 1.2 peak sun hours, generation ≈ 4.3 kWh/day, deficit -0.1 kWh/day drawn from battery reserve. Both cases belong in the specification.

## Exercises

1. Usable battery 7.5 kWh, critical average 250 W. Find endurance hours and days without sun.
2. Critical loads: refrigerator 1.2 kWh/day, lighting 0.4, communications 0.3, pump 0.8. Find daily critical energy and average power.
3. Inverter surge 6 kW. Coincident starts: pump 2.8 kW, refrigerator 0.8 kW, base load 0.5 kW, freezer 0.8 kW. Assess.
4. Array 3 kWp, peak sun hours 2.2, PR 0.70. Find daily generation and compare with critical demand 3.8 kWh/day.
5. Why must backed-up and non-backed-up loads be separated in wiring before an outage, rather than switched by user discipline alone?
6. A medical device draws 90 W continuously and must not lose power. State the backup specification items and redundancy measures in principle.

## Solutions

1. Hours = 7.5/0.25 = 30 h, about 1.25 days.
2. Daily energy = 2.7 kWh/day. Average power = 2.7/24 ≈ 112 W.
3. Total surge demand = 4.9 kW, below 6 kW surge rating, subject to surge duration and continuous rating after starting.
4. Generation = 3 × 2.2 × 0.70 = 4.6 kWh/day, deficit -0.8 kWh/day against critical demand, met from battery until reserve policy or load shedding intervenes.
5. Separation guarantees the inverter sees only budgeted loads, prevents overload trips that would black out critical circuits, and makes endurance predictable. User discipline during a stressful outage, with every socket live, reliably fails; wiring enforces the triage automatically.
6. Specification: device power and energy per day (2.16 kWh/day at 90 W), transfer time tolerated, inverter continuous/surge, usable battery, endurance without sun, array daily contribution, alarms. Redundancy: dedicated UPS for the device, failure alarm, reserve policy, extended-outage plan independent of a single inverter/battery.

## Essay prompts

1. Design a critical-loads backup specification from a load audit: power, energy, surge, transfer, endurance, sustainability. Price the inclusion of one thermal load.
2. Backup as operating procedure: reserve policy, storm mode, load discipline, rehearsal, and honest specification versus marketing claims.
