# Evaluation — PV-013 System Architectures

Sprint UUID: 4c295ce3-d3d1-4a3c-a3b4-094ba947d4f9

Only this evaluation is fed back for grading. Answer all questions, show working, units, and assumptions. There are no solutions in this document. Submit the answers with the sprint UUID quoted exactly as above. Allow roughly ninety minutes, without notes for the first attempt; a calculator is expected. Where a question gives a teaching value, use that value rather than a remembered product specification. Safety-related questions are awareness-level: state what a qualified professional must do, and do not describe live-mains work procedures.

## Calculation questions

1. Generation 26 kWh, load 21 kWh, export 15 kWh. Find self-consumed, import, self-consumption fraction, self-sufficiency.
2. Array 7.2 kWp, inverter 6 kW. DC/AC ratio? At 88 percent DC output and 97.5 percent efficiency, available AC and clipping?
3. Off-grid load 5 kWh/day, worst-month PSH 3.4 h, PR 0.63. Required array? Battery usable for 2.5 days autonomy?
4. Battery nominal 48 V 250 Ah lithium, usable fraction 0.85×0.95. Find usable kWh and autonomy at 4.5 kWh/day.
5. Hybrid dispatch: charge value R$0.42/kWh, avoided import R$0.92, round-trip 89 percent, degradation R$0.28/kWh delivered. Margin per delivered kWh?
6. Usable battery 11 kWh, critical average 380 W. Backup hours without sun? With 1.2 kW heater added continuously?
7. Path efficiencies: DC-coupled stored 88 percent, AC-coupled stored 83.5 percent, stored throughput 2,600 kWh/year. Delivered difference and value at R$0.90/kWh?
8. Critical daily energy 3.6 kWh; array 4.5 kWp, PSH 2.6, PR 0.72. Daily generation and surplus/deficit versus critical demand.
9. Flow audit: generated 9,800 kWh, direct self-consumption 4,100, battery charge 2,700, battery delivered 2,376, load 12,400. Find export and import; check round-trip efficiency.
10. Curtailment 720 kWh/year at export value R$0.48/kWh. Annual cost? Flexible load absorbs 60 percent at full avoided-import value R$0.90/kWh instead; find recovered value.
11. Silent string failure loses 8.5 kWh/day; detection in 10 days versus 200 days. Lost energy each case and difference valued at R$0.82/kWh.
12. Hybrid premium R$19,000; annual net benefit R$2,900, 12 years, annuity factor 7.54 at 8 percent; battery replacement present value R$5,500. NPV?

## Essay questions

1. Compare grid-tie, off-grid, and hybrid architectures: energy flows, sizing logic, backup capability, failure modes, and the service each actually provides. Include numbers.
2. AC versus DC coupling and battery dispatch economics together: conversion paths, tariff spread, degradation, reserve policy. When does each coupling and each dispatch strategy win?
3. Backup design from critical-load audit to honest specification, including surge, endurance, sustainability, transfer, and redundancy for medical loads.
4. Architecture decision framework applied to a household with stated tariff, outage pattern, export limit, and budget: filtering, lifecycle comparison at equal service, sensitivity, and review triggers.

## Self-report

1. Rate confidence 1–5 for each topic and name the architecture claim now best challenged, with the number to demand.
2. State the service definition that would make a battery rational in a stated case, including outage cost or tariff spread.
3. Write one flow-accounting identity from memory and one claim it can audit.
