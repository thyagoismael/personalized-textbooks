# Topic 6 — Degradation, Replacements, and Operating Costs

A photovoltaic system is a 25-year asset whose output declines slowly, whose inverter likely needs replacement once, and whose operating costs are small but not zero. Ignoring these facts flatters every criterion in Topics 3–5. This topic quantifies degradation, replacement reserves, and opex, and shows how to fold them into NPV without false precision. Warranties are treated as what they are: contractual promises with conditions, valuable exactly to the extent they are honoured and the warrantor survives.

## Degradation arithmetic

Module output degrades at a generic teaching rate of a few tenths of a percent per year — use 0.5%/year here as an assumption to be replaced by datasheet and warranty terms. Year-n output is E_1(1−d)^(n−1): at d = 0.5%, year 25 output is about 89% of year one, and 25-year total energy is about 6% less than 25 × year-one output. Revenue degrades with output unless tariffs escalate faster. Performance warranties typically guarantee a degradation ceiling, not exact output, and claiming requires measured evidence against weather — another reason monitoring and records (PV-022) have economic value. Degradation of the array must be distinguished from soiling, shading growth, and sensor drift before any warranty conversation.

## Replacements and reserves

The inverter, with power electronics, fans or capacitors, and thermal cycling, is the component most likely to need replacement within array life; generic planning assumes one replacement around years 10–15 at a cost stated as an assumption. A sinking-fund reserve converts that lump into an annual charge: R$ 6,000 in 12 years at 6% earnings requires about R$ 355/year set aside. In NPV, the replacement enters discounted in its year; in payback, honest analysis uses saving net of reserve. Batteries, where present, dominate replacement economics with shorter lives (PV-023). Structure, wiring, and modules should not need replacement if correctly specified and installed — which is what Topic 1's refusal to cut those components buys.

## Opex: small, real, and variable

Operating costs include cleaning where soiling economics justify it (PV-022), periodic inspection, monitoring subscriptions if any, insurance increments, and minor repairs. A generic allowance of a few hundred reais per year for a small system is a teaching assumption to be replaced by local quotes; the error to avoid is zero. Opex also includes owner time where the owner values it. Conversely, inventing large opex to kill a project is as dishonest as omitting it. State the allowance, its basis, and its sensitivity: because opex is annual and level, its present value is opex times the annuity factor — at 8% over 25 years, every R$ 100/year of opex is about R$ 1,070 of NPV.

## Quantitative toolkit

- Year-n output = E_1(1−d)^(n−1); 25-year total = E_1[1−(1−d)^(25)]/d.
- At d = 0.5%/year, lifetime energy ≈ 6% below 25 × year-one output.
- Sinking fund: annual reserve = C·r/[(1+r)^(n) − 1] for replacement cost C in n years.
- PV of level opex = opex × annuity factor; R$ 100/year at 8%, 25 years ≈ R$ 1,070.
- Warranty value depends on conditions, evidence, and warrantor survival; do not capitalise it at face value.

## Judgement, limits, and trade-offs

Lifetime-cost honesty trades against sales simplicity. Every degradation, replacement, and opex line lengthens payback and reduces NPV, tempting omission; every omission transfers cost to the owner's future self. The professional standard is a stated allowance for each, with sensitivity, even when the allowance is rough. Rough and present beats precise and absent, because the decision error from omitting a R$ 6,000 inverter replacement dwarfs the error from estimating it at R$ 5,000 or R$ 7,000.

> **Misconception:** Solar systems are maintenance-free and output is constant for 25 years. Output degrades measurably, inverters age, soiling and faults occur, and monitoring only helps if someone reads it. 'Low maintenance' is true and valuable; 'no maintenance, no degradation, no replacements' is a sales claim that lifetime arithmetic refutes.

## Checks before you trust a number

- What degradation rate is assumed, from datasheet or warranty?
- When is inverter replacement assumed, at what cost, reserved how?
- What annual opex allowance is included, on what basis?
- How would degradation be evidenced if a warranty claim were needed?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how degradation, replacements, and operating costs interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** First-year output is 8,000 kWh and degradation is 0.7%/year. Find output in year 10 and total 25-year output, comparing with 25 × first-year output.

