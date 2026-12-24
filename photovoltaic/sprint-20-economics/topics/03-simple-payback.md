# Topic 3 — Simple Payback and Its Limits

Simple payback — capex divided by annual net saving — is the most quoted and most abused number in solar economics. It is a useful screening ratio and a terrible decision rule: it ignores the time value of money, everything after the payback year, degradation, replacements, and risk. This topic computes it correctly, then dismantles it carefully, so that later topics can replace it with discounted criteria without losing the intuition payback provides. Generic reais values throughout; sensitivity stated.

## Computing payback honestly

Net annual saving is revenue (Topic 2) minus opex, not gross generation value. Capex is the full installed cost (Topic 1), including paperwork and any switchboard work the system requires. Payback = capex ÷ net saving: R$ 24,000 ÷ R$ 4,800/year = 5.0 years. Every input carries uncertainty, so payback is a range: saving ±20% moves 5.0 years to 4.2 or 6.3 years, asymmetrically, because payback is inversely proportional to saving. Quote the range. A payback quoted to a decimal place from uncertain inputs is false precision, and a payback computed from gross saving and partial capex is simply wrong in the seller's favour.

## What payback ignores

Four omissions matter. Time value: a real saved in year eight is worth less than a real today, so discounted payback is always longer. Post-payback value: a system lasting 25 years with 6-year payback earns for 19 more years; a competing investment with 5-year payback and 7-year life may be worse. Degradation and replacements: saving declines slowly and the inverter replacement lands mid-life, neither visible to the simple ratio. Risk: tariff, rule, and yield uncertainty mean payback is a distribution. Two projects with equal simple payback can differ enormously in value; payback cannot rank them. It answers 'how long until cash returns?' — a liquidity question — not 'is this a good use of capital?'

## Legitimate uses

Payback remains useful as a first screen (a 20-year simple payback on a 25-year asset needs extraordinary justification), as a liquidity measure for owners who genuinely face cash constraints, and as a communication device — provided its limits are stated in the same breath. Discounted payback repairs the time-value omission while keeping the intuition, at the cost of choosing a discount rate. The professional sequence is: payback for screening, NPV for decision (Topic 4), sensitivity for honesty (Topic 8). An owner shown only payback has been shown the advertisement, not the analysis.

## Quantitative toolkit

- Simple payback = capex ÷ (annual revenue − annual opex), years.
- Saving uncertainty maps asymmetrically: payback ∝ 1/saving.
- Discounted payback: first year cumulative discounted saving reaches capex; always ≥ simple payback.
- Post-payback earnings and asset life must accompany any payback claim.
- Payback screens liquidity; NPV ranks value. Do not substitute one for the other.

## Judgement, limits, and trade-offs

Simplicity is payback's virtue and vice. Owners understand it instantly; that very fluency lets it crowd out better criteria and lets sellers choose inputs that flatter it. The designer's responsibility is bilingualism: speak payback because owners think in it, then translate into NPV and sensitivity before any decision. Refusing to discuss payback alienates owners; stopping at payback betrays them. The translation, done openly with the same inputs, usually changes the decision less than owners fear and more than sellers hope.

> **Misconception:** Shorter payback always means better investment. A small, cheap, short-lived system can pay back fastest and earn least; a larger system with slightly longer payback can create far more lifetime value. Payback measures speed of cash return, not amount of value created.

## Checks before you trust a number

- Is saving net of opex, and capex complete?
- What payback range follows from saving uncertainty?
- What asset life and post-payback earnings accompany the claim?
- Has discounted payback or NPV been shown alongside?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how simple payback and its limits interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** Capex is R$ 32,000, first-year gross saving R$ 7,200, and annual operating cost R$ 200. Find simple payback, and state two things simple payback ignores.

Net annual saving = 7,200 − 200 = R$ 7,000. Simple payback = 32,000/7,000 ≈ 4.6 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.

**Example 2.** Capex R$ 24,000, net saving R$ 7,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.

