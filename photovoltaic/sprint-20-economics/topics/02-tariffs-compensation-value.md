# Topic 2 — Tariffs, Compensation Value, and Revenue

Revenue from a grid-connected system is avoided cost plus credit value, computed kilowatt-hour by kilowatt-hour according to timing. The tariff is not one number: it bundles energy, network charges, and taxes, may vary by time of day and consumption band, and sits alongside fixed charges that generation cannot remove. Compensation values exported energy at some fraction of tariff under rules that change. This topic builds revenue honestly from yield, self-consumption, tariff, and credit fraction, with sensitivity stated — the revenue counterpart of Topic 1's cost anatomy.

## Yield first, then value

Annual energy is capacity times specific yield: a 5 kWp system at 1,450 kWh/kWp yields 7,250 kWh in year one, before degradation. Specific yield depends on irradiation, orientation, shading, temperature, and losses (PV-001, PV-015); use a stated value with uncertainty, not a salesman's best month annualised. Value then splits by timing: self-consumed energy at full avoided tariff, exported energy at credit value. With tariff R$ 0.90/kWh, credit fraction 0.65, and self-consumption 45%, effective value is 0.90 × [0.45 + 0.55 × 0.65] ≈ R$ 0.73/kWh, and first-year value about R$ 5,290 — materially less than 7,250 × 0.90 = R$ 6,525, the figure obtained by valuing every kilowatt-hour at full tariff. That gap is the most common exaggeration in solar marketing.

## Tariff structure

Generic tariff components matter because compensation may offset some and not others. Energy charges, network-use charges, taxes, and fixed availability charges behave differently under credit rules, and time-of-use tariffs price noon and evening energy differently — potentially inverting naive assumptions if evening energy is dear and noon export cheap. The designer's revenue model therefore names: tariff value assumed, which components credits offset, fixed charges excluded from savings, and escalation assumed for future years. Each is an assumption with a sensitivity. A revenue figure without its tariff decomposition cannot be audited and should not be believed, including when it appears in this textbook as a teaching example.

## Escalation and uncertainty

Tariffs escalate with inflation, energy costs, and policy; assuming a constant tariff for 25 years understates revenue if escalation is real, while assuming aggressive escalation manufactures payback. The honest treatment is scenarios: low, central, high escalation, each discounted consistently (nominal cash flows at nominal discount rate, or real at real — Topic 7). Yield uncertainty (weather years vary a few percent, soiling and shading estimates vary more) and compensation-rule uncertainty complete the revenue risk picture. Revenue is a distribution, not a point; economics that only work at the optimistic corner of that distribution are speculation, and should be labelled as such to the owner.

## Quantitative toolkit

- Year-one energy = kWp × specific yield (kWh/kWp); state yield and its source.
- Effective value/kWh = tariff × [s + (1−s)·f], s self-consumption, f credit fraction.
- First-year value = energy × effective value; compare with the full-tariff upper bound to expose exaggeration.
- Fixed charges are not saved; exclude them from revenue.
- Escalation scenarios: value in year n = year-one value × (1+g)^(n−1), before degradation.

## Judgement, limits, and trade-offs

Revenue modelling trades precision against honesty. Interval simulation with hourly load and generation profiles is more precise and demands data most houses lack; annual models with stated s and f are transparent and sensitisable. The right level is the one whose uncertainty is dominated by genuine unknowns (future tariffs, rules) rather than modelling theatre. What is never acceptable is asymmetric precision: exact capex, hand-waved revenue. Both sides of the ledger deserve the same rigour, and the sensitivity table is where rigour becomes visible to a non-specialist owner.

> **Misconception:** Annual saving equals annual generation times the tariff. That holds only if every kilowatt-hour is self-consumed or credited at full tariff, fixed charges are ignored, and yield is exact. In general it overstates saving by the export-value gap, which Topic 3 shows can move payback by years.

## Checks before you trust a number

