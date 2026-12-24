# Topic 5 — Storage Sizing and Autonomy

Night load is 4.0 kWh; the brief wants essential loads to ride through outages of several hours; midday generation exceeds load by enough to charge a battery most days. Storage sizing converts those sentences into kilowatt-hours of capacity, kilowatts of charge and discharge power, and an honest autonomy statement with weather and state-of-charge assumptions attached. The battery is also the most expensive component per unit of service in this design, so its sizing argument must be the most explicit — including the option of no battery at all, priced in Topic 7.

## Energy capacity: usable versus nominal

Battery capacity is quoted nominally; usable energy is nominal times allowed depth of discharge, times discharge efficiency to the load. The design selects lithium iron phosphate (LFP) for cycle life, safety characteristics, and tolerance of partial state of charge, in a generic 51.2 V, 150 Ah unit: nominal energy 51.2 × 150/1000 = 7.68 kWh. At 90 percent usable depth of discharge, stored usable energy is about 6.9 kWh; delivered through the inverter at 95 percent efficiency, about 6.6 kWh reaches loads. Against night load of 4.0 kWh, that is 1.65 nights of full night load, or — the more relevant backup figure — essential-load autonomy: essential loads average perhaps 0.35 kW overnight (refrigerator cycling, lights, fans, router), so 6.6 kWh delivered is roughly 19 hours of essential service from a full battery, less whatever state of charge the outage finds. Autonomy claims must state starting state of charge; an outage at 18:00 after a cloudy day finds a different battery than one at 10:00 after a sunny morning.

Why not smaller? A 5.12 kWh unit (51.2 V, 100 Ah) delivers about 4.4 kWh usable-to-load: one night, thin margin, deeper cycling. Why not larger? A 10 kWh unit adds cost for autonomy against multi-day cloudy sequences that the grid already covers in this grid-connected design; its marginal kilowatt-hours cycle rarely. The 7.68 kWh choice balances one full night plus reserve, daily cycling depth near 55–65 percent (gentle for LFP cycle life), and expansion by paralleling a second unit later. Each alternative is priced in Topic 7; sizing here is about service, economics there about value.

## Power: charge and discharge rates

Energy capacity without power capability is a reservoir behind a straw. Discharge must cover backup peak 2.55 kW: at 51.2 V and 95 percent efficiency, about 52 A, a C-rate of 52/150 ≈ 0.35C — comfortable for LFP. Charge power should absorb midday surplus up to about 2 kW: about 41 A, 0.27C. Both are modest; the binding constraints are inverter battery-port limits and BMS continuous ratings, specified at 100 A class in Topic 4 for margin and surge. Cycle life at these rates and depths is typically several thousand cycles to 80 percent capacity for quality LFP — at one partial cycle per day, calendar ageing may dominate, and the economics assume battery replacement or augmentation around year 10 as a conservative provision, tested in sensitivity analysis.

Round-trip efficiency — AC energy out divided by AC energy in, through inverter and battery — is about 85–90 percent for this class of system. Storing a surplus kilowatt-hour that would have exported at R$0.55 and later displacing an import at R$0.90 returns 0.88 × 0.90 ≈ R$0.79 of value against R$0.55 forgone: storage arbitrage earns about R$0.24 per kilowatt-hour cycled at case prices, before battery wear. If wear is priced at, say, R$0.30–0.50 per kilowatt-hour of throughput over life, pure price arbitrage may not pay; the battery's justification in this design is backup service plus self-consumption, stated plainly rather than dressed as profit.

## Operating strategy and reserve policy

The energy-management settings are part of the design: charge from solar surplus first; discharge to cover evening load; hold a reserve floor — for example 30 percent state of charge — that normal cycling does not cross, preserving about 2 kWh for outages; recharge from grid only if state of charge falls below a lower threshold ahead of forecast bad weather, since grid-charging at R$0.90 to displace R$0.90 later through 88 percent efficiency loses money by construction. Reserve floor is a values dial: higher floor, more backup security, less daily self-consumption. The dossier records the chosen settings and the reasoning, because the owners will live with the consequences and may legitimately choose differently once they see the trade-off quantified: each 10 percent of reserve floor is about 0.66 kWh delivered, roughly two hours of essential load, withheld from daily cycling.

Degradation and temperature complete the picture. Capacity fades with cycles and calendar; the year-10 battery may hold 80–85 percent of initial capacity, and autonomy statements should be made at end-of-life capacity, not day-one. LFP charging below freezing is restricted — rarely binding in most of Brazil, but the BMS limits exist and the design notes them. Siting follows manufacturer clearances, ventilation, and protection from flooding and direct sun; battery location is a safety decision recorded on the layout in Topic 6, installed by qualified professionals under applicable rules.

> **Misconception:** Battery size is chosen by matching array size — "3.3 kWp needs about 7 kWh" as a rule of thumb. Storage is sized from night load, essential-load autonomy, reserve policy, and cycling depth, then checked against charge power from surplus. Rules of thumb that skip the load profile produce batteries that are simultaneously expensive and disappointing.

## Worked examples

