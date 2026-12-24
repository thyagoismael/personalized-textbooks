# Topic 1 — System Cost Breakdown: Where the Money Goes

A photovoltaic system's price is not a price for panels. Modules are one component among inverter, structure, wiring, protection, labour, design, paperwork, and margin, and the shares determine what future price falls can and cannot do, what can be negotiated, and what must never be cut. This topic builds a cost breakdown in generic reais per kilowatt-peak, states sensitivity to each component, and establishes the habit that governs the sprint: every economic figure carries its assumptions, in writing, next to the number. Teaching values here are order-of-magnitude and generic, not quotations.

## Capex anatomy

Write capex as a sum: modules, inverter, mounting structure, DC and AC wiring with protection, installation labour, design and connection paperwork, and installer margin and warranty provision. A generic teaching split for a small rooftop system might put modules near 35–45% of capex, inverter 12–20%, structure and electrical balance-of-system 15–25%, and labour, design, paperwork, and margin the remainder — shares to be replaced by any real quotation's itemisation. Cost per kWp falls with system size because fixed costs (design, paperwork, mobilisation, inverter step sizes) spread over more capacity; comparing R$/kWp between a 3 kWp and a 10 kWp quote without noting size is a category error. Itemised quotes are comparable; lump sums are not.

## What price falls do

If modules halve in price and modules are 40% of capex, system price falls 20%, not 50%. Balance-of-system and labour — local, regulated, safety-bearing — set a floor under installed cost that global module prices cannot breach. This is why installed prices differ between countries with identical modules, and why cutting labour, protection, or structure quality to chase a headline R$/kWp is false economy: those components carry the safety and durability of the asset. The negotiable margins are usually scope clarity, equipment tier, and installer efficiency, not the existence of protection devices. A quote far below peers is a question, not a bargain: which component is missing?

## Costs beyond capex

Lifetime cost adds operating expenditure: cleaning where soiling warrants it, inspection, monitoring, insurance where applicable, inverter replacement typically once in a 25-year life, and eventual decommissioning. It also includes opportunity cost — capital committed here cannot earn elsewhere — which discounting formalises in Topic 4. Financing converts capex into interest-bearing payments (Topic 7). A complete economic statement therefore has four lines before any revenue: capex itemised, annual opex, scheduled replacements, and financing terms if any. Revenue lines follow in Topic 2. Any payback claim missing one of the four cost lines is incomplete in a direction that flatters the seller.

## Quantitative toolkit

- Capex = modules + inverter + structure + wiring/protection + labour + design/paperwork + margin.
- Cost per kWp = capex ÷ DC nameplate kWp; state system size whenever quoting it.
- Component share = component ÷ capex; module price change × module share = system price change.
- Fixed costs spread: R$/kWp normally falls as kWp rises, all else equal.
- Lifetime cost = capex + discounted opex + discounted replacements; capex alone understates it.

## Judgement, limits, and trade-offs

The cheapest system and the best-value system differ. Premium modules buy yield per area and warranty strength; premium inverters buy efficiency, monitoring, and service network; competent labour buys twenty-five years of not leaking, not corroding, and not tripping. Each premium must justify itself in discounted energy or avoided cost, not brand comfort. Conversely, gold-plating — oversized structure, unnecessary storage, monitoring nobody reads — destroys return as surely as corner-cutting destroys reliability. Itemisation is what makes this judgement possible: without shares, neither premium nor saving can be evaluated.

> **Misconception:** System price tracks module price, so waiting for cheaper panels proportionally cheapens installations. Modules are a minority share of installed cost in small systems; labour, structure, electrical work, and paperwork dominate the remainder and follow local costs. Waiting also forfeits years of generation value, which Topic 3 prices.

## Checks before you trust a number

- Is the quote itemised, with shares that sum to the total?
- What system size does the R$/kWp refer to?
- Which lifetime costs — opex, inverter replacement, financing — are included or excluded?
- Which component explains any large difference from competing quotes?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A generic teaching quotation for a 3 kWp system breaks down as modules R$ 2,600/kWp, inverter R$ 1,600/kWp, and structure, wiring, labour, and paperwork R$ 1,400/kWp. Find cost per kWp, total capex, and each component's share.

