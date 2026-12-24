# Topic 4 — Discounting and Net Present Value

Money has a time price: a real today can be invested, so a real next year is worth less than a real now. Discounting converts future cash flows to present values at a chosen rate, and net present value — discounted inflows minus capex — is the primary criterion for whether a system creates value. This topic derives the annuity formula, computes NPV for generic systems, and confronts the choice of discount rate, where economics meets the owner's actual alternatives. Sensitivity to that rate is not a footnote; it is part of the answer.

## Present value and annuities

A cash flow C in year n has present value C/(1+r)^(n) at discount rate r. A level annual saving A for n years sums to A × [1 − (1+r)^(−n)]/r, the annuity factor. At r = 8% over 25 years the factor is about 10.7, not 25: distant savings count for far less than near ones. NPV = −capex + PV(savings) − PV(opex and replacements). Positive NPV means the project beats the alternative earning r; negative means capital is better deployed there. For a system costing R$ 24,000 saving a level net R$ 4,800/year for 25 years, NPV at 8% is about R$ 27,300; at 14% the annuity factor falls to about 6.9 and NPV to about R$ 9,100. Same panels, same sun — the discount rate is doing real work, because it encodes opportunity cost and risk.

## Choosing the discount rate

The discount rate is the owner's opportunity cost of capital adjusted for project risk: what the same money would earn in its best alternative use, of comparable risk and liquidity. For a household, alternatives might be debt repayment (a guaranteed return equal to the loan rate), savings instruments, or other investments. Using a rate far below the owner's borrowing rate while financing the system with debt is incoherent. Nominal cash flows (with tariff escalation) pair with nominal rates; constant-price cash flows pair with real rates (Topic 7). Because reasonable owners disagree about r, professional practice reports NPV at two or three rates and shows the internal rate of return (Topic 5) as the break-even rate. The decision is then explicitly the owner's judgement about alternatives, informed rather than replaced by arithmetic.

## NPV versus payback, reconciled

NPV contains payback's information and more: if NPV is positive at the owner's rate, discounted payback occurs within life; the magnitude of NPV measures value created, which payback cannot. NPV also handles irregular cash flows — inverter replacement in year twelve, tariff escalation, degradation — by discounting each in its year. Its weakness is dependence on r and on long-horizon assumptions, which sensitivity analysis exposes rather than hides. A project with strongly positive NPV across plausible rates and tariff scenarios is robust; one whose NPV flips sign within the plausible range is a judgement call, and should be presented as one.

## Quantitative toolkit

- PV of year-n cash flow = C/(1+r)^(n).
- Annuity factor = [1 − (1+r)^(−n)]/r; at 8%, 25 years ≈ 10.7; at 14% ≈ 6.9.
- NPV = −capex + PV(revenue) − PV(opex) − PV(replacements).
- Discount rate = opportunity cost of capital for comparable risk; state it and sensitise it.
- Nominal flows ↔ nominal rate; real flows ↔ real rate. Never mix.

## Judgement, limits, and trade-offs

Discounting is sometimes accused of undervaluing the future, and at high rates it does: savings in year twenty-five nearly vanish. But the rate is not a moral judgement; it is the measured price of capital alternatives. An owner with expensive debt genuinely should demand faster returns than an owner with idle savings. The ethical failure is not discounting but hiding the rate, or choosing it to manufacture a desired answer. Transparency — NPV at stated rates, IRR as break-even — converts a hidden lever into an explicit owner decision.

> **Misconception:** Discounting is a banker's trick to make solar look bad. It is the arithmetic of opportunity cost, applied to every investment including the alternative of not buying panels. Refusing to discount implicitly assumes capital is free, which flatters any project with distant returns and misleads owners with real alternatives.

## Checks before you trust a number

- What discount rate is used, and what alternative does it represent?
- Are cash flows and rate consistently nominal or real?
- What is NPV at a rate 4 points higher and lower?
- Are replacements and opex inside the NPV, discounted in their years?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** A system costs R$ 40,000 and returns a level net R$ 6,500 per year for 15 years. At discount rate 11%/year, find present value of returns and NPV.

Annuity factor = [1 − (1+0.11)^(-15)]/0.11 ≈ 7.19. PV = 6,500 × 7.19 ≈ R$ 46,741. NPV = 46,741 − 40,000 ≈ R$ 6,741. Positive NPV means the project beats earning the discount rate elsewhere on these assumptions; the discount rate is an assumption about opportunity cost and risk, so report NPV at at least two rates.