Year 10 output = 8,000 × (1 − 0.007)^(9) ≈ 7,510 kWh. Twenty-five-year total = 8,000 × [1 − (1−0.007)^(25)]/0.007 ≈ 184,068 kWh, versus 200,000 kWh with no degradation — about 8% less. Small annual percentages compound into material lifetime energy differences.

**Example 2.** An inverter replacement costing R$ 7,500 is expected in 13 years. Money set aside earns 6%/year. Find the level annual reserve that accumulates to the replacement cost.

Sinking-fund payment = C r/[(1+r)^(n) − 1] = 7,500 × 0.06/[(1+0.06)^(13) − 1] ≈ R$ 397.2/year. Ignoring replacements flatters payback; including a reserve converts a future lump into an honest annual cost. If the reserve earns nothing, the payment is simply 7,500/13 = R$ 576.9/year.

**Example 3.** A system costs R$ 34,000 and returns a level net R$ 7,000 per year for 20 years. At discount rate 11%/year, find present value of returns and NPV.

Annuity factor = [1 − (1+0.11)^(-20)]/0.11 ≈ 7.96. PV = 7,000 × 7.96 ≈ R$ 55,743. NPV = 55,743 − 34,000 ≈ R$ 21,743. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.

## Exercises

1. Capex R$ 28,000, operating cost R$ 600/year, level output 9,000 kWh/year for 25 years, discount rate 12%. Estimate levelised cost of energy, ignoring degradation.
2. Capex R$ 24,000, net saving R$ 6,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.
3. Capex is R$ 26,000, first-year gross saving R$ 7,600, and annual operating cost R$ 600. Find simple payback, and state two things simple payback ignores.
4. A 7 kWp system yields 1,450 kWh/kWp in its first year. Generic tariff R$ 0.8/kWh; 65% self-consumed at full tariff value, exported remainder credited at 95% of tariff. Find first-year energy and value.
5. First-year saving is R$ 4,500 and tariffs escalate at 3%/year while output is held level for this exercise. Find saving in year 15 and cumulative saving over 15 years.
6. A generic teaching quotation for a 3 kWp system breaks down as modules R$ 2,500/kWp, inverter R$ 1,100/kWp, and structure, wiring, labour, and paperwork R$ 2,100/kWp. Find cost per kWp, total capex, and each component's share.

## Solutions

1. Annuity factor ≈ 7.84. Discounted cost = 28,000 + 600 × 7.84 ≈ R$ 32,706. Discounted energy = 9,000 × 7.84 ≈ 70,588 kWh. LCOE ≈ R$ 0.463/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.
2. Base payback = 24,000/6,000 = 4 years. Saving +20%: 3.3 years. Saving −20%: 5 years. The downside stretches payback by 1 years while the upside shortens it by only 0.7 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.
3. Net annual saving = 7,600 − 600 = R$ 7,000. Simple payback = 26,000/7,000 ≈ 3.7 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.
4. Energy = 7 × 1,450 = 10,150 kWh. Effective value per kWh = 0.8 × [0.65 + 0.35 × 0.95] ≈ R$ 0.786/kWh. First-year value ≈ 10,150 × that ≈ R$ 7,978. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.
5. Year 15 saving = 4,500 × (1+0.03)^(14) ≈ R$ 6,807. Cumulative = 4,500 × [(1+0.03)^(15) − 1]/0.03 ≈ R$ 83,695, versus 67,500 with no escalation. Escalation assumptions are powerful and uncertain; they must be stated and sensitised, never buried.
6. Cost per kWp = 2,500 + 1,100 + 2,100 = R$ 5,700/kWp. Total = 3 × 5,700 = R$ 17,100. Shares: modules 44%, inverter 19%, remainder 37%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.

## Essay prompts

1. Recompute a stated system's NPV and payback with and without degradation, one inverter replacement, and opex. Which omission matters most?
2. Design a monitoring and records regime that makes a performance-warranty claim credible in year fifteen.