Cost per kWp = 2,600 + 1,600 + 1,400 = R$ 5,600/kWp. Total = 3 × 5,600 = R$ 16,800. Shares: modules 46%, inverter 29%, remainder 25%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.

**Example 2.** Capex R$ 20,000, net saving R$ 5,500/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.

Base payback = 20,000/5,500 = 3.6 years. Saving +20%: 3 years. Saving −20%: 4.5 years. The downside stretches payback by 0.9 years while the upside shortens it by only 0.6 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.

**Example 3.** Capex is R$ 38,000, first-year gross saving R$ 4,400, and annual operating cost R$ 400. Find simple payback, and state two things simple payback ignores.

Net annual saving = 4,400 − 400 = R$ 4,000. Simple payback = 38,000/4,000 ≈ 9.5 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.

## Exercises

1. A 8 kWp system yields 1,700 kWh/kWp in its first year. Generic tariff R$ 0.85/kWh; 35% self-consumed at full tariff value, exported remainder credited at 90% of tariff. Find first-year energy and value.
2. An inverter replacement costing R$ 7,500 is expected in 14 years. Money set aside earns 4%/year. Find the level annual reserve that accumulates to the replacement cost.
3. A loan of R$ 40,000 is repaid in 48 monthly payments at nominal 18%/year compounded monthly. Find the monthly payment and total repaid.
4. Capex R$ 40,000, operating cost R$ 450/year, level output 6,500 kWh/year for 25 years, discount rate 10%. Estimate levelised cost of energy, ignoring degradation.
5. A system costs R$ 16,000 and returns a level net R$ 6,500 per year for 15 years. At discount rate 9%/year, find present value of returns and NPV.
6. First-year output is 6,500 kWh and degradation is 0.6%/year. Find output in year 25 and total 25-year output, comparing with 25 × first-year output.

## Solutions

1. Energy = 8 × 1,700 = 13,600 kWh. Effective value per kWh = 0.85 × [0.35 + 0.65 × 0.9] ≈ R$ 0.795/kWh. First-year value ≈ 13,600 × that ≈ R$ 10,809. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.
2. Sinking-fund payment = C r/[(1+r)^(n) − 1] = 7,500 × 0.04/[(1+0.04)^(14) − 1] ≈ R$ 410/year. Ignoring replacements flatters payback; including a reserve converts a future lump into an honest annual cost. If the reserve earns nothing, the payment is simply 7,500/14 = R$ 535.7/year.
3. Monthly rate = 1.5%. Payment = P i/[1 − (1+i)^(−n)] = 40,000 × 0.015/[1 − (1+0.015)^(-48)] ≈ R$ 1,175/month. Total repaid ≈ 48 × 1,175 = R$ 56,400, of which about R$ 16,400 is interest. Financing does not change the project's energy; it changes who bears risk and how much of the saving is consumed by interest.
4. Annuity factor ≈ 9.08. Discounted cost = 40,000 + 450 × 9.08 ≈ R$ 44,085. Discounted energy = 6,500 × 9.08 ≈ 59,001 kWh. LCOE ≈ R$ 0.747/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.
5. Annuity factor = [1 − (1+0.09)^(-15)]/0.09 ≈ 8.06. PV = 6,500 × 8.06 ≈ R$ 52,394. NPV = 52,394 − 16,000 ≈ R$ 36,394. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.
6. Year 25 output = 6,500 × (1 − 0.006)^(24) ≈ 5,626 kWh. Twenty-five-year total = 6,500 × [1 − (1−0.006)^(25)]/0.006 ≈ 151,321 kWh, versus 162,500 kWh with no degradation — about 6.9% less. Small annual percentages compound into material lifetime energy differences.

## Essay prompts

1. Itemise a generic 6 kWp system, compute shares, and show the effect on total price of module prices halving and labour rising 30%. What should a buyer negotiate?
2. Argue where premium spending earns its return in a rooftop system and where it does not, with discounted-energy reasoning.
