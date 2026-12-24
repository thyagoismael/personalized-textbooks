# Topic 7 — Economics: Cost, Payback, and Sensitivity

The design so far: 3.3 kWp array (six 550 Wp modules), 3 kW hybrid inverter, 7.68 kWh LFP battery, essential-load backup panel, generating about 4517 kWh in year one against consumption of 3650 kWh. This topic prices it. All costs are generic teaching values in Brazilian reais, order-of-magnitude, not quotations; the method — itemised capital cost, valued energy flows, degradation, replacement provision, discounting, and sensitivity analysis — is the deliverable, and it transfers to any real quotation by replacing the inputs.

## Capital cost, itemised

| Item | Assumed cost |
|---|---|
| 6 × 550 Wp modules at R$700 | R$4200 |
| Hybrid inverter 3 kW | R$4500 |
| Battery 7.68 kWh LFP | R$8000 |
| Mounting structure, cables, protection, panels | R$3000 |
| Labour, design, commissioning, paperwork | R$3000 |
| **Total installed** | **R$22,700** |

Itemisation matters because alternatives differ item by item: removing the battery saves R$8000 and the backup service; a grid-tie inverter saves part of the inverter line and strands storage. Cost per watt-peak installed is 22700/3300 ≈ R$6.88/Wp with storage, or 14700/3300 ≈ R$4.45/Wp without the battery — the storage premium stated plainly. Generic market prices move; the dossier dates its assumptions and the sensitivity analysis covers the movement.

## Valuing the energy flows

Generation 4517 kWh/year splits into self-consumed and exported. With storage and load-shifting, the design assumes 70 percent self-consumption: 3162 kWh displacing imports at R$0.90 = R$2846/year, and 1355 kWh exported at R$0.55 = R$745/year. Total first-year energy value ≈ R$3591/year. Simple payback = 22700/3591 ≈ 6.3 years. Without the battery, capital falls to R$14,700, self-consumption falls to an assumed 55 percent, value becomes 4517 × (0.55 × 0.90 + 0.45 × 0.55) ≈ R$3354/year, and simple payback shortens to about 4.4 years. The battery therefore costs about two years of payback; what it buys is backup autonomy and higher self-consumption. That sentence, with numbers, is the honest core of the economics — owners who value backup buy it knowingly, owners who do not should not be sold it as an investment.

Simple payback ignores degradation (0.5 percent/year), maintenance (assume R$300/year average for cleaning, inspection, minor repairs), battery replacement or augmentation around year 10 (assume R$6000 in future money), tariff escalation, and the time value of money. Net present value over 15 years at 8 percent discount rate, with energy value degrading 0.5 percent/year, R$300/year maintenance, and R$6000 battery cost in year 10, gives NPV ≈ +R$1850 for the with-battery design. Positive but not lavish: the project clears an 8 percent hurdle on energy value alone, with backup service as unpriced additional return. Levelised cost of energy on the same assumptions — discounted costs over discounted generation — is about R$0.75/kWh, below the R$0.90 import price and above the R$0.55 export credit, which is exactly the structure that makes self-consumption fraction decisive.

## Sensitivity: what the answer depends on

A single NPV is a claim; a sensitivity table is an argument. Vary one input at a time from the base case (simple payback 6.3 years, NPV +R$1850):

- **Tariff and export credit −20 percent:** energy value falls to about R$2873/year, simple payback stretches to about 7.9 years, NPV turns negative (roughly −R$3000). The design is tariff-exposed.
- **Yield −10 percent** (PR or resource disappointment): value about R$3232/year, payback about 7.0 years.
- **Self-consumption 55 instead of 70 percent** (storage underused, loads unshifted): value = 4517 × 0.7425 ≈ R$3354/year, payback about 6.8 years — behaviour matters as much as hardware.
- **Battery replacement avoided** (battery lasts 15 years): NPV rises by the discounted R$6000, about R$2780, to roughly +R$4600.
- **Load growth 3 percent/year** absorbs exports into self-consumption at the higher value, improving returns year by year; by year 7 consumption reaches generation and nearly all energy is self-consumed or stored.

The pattern is the lesson: returns are most sensitive to tariff/export rules and self-consumption behaviour, less to module price. A design review that negotiates R$200 off modules while assuming export credit forever has optimised the wrong variable.

## Financing and the cost of waiting

If the system is financed, interest is a real cost line: borrowing R$22,700 over 5 years at, say, 1.2 percent per month adds roughly R$8500 of interest, extending effective payback beyond 8 years unless tariffs escalate. Conversely, waiting has a cost too: each year of delay forgoes about R$3591 of energy value while equipment prices may fall. The comparison is between known forgone savings and speculative price declines, and the dossier should show both rather than asserting urgency or patience. Incentives, tax treatment, and distributor compensation rules change over time and by jurisdiction; a real project verifies current rules at contract date and records them, because the economics inherit whatever regime actually applies.

## What economics cannot decide

Backup value, independence from outages, and environmental preference are real returns that resist pricing. The correct treatment is to price what can be priced, state the residual explicitly — "the battery costs about two years of payback and buys roughly 19 hours of essential-load autonomy" — and let the owners assign the residual value. Economics that smuggles unpriced benefits into a payback figure, or omits them to kill a project the owners value, has stopped being analysis.

