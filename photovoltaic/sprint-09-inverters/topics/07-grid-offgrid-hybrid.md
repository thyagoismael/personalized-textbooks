# Topic 7 — Grid-Tie, Off-Grid, and Hybrid Inverters

The same bridge hardware behaves as three different machines depending on what sets voltage and frequency. A grid-tie inverter follows the grid, injecting current. An off-grid inverter forms the grid, setting voltage and frequency for its loads. A hybrid does both, switching roles as grid presence and settings dictate. The distinction governs protection, sizing, behaviour during outages, and what happens when the sun shines but loads are small.

## Grid-following (grid-tie) operation

A grid-tie inverter synchronises to grid voltage via a phase-locked loop, then injects sinusoidal current in phase with voltage for unity power factor, or at a commanded phase for reactive-power support. It is a current source: the grid, with its low impedance, sets voltage. Maximum-power tracking extracts array energy; if grid voltage or frequency leaves permitted windows, the inverter disconnects within specified times. It cannot operate alone — by design and by anti-islanding requirement (Topic 8) — so a plain grid-tie system provides no power during an outage, however bright the sun. That surprise motivates hybrid and backup systems.

Grid codes increasingly require grid-support functions: reactive power as function of voltage, active-power reduction at high frequency, fault ride-through for brief disturbances, and ramp-rate limits. The inverter becomes a controllable grid asset rather than a passive injector. Certification to local standards — in Brazil, INMETRO certification and utility connection rules under ANEEL regulation — is mandatory for legal grid connection; uncertified equipment must not be connected.

## Grid-forming (off-grid) operation

An off-grid inverter sets voltage magnitude and frequency, supplying whatever current loads demand up to its limits. It must start motors, tolerate non-linear load currents, limit short-circuit current safely, and regulate voltage through load steps. Energy balance is unforgiving: array plus battery must meet loads at every instant, and the inverter's low-battery cutoff is the last protection against deep discharge. Frequency and voltage quality are the inverter's own product; parallel units share load by droop or communication. Generator integration adds AC input for charging and load support, with transfer switching and generator start control.

Sizing follows load, as Topic 6 established, and reliability dominates: overload or battery exhaustion means loss of supply. Critical-load separation — essential circuits on the inverter, heavy discretionary loads elsewhere — reduces required capacity and battery drain.

## Hybrid operation and backup

A hybrid inverter grid-follows while grid is present, charging and discharging battery by schedule or self-consumption logic, and grid-forms for backup loads when grid fails, transferring within milliseconds to tens of milliseconds depending on design. Whole-home backup requires inverter capacity for all loads and careful load management; critical-loads panels back up a subset. Transfer time matters for sensitive electronics; uninterruptible-power-supply-grade transfer under 10–20 ms keeps most equipment running, slower transfer may reboot computers.

Energy management modes include self-consumption (store surplus, discharge to loads), time-of-use arbitrage (charge off-peak, discharge peak, where tariffs reward it), backup reserve (hold battery charge against outage), and export limiting. Modes conflict: a battery held full for backup cannot absorb midday surplus; a battery cycled daily for savings may be empty when outage comes. Settings express priorities, and honest design states them.

Brazilian context: residential supply is commonly 127/220 V single or two-phase, or 220/380 V three-phase depending on region and utility. Inverter voltage, phase configuration, and certification must match the local supply and utility requirements; generic design in this course uses 127/220 V examples without replacing utility rules.

Virtual power plants aggregate hybrid inverters into dispatchable fleets, charging and discharging thousands of home batteries under aggregator control for grid services. The individual inverter's grid-support functions — reactive power, frequency response, export limiting — become fleet capabilities, and communication security and owner override rights become design questions. The boundary between appliance and grid infrastructure dissolves, with certification and market rules following.

Off-grid systems at village scale form microgrids: multiple grid-forming inverters, battery storage, solar and possibly diesel generation, sharing load by droop control and energy management. The single-house hybrid is the same architecture at smallest scale, which is why concepts transfer: formation, sharing, protection, and energy balance under uncertainty.

Regulatory categories lag technology. A hybrid inverter may be generator, load, storage, and backup supply within one day, and connection rules, metering, and tariffs must classify each flow. Designers verify current utility and national requirements for the specific operating modes enabled, rather than assuming a certified box implies a permitted configuration.