**Example 2.** Capex is R$ 42,000, first-year gross saving R$ 5,200, and annual operating cost R$ 300. Find simple payback, and state two things simple payback ignores.

Net annual saving = 5,200 − 300 = R$ 4,900. Simple payback = 42,000/4,900 ≈ 8.6 years. It ignores the time value of money (a real in year ten is worth less than a real today) and everything after payback, including degradation, replacements, and tariff changes. It is a screening ratio, not a decision.

**Example 3.** Capex R$ 40,000, level net return R$ 5,400/year for 20 years. Estimate the internal rate of return by trial: evaluate NPV at two rates bracketing zero, then refine.

NPV(r) = −40,000 + 5,400 × [1 − (1+r)^(−20)]/r. At r = 9%, NPV ≈ R$ 8,829; at r = 15%, NPV ≈ −R$ 6,448. Interpolating/refining gives IRR ≈ 12.1%/year. IRR is the discount rate that makes NPV zero; it assumes interim cash can be reinvested at the IRR, which is why NPV at a stated opportunity-cost rate is the safer primary criterion.

## Exercises

1. Capex R$ 32,000, net saving R$ 7,500/year. Find simple payback if saving is 20% higher and 20% lower than assumed, and comment on asymmetry.
2. An inverter replacement costing R$ 5,500 is expected in 12 years. Money set aside earns 10%/year. Find the level annual reserve that accumulates to the replacement cost.
3. Nominal discount rate is 14%/year and inflation 4%/year. Find the exact real rate and the common approximation, and state when each cash-flow convention must be used.
4. First-year saving is R$ 3,500 and tariffs escalate at 3%/year while output is held level for this exercise. Find saving in year 10 and cumulative saving over 10 years.
5. Capex R$ 28,000, operating cost R$ 350/year, level output 10,500 kWh/year for 25 years, discount rate 12%. Estimate levelised cost of energy, ignoring degradation.
6. First-year output is 7,500 kWh and degradation is 0.8%/year. Find output in year 20 and total 25-year output, comparing with 25 × first-year output.

## Solutions

1. Base payback = 32,000/7,500 = 4.3 years. Saving +20%: 3.6 years. Saving −20%: 5.3 years. The downside stretches payback by 1.1 years while the upside shortens it by only 0.7 years, because payback is inversely proportional to saving. Sensitivity tables should show both directions; quoting only the favourable case is marketing.
2. Sinking-fund payment = C r/[(1+r)^(n) − 1] = 5,500 × 0.1/[(1+0.1)^(12) − 1] ≈ R$ 257.2/year. Ignoring replacements flatters payback; including a reserve converts a future lump into an honest annual cost. If the reserve earns nothing, the payment is simply 5,500/12 = R$ 458.3/year.
3. Real rate = (1+0.14)/(1+0.04) − 1 ≈ 9.62%/year. Approximation 14 − 4 = 10%/year is close but not exact. Discount nominal cash flows (with tariff escalation) at the nominal rate, or constant-price cash flows at the real rate; mixing conventions double-counts or omits inflation.
4. Year 10 saving = 3,500 × (1+0.03)^(9) ≈ R$ 4,567. Cumulative = 3,500 × [(1+0.03)^(10) − 1]/0.03 ≈ R$ 40,124, versus 35,000 with no escalation. Escalation assumptions are powerful and uncertain; they must be stated and sensitised, never buried.
5. Annuity factor ≈ 7.84. Discounted cost = 28,000 + 350 × 7.84 ≈ R$ 30,745. Discounted energy = 10,500 × 7.84 ≈ 82,353 kWh. LCOE ≈ R$ 0.373/kWh. Compare with the effective value per kWh (tariff for self-consumption, credit value for export), not with the headline tariff alone. Degradation raises LCOE by shrinking the denominator.
6. Year 20 output = 7,500 × (1 − 0.008)^(19) ≈ 6,438 kWh. Twenty-five-year total = 7,500 × [1 − (1−0.008)^(25)]/0.008 ≈ 170,557 kWh, versus 187,500 kWh with no degradation — about 9% less. Small annual percentages compound into material lifetime energy differences.

## Essay prompts

1. Compute NPV for a stated system at three discount rates and explain to the owner what choosing among them means in terms of their alternatives.
2. Reconcile simple payback, discounted payback, and NPV on one example. Which question does each answer?
