# Practical Project — PV-020 Tariff-Bill Analysis and NPV Model

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a spreadsheet model that takes generic monthly consumption, generation, self-consumption, tariff, and credit fraction, and outputs bill, annual value, simple and discounted payback, NPV at two discount rates, IRR estimate, and LCOE — then stress it with sensitivity and scenarios until you know which assumptions decide the answer.

## Physics used

Energy = kWp × specific yield; value = G·t·[s + (1−s)f]; billed = max(imports − credits used, 0) plus fixed charges; NPV = −capex + Σ net cash flow/(1+r)^(n); annuity factor [1−(1+r)^(−n)]/r; degradation E_n = E_1(1−d)^(n−1); LCOE = PV(costs)/PV(energy). All tariffs and costs are generic teaching values in reais, not quotations; compensation rules change and must be checked currently for any real decision.

## Materials

Spreadsheet software; calculator; this sprint's topics. No hardware, no electrical work.

## Estimated cost and time

R$ 0 with software you already have; 3–4 hours including sensitivity analysis.

## Safety limits

Desk work only. No live mains, no meter or switchboard access, no roof work. Use fictional or generic numbers; do not publish anyone's real bill data.

## Procedure

1. Inputs sheet: capex itemised (modules, inverter, structure, wiring/protection, labour, paperwork), kWp, specific yield, self-consumption fraction, tariff, credit fraction, fixed charge, opex, degradation, inverter replacement year and cost, tariff escalation, discount rates. Every input labelled with source or 'assumption'.
2. Year-one sheet: generation, self-consumed, exported, imports, credits, billed energy, bill with and without the system, annual value. Reconcile by two routes (bill difference and value formula); they must agree.
3. Lifetime sheet: 25 yearly rows — generation with degradation, value with escalation, opex, replacement in its year, net cash flow, discount factor, present value. Sum to NPV; find simple and discounted payback from cumulative columns.
4. Criteria block: NPV at two rates, IRR by trial (vary rate until NPV crosses zero), LCOE from discounted cost and energy columns.
5. Sensitivity: vary credit fraction (1.0, 0.8, 0.65, 0.5), self-consumption (0.3, 0.5, 0.7), capex (±20%), discount rate (±4 points). Record NPV each time; rank swings.
6. Scenarios: favourable, central, adverse combinations. Write the one-paragraph recommendation with break-even credit fraction and what would change it.

## Observe and record

The model, criteria table, sensitivity ranking, scenario NPVs, and every reconciliation discrepancy you found and fixed. Note which input you would most like to measure better.

## Expected results

Bill-difference and value-formula routes agree; NPV falls as discount rate rises and as credit fraction falls; sensitivity ranking is dominated by a few inputs; adverse scenario may approach or cross zero NPV, identifying the robustness margin.

## Troubleshooting

NPV implausibly large: check escalation discounted at a real rate, or fixed charges counted as saved. Payback shorter than capex/annual value: opex or replacement omitted. IRR search fails: NPV may not cross zero in the tried range — widen it and report the bracket.

## Harder variation

Add a loan: monthly payment, cash-flow column, and NPV to the owner after debt service. Then add an electric-vehicle load in year five that raises self-consumption, and re-run scenarios.
