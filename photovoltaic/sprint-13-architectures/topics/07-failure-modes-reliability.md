# Topic 7 — Failure Modes and Reliability by Architecture

Architectures differ in how they fail. A grid-tie system with a failed inverter generates nothing but the house runs on grid. An off-grid system with a failed charge controller or battery loses supply entirely. A hybrid can fail in modes that leave neither backup nor generation. Reliability design asks what single failure does, how it is detected, how long repair takes, and what degraded service remains. Mean time between failures matters less to owners than consequence and detectability.

## Single points of failure

String inverter: one failure stops all generation. Microinverters or optimisers: one failure stops one module's contribution, at higher component count and roof-access repair cost. Single battery inverter in hybrid/off-grid: failure stops backup and possibly all supply. Battery management system fault can disconnect the bank. Charge controller failure in off-grid can overcharge (if failed short) or starve (if failed open) the battery. Mitigations include modular redundancy, spare parts for remote sites, bypass arrangements where standards permit, and monitoring alarms that convert silent failures into scheduled repairs. Redundancy is bought where consequence justifies it; a grid-tie house rarely needs two inverters, a remote clinic does.

## Degraded and silent failures

Partial failures hide: one string disconnected, one module shaded by new growth, battery capacity faded 30 percent, current transformer reversed so dispatch inverts. Production monitoring against expected yield — from irradiance or peer comparison — detects underperformance; battery state-of-health tracking detects capacity fade; periodic mode tests detect backup failures before outages do. Silent failure cost is duration times loss rate: a string producing nothing for six months loses more energy than an inverter repaired in a week. Detection speed is therefore a reliability parameter equal to component quality. Alarm configuration and someone responsible for acting on alarms complete the system.

## Environmental and installation failures

Heat, moisture, dust, insects, rodents, corrosion, and ultraviolet exposure attack electronics and connections. Inverter mounting in direct sun or unventilated enclosures shortens capacitor and fan life; battery rooms need temperature and ventilation appropriate to chemistry; cable entries need sealing against water and pests. Installation defects — torque, crimp, polarity, settings — cause early failures that masquerade as component unreliability. Warranty terms distinguish product defects from installation and environmental causes; documentation of correct installation protects claims. Reliability is manufactured, installed, and maintained; no single stage suffices.

## Spares, repair, and lifecycle planning

Lifecycle cost includes inverter replacement (often once in a 25-year array life), battery replacement by cycle/calendar life, fan and capacitor service, and monitoring subscriptions. Remote off-grid systems justify on-site spares of fuses, controller, and possibly inverter, because transport delay is outage duration. Standardised equipment across a fleet simplifies spares and expertise. End-of-life disposal, especially batteries, belongs in lifecycle accounting. Architecture comparison that counts only purchase price systematically favours complex systems whose replacements and failures were left unpriced.

Availability arithmetic:

$$ availability ≈ MTBF/(MTBF + MTTR),     energy\ lost\ to\ failure ≈ P_{avg} × downtime $$

Example: inverter MTBF 10 years, repair time 14 days including diagnosis and parts. Availability ≈ 3650/(3650 + 14) ≈ 99.6 percent; expected downtime about 1.4 days/year. At average generation 20 kWh/day, expected lost energy ≈ 28 kWh/year — small. Contrast a silent string failure losing 8 kWh/day for 180 days: 1,440 kWh, fifty times more, from a cheaper component. Detection and repair logistics dominate component MTBF in most real systems.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move single points of failure and degraded operation by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around single points of failure and degraded operation. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with single points of failure and degraded operation is to test the limiting cases before trusting a detailed model. When single points of failure and degraded operation tends toward zero, the result should approach no failures and full availability; when it becomes large, detection delay and repair logistics should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: days of downtime and kilowatt-hours lost. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** Reliability is bought by choosing the brand with the longest warranty. Warranty length is a commercial term; field reliability depends on installation quality, environment, detection speed, repair logistics, and architecture redundancy. A warranted inverter awaiting parts for a month still produces nothing.

## Worked examples

**Example 1 — Availability estimate.** MTBF 8 years (2,920 days), MTTR 21 days. Availability = 2920/(2920 + 21) ≈ 99.29 percent. Expected downtime per year ≈ 365 × 21/2941 ≈ 2.6 days. Halving repair time through local spares improves availability as surely as doubling MTBF, usually more cheaply.

**Example 2 — Silent failure cost.** One of three strings fails silently, losing 9 kWh/day. Detected by monitoring in 7 days: loss 63 kWh. Detected at annual inspection: loss up to 3285 kWh, valued at R$0.80/kWh about R$2628. Monitoring subscription and alarm response are reliability equipment with calculable payback.

**Example 3 — Redundancy comparison.** Single 10 kW inverter failure: generation zero during repair. Two 5 kW inverters, one fails: generation halves. If failure probability per unit per year is 3 percent and repair takes 14 days, expected annual lost generation fraction: single unit 0.03 × 14/365 ≈ 0.12 percent of annual energy; dual unit, half output during one repair, expected loss about the same total energy (two units each half) unless common-cause failures dominate — redundancy mainly cuts variance and worst case, not expectation. For backup-critical systems variance is exactly what matters.

## Exercises

1. MTBF 12 years, MTTR 10 days. Find availability and expected downtime days per year.
2. A failed string loses 7 kWh/day for 120 days before detection. Find lost energy and value at R$0.85/kWh.
3. List single points of failure in (a) grid-tie string system, (b) off-grid system, (c) hybrid backup system. Two each.
4. Battery capacity fades from 10 kWh usable to 7 kWh. Backup load average 350 W. Find endurance before and after.
5. Why can redundancy leave expected energy loss unchanged while still being worth buying for backup systems?
6. Inverter replacement at year 13 costs R$7,000; battery replacement at year 10 costs R$15,000. State total undiscounted replacement cost over 25 years and why discounting changes architecture comparison.

## Solutions

1. MTBF days = 4380. Availability = 4380/(4380 + 10) ≈ 99.77 percent. Downtime/year ≈ 365 × 10/4390 ≈ 0.83 days.
2. Lost energy = 7 × 120 = 840 kWh. Value ≈ 840 × 0.85 = R$714.
3. Grid-tie: string inverter; grid connection/protection. Off-grid: charge controller; battery bank/BMS; inverter. Hybrid: hybrid inverter; battery/BMS; transfer equipment; current-transformer/settings faults. Any two each, with consequence stated.
4. Before: 10/0.35 ≈ 29 h. After: 7/0.35 = 20 h. Capacity fade directly cuts endurance; state-of-health tracking makes the loss visible before an outage tests it.
5. Expected loss sums probability × consequence; splitting capacity splits consequence but doubles failure opportunities, leaving expectation similar. Redundancy reduces probability of total loss (variance/worst case), which is the relevant metric where backup continuity matters.
6. Undiscounted total = R$22000. Discounting values future replacements less than present cost, favouring architectures with deferred costs; the discount rate assumption must be stated because it can reverse rankings.

## Essay prompts

1. Failure-mode analysis by architecture: single points, silent degradation, detection, repair logistics, redundancy. Quantify one silent-failure scenario.
2. Lifecycle cost beyond purchase price: replacements, spares, monitoring, disposal, discounting. How does full accounting change architecture ranking?
