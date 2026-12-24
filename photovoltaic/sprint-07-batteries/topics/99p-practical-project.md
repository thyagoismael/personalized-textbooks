# Practical Project — PV-007 Batteries and Electrochemistry

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Measure a small battery's rested voltage, voltage sag under known loads, internal resistance, and delivered ampere-hours during a controlled partial discharge, and compare the results with Topics 1, 4, and 8.

## Physics used

Terminal voltage V = E_{oc} − I R_{int} − η; charge Q = ∫I dt; energy E = ∫V I dt; capacity depends on rate and cutoff. A load-step measurement gives R_{int} ≈ ΔV/ΔI.

## Materials

One small sealed 12 V lead-acid battery (7–12 Ah) or a 12.8 V LFP battery with built-in protection; a suitable low-voltage charger for that chemistry; multimeter; resistive loads such as 12 V lamps or power resistors totalling roughly 1 A, 2 A, and 4 A; inline fuse (5 A) and holder; insulated leads with clips; notebook or spreadsheet; thermometer if available.

## Estimated cost and time

About R$ 150–350 if the battery and charger must be bought; under R$ 60 for fuse, leads, and lamps if a battery is already available. Two sessions: 1 hour setup and load steps, plus a discharge run of 2–4 hours with periodic readings.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY: 12 V-class battery, no mains wiring, no inverter, no household circuits. Fit the 5 A fuse in series at the battery terminal before connecting any load. Never short the battery, never bypass lithium protection, and stop if the battery, leads, or load become hot, swell, smell, or vent. Do not discharge lead-acid below 11.8 V under load in this project, and recharge it fully the same day to avoid sulfation. Keep sparks and flames away; charge in a ventilated place. Eye protection when handling lead-acid batteries. Larger banks and installation work belong with qualified professionals under NR-10.

## Procedure

1. Charge the battery fully with its correct charger, then rest it disconnected for at least 2 hours. Record rested voltage and temperature.
2. Connect the fuse, then the smallest load. Record voltage and current after 30 seconds and after 5 minutes. Disconnect and let the battery rest 10 minutes; record recovered voltage.
3. Repeat with the larger loads, resting between steps. Keep each step short so total charge removed stays under about 15 percent of capacity.
4. Compute R_{int} from each load step, ΔV/ΔI, using rested voltage before the step and loaded voltage at 30 seconds.
5. Recharge fully and rest again. Then discharge at a steady moderate load near C/10 (about 1 A for a 10 Ah battery), recording voltage and current every 15 minutes, until loaded voltage reaches 11.8 V (lead-acid) or the protection or 12.0 V cutoff is reached (LFP), whichever comes first. Stop earlier if anything heats.
6. Integrate current over time for ampere-hours delivered and voltage × current over time for watt-hours. Recharge fully immediately afterwards.

## What to observe and record

Rested voltage before and after each step; loaded voltage at 30 s and 5 min; currents; recovery behaviour; discharge curve of voltage against ampere-hours removed; temperature; any heating, odour, or unexpected cutoff.

## Expected results

A charged 12 V lead-acid battery rests near 12.6–12.8 V; LFP near 13.3–13.6 V depending on charge settings. Sag of a few tenths of a volt at several amperes, giving R_{int} of order 20–80 mΩ for a small battery including leads. Voltage recovers most of the sag within minutes of disconnecting. Delivered charge to the conservative cutoff will be well under nameplate capacity, illustrating the usable-window correction.

## Troubleshooting

No load current: check fuse, clip contact, and polarity. Voltage collapses immediately: battery discharged, aged, or load far larger than intended; disconnect and recharge. Readings jump: poor clip contact; clean and re-seat terminals with power disconnected. Charger never finishes: wrong chemistry setting or failing battery; stop and check the manual.

## Harder variation

Repeat the discharge at roughly C/20 and C/5 on separate days, recharging fully between runs, and estimate a Peukert exponent from the two delivered capacities. Keep the same conservative cutoff and fuse limits.
