# Evaluation — PV-022 Maintenance and Troubleshooting

Sprint UUID: 5c7adf41-24f8-41aa-8542-da36d9925e09

Only this evaluation is fed back. Answer all, show working and assumptions, no solutions in this PDF, submit with the UUID quoted exactly. Roughly ninety minutes, without notes first. Generic teaching values are used throughout; where regulation or current rules matter, state that they change and must be checked, rather than inventing specific current requirements.

## Calculation questions

1. A 10 kWp array receives plane-of-array irradiation of 140 kWh/m² in a 30-day month (so 140 equivalent peak-sun hours per kWp) and delivers 32,640 kWh AC. Find the performance ratio and specific yield for the month.
2. Clean monthly output would be 900 kWh. Soiling reduces output by 3%. At a generic value of R$ 0.8/kWh, find lost energy and lost value per month.
3. Cleaning restores 180 kWh/month of output initially, and the benefit decays roughly linearly to zero over 9 weeks as soiling returns. Value energy at R$ 0.9/kWh. Estimate total recovered value and hence the maximum cleaning cost that breaks even.
4. A 7 kWp system yields about 5 kWh/kWp/day. A fault disables a fraction 100% of capacity for 2 days before repair. Estimate lost energy.
5. A string has 18 modules with V_mp = 38 V and V_oc = 46 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 30 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)
6. A DC cable loop carrying 8 A has measured loop resistance 0.55 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.
7. Insulation resistance from a DC circuit at 400 V to earth is measured (by a qualified professional with suitable instruments) as 19 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.
8. Weather-normalised performance ratio was 0.83 at commissioning and degrades at 0.3%/year. Estimate PR after 10 years, and state what must be controlled before attributing a PR fall to degradation.
9. A fleet of 180 identical components suffers 10 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.
10. An array has 2 equal parallel strings and would produce 1,000 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
11. Cleaning uses about 1 L/m² over 50 m² of modules. Water and consumables cost a generic R$ 0.04/L. Find water volume and consumable cost per clean.
12. A shaded cell substring forces string current 11 A through a bypass diode clamping about 14 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.

## Essay questions

1. Design a monitoring, baseline, and alarm regime for a rooftop system, including PR trending, responder, and downtime economics.
2. Soiling and cleaning: measure, compute break-even, and set a cleaning policy for a stated climate, including safe-practice boundaries.
3. Fault-finding: given a quantitative symptom set, rank hypotheses and discriminating tests, state safety boundaries, and write the professional symptom report.
4. Failure modes and lifecycle: build a risk-ranked failure catalogue and evaluate repair versus repowering for an ageing system.

## Self-report

Rate 1–5: performance ratio, monitoring, and baselines; soiling losses and cleaning economics; visual inspection routine; fault-finding method at safe points; common failure modes and their signatures; string comparison and i–v diagnostics in concept; preventive maintenance schedule, spares, and records; when to call a professional: limits, lifecycle, and repowering. One idea to re-teach differently.
