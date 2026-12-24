# Topic 8 — Sensitivity, Scenarios, and Making the Decision

Every number in this sprint rests on assumptions: yield, self-consumption, credit fraction, tariff escalation, degradation, replacement cost, discount rate. Sensitivity analysis varies them, scenarios combine them coherently, and decision rules convert the resulting distribution into a choice. This topic integrates the sprint into a reporting standard: one assumption table, criteria from Topics 3–5, sensitivity on the inputs that matter, and a recommendation that states what would have to be true for it to change. That last clause is what makes analysis trustworthy.

## One-way sensitivity

Vary each key input across its plausible range, holding others central, and record NPV and payback. Typically credit fraction, self-consumption, discount rate, and capex dominate; opex and degradation matter less. A tornado ordering — largest NPV swing first — tells owner and designer where to spend effort: measuring daytime load to pin down self-consumption may be worth more than negotiating module brand. Sensitivity ranges must be honest, not theatrical: ±5% on everything understates rule-change risk, while ±50% manufactures paralysis. Base ranges on evidence: yield from irradiation data, self-consumption from load estimates, credit fraction from current rules plus plausible reform, discount rate from owner's alternatives.

## Scenarios and robustness

Scenarios combine correlated assumptions: a favourable world (high tariff escalation, generous credit, high self-consumption), a central world, and an adverse world (credit reform, low escalation, inverter replacement early). Evaluate NPV in each. A design positive in all three is robust; positive only in the favourable world is a bet, and should be sized and priced as one. Robust design choices recur: size to demonstrated consumption, maximise cheap self-consumption, avoid dependence on credit banking, keep financing rate below conservative IRR. Robustness is not pessimism; it is buying insurance whose premium is the small NPV forgone in the favourable world.

## Decision rules and reporting

Decide by NPV at the owner's discount rate in the central scenario, checked against adverse-scenario NPV and cash-flow feasibility, with IRR, LCOE, and payback reported from the same assumptions. State the break-even values: the credit fraction, tariff, or capex at which NPV reaches zero. Break-evens convert argument into observation — the owner can judge whether break-even conditions are plausible. The report closes with what would change the recommendation: a rule change, a load change (electric vehicle, home office), a financing offer. Economics then becomes a living decision, revisited when facts move, rather than a sales artefact filed and forgotten.

## Quantitative toolkit

- Sensitivity: vary one input across its evidence-based range; rank by NPV swing.
- Break-even input value: solve NPV = 0 for that input, others central.
- Scenario NPVs: favourable, central, adverse — with correlated assumptions stated.
- Robust design: NPV positive in adverse scenario, not only central.
- Report assumption table, criteria set, sensitivity, break-evens, and change-triggers together.

## Judgement, limits, and trade-offs

Analysis depth trades against decision delay. Infinite sensitivity study is its own cost: seasons of generation forgone while refining the third decimal. The stopping rule is decision relevance — refine inputs until the recommendation is stable across remaining uncertainty, then decide. Binary discipline helps: reversible choices quickly, irreversible capital commitments after the analysis that could change them. A good report makes further analysis obviously unnecessary or obviously essential; a bad one leaves the owner exactly as uncertain as before, with more pages.

> **Misconception:** A single NPV figure, precisely computed, settles the decision. Precision of arithmetic is not accuracy of assumptions. Without sensitivity and break-evens, a precise NPV is a precise answer to an unspecified question, and small assumption changes reverse it silently.

## Checks before you trust a number

- Which three inputs swing NPV most, and are their ranges evidence-based?
- What are break-even credit fraction, capex, and discount rate?
- Is NPV positive in the adverse scenario, and is cash flow feasible throughout?
- What future fact would change the recommendation?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how sensitivity, scenarios, and making the decision interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** Capex R$ 22,000, net saving R$ 5,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.

Base payback = 22,000/5,000 = 4.4 years. Saving +20%: 3.7 years. Saving −20%: 5.5 years. The downside stretches payback by 1.1 years while the upside shortens it by only 0.7 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.