Metering arrangement decides what modes earn or save money, so tariff and compensation rules belong in hybrid design alongside electrical ratings.

Owner understanding is part of the design: mode settings, backup limits, and expected outage behaviour should be explained and labelled, because a hybrid system operated against its design intent disappoints however good the hardware is. Commissioning includes demonstrating transfer to backup under load, verifying which circuits remain live, and recording the result for the owner and future maintainers.

> **Misconception:** A grid-tie system keeps working in a blackout because the panels still generate, and a hybrid's battery automatically backs up the whole house. Grid-tie inverters must shut down without grid reference; hybrids back up only loads wired to their backup output, within inverter and battery limits. Outage behaviour is an architecture and wiring decision made before the outage.

## Worked examples

**Example 1 — Outage energy.** Hybrid battery usable 8 kWh, backup loads average 600 W, inverter efficiency 94 percent. Runtime without sun ≈ 8 × 0.94/0.6 ≈ 12.5 hours. With array producing average 1.5 kW through the outage day, loads plus charging are covered and runtime extends indefinitely in energy terms, subject to peaks.

**Example 2 — Self-consumption shift.** Household uses 18 kWh/day, array generates 20 kWh, direct self-consumption without battery 7 kWh, export 13 kWh, import 11 kWh. Battery stores 8 kWh of surplus at 88 percent round-trip, delivering about 7 kWh to evening loads. Import falls to about 4 kWh, export to 5 kWh. Self-consumption rises from 39 to about 78 percent of generation.

**Example 3 — Transfer and load step.** Backup output rated 5 kW; grid fails while loads draw 6.5 kW including a water heater. Inverter overloads and shuts down backup output unless load shedding disconnects the heater. Whole-home backup without load management fails exactly when most wanted; critical-load separation or smart shedding is the remedy.

## Exercises

1. Battery usable 10 kWh, backup load 800 W average, inverter efficiency 93 percent. Runtime without sun? With 1 kW average solar contribution?
2. Array generates 24 kWh/day, direct use 8 kWh, battery stores 10 kWh surplus at 90 percent round-trip. Find export, battery delivery, and self-consumption percentage.
3. Grid-tie inverter injects 5 kW at 220 V, unity power factor. Find current. At power factor 0.9 delivering 5 kW active, find current and reactive power.
4. Hybrid backup rating 6 kW, critical loads peak 4.2 kW, motor surge adds 3 kW for 2 s. Surge rating 9 kW. Assess.
5. Time-of-use: charge 10 kWh off-peak at R$ 0.60/kWh, discharge delivering 8.8 kWh at peak value R$ 1.40/kWh. Find gross daily saving before battery wear cost.
6. Explain why a grid-following inverter cannot simply keep supplying a house during outage by holding its last voltage reference. Name the safety issue.

## Solutions

1. Runtime = 10 × 0.93/0.8 ≈ 11.6 hours. With 1 kW solar exceeding 0.8 kW load, battery charges on average; runtime extends through daylight, limited by night hours and peaks.
2. Export = 24 − 8 − 10 = 6 kWh. Battery delivers 9 kWh. Self-consumption = (8 + 9)/24 ≈ 71 percent.
3. Current = 5000/220 ≈ 22.7 A. At PF 0.9, apparent power = 5.56 kVA, current ≈ 25.3 A, reactive power = √(5.56² − 5²) ≈ 2.42 kvar.
4. Peak demand with surge ≈ 7.2 kW, within 9 kW surge and above 6 kW continuous only briefly: acceptable if surge duration rating covers 2 s.
5. Cost 10 × 0.60 = R$ 6.00; value 8.8 × 1.40 = R$ 12.32; gross saving R$ 6.32/day before wear, which may consume much of it.
6. Without grid reference, voltage and frequency drift, loads and generation rarely balance, and energising a supposedly dead network endangers line workers and equipment — the islanding hazard. Certified anti-islanding shutdown is mandatory.

## Essay prompts

1. Grid-following, grid-forming, and hybrid operation: control objectives, protection, sizing logic, and outage behaviour. Why does plain grid-tie provide no backup?
2. Hybrid energy-management modes conflict. Analyse self-consumption, backup reserve, arbitrage, and export limiting with an energy-flow example and stated priorities.