Base payback = 24,000/7,000 = 3.4 years. Saving +20%: 2.9 years. Saving −20%: 4.3 years. The downside stretches payback by 0.9 years while the upside shortens it by only 0.6 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.

**Example 3.** A generic teaching quotation for a 10 kWp system breaks down as modules R$ 2,800/kWp, inverter R$ 1,100/kWp, and structure, wiring, labour, and paperwork R$ 2,000/kWp. Find cost per kWp, total capex, and each component's share.

Cost per kWp = 2,800 + 1,100 + 2,000 = R$ 5,900/kWp. Total = 10 × 5,900 = R$ 59,000. Shares: modules 47%, inverter 19%, remainder 34%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.

## Exercises

1. A 7 kWp system yields 1,500 kWh/kWp in its first year. Generic tariff R$ 0.9/kWh; 45% self-consumed at full tariff value, exported remainder credited at 85% of tariff. Find first-year energy and value.
2. A system costs R$ 28,000 and returns a level net R$ 4,000 per year for 20 years. At discount rate 10%/year, find present value of returns and NPV.
3. An inverter replacement costing R$ 4,000 is expected in 14 years. Money set aside earns 10%/year. Find the level annual reserve that accumulates to the replacement cost.
4. First-year output is 11,500 kWh and degradation is 0.4%/year. Find output in year 15 and total 25-year output, comparing with 25 × first-year output.
5. A loan of R$ 20,000 is repaid in 36 monthly payments at nominal 8%/year compounded monthly. Find the monthly payment and total repaid.
6. Capex R$ 20,000, level net return R$ 6,600/year for 20 years. Estimate the internal rate of return by trial: evaluate NPV at two rates bracketing zero, then refine.

## Solutions

1. Energy = 7 × 1,500 = 10,500 kWh. Effective value per kWh = 0.9 × [0.45 + 0.55 × 0.85] ≈ R$ 0.826/kWh. First-year value ≈ 10,500 × that ≈ R$ 8,670. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.
2. Annuity factor = [1 − (1+0.1)^(-20)]/0.1 ≈ 8.51. PV = 4,000 × 8.51 ≈ R$ 34,054. NPV = 34,054 − 28,000 ≈ R$ 6,054. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.
3. Sinking-fund payment = C r/[(1+r)^(n) − 1] = 4,000 × 0.1/[(1+0.1)^(14) − 1] ≈ R$ 143/year. Ignoring replacements flatters payback; including a reserve converts a future lump into an honest annual cost. If the reserve earns nothing, the payment is simply 4,000/14 = R$ 285.7/year.
4. Year 15 output = 11,500 × (1 − 0.004)^(14) ≈ 10,872 kWh. Twenty-five-year total = 11,500 × [1 − (1−0.004)^(25)]/0.004 ≈ 274,114 kWh, versus 287,500 kWh with no degradation — about 4.7% less. Small annual percentages compound into material lifetime energy differences.
5. Monthly rate = 0.67%. Payment = P i/[1 − (1+i)^(−n)] = 20,000 × 0.0067/[1 − (1+0.0067)^(-36)] ≈ R$ 626.7/month. Total repaid ≈ 36 × 626.7 = R$ 22,562, of which about R$ 2,562 is interest. Financing does not change the project's energy; it changes who bears risk and how much of the saving is consumed by interest.
6. NPV(r) = −20,000 + 6,600 × [1 − (1+r)^(−20)]/r. At r = 30%, NPV ≈ R$ 1,964; at r = 36%, NPV ≈ −R$ 1,649. Interpolating/refining gives IRR ≈ 32.9%/year. IRR is the discount rate that makes NPV zero; it assumes interim cash can be reinvested at the IRR, which is why NPV at a stated opportunity-cost rate is the safer primary criterion.

## Essay prompts

1. Construct two projects with equal simple payback and very different lifetime value. What criteria rank them correctly?
2. Write the honest one-paragraph payback statement for a stated system, including range, life, and what payback ignores.
