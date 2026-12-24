# Topic 7 — Financing, Opportunity Cost, and Inflation

How a system is paid for changes its economics as surely as how much sun it receives. Cash purchase commits capital that could earn elsewhere; borrowing converts capex into interest-bearing payments; inflation and tariff escalation move future savings in nominal terms. This topic computes loan payments, separates nominal from real analysis, and states the coherence rules that prevent financing from manufacturing illusory returns. Generic rates are teaching values; any real decision uses the owner's actual borrowing and alternative rates.

## Loan arithmetic

A loan of principal P over n monthly payments at monthly rate i costs P·i/[1−(1+i)^(−n)] per month. R$ 24,000 over 60 months at 1.2%/month (about 15.4% effective annual) costs about R$ 564/month, repaying about R$ 33,800 in total — roughly R$ 9,800 of interest. Compare monthly payment with monthly net saving: if saving averages R$ 400/month, the financed system is cash-negative for five years despite positive lifetime NPV at a low discount rate. Cash-flow timing is a real constraint for households, distinct from value. Financing does not change energy produced; it reallocates risk and consumes part of the saving as interest. A project whose IRR is below the loan rate destroys value when debt-funded, however attractive its unfinanced payback appeared.

## Nominal, real, and escalation

Inflation erodes money; tariff escalation grows nominal savings. Consistency rule: discount nominal cash flows at a nominal rate, or constant-price (real) cash flows at a real rate, where (1+nominal) = (1+real)(1+inflation). At nominal 12% and inflation 5%, the real rate is about 6.7%, not 7%. Mixing conventions — escalating savings at inflation while discounting at a real rate — double-counts inflation and inflates NPV. Tariff escalation above inflation is a real increase and belongs in either convention if handled consistently. State the convention on the first page of any analysis; half of all spreadsheet disputes are convention mismatches in disguise.

## Opportunity cost in household terms

The relevant alternative to panels is specific: repaying expensive debt (return equal to its rate, risk-free), building an emergency reserve (return partly in resilience, not only interest), or investing. An owner carrying revolving debt at very high rates should almost never buy panels first; the guaranteed return on debt repayment dwarfs solar IRR. An owner with idle savings earning little faces the opposite comparison. This is why identical systems are good decisions for one household and poor for another, and why generic payback advertising, blind to the owner's balance sheet, cannot decide the question. The engineer's analysis must ask about alternatives; the owner's answer sets the discount rate.

## Quantitative toolkit

- Monthly payment = P·i/[1−(1+i)^(−n)]; total interest = n × payment − P.
- Effective annual rate = (1+i_monthly)^(12) − 1; nominal annual ÷ 12 is the monthly rate only if so quoted.
- (1+nominal) = (1+real)(1+inflation); real ≈ nominal − inflation only approximately.
- Debt-fund only if project IRR exceeds loan rate with margin for risk.
- Compare monthly payment with monthly net saving for cash-flow feasibility, separately from NPV.

## Judgement, limits, and trade-offs

Financing trades liquidity against interest cost and risk. Borrowing preserves cash reserves and accelerates installation — capturing years of saving — at the price of interest and a fixed obligation against uncertain savings. Cash purchase maximises return and minimises risk but concentrates capital. The optimum depends on the owner's reserves, debt, and income stability, not on the panels. Presenting both routes with identical energy assumptions, differing only in financing lines, makes the trade explicit and prevents interest from hiding inside a single payback figure.

> **Misconception:** If monthly saving exceeds the loan payment, the system is free. Saving is uncertain, payments are certain, degradation and replacements continue after the loan ends, and the comparison ignores opportunity cost and risk. Cash-flow-positive financing can still be value-negative if the loan rate exceeds project IRR.

## Checks before you trust a number

- What are the owner's actual borrowing rate and best alternative return?
- Are nominal/real conventions consistent throughout?
- Is monthly cash flow feasible in poor-generation months, not only on average?
- Does project IRR exceed the loan rate with margin?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A loan of R$ 37,500 is repaid in 84 monthly payments at nominal 14%/year compounded monthly. Find the monthly payment and total repaid.

