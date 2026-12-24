# Practical Project — PV-013 Architecture Energy-Flow Simulation on Paper and Spreadsheet

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Simulate one day of energy flows for grid-tie, hybrid, and off-grid architectures serving the same load with the same array, using a spreadsheet or hand calculation, and reconcile every flow with the interval identity. No electrical hardware is involved.

## Physics used

Interval balance: generation + import + battery discharge = load + export + battery charge + losses. Self-consumption and self-sufficiency ratios. Battery usable energy, round-trip efficiency, reserve. Curtailment when battery is full and export is limited or absent.

## Materials

Spreadsheet software or paper and calculator; the hourly profiles below (teaching values, or substitute measured profiles if available from monitoring data already in hand). No purchases, no wiring, no roof access.

## Estimated cost and time

R$0. Time: 1.5–2.5 hours including checking identities.

## Safety limits

Desk work only. LOW-VOLTAGE / NO-HARDWARE project: no mains, no battery terminals, no roof work, no opening equipment. If measured profiles are used, take them from existing monitoring exports or plug-in meter readings already collected safely; do not install measurement equipment in fixed wiring for this project — such work belongs to qualified professionals under NR-10.

## Procedure

1. Use these hourly teaching values (kW average for the hour, hours 0–23). Load: night 0.25 kW (0–5), morning 1.2 kW (6–8), daytime 0.6 kW (9–16), evening 1.8 kW (17–21), late 0.5 kW (22–23). Array generation: zero at night, then 0.3, 0.9, 1.8, 2.8, 3.6, 4.1, 4.3, 4.0, 3.2, 2.2, 1.2, 0.4 kW for hours 6–17 respectively, zero after. Compute daily load energy and generation energy.
2. Grid-tie case: for each hour compute self-consumption (minimum of generation and load), export, and import. Sum the day; compute self-consumption fraction and self-sufficiency.
3. Hybrid case: battery usable 8 kWh, round-trip efficiency 88 percent applied on discharge accounting (charge stored fully, delivered energy reduced), initial state of charge 2 kWh, reserve floor 1.6 kWh (20 percent) not used for daily shifting. Dispatch rule: surplus charges battery first, then exports; deficit discharges battery to reserve floor, then imports. Simulate hour by hour, tracking state of charge.
4. Off-grid case: same battery without reserve floor, no import/export; surplus beyond full battery is curtailed, deficit beyond empty battery is unserved energy. Record curtailed and unserved totals.
5. Reconcile each case with the flow identity over the day. Any imbalance is an arithmetic error to find, not a physical effect.
6. Value the grid-tie and hybrid days at generic prices: import R$0.90/kWh, export R$0.45/kWh. Compare daily energy cost and state what annualising a single day would wrongly assume.

## Observe and record

Daily energies by flow for three architectures; battery state-of-charge trajectory; curtailed and unserved energy off-grid; self-consumption and self-sufficiency; daily cost comparison; assumptions list.

## Expected results

Load energy: night 6 × 0.25 = 1.5, morning 3 × 1.2 = 3.6, daytime 8 × 0.6 = 4.8, evening 5 × 1.8 = 9.0, late 2 × 0.5 = 1.0; total 19.9 kWh. Generation sum hours 6–17: 0.3+0.9+1.8+2.8+3.6+4.1+4.3+4.0+3.2+2.2+1.2+0.4 = 28.8 kWh. Grid-tie self-consumption is limited by daytime load, so export is large (roughly 17–19 kWh) and evening import substantial despite generation exceeding load. Hybrid shifts several kilowatt-hours to evening, cutting import and export, limited by 8 kWh usable and reserve. Off-grid shows both curtailment at midday (battery full) and unserved evening energy if battery empties — the signature of architecture mismatch to load timing. Exact figures depend on hour-boundary conventions; identities must close regardless.

## Troubleshooting

Identity does not close: battery charge/discharge double-counted, efficiency applied twice, or state-of-charge change over the day omitted from the balance. Battery exceeds capacity or below floor: dispatch rule order wrong in surplus/deficit hours. Results look too favourable: initial state of charge gifted energy that the day did not generate — account for start/end state difference. Spreadsheet circularity: state of charge must reference previous hour only.

## Harder variation

Repeat with a winter generation profile scaled to 55 percent and evening load raised 20 percent; then add flexible water heating absorbing up to 2 kW of surplus for 3 kWh/day in the hybrid case. Compare which measure — battery, flexible load, or larger array — most reduces import per real of generic cost, stating cost assumptions explicitly.
