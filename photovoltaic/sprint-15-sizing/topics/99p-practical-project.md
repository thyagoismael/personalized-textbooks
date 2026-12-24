# Practical Project — PV-015 Sizing a Real System

Optional, not graded. Paper design only: no electrical connection, no roof climbing, no live circuits of any kind.

## Goal

Produce a complete written sizing design for a stated household load, with every assumption and margin shown, and test how sensitive the design is to its inputs.

## Physics

Energy balance E = P × PSH × PR; multiplicative loss budgeting; usable battery energy = nominal × DoD × inverter efficiency; autonomy = usable energy / essential daily load; cold-Voc and hot-Vmp string limits.

## Materials, cost and time

Notebook or spreadsheet, a calculator, and published solar-resource figures for a generic site (any public atlas values, cited in the design). Cost: R$ 0. Time: 2–3 hours.

## Safety

This is a paper exercise. Do not connect modules, batteries or inverters, do not climb on a roof to measure, and do not open any electrical panel. Measure roof area, if at all, from the ground or from plans. All installation work discussed in the design is for qualified professionals.

## Procedure

1. Invent or audit a household load list: each appliance, watts, hours per day, kWh/day; total daily energy and peak simultaneous power. Split essential and discretionary loads.
2. Choose a generic site PSH (annual and worst month) from a cited public source and state tilt/azimuth assumptions.
3. Build a loss budget factor by factor and multiply to PR, for grid mode and, if storage is included, storage mode.
4. Size the array, round to whole 550 Wp modules, and compute expected daily and annual delivery and roof area at 21% module efficiency plus gaps.
5. Choose inverter rating via DC/AC ratio; estimate peak AC power and clipping.
6. If backup is included, size the battery for a stated autonomy against the essential list, check inverter continuous and surge ratings against the essential peak and largest motor surge.
7. Check one string design: cold Voc against a stated inverter maximum, hot Vmp against a stated MPPT window, using module coefficients from Topic 6.
8. Write the one-paragraph design basis and an indicative budget in reais with dated, generic unit costs.
9. Sensitivity table: vary PSH ±10%, PR ±0.04, load +25%, battery ageing to 80%. Record delivery and autonomy in each case.

## What to observe

Which input the design is most sensitive to; where rounding to whole modules helps or hurts; how much of the budget is battery versus array; and whether the roof area or the load is the binding constraint.

## Expected results

A design that meets its stated promise on the design average, with margins quantified: for example delivery 0–15% above load when new, autonomy stated in essential days, string voltages inside limits at both temperature extremes, and a sensitivity table showing which assumption, if wrong, breaks the promise first.

## Troubleshooting

If delivery falls short, check units first (kWp × h = kWh), then whether losses were added instead of multiplied, then whether battery nominal capacity was mistaken for usable capacity. If string voltage exceeds the limit, shorten the string or split into two strings and recheck current. If the budget is dominated by battery, revisit the essential-load list before enlarging anything.

## Harder variation

Design the same household twice — grid-only and grid-plus-backup — and price the backup premium per hour of essential-load coverage. Then design a third variant, fully off-grid at worst-month PSH with two days autonomy, and compare cost per daily kWh across all three. State which design you would recommend under two different outage scenarios and why.
