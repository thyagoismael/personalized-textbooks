# Practical Project — PV-023 BMS Behaviour Observation on a Small Protected Pack (or Simulation)

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Observe how a small, factory-protected battery pack behaves through charge and discharge — voltage curve, SOC indication if provided, charge termination, and low-voltage cut-off — or simulate the same behaviour in a spreadsheet if no suitable pack is available. The deliverable is a logged curve and an estimation-error discussion, not a modified battery.

## Physics used

SOC change = ampere-hours throughput ÷ capacity; terminal voltage = open-circuit voltage ± I×R_internal; lithium iron phosphate OCV is flat mid-range and steep at the ends, so voltage is weak mid-range SOC evidence; coulomb counting drifts with sensor bias; usable energy = nominal × DoD window × efficiency. Protection thresholds are set by the manufacturer and are observed, never adjusted.

## Materials

Option A: a small factory-sealed protected pack with its specified charger and a modest resistive or electronic load within its ratings (for example a USB power bank with a USB load, or a small sealed lead-acid battery with its charger and a lamp load), plus multimeter and notebook/spreadsheet. Option B: spreadsheet only. Generic teaching cost R$ 0–200 if a power bank and USB meter are bought; use what exists.

## Estimated cost and time

R$ 0–200 depending on existing equipment; 2–4 hours spread over charge/discharge cycles, or 2 hours for the simulation.

## Safety limits

LOW-VOLTAGE ONLY, sealed equipment only: do not open any battery or power bank, do not build packs from loose cells, do not bypass or test protection by short-circuiting, do not charge with anything but the specified charger, and stop immediately if the pack swells, overheats, smells, or is damaged — isolate it away from flammables and seek professional disposal advice. Keep loads within ratings, supervise charging, and never leave charging unattended. No mains wiring; plug-in chargers used as designed only.

## Procedure

1. Record pack nameplate: chemistry if stated, nominal voltage, capacity (Ah or Wh), charger specification, load rating. Compute nominal energy and predict usable energy with stated DoD/efficiency assumptions.
2. Charge fully with the specified charger, logging time and, where the equipment provides it, SOC indication or terminal voltage at intervals. Note how charge current or indication behaves near full (taper/termination).
3. Discharge through the rated load, logging time, voltage, and current if measurable externally (for example a USB meter in line, used as designed). Continue only until the pack's own low-voltage cut-off or indicated empty — the protection deciding is the observation.
4. Compute ampere-hours and watt-hours delivered by summing current × time intervals; compare with nameplate and with your usable-energy prediction. Plot voltage against cumulative ampere-hours and mark the flat and steep regions.
5. Estimation discussion: where would voltage alone have misjudged SOC? How large would a 2% current-measurement bias make the coulomb-count error over the discharge?
6. Simulation alternative: model OCV(SOC) with a flat mid-range curve, add I×R drop, integrate a load profile, and reproduce steps 4–5 numerically.

## Observe and record

Charge and discharge logs, voltage-versus-charge plot, delivered Ah/Wh versus nameplate, cut-off behaviour, temperature by touch category, and estimation-error calculations. Note every quantity the sealed equipment would not let you observe — that opacity is itself a BMS lesson.

## Expected results

Delivered energy below nameplate by DoD window and efficiency; voltage flat through mid-discharge (especially lithium iron phosphate) and falling steeply near empty; charge taper near full; cut-off occurring at a repeatable voltage. SOC indication, if present, moves more smoothly than voltage — evidence of coulomb counting with anchors.

## Troubleshooting

Load stops early: protection cut-off, load exceeding rating, or cable voltage drop — check ratings and record which. Voltage rebounds after load removal: internal-resistance drop disappearing, not recovered capacity. Capacity far below prediction: ageing, temperature, high discharge rate, or optimistic nameplate — quantify each candidate before concluding.

## Harder variation

Repeat discharge at a second, lower load current and compare delivered energy and voltage sag, estimating internal resistance from ΔV/ΔI at matched SOC. Discuss what resistance growth would do to surge capability as SOH declines.