- What specific yield is assumed, from what source, with what uncertainty?
- What self-consumption fraction and credit fraction are assumed?
- Which tariff components do credits offset in the assumed scheme?
- Are fixed charges excluded from claimed savings?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how tariffs, compensation value, and revenue interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A 7 kWp system yields 1,300 kWh/kWp in its first year. Generic tariff R$ 1/kWh; 55% self-consumed at full tariff value, exported remainder credited at 80% of tariff. Find first-year energy and value.

Energy = 7 × 1,300 = 9,100 kWh. Effective value per kWh = 1 × [0.55 + 0.45 × 0.8] ≈ R$ 0.91/kWh. First-year value ≈ 9,100 × that ≈ R$ 8,281. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.

**Example 2.** First-year saving is R$ 7,500 and tariffs escalate at 2%/year while output is held level for this exercise. Find saving in year 10 and cumulative saving over 10 years.

Year 10 saving = 7,500 × (1+0.02)^(9) ≈ R$ 8,963. Cumulative = 7,500 × [(1+0.02)^(10) − 1]/0.02 ≈ R$ 82,123, versus 75,000 with no escalation. Escalation assumptions are powerful and uncertain; they must be stated and sensitised, never buried.

**Example 3.** Capex R$ 38,000, net saving R$ 4,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.

Base payback = 38,000/4,000 = 9.5 years. Saving +20%: 7.9 years. Saving −20%: 11.9 years. The downside stretches payback by 2.4 years while the upside shortens it by only 1.6 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.

## Exercises

1. A generic teaching quotation for a 8 kWp system breaks down as modules R$ 1,900/kWp, inverter R$ 1,400/kWp, and structure, wiring, labour, and paperwork R$ 2,200/kWp. Find cost per kWp, total capex, and each component's share.
2. Capex is R$ 24,000, first-year gross saving R$ 4,400, and annual operating cost R$ 400. Find simple payback, and state two things simple payback ignores.
3. First-year output is 8,500 kWh and degradation is 0.4%/year. Find output in year 25 and total 25-year output, comparing with 25 × first-year output.
4. A system costs R$ 18,000 and returns a level net R$ 5,500 per year for 15 years. At discount rate 5%/year, find present value of returns and NPV.
5. Capex R$ 26,000, operating cost R$ 250/year, level output 11,000 kWh/year for 25 years, discount rate 6%. Estimate levelised cost of energy, ignoring degradation.
6. Nominal discount rate is 11%/year and inflation 7%/year. Find the exact real rate and the common approximation, and state when each cash-flow convention must be used.

## Solutions

1. Cost per kWp = 1,900 + 1,400 + 2,200 = R$ 5,500/kWp. Total = 8 × 5,500 = R$ 44,000. Shares: modules 35%, inverter 25%, remainder 40%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.
2. Net annual saving = 4,400 − 400 = R$ 4,000. Simple payback = 24,000/4,000 ≈ 6 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.
3. Year 25 output = 8,500 × (1 − 0.004)^(24) ≈ 7,720 kWh. Twenty-five-year total = 8,500 × [1 − (1−0.004)^(25)]/0.004 ≈ 202,606 kWh, versus 212,500 kWh with no degradation — about 4.7% less. Small annual percentages compound into material lifetime energy differences.
4. Annuity factor = [1 − (1+0.05)^(-15)]/0.05 ≈ 10.38. PV = 5,500 × 10.38 ≈ R$ 57,088. NPV = 57,088 − 18,000 ≈ R$ 39,088. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.
5. Annuity factor ≈ 12.78. Discounted cost = 26,000 + 250 × 12.78 ≈ R$ 29,196. Discounted energy = 11,000 × 12.78 ≈ 140,617 kWh. LCOE ≈ R$ 0.208/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.
6. Real rate = (1+0.11)/(1+0.07) − 1 ≈ 3.74%/year. Approximation 11 − 7 = 4%/year is close but not exact. Discount nominal cash flows (with tariff escalation) at the nominal rate, or constant-price cash flows at the real rate; mixing conventions double-counts or omits inflation.

## Essay prompts

1. Build first-year revenue for a stated house three ways — full-tariff, split self/export, and time-of-use — and explain the differences to a non-specialist owner.
2. Which revenue assumption deserves the widest sensitivity range: yield, self-consumption, credit fraction, or tariff escalation? Justify with numbers.
