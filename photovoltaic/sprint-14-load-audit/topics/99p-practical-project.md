# Practical Project — PV-014 One-Week Household Load Audit with Plug-In Meter

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Audit real consumption over one week using bills, inventory, and a plug-in energy meter, producing a reconciled profile summary: daily energy, base/standby load, major appliance energies, and an efficiency ranking. The deliverable is the audit table and reconciliation, not new hardware.

## Physics used

Energy E = ∫P dt; average power and duty cycle; standby annualisation P × 8760; reconciliation residual between metered total and appliance inventory; cost of saved energy for ranked measures.

## Materials

Twelve months of electricity bills (or as many as available); plug-in energy meter rated for socket loads (typically up to 10–16 A; check rating); notebook or spreadsheet; appliance inventory list. Optional: smart-meter interval export if already available from the utility account. No switchboard opening, no clamp installation in fixed wiring, no measurement of fixed high-power circuits by plug meter.

## Estimated cost and time

R$60–R$150 for a plug-in energy meter if one must be bought; zero if available. Time: about 1 hour setup and inventory, brief daily readings for a week, 1–2 hours analysis.

## Safety limits

PLUG-IN MEASUREMENT ONLY, within the meter's rated current and voltage, at ordinary sockets. Never measure electric showers, fixed air-conditioning circuits, ovens on fixed wiring, or any load exceeding the meter rating; estimate those by nameplate, duty, and bill reconciliation instead. No live mains work, no opening switchboards or appliances, no roof work. Fixed-wiring measurement belongs to qualified professionals under NR-10. Treat interval consumption data as personal data: store it privately and share only summaries with consent.

## Procedure

1. Bills: tabulate monthly kWh for twelve months; compute daily average by month and identify seasonal pattern. Note tariff and any demand charges.
2. Inventory: list appliances with nameplate watts, estimated hours/day, duty assumption, and estimated kWh/day. Sum the inventory estimate and compare with bill daily average; record the gap.
3. Plug-meter campaign: measure refrigerator for at least 3 full days (energy and elapsed time give average power and duty insight); washing machine over at least 3 complete cycles (kWh per cycle, programme noted); entertainment/computing cluster for 24 h including standby periods; one further suspected major load within meter rating. Record start/end energy and time for each.
4. Standby hunt: measure clusters in standby state; inventory always-on devices with estimated watts; compute annual standby energy and cost.
5. Profile sketch: from interview and measurements, construct a representative weekday profile by period (night, morning, solar hours, evening, late) with average kW and kWh per period, summing to bill daily average within stated residual.
6. Reconciliation: compare inventory sum, measured majors plus estimated minors, and bill total. State residual in kWh/day and percent; list candidate missing loads if residual exceeds about 15 percent.
7. Efficiency ranking: propose three measures with cost, life, expected saving, cost of saved energy, and payback at the household tariff. Rank them against each other; state what measurement would verify each saving.

## Observe and record

Monthly bill table; inventory with assumptions; plug-meter logs with durations; standby inventory; period profile; reconciliation residual; ranked measures; context notes (occupancy, weather, unusual events during the week).

## Expected results

Refrigerator average power typically 40–90 W depending on size, age, and ambient, giving roughly 1.0–2.2 kWh/day — well below nameplate-times-24. Washing machine commonly 0.3–0.9 kWh per cycle depending on programme temperature. Standby clusters often total 20–60 W, worth roughly 175–525 kWh/year. Inventory-first estimates commonly miss bill total by 10–30 percent until base/standby and water-heating loads are found. A residual under about 15 percent with named minor loads is a good first audit; larger residual is a finding, not a failure, provided it is reported and hunted.

## Troubleshooting

Meter resets or loses accumulation on power interruption: record readings daily. Refrigerator energy implausibly high: check door seals, ambient, duty near 100 percent, and whether measurement included defrost. Cluster measurement includes active use mixed with standby: separate periods by time log. Bill total far above inventory: hunt water heating, pumps, air conditioning hours, and always-on loads before questioning the bill. Seasonal mismatch: state campaign season beside every annualised figure.

## Harder variation

Repeat the campaign in a contrasting season or obtain utility interval data and construct hourly profiles for weekday/weekend; compute solar-hours load energy and maximum direct self-consumption fraction for a hypothetical array profile. Alternatively, verify one efficiency measure by before/after plug-meter measurement over matched periods, weather and usage noted.
