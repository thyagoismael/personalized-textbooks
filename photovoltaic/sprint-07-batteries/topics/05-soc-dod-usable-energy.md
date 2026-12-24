# Topic 5 — State of Charge, Depth of Discharge, and Usable Energy

State of charge (SoC) is the fraction of capacity currently stored; depth of discharge (DoD) is the fraction removed. They sum to one only when both refer to the same capacity definition — a subtlety that matters when capacity itself depends on rate and age. If a battery is at 70 percent SoC, it has been discharged 30 percent from full. A cycle between 100 and 50 percent SoC is a 50 percent DoD cycle; a cycle between 80 and 30 percent is also 50 percent DoD but centred lower, which lead-acid tolerates worse because it spends its life partly sulfated.

## Measuring state of charge

Four methods exist, none perfect. Rested open-circuit voltage works for lead-acid (Topic 2) and poorly for LFP (Topic 3). Specific gravity works only for flooded lead-acid with accessible electrolyte. Coulomb counting integrates current and works for any chemistry but drifts, needing recalibration at known endpoints. Model-based estimators combine voltage, current, temperature, and a battery model, as in vehicle battery management systems; they are only as good as the model and sensors. In PV practice, a shunt-based coulomb counter with periodic full-charge synchronisation is the standard, and its displayed percentage should be read as an estimate with several percent uncertainty, not a gauge of record.

The synchronisation point matters. Many monitors declare "100 percent" when charging voltage and tail current criteria are met — for lead-acid, absorption voltage held until current falls to about 1–2 percent of capacity in amperes (for 200 Ah, 2–4 A). If the array rarely completes absorption in winter, the monitor may never synchronise and drift accumulates exactly when accurate knowledge matters most.

## Usable energy and the design window

Usable energy is nameplate energy multiplied by the allowed SoC window, corrected for rate, temperature, ageing, and conversion losses:

$$ E_{usable} ≈ V_{nom} × C_{Ah} × (SoC_{max} − SoC_{min}) × f_{rate} × f_{temp} × f_{age} × η_{inverter} $$

Each factor is at most one, and they multiply. A 48 V, 200 Ah lead-acid bank is 9.6 kWh nameplate. With a 100–50 percent window (0.5), rate factor 0.85, temperature factor 0.95, ageing factor 0.9, and inverter efficiency 0.92, usable AC energy is 9.6 × 0.5 × 0.85 × 0.95 × 0.9 × 0.92 ≈ 3.2 kWh — one third of the nameplate. The same arithmetic for LFP with a 95–10 percent window (0.85), rate factor 0.99, temperature 0.98, ageing 0.9, inverter 0.92 gives 9.6 × 0.85 × 0.99 × 0.98 × 0.9 × 0.92 ≈ 6.6 kWh, double. Most "the battery is too small" complaints are this multiplication discovered after purchase.

Autonomy follows directly: autonomy days = usable energy / daily load energy. A 3.2 kWh usable bank serving a 2 kWh/day critical load gives 1.6 days without sun. Whether that suffices is a reliability decision, not a physics fact; it depends on cloudy-spell statistics and the cost of failure.

## Depth of discharge versus cycle life

Cycle life falls steeply, roughly exponentially, with DoD for lead-acid, and more gently for LFP. Representative teaching figures for deep-cycle flooded lead-acid: about 3000 cycles at 20 percent DoD, 1500 at 30 percent, 800 at 50 percent, 400 at 80 percent. Lifetime charge throughput is cycles × DoD: 3000 × 0.2 = 600, 1500 × 0.3 = 450, 800 × 0.5 = 400, 400 × 0.8 = 320 equivalent full cycles. Shallow cycling extracts more total energy over life, but needs a bigger, costlier bank for the same nightly energy, and calendar ageing eventually caps the benefit: a bank cycled at 20 percent DoD for 3000 cycles needs over eight years of nightly use, by which time corrosion and water loss may end its life anyway. The economic optimum balances bank size against replacement frequency, and for lead-acid usually sits near 30–50 percent maximum DoD.

For LFP, representative figures are 6000+ cycles at 80 percent DoD and perhaps 3000 at 100 percent, with throughput still favouring moderate depth but weakly. The binding constraint is often calendar life of 10–15 years. Designing LFP to an 80–90 percent window is therefore normal, while designing lead-acid to 80 percent is a decision to replace it soon.

Partial-state-of-charge operation deserves special mention. PV batteries in cloudy weeks may hover between 40 and 70 percent SoC for days. LFP tolerates this well. Lead-acid sulfates progressively unless it regularly reaches true full charge; systems that chronically undercharge lead-acid — undersized array, oversized bank, winter deficit — kill banks in a year or two regardless of DoD statistics. The array-to-battery ratio must be large enough to finish absorption on a normal sunny day, a constraint revisited in charge-controller and sizing topics.

