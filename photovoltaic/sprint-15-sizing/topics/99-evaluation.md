# Evaluation — PV-015 Sizing a Real System

Sprint UUID: 91b16301-d18f-4c29-afbc-d4bae355772e

Only this evaluation is fed back. Answer all questions, show working and state assumptions. There are no solutions in this document. Submit with the UUID quoted exactly. Allow roughly ninety minutes, without notes first.

## Calculation questions

1. A household uses 14 kWh/day. Site PSH = 5.1, PR = 0.77, modules are 550 Wp. Find required array kWp, module count rounding up, installed kWp, and expected daily delivery.
2. An array of 4.95 kWp operates at PSH 5.4 with PR 0.79. Find average daily energy and annual energy (365 days).
3. Build the performance ratio from: temperature 0.86, soiling 0.96, mismatch 0.98, wiring 0.985, inverter 0.965. State PR and total percentage loss.
4. Off-grid load 6.2 kWh/day, worst-month PSH 3.7, PR 0.66 including storage. Find required array kWp and module count at 550 Wp. What would annual-average PSH 5.4 have (wrongly, for this promise) suggested?
5. Array 6.6 kWp, inverter 5.0 kW AC. Find DC/AC ratio. With noon derating 0.85 and inverter efficiency 0.97, find peak AC power and comment on clipping.
6. A battery must deliver 5.0 kWh usable AC through a 93% inverter. Find nominal capacity as LFP (DoD 0.85) and as lead-acid (DoD 0.50).
7. A bank is 48 V, 200 Ah LFP (DoD 0.85, inverter 0.92). Find nominal kWh, usable AC kWh, and autonomy against an essential load of 3.4 kWh/day.
8. Module Voc = 49.5 V, coefficient −0.27%/°C, minimum cell temperature 5 °C, inverter maximum input 600 V. Find cold Voc per module and maximum series modules.
9. Module Vmp = 41.5 V, coefficient −0.34%/°C, maximum cell temperature 65 °C. Find hot Vmp per module and for a string of 6. The MPPT window is 90–560 V; is the string acceptable when hot?
10. Array 2.2 kWp charges a 24 V bank; derating 0.88, controller efficiency 0.96. Estimate maximum charge current. Choose between 60 A and 80 A controllers and justify.
11. Load 8 kWh/day, PR 0.70. Size the array at worst-month PSH 4.2 and at annual PSH 5.6. Give both kWp values and the percentage difference.
12. A 3.3 kWp array degrades 0.5%/year. PSH 5.2, PR 0.78. Find delivery when new and in year 15. What initial array would still deliver the new-system daily energy in year 15?

## Essay questions

1. Explain the complete sizing sequence from load audit to written design basis. Where do insolation, loss budgeting, inverter ratio, storage and string limits enter, and what failure does each check prevent?
2. Annual-average sizing versus worst-month sizing: what promise does each make, for which architecture is each defensible, and how large is the difference in a typical case? Use numbers.
3. Batteries are bought for autonomy, not cheap energy. Develop this claim with usable-capacity fractions, wear cost per delivered kWh, and the essential-load split in backup design.
4. A client wants the cheapest system that "covers the bill". Discuss margins: degradation, load growth, PR uncertainty, clipping, and expansion path. Which margins are cheap insurance and which are wasted capital?

## Self-report

Rate your confidence 1–5 in each: (a) array sizing from insolation and loss budgeting; (b) inverter ratio, battery sizing and autonomy; (c) string/controller limits and complete worked designs. Then name one idea from this sprint you would re-teach differently, and say how.