**Example 1 — Autonomy.** Usable delivered energy about 6.6 kWh. Essential overnight load: refrigerator 0.125 + lights 0.06 (partial) + fans 0.10 + router 0.02 ≈ 0.31 kW average. Autonomy from full ≈ 6.6/0.31 ≈ 21 hours. From the 30 percent reserve floor alone (about 2.0 kWh delivered): roughly 6.5 hours. Both numbers, with starting conditions, go in the dossier.

**Example 2 — Daily cycling depth.** Night discharge serving 4.0 kWh of load draws about 4.0/0.95 ≈ 4.2 kWh from the battery, which is 4.2/7.68 ≈ 55 percent of nominal capacity. If daytime surplus also cycles 1 kWh through storage for evening peaks, total throughput about 5.2 kWh/day, roughly 1900 kWh/year, or about 250 equivalent full cycles per year — consistent with a 10-plus-year service expectation for LFP at moderate depth.

**Example 3 — Storage value per cycle.** One kilowatt-hour of surplus stored and later used: value 0.88 × R$0.90 ≈ R$0.79, forgone export R$0.55, gross gain R$0.24. Cycling 4 kWh/day gains about R$0.96/day, roughly R$350/year gross — against battery capital near R$8000 in this design. The battery is bought for backup and independence, not for arbitrage profit, and the design says so.

## Exercises

1. A variant household has night load 6.5 kWh and wants one full night from storage with 20 percent reserve remaining. Size nominal LFP capacity at 90 percent usable depth and 95 percent inverter efficiency. Round to a plausible product size.
2. Essential load averages 0.45 kW. Battery usable delivered energy is 6.6 kWh. Find autonomy from full and from 40 percent state of charge. What reserve floor guarantees 8 hours of essential load?
3. Discharge peak is 3.2 kW AC from a 51.2 V battery through a 94 percent efficient inverter. Find battery current at nominal voltage and at 47 V. What BMS continuous rating gives 25 percent margin on the worse figure?
4. Round-trip efficiency is 86 percent. Export credit is R$0.40/kWh, import price R$1.05/kWh. Find gross gain per kilowatt-hour cycled from surplus, and annual gain at 5 kWh/day cycling. Compare with wear at R$0.35/kWh throughput.
5. A smaller 5.12 kWh battery costs R$5500; the 7.68 kWh unit costs R$8000. Night load is 4.0 kWh. Compare usable delivered energy, cycling depth for night service, and marginal cost per usable kilowatt-hour of the larger unit.
6. Battery capacity fades to 82 percent by year 10. Recompute essential-load autonomy (0.31 kW average) from full at year 10, and the reserve floor (percent of faded capacity) needed to preserve 6 hours of essential load.

## Solutions

1. Delivered energy needed with reserve: the night draws 6.5 kWh and that should be 80 percent of usable delivered, so usable delivered = 6.5/0.8 ≈ 8.13 kWh. Nominal = 8.13/(0.90 × 0.95) ≈ 9.5 kWh. A 10 kWh-class unit (for example 51.2 V, 200 Ah = 10.24 kWh) fits.
2. From full: 6.6/0.45 ≈ 14.7 hours. From 40 percent: 0.4 × 6.6/0.45 ≈ 5.9 hours (approximately, treating delivered energy as proportional to state of charge). Eight hours needs 3.6 kWh delivered, a reserve floor of 3.6/6.6 ≈ 55 percent — high; the owners must choose between daily cycling and guaranteed autonomy.
3. At 51.2 V: 3200/(0.94 × 51.2) ≈ 66.5 A. At 47 V: 3200/(0.94 × 47) ≈ 72.4 A. With 25 percent margin: about 91 A, so a 100 A-class BMS.
4. Stored kilowatt-hour returns 0.86 × 1.05 ≈ R$0.90; forgone export R$0.40; gross gain ≈ R$0.50/kWh. At 5 kWh/day: about R$913/year gross. Wear at R$0.35/kWh throughput costs 5 × 365 × 0.35 ≈ R$639/year, leaving about R$274/year net before capital recovery — arbitrage alone still does not buy the battery.
5. Usable delivered: 5.12 × 0.90 × 0.95 ≈ 4.38 kWh; 7.68 × 0.90 × 0.95 ≈ 6.57 kWh. Night service draws 4.0/0.95 ≈ 4.21 kWh from storage: depth 82 percent of nominal for the small unit (deep daily cycling), 55 percent for the larger. Marginal cost: (8000 − 5500)/(6.57 − 4.38) ≈ R$1140 per additional usable kilowatt-hour.
6. Faded usable delivered ≈ 6.6 × 0.82 ≈ 5.4 kWh. Autonomy from full ≈ 5.4/0.31 ≈ 17.4 hours. Six hours needs 1.86 kWh, which is 1.86/5.4 ≈ 34 percent of faded capacity — reserve floor must rise from 30 to about 34 percent to hold the same service, a settings change the dossier should anticipate.

## Essay prompts

1. Size the battery three ways — night-load shifting, essential-load autonomy, and price arbitrage — and show why they give different answers. Which criterion governs this design, and what would change the governing criterion?
2. Reserve floor is a values dial disguised as a setting. Quantify the trade-off for the stated case and write the paragraph you would give the owners so they can choose the setting themselves.