> **Misconception:** Payback period is the economics. Simple payback ignores degradation, maintenance, replacement, discounting, tariff risk, and everything after the payback date — a system paying back in 6 years and lasting 25 is a different asset from one paying back in 6 and dying in 8. NPV with sensitivity analysis, plus explicitly unpriced benefits, is the minimum honest presentation.

## Worked examples

**Example 1 — Value split.** Generation 4517 kWh, 70 percent self-consumed at R$0.90, 30 percent exported at R$0.55: value = 4517 × (0.63 + 0.165) = 4517 × 0.795 ≈ R$3591/year. Average value per generated kilowatt-hour is R$0.795 — between export credit and import price, weighted by behaviour.

**Example 2 — No-battery comparison.** Capital R$14,700, self-consumption 55 percent: value ≈ R$3354/year, payback 4.4 years. The battery's incremental economics: extra capital R$8000, extra energy value R$3591 − R$3354 = R$237/year, incremental simple payback on energy alone about 34 years. Conclusion stated plainly: the battery is bought for backup, not energy profit, at case prices.

**Example 3 — LCOE check.** Discounted costs over 15 years at 8 percent: capital 22700 + maintenance present value about 2570 + battery replacement present value about 2780 ≈ R$28,050. Discounted generation with degradation ≈ 37,600 kWh. LCOE ≈ 28050/37600 ≈ R$0.75/kWh. Compare with import price R$0.90: generating for self-consumption beats buying; generating for export at R$0.55 does not cover LCOE — again, self-consumption is decisive.

## Exercises

1. Recompute first-year energy value and simple payback if self-consumption is 80 percent (excellent load shifting) and if it is 50 percent, other case figures unchanged.
2. Capital cost rises 15 percent (equipment prices). Find new total, simple payback at base energy value, and cost per Wp with storage.
3. Tariffs escalate 5 percent per year while generation degrades 0.5 percent per year. Estimate energy value in year 10 (base R$3591) and comment on the effect on NPV direction.
4. A loan finances the full R$22,700 over 60 months at 1.0 percent per month. Using the annuity formula, find monthly payment and total interest. Compare monthly payment with average monthly energy value.
5. Export credit falls to R$0.25/kWh while import price stays R$0.90. Recompute energy value at 70 percent self-consumption and simple payback. What self-consumption fraction would restore the original R$3591 value?
6. The no-battery design (R$14,700, value R$3354/year) is compared over 15 years with the battery design, ignoring discounting, degradation, and maintenance, but including R$6000 battery replacement at year 10. Compute 15-year net position of each and state what the difference buys.

## Solutions

1. At 80 percent: value = 4517 × (0.72 + 0.11) = 4517 × 0.83 ≈ R$3749/year; payback = 22700/3749 ≈ 6.1 years. At 50 percent: value = 4517 × (0.45 + 0.275) = 4517 × 0.725 ≈ R$3275/year; payback ≈ 6.9 years. Behaviour swings payback by about 0.8 year.
2. New total = 22700 × 1.15 ≈ R$26,105. Payback = 26105/3591 ≈ 7.3 years. Cost per Wp = 26105/3300 ≈ R$7.91/Wp.
3. Year-10 value = 3591 × 1.05⁹ × 0.995⁹ ≈ 3591 × 1.551 × 0.956 ≈ R$5324. Tariff escalation outruns degradation easily; NPV computed with flat tariffs is conservative if escalation is real, which is why the assumption must be stated and sensitised, not hidden.
4. Payment = P·r/(1 − (1+r)^(−n)) = 22700 × 0.01/(1 − 1.01^(−60)) ≈ 227/(1 − 0.550) ≈ R$504/month. Total paid ≈ R$30,270; interest ≈ R$7570. Average monthly energy value = 3591/12 ≈ R$299 — the loan payment exceeds energy savings by about R$205/month during the loan term; cash-flow-negative financing must be presented as such.
5. Value = 4517 × (0.70 × 0.90 + 0.30 × 0.25) = 4517 × 0.705 ≈ R$3184/year; payback ≈ 7.1 years. Restoring R$3591 needs average value R$0.795/kWh: solve 0.90s + 0.25(1 − s) = 0.795, giving s ≈ 0.838 — 84 percent self-consumption, achievable only with aggressive shifting and storage use.
6. No battery: 15 × 3354 − 14700 = 50310 − 14700 = R$35,610 net. With battery: 15 × 3591 − 22700 − 6000 = 53865 − 28700 = R$25,165 net. Difference about R$10,445 over 15 years buys backup autonomy and higher self-consumption. (Undiscounted, no degradation — a screening comparison, labelled as such.)

## Essay prompts

1. Present the economics of the stated design to the owners in one page of prose: capital, value split, payback, NPV, sensitivity, and the battery decision priced honestly. Include what you refuse to claim.
2. Sensitivity analysis shows tariff and behaviour dominate module price. Discuss where design effort and negotiation effort should therefore go, and how the design can be made robust to export-credit reduction.