**Example 2.** A system costs R$ 36,000 and returns a level net R$ 4,000 per year for 20 years. At discount rate 11%/year, find present value of returns and NPV.

Annuity factor = [1 − (1+0.11)^(-20)]/0.11 ≈ 7.96. PV = 4,000 × 7.96 ≈ R$ 31,853. NPV = 31,853 − 36,000 ≈ −R$ 4,147. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.

**Example 3.** Capex R$ 27,500, level net return R$ 5,000/year for 20 years. Estimate the internal rate of return by trial: evaluate NPV at two rates bracketing zero, then refine.

NPV(r) = −27,500 + 5,000 × [1 − (1+r)^(−20)]/r. At r = 14%, NPV ≈ R$ 4,769; at r = 20%, NPV ≈ −R$ 3,646. Interpolating/refining gives IRR ≈ 17.5%/year. IRR is the discount rate that makes NPV zero; it assumes interim cash can be reinvested at the IRR, which is why NPV at a stated opportunity-cost rate is the safer primary criterion.

## Exercises

1. Capex R$ 36,000, operating cost R$ 600/year, level output 10,500 kWh/year for 25 years, discount rate 12%. Estimate levelised cost of energy, ignoring degradation.
2. Capex is R$ 26,000, first-year gross saving R$ 5,200, and annual operating cost R$ 400. Find simple payback, and state two things simple payback ignores.
3. A 8 kWp system yields 1,600 kWh/kWp in its first year. Generic tariff R$ 0.85/kWh; 40% self-consumed at full tariff value, exported remainder credited at 80% of tariff. Find first-year energy and value.
4. A loan of R$ 20,000 is repaid in 36 monthly payments at nominal 8%/year compounded monthly. Find the monthly payment and total repaid.
5. First-year output is 7,000 kWh and degradation is 0.6%/year. Find output in year 20 and total 25-year output, comparing with 25 × first-year output.
6. First-year saving is R$ 4,000 and tariffs escalate at 5%/year while output is held level for this exercise. Find saving in year 15 and cumulative saving over 15 years.

## Solutions

1. Annuity factor ≈ 7.84. Discounted cost = 36,000 + 600 × 7.84 ≈ R$ 40,706. Discounted energy = 10,500 × 7.84 ≈ 82,353 kWh. LCOE ≈ R$ 0.494/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.
2. Net annual saving = 5,200 − 400 = R$ 4,800. Simple payback = 26,000/4,800 ≈ 5.4 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.
3. Energy = 8 × 1,600 = 12,800 kWh. Effective value per kWh = 0.85 × [0.4 + 0.6 × 0.8] ≈ R$ 0.748/kWh. First-year value ≈ 12,800 × that ≈ R$ 9,574. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.
4. Monthly rate = 0.67%. Payment = P i/[1 − (1+i)^(−n)] = 20,000 × 0.0067/[1 − (1+0.0067)^(-36)] ≈ R$ 626.7/month. Total repaid ≈ 36 × 626.7 = R$ 22,562, of which about R$ 2,562 is interest. Financing does not change the project's energy; it changes who bears risk and how much of the saving is consumed by interest.
5. Year 20 output = 7,000 × (1 − 0.006)^(19) ≈ 6,244 kWh. Twenty-five-year total = 7,000 × [1 − (1−0.006)^(25)]/0.006 ≈ 162,961 kWh, versus 175,000 kWh with no degradation — about 6.9% less. Small annual percentages compound into material lifetime energy differences.
6. Year 15 saving = 4,000 × (1+0.05)^(14) ≈ R$ 7,920. Cumulative = 4,000 × [(1+0.05)^(15) − 1]/0.05 ≈ R$ 86,314, versus 60,000 with no escalation. Escalation assumptions are powerful and uncertain; they must be stated and sensitised, never buried.

## Essay prompts

1. Produce a complete decision report for a stated house: assumptions, criteria, sensitivity, scenarios, break-evens, recommendation, and change-triggers.
2. Which design choices make a system robust to compensation reform, and what do they cost in the favourable scenario? Quantify the insurance premium.
