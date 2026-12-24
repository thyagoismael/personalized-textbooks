# Topic 5 — Internal Rate of Return and Levelised Cost of Energy

Two further criteria complete the toolkit. Internal rate of return (IRR) is the discount rate at which NPV is zero — the project's break-even return, comparable with loan rates and alternative investments. Levelised cost of energy (LCOE) divides discounted lifetime cost by discounted lifetime energy, giving a cost per kilowatt-hour comparable with tariff and credit value. Each illuminates what NPV hides and hides what NPV shows; professional analysis reports them together, with assumptions. Generic values, sensitivity stated, as throughout.

## IRR: the break-even rate

IRR solves −capex + Σ C_n/(1+IRR)^(n) = 0, found by trial or iteration. A system costing R$ 24,000 returning a level net R$ 4,800/year for 25 years has IRR near 19–20%/year: at that rate the annuity factor is 5.0, exactly capex over saving. Compare IRR with the owner's borrowing rate and alternative returns: borrowing at 12% to fund a 19% IRR project creates value; borrowing at 24% destroys it, whatever payback says. IRR's flaws are real: it assumes interim cash reinvests at the IRR, it ignores project scale (a tiny project can have stellar IRR and trivial value), and irregular cash flows can produce multiple IRRs. Use it as a break-even gauge beside NPV, never as sole criterion.

## LCOE: cost per kilowatt-hour

LCOE = discounted lifetime cost ÷ discounted lifetime energy. Capex R$ 24,000, opex R$ 400/year, output 7,250 kWh/year level for 25 years, discount 8%: discounted cost ≈ 24,000 + 400 × 10.7 ≈ R$ 28,280; discounted energy ≈ 7,250 × 10.7 ≈ 77,600 kWh; LCOE ≈ R$ 0.36/kWh. Compare with effective value per kWh from Topic 2 (about R$ 0.73 in that example), not headline tariff: the margin between LCOE and effective value, times discounted energy, is NPV in another dress. Degradation raises LCOE by shrinking discounted energy; replacements raise it through cost. LCOE's strength is comparability across technologies and sizes; its weakness is silence about timing value — a kilowatt-hour at noon and at 19:00 have the same LCOE and different worth.

## Using the three criteria together

NPV measures value created at a stated opportunity cost. IRR measures break-even return, scale-free. LCOE measures unit cost against unit value. A coherent report gives all three with one consistent assumption set, plus payback for liquidity. Inconsistency between criteria is diagnostic: high IRR with negative NPV means the discount rate exceeds IRR — the owner's alternatives are better; LCOE below tariff with negative NPV usually means export value, not tariff, is the right comparator and the margin was overstated. Criteria are lenses, not votes; disagreement between them locates the assumption that matters.

## Quantitative toolkit

- IRR: discount rate making NPV zero; compare with borrowing rate and alternatives.
- Level annuity IRR check: annuity factor at IRR equals capex ÷ annual saving.
- LCOE = PV(costs) ÷ PV(energy); compare with effective value/kWh, not headline tariff.
- Margin × discounted energy ≈ NPV; use as a cross-check.
- Report NPV, IRR, LCOE, and payback from one assumption set; investigate disagreements.

## Judgement, limits, and trade-offs

Each criterion optimises a different owner question, and sellers select the criterion that flatters the project: payback for speed, IRR for return percentage, LCOE against full tariff for apparent cheapness. The defence is a fixed reporting set from shared assumptions, chosen before seeing results. Owners, for their part, should decide which question is theirs — value, return, unit cost, or liquidity — and weight criteria accordingly, rather than accepting the seller's choice of lens.

> **Misconception:** LCOE below the tariff proves the system is profitable. Exported energy earns credit value, not tariff; fixed charges remain; and LCOE depends on discount rate, degradation, and replacement assumptions. The correct comparison is LCOE against effective value per kilowatt-hour, with NPV as arbiter.

## Checks before you trust a number

- What IRR results, and how does it compare with borrowing cost?
- Is LCOE compared with effective value or headline tariff?
- Do NPV, IRR, and LCOE use identical assumptions?
- What scale of value (NPV) accompanies the percentage return?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how internal rate of return and levelised cost of energy interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** Capex R$ 27,500, level net return R$ 7,000/year for 20 years. Estimate the internal rate of return by trial: evaluate NPV at two rates bracketing zero, then refine.