Monthly rate = 1.17%. Payment = P i/[1 − (1+i)^(−n)] = 37,500 × 0.0117/[1 − (1+0.0117)^(-84)] ≈ R$ 702.8/month. Total repaid ≈ 84 × 702.8 = R$ 59,031, of which about R$ 21,531 is interest. Financing does not change the project's energy; it changes who bears risk and how much of the saving is consumed by interest.

**Example 2.** Nominal discount rate is 15%/year and inflation 5%/year. Find the exact real rate and the common approximation, and state when each cash-flow convention must be used.

Real rate = (1+0.15)/(1+0.05) − 1 ≈ 9.52%/year. Approximation 15 − 5 = 10%/year is close but not exact. Discount nominal cash flows (with tariff escalation) at the nominal rate, or constant-price cash flows at the real rate; mixing conventions double-counts or omits inflation.

**Example 3.** Capex R$ 30,000, level net return R$ 7,000/year for 20 years. Estimate the internal rate of return by trial: evaluate NPV at two rates bracketing zero, then refine.

NPV(r) = −30,000 + 7,000 × [1 − (1+r)^(−20)]/r. At r = 20%, NPV ≈ R$ 4,150; at r = 26%, NPV ≈ −R$ 3,302. Interpolating/refining gives IRR ≈ 23%/year. IRR is the discount rate that makes NPV zero; it assumes interim cash can be reinvested at the IRR, which is why NPV at a stated opportunity-cost rate is the safer primary criterion.

## Exercises

1. A system costs R$ 38,000 and returns a level net R$ 8,000 per year for 25 years. At discount rate 13%/year, find present value of returns and NPV.
2. First-year saving is R$ 6,500 and tariffs escalate at 6%/year while output is held level for this exercise. Find saving in year 15 and cumulative saving over 15 years.
3. Capex R$ 38,000, net saving R$ 7,000/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.
4. Capex is R$ 24,000, first-year gross saving R$ 4,400, and annual operating cost R$ 600. Find simple payback, and state two things simple payback ignores.
5. A generic teaching quotation for a 9 kWp system breaks down as modules R$ 2,200/kWp, inverter R$ 1,300/kWp, and structure, wiring, labour, and paperwork R$ 2,200/kWp. Find cost per kWp, total capex, and each component's share.
6. A 8 kWp system yields 1,600 kWh/kWp in its first year. Generic tariff R$ 0.85/kWh; 60% self-consumed at full tariff value, exported remainder credited at 80% of tariff. Find first-year energy and value.

## Solutions

1. Annuity factor = [1 − (1+0.13)^(-25)]/0.13 ≈ 7.33. PV = 8,000 × 7.33 ≈ R$ 58,640. NPV = 58,640 − 38,000 ≈ R$ 20,640. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.
2. Year 15 saving = 6,500 × (1+0.06)^(14) ≈ R$ 14,696. Cumulative = 6,500 × [(1+0.06)^(15) − 1]/0.06 ≈ R$ 151,294, versus 97,500 with no escalation. Escalation assumptions are powerful and uncertain; they must be stated and sensitised, never buried.
3. Base payback = 38,000/7,000 = 5.4 years. Saving +20%: 4.5 years. Saving −20%: 6.8 years. The downside stretches payback by 1.4 years while the upside shortens it by only 0.9 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.
4. Net annual saving = 4,400 − 600 = R$ 3,800. Simple payback = 24,000/3,800 ≈ 6.3 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.
5. Cost per kWp = 2,200 + 1,300 + 2,200 = R$ 5,700/kWp. Total = 9 × 5,700 = R$ 51,300. Shares: modules 39%, inverter 23%, remainder 39%. These are teaching values, not quotations; the shares matter because module price falls do not reduce labour, structure, or connection costs.
6. Energy = 8 × 1,600 = 12,800 kWh. Effective value per kWh = 0.85 × [0.6 + 0.4 × 0.8] ≈ R$ 0.782/kWh. First-year value ≈ 12,800 × that ≈ R$ 10,010. Yield, self-consumption fraction, and credit fraction are the three sensitivities; a quote that states only tariff × generation overstates value whenever export is credited below tariff.

## Essay prompts

1. Compare cash and financed purchase of one system for two owners: one with expensive debt, one with idle savings. Show payments, NPV, and cash flow.
2. Explain nominal versus real analysis with a tariff-escalation example, and show the NPV error from mixing conventions.