A related distinction is between energy capacity and charge capacity as the battery ages. Ampere-hour capacity and watt-hour capacity fade together roughly, but rising internal resistance means a growing share of the remaining energy is lost as heat at high currents, so usable energy at the load falls faster than a low-rate capacity test suggests. Reserve margins should therefore be checked at the actual discharge rate. Designers also separate the normal operating window from emergency reserve: a system may cycle daily between 90 and 30 percent SoC yet permit discharge to 15 percent during rare outages, accepting accelerated ageing on those few occasions in exchange for keeping critical loads alive. Stating both windows explicitly — routine and emergency — prevents the emergency depth from silently becoming the routine one.

> **Misconception:** Depth of discharge and state of charge are interchangeable, and a bigger bank always lasts proportionally longer. A 50 percent DoD cycle from full and one centred at half charge stress lead-acid very differently. And doubling bank size to halve DoD does not double life indefinitely: calendar ageing, sulfation from incomplete charging, and self-discharge take over, while the larger bank needs a larger array to ever reach full charge.

## Worked examples

**Example 1 — Usable energy with corrections.** A 24 V, 300 Ah lead-acid bank: nameplate 7.2 kWh. Window 0.5, rate factor 0.9, ageing 0.85, inverter 0.9. Usable AC ≈ 7.2 × 0.5 × 0.9 × 0.85 × 0.9 ≈ 2.48 kWh. Serving a 1.5 kWh/day load gives about 1.65 days autonomy.

**Example 2 — Throughput optimum.** Nightly need is 2 kWh usable. Option A: 4 kWh nameplate lead-acid at 50 percent DoD, 800 cycles, lifetime delivered ≈ 2 × 800 = 1600 kWh. Option B: 6.7 kWh nameplate at 30 percent DoD, 1500 cycles, lifetime ≈ 3000 kWh. Option B costs about 1.67 times more initially and delivers 1.875 times the lifetime energy — slightly cheaper per delivered kilowatt-hour before discounting, and fewer replacements.

**Example 3 — Coulomb counter synchronisation.** A 200 Ah bank's monitor synchronises at absorption voltage with tail current below 2 percent of capacity: 0.02 × 200 = 4 A. If loads keep net charging current above 4 A all afternoon, synchronisation never triggers even though the battery is effectively full, and the displayed SoC keeps drifting.

## Exercises

1. A battery cycles between 90 and 35 percent SoC. State the DoD and the SoC window width. If nameplate is 10 kWh, how much energy per cycle before losses?
2. A 51.2 V, 150 Ah LFP battery, window 95–15 percent, inverter efficiency 0.93. Find usable AC energy.
3. Usable energy is 4 kWh, critical load 1.2 kWh/day. Find autonomy. What usable energy gives 3 days?
4. Using the lead-acid cycle figures in the text, compute equivalent full cycles at 20, 50, and 80 percent DoD and comment.
5. A monitor has a current offset of 0.2 A and synchronises monthly. Worst-case SoC error on a 400 Ah bank just before synchronisation?
6. A bank must deliver 6 kWh usable AC. LFP window 0.85, combined other factors 0.85. Find required nameplate energy and ampere-hours at 51.2 V.

## Solutions

1. DoD = 55 percent; window 0.55; energy ≈ 5.5 kWh per cycle before losses.
2. Nameplate = 51.2 × 150 = 7680 Wh. Usable AC = 7680 × 0.80 × 0.93 ≈ 5714 Wh ≈ 5.7 kWh.
3. Autonomy = 4/1.2 ≈ 3.3 days. Three days needs 3.6 kWh usable — already satisfied; note this assumes no solar input at all.
4. 3000 × 0.2 = 600; 800 × 0.5 = 400; 400 × 0.8 = 320 equivalent full cycles. Shallower cycling yields more lifetime throughput, with diminishing returns and calendar-ageing limits.
5. Error charge = 0.2 × 24 × 30 = 144 Ah, which is 36 percent of 400 Ah — synchronisation criteria and sensor quality are not details.
6. Nameplate = 6/(0.85 × 0.85) ≈ 8.3 kWh. Ampere-hours = 8300/51.2 ≈ 162 Ah, so a 200 Ah unit gives margin.

## Essay prompts

1. Build the full correction chain from nameplate kilowatt-hours to usable AC energy for lead-acid and LFP banks of equal nameplate, and explain each factor's origin. Which factors can design control, and which are physics?
2. Discuss depth of discharge as an economic variable: cycle life, throughput, bank size, array size, calendar ageing, and partial-state-of-charge operation. Where is the optimum for each chemistry, and what moves it?
