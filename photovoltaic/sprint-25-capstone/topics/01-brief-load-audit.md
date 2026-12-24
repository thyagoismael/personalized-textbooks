# Topic 1 — Defining the Brief and Load Audit

A capstone design is an argument: given this site, this load, and these constraints, this system — and here is the arithmetic that justifies every component and the review that tried to break it. The eight topics of this sprint walk one complete design from brief to presentation. The case is invented and generic, with round numbers chosen so every step can be checked by hand: a four-person household, grid-connected, wanting lower bills and backup power for essential loads during outages. Nothing in the method depends on the specific numbers; the exercises vary them, and the evaluation presents a fresh case.

## The stated case

The household uses 10.0 kWh per day on average, of which 4.0 kWh falls between 18:00 and 06:00. The roof offers about 40 m² of usable, largely unshaded area at a fixed tilt near latitude. The site receives an average of 5.0 peak sun hours per day over the year, falling to 4.0 in the worst month — plausible generic values for much of Brazil, stated here as design inputs, not as a claim about any real address. Electricity bought from the grid costs an assumed R$0.90/kWh all-in; exported energy is credited at an assumed effective R$0.55/kWh after charges and compensation rules, a simplification the economics topic will stress-test. The owners want essential loads — refrigeration, lighting, fans, communications, water pumping — to ride through outages of several hours. A 4 kW electric shower exists and is explicitly not a backup load. Budget is a consideration but not a hard cap; the design must justify itself economically over 15 years.

Every phrase in that paragraph is a design decision. "Grid-connected with backup" selects a hybrid inverter architecture over pure grid-tie or off-grid. "Essential loads ride through" defines a backed-up sub-panel and excludes the shower, which would otherwise dominate inverter and battery sizing. "Worst month 4.0 peak sun hours" forces a seasonal check, not only an annual average. A brief that omits any of these produces a design that answers a different question.

## Load audit: energy first, power second

The load audit lists each load's power, hours of use, and daily energy. For the stated case:

| Load | Power | Hours/day | Energy |
|---|---|---|---|
| Refrigerator (average) | 0.125 kW | 12 h equivalent | 1.5 kWh |
| Lighting | 0.12 kW | 5 h | 0.6 kWh |
| Fans | 0.20 kW | 8 h | 1.6 kWh |
| TV, router, electronics | 0.15 kW | 6 h | 0.9 kWh |
| Washing machine (average) | 0.50 kW | 1 h | 0.5 kWh |
| Water pump | 0.80 kW | 1 h | 0.8 kWh |
| Kitchen small appliances | 0.80 kW | 2 h | 1.6 kWh |
| Charging and miscellaneous | 0.05 kW | 10 h | 0.5 kWh |
| Electric shower | 4.0 kW | 0.5 h | 2.0 kWh |
| **Total** | | | **10.0 kWh/day** |

Refrigerator "12 h equivalent" encodes duty cycle: a compressor drawing 0.25 kW half the time averages 0.125 kW. Audits built from nameplate power times clock hours overstate cycling loads; audits built from a plug-in energy meter over a representative week are better, and utility bills bound the total: 10 kWh/day is about 300 kWh/month, which the bill either confirms or refutes. Cross-checking the audit against billed consumption is the cheapest error detection in the whole design.

Energy sizes the array and battery; power sizes the inverter and cables. Peak simultaneous demand, excluding the shower, is estimated by adding loads plausibly coincident: refrigerator 0.15 + lighting 0.08 + fans 0.15 + TV/router 0.12 + pump 0.75 + kitchen 0.80 + washer 0.50 ≈ 2.55 kW. With the shower, unmanaged peak reaches about 6.5 kW. The design response is load management by architecture: the shower stays on the grid side, never on the backup output, and the inverter is sized near 3 kW rather than 7 kW. One excluded load halves the power electronics budget. Conversely, a brief that promised whole-house backup including the shower would be a different, much more expensive design, and the honest response is to price both and let the owners choose with numbers in front of them.

## Load profile shape and self-consumption

When energy is used matters as much as how much. Of the 10 kWh, 4.0 kWh is night load that solar cannot serve directly; it must come from storage or the grid. Daytime load of 6.0 kWh overlaps generation, but not perfectly: midday surplus will export unless stored or shifted (washer and pump are schedulable). Self-consumption fraction — the share of solar generation used on site — drives economics because self-consumed energy is worth R$0.90/kWh and exported energy R$0.55/kWh in this case. The design target, to be verified in Topic 7, is about 70 percent self-consumption with storage. Every design lever that shifts load into solar hours (timers on the washer and pump, pre-cooling) raises that fraction at near-zero capital cost and should be exhausted before buying battery capacity to do the same job.

Growth and uncertainty belong in the brief too. A 20 percent load increase over five years — a freezer, a home office, an air conditioner used sparingly — is a scenario, not a surprise. The design should state what it does under growth: roof space reserved, inverter headroom or a second unit, battery expandability. Designing exactly to today's audit with no margin is designing for a household that does not change, which is to say a fictional one — and this case is fictional enough already.

