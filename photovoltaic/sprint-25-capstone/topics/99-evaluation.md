# Evaluation — PV-025 Capstone: Design, Justify, Review

Sprint UUID: 176ed02a-cdf0-49e6-ae86-c7e03ef1221f

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the UUID exactly when submitting. There are no solutions in this document. Roughly two hours, without notes first; a calculator is expected. Costs are generic teaching values in Brazilian reais, not quotations. Design decisions must be justified; a justified range of answers is acceptable, an unjustified number is not.

## The fresh case

A small rural property with a house and a workshop wants a grid-connected hybrid PV system with backup for essential loads. Stated inputs:

- Average consumption 18.0 kWh/day, of which 7.0 kWh falls between 18:00 and 06:00. Monthly bills average about 540 kWh.
- Coincident peak demand 4.0 kW excluding a 5.5 kW electric shower and a 2.2 kW workshop saw used intermittently. Essential loads (refrigeration, lighting, fans, router, water pump) average 0.50 kW overnight; the pump is 1.1 kW running, starting at about 5× current.
- Roof: about 55 m² usable, unshaded, equator-facing, tilt near latitude.
- Resource: 4.5 peak sun hours/day annual average on the tilted plane, 3.6 in the worst month. Performance ratio to be assumed and defended.
- Prices: imported energy R$0.95/kWh; exported energy credited at an effective R$0.50/kWh.
- Generic components available: 550 Wp modules (V_oc = 49.8 V, V_mp = 41.7 V, I_sc = 13.9 A, I_mp = 13.2 A, about 2.6 m² each, V_oc coefficient −0.27 percent/°C, V_mp coefficient −0.34 percent/°C); hybrid inverters in 3, 5, and 8 kW classes (maximum DC input 500 V, MPPT range 90–450 V, surge about 2× continuous for a few seconds, battery port 48 V class); LFP batteries 51.2 V in 100 Ah (5.12 kWh) and 200 Ah (10.24 kWh) units, 90 percent usable depth of discharge, parallelable.
- Generic costs: modules R$700 each; hybrid inverter R$4500 (3 kW), R$6500 (5 kW), R$9500 (8 kW); battery R$5500 per 5.12 kWh unit, R$10,000 per 10.24 kWh unit; structure, cables, protection, panels R$4000; labour, design, commissioning R$4000. Maintenance R$350/year; battery replacement provision at year 10 if you judge it necessary, stated explicitly.

## Calculation questions

Design the system end to end. Each question builds on your previous answers; state assumptions where the case is silent.

1. Audit check: does the stated daily consumption agree with the monthly bill? Compute night fraction and maximum solar-direct fraction of daily energy. State which loads you place on the backup panel and which you exclude, with reasons.
2. Choose and defend a performance ratio with a loss budget. Compute specific yield (kWh/kWp/day, average and worst month; kWh/kWp/year).
3. Size the array: kWp for annual balance and for worst-month balance; choose a module count and justify it against export value, roof area, and load growth. Compute expected generation (kWh/day average and worst month; kWh/year).
4. String design: propose a string configuration for your module count. Compute string V_oc at standard conditions and at 5 °C cell temperature, and V_mp at 65 °C cell temperature. Check against inverter limits and state expansion headroom.
5. Inverter selection: choose a class and justify against coincident peak, pump starting surge, DC/AC ratio, and battery-port requirements. Estimate clipping behaviour and standby consumption significance (assume 20 W if not otherwise stated).
6. Storage sizing: choose battery capacity from night load and essential-load autonomy. Compute usable delivered energy, autonomy from full at the stated essential load, and autonomy from a 30 percent reserve floor. State your reserve policy.
7. Battery power: compute discharge current at backup peak (state the peak you design for) at 51.2 V and 48 V, inverter efficiency 95 percent. Specify BMS and battery-cable requirements qualitatively with numbers.
8. Cable checks: DC string run 14 m one-way; AC output run 20 m one-way at 220 V carrying inverter rated current. Choose copper sections meeting a 1 percent voltage-drop target per segment (resistivity 0.0175 Ω·mm²/m) and compute drops and full-power losses.
9. Protection schedule: list each circuit (PV string(s), battery, AC grid connection, backup panel) with protective device type and rating basis, including inverter-limited fault current on the backup output and the string-fuse decision for your configuration.
10. Economics: itemise capital cost. Assume and defend a self-consumption fraction; compute first-year energy value, simple payback, and cost per Wp. Compare with the no-battery variant of your design.
11. Sensitivity: recompute simple payback for (a) export credit falling to R$0.20/kWh, (b) yield 10 percent below estimate, (c) self-consumption 15 percentage points below your assumption. State which risk dominates and one structural mitigation.
12. Risk and commissioning: give three failure modes with mitigations and residual risks, and a commissioning checklist of five measurements with predicted values from your design.

## Essay questions

1. The owners ask why the shower and saw are not on backup. Write the explanation you would give them, with the cost and sizing consequences of including each, and the conditions under which you would change the answer.
2. Your array choice balances annual consumption, worst-month consumption, export value, and growth. Defend the balance you struck and state what tariff or load change would move it by two modules in either direction.
3. Storage in this design is bought for backup, self-consumption, or arbitrage — in what proportions, at these prices? Price each service as far as arithmetic allows and state the residual the owners must value themselves.
4. Write the one-page design summary you would hand over with the system: brief, design, predicted performance with assumptions, economics with sensitivity, risks, maintenance, and trigger conditions for design review.

## Self-report

Rate your confidence 1–5 in each area: brief and load audit; resource and yield; array and string design; inverter selection; storage sizing; wiring and protection; economics and sensitivity; risk review and presentation. Name the decision in your design you are least sure of, and what information would settle it.