NPV(r) = −27,500 + 7,000 × [1 − (1+r)^(−20)]/r. At r = 22%, NPV ≈ R$ 3,500; at r = 28%, NPV ≈ −R$ 2,824. Interpolating/refining gives IRR ≈ 25.2%/year. IRR is the discount rate that makes NPV zero; it assumes interim cash can be reinvested at the IRR, which is why NPV at a stated opportunity-cost rate is the safer primary criterion.

**Example 2.** Capex R$ 32,000, operating cost R$ 400/year, level output 7,000 kWh/year for 25 years, discount rate 8%. Estimate levelised cost of energy, ignoring degradation.

Annuity factor ≈ 10.67. Discounted cost = 32,000 + 400 × 10.67 ≈ R$ 36,270. Discounted energy = 7,000 × 10.67 ≈ 74,723 kWh. LCOE ≈ R$ 0.485/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.

**Example 3.** A system costs R$ 26,000 and returns a level net R$ 5,000 per year for 25 years. At discount rate 10%/year, find present value of returns and NPV.

Annuity factor = [1 − (1+0.1)^(-25)]/0.1 ≈ 9.08. PV = 5,000 × 9.08 ≈ R$ 45,385. NPV = 45,385 − 26,000 ≈ R$ 19,385. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.

## Exercises

1. Capex is R$ 34,000, first-year gross saving R$ 6,800, and annual operating cost R$ 200. Find simple payback, and state two things simple payback ignores.
2. A 6 kWp system yields 1,450 kWh/kWp in its first year. Generic tariff R$ 0.95/kWh; 60% self-consumed at full tariff value, exported remainder credited at 65% of tariff. Find first-year energy and value.
3. Capex R$ 28,000, net saving R$ 6,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.
4. First-year output is 5,000 kWh and degradation is 0.7%/year. Find output in year 25 and total 25-year output, comparing with 25 × first-year output.
5. An inverter replacement costing R$ 4,500 is expected in 12 years. Money set aside earns 8%/year. Find the level annual reserve that accumulates to the replacement cost.
6. A generic teaching quotation for a 9 kWp system breaks down as modules R$ 2,400/kWp, inverter R$ 1,000/kWp, and structure, wiring, labour, and paperwork R$ 2,000/kWp. Find cost per kWp, total capex, and each component's share.

## Solutions

1. Net annual saving = 6,800 − 200 = R$ 6,600. Simple payback = 34,000/6,600 ≈ 5.2 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.
2. Energy = 6 × 1,450 = 8,700 kWh. Effective value per kWh = 0.95 × [0.6 + 0.4 × 0.65] ≈ R$ 0.817/kWh. First-year value ≈ 8,700 × that ≈ R$ 7,108. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.
3. Base payback = 28,000/6,000 = 4.7 years. Saving +20%: 3.9 years. Saving −20%: 5.8 years. The downside stretches payback by 1.2 years while the upside shortens it by only 0.8 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.
4. Year 25 output = 5,000 × (1 − 0.007)^(24) ≈ 4,224 kWh. Twenty-five-year total = 5,000 × [1 − (1−0.007)^(25)]/0.007 ≈ 115,042 kWh, versus 125,000 kWh with no degradation — about 8% less. Small annual percentages compound into material lifetime energy differences.
5. Sinking-fund payment = C r/[(1+r)^(n) − 1] = 4,500 × 0.08/[(1+0.08)^(12) − 1] ≈ R$ 237.1/year. Ignoring replacements flatters payback; including a reserve converts a future lump into an honest annual cost. If the reserve earns nothing, the payment is simply 4,500/12 = R$ 375/year.
6. Cost per kWp = 2,400 + 1,000 + 2,000 = R$ 5,400/kWp. Total = 9 × 5,400 = R$ 48,600. Shares: modules 44%, inverter 19%, remainder 37%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.

## Essay prompts

1. Compute NPV, IRR, LCOE, and payback for one stated system from a single assumption set, and reconcile the four numbers.
2. When can IRR mislead a household decision? Give numeric examples of scale and reinvestment problems.