> **Misconception:** System sizing starts with the roof or the budget — "how many panels fit" or "what does R$20,000 buy". Sizing starts with the load: daily energy, night fraction, peak power, and which loads must never drop. Panels and budgets are then fitted to a requirement; reversed, the result is a system that is exactly the wrong size with great precision.

## Worked examples

**Example 1 — Audit cross-check.** The audit totals 10.0 kWh/day, predicting about 300 kWh/month. If the household's bills average 420 kWh/month, the audit misses 4 kWh/day — an unlisted load (a second refrigerator, a freezer, long shower use) must be found before sizing. Sizing to the audit anyway would underbuild by 29 percent.

**Example 2 — Peak demand and diversity.** Sum of all load powers excluding shower: 0.125 + 0.12 + 0.20 + 0.15 + 0.50 + 0.80 + 0.80 + 0.05 ≈ 2.75 kW nameplate. Coincident peak estimated at 2.55 kW implies a diversity factor near 0.93 — high, because these are few, large loads. With the shower the nameplate sum is 6.75 kW; excluding it from backup is the single largest sizing decision in the project.

**Example 3 — Night fraction.** Night load 4.0 kWh of 10.0 total is 40 percent. Even with a perfect array, at most 60 percent of daily energy can be solar-direct; the rest needs storage or grid. This bounds self-consumption ambitions before any component is chosen: without storage, self-consumption of a 12 kWh/day generation would be capped near 6/12 = 50 percent, and in practice lower from midday mismatch.

## Exercises

1. A variant household audits to 14.0 kWh/day with 6.0 kWh at night. Monthly bills average 390 kWh. Check the audit against the bill and state the discrepancy in kWh/day and percent. Which figure should sizing trust, and what do you do about the gap?
2. Recompute the case audit if the shower runs 0.75 h/day instead of 0.5 h, and fans run 10 h instead of 8 h. New daily total and new night energy, assuming the extra fan hours are at night and shower timing is unchanged in split (half the shower energy at night)?
3. Estimate coincident peak for the case if the pump (0.80 kW) and washer (0.50 kW) are interlocked so they never run together, other coincident loads as in the text (2.55 kW including both). What inverter size does this suggest?
4. A household wants the shower on backup as well. Using the case numbers, estimate the new coincident peak and state two consequences for inverter and battery sizing.
5. Daytime load is 6.0 kWh, generation will be about 12.4 kWh/day average (Topic 3). Without storage, what is the maximum possible self-consumption fraction, and why is the achieved fraction lower? Name two load-shifting measures and estimate their effect if they move 1.5 kWh/day into solar hours.
6. Load grows 3 percent per year. What is daily energy after 5 and 10 years from the 10.0 kWh base? If the array is fixed, what happens to the fraction of consumption it covers?

## Solutions

1. Audit predicts 14 × 30 = 420 kWh/month; bills say 390, i.e. 13.0 kWh/day. Discrepancy 1.0 kWh/day, about 7 percent of the audit. Trust the bill for total energy — it is metered — and reconcile the audit downward (duty cycles are the usual suspects) before sizing; sizing to 14 would overbuild by about 8 percent.
2. Shower: 4.0 × 0.75 = 3.0 kWh (+1.0). Fans: 0.20 × 10 = 2.0 kWh (+0.4). New total 11.4 kWh/day. Night: base 4.0 + extra fan 0.4 + extra shower night half 0.5 = 4.9 kWh.
3. Removing the smaller of pump/washer from coincidence: 2.55 − 0.50 = 2.05 kW. A 2.5 kW inverter would cover peak with modest margin, though motor starting surge and growth may still argue for 3 kW — state the trade-off rather than hiding it.
4. Peak rises to about 2.55 + 4.0 = 6.55 kW. Inverter must roughly double (6–7 kW class) and battery discharge power likewise; battery energy for a 0.5 h shower is 2.0 kWh delivered, a large fraction of usable storage. Cost rises sharply for one load — the case for exclusion, priced explicitly.
5. Maximum self-consumption without storage is bounded by daytime load: 6.0/12.4 ≈ 48 percent. Achieved is lower because generation peaks at midday while daytime load is spread; surplus exports while morning/evening load imports. Shifting washer and pump (1.3 kWh combined) plus pre-cooling into solar hours, moving 1.5 kWh/day, raises the bound to 7.5/12.4 ≈ 60 percent and achieved self-consumption substantially, at timer cost.
6. After 5 years: 10 × 1.03⁵ ≈ 11.6 kWh/day. After 10 years: 10 × 1.03¹⁰ ≈ 13.4 kWh/day. Fixed generation covers a falling share: from roughly 124 percent of consumption (12.4/10) to about 92 percent at year 10 — the system drifts from exporter to balanced, which economics should model rather than assume static.

## Essay prompts

1. The brief is where capstone designs succeed or fail. Write the brief for the stated case as you would present it to the owners for signature: requirements, exclusions, assumptions, and the decisions reserved to them. Defend each exclusion.
2. Load audits are estimates wearing the costume of data. Discuss duty cycles, seasonal variation, bill cross-checks, and growth, and state how much sizing margin each uncertainty justifies — and where margin becomes waste.
