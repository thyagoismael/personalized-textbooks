# Topic 3 — Lithium-Ion and Lithium Iron Phosphate

Lithium-ion batteries store energy by moving lithium ions between two host materials rather than by converting electrodes into new compounds. On discharge, lithium leaves the negative electrode (usually graphite), crosses the electrolyte as Li^{+}, and inserts into the positive electrode; electrons take the external circuit. Charging reverses the shuttle. Because the hosts change volume only modestly and the electrolyte is not a reactant, the process is highly reversible — thousands of cycles — provided voltage, current, and temperature stay inside strict limits.

## Chemistries within the family

The positive-electrode material names the chemistry. Lithium cobalt oxide and nickel-manganese-cobalt (NMC) cells run at about 3.7 V nominal, store 150–260 Wh/kg, and dominate phones and electric vehicles. Their weakness is thermal stability: if overheated, overcharged, or damaged, the cathode can release oxygen and drive thermal runaway, a self-heating fire that is hard to extinguish. Lithium iron phosphate (LFP, LiFePO_{4}) runs at about 3.2 V nominal, stores roughly 90–160 Wh/kg at cell level, and is the standard choice for stationary PV storage. The phosphate bond holds its oxygen far more tightly, so LFP cells tolerate abuse that would ignite NMC, and they deliver several thousand cycles. The price is lower energy density and a very flat voltage curve, discussed below. Lithium titanate offers extreme cycle life and fast charging at 2.4 V nominal but costs more per kilowatt-hour; it appears in specialised applications rather than rooftop storage.

Cell formats are cylindrical (for example 18650 and 32700 sizes), prismatic (rectangular cans), and pouch. Stationary batteries increasingly use large prismatic LFP cells of 100–300 Ah. Four LFP cells in series give 12.8 V nominal, eight give 25.6 V, and sixteen give 51.2 V — the "12 V", "24 V", and "48 V" lithium replacements. Maximum charge voltage is typically 3.65 V per cell, so a 12.8 V battery charges to at most 14.6 V; the recommended absorption is often 3.45–3.55 V per cell (13.8–14.2 V), since the last few percent of capacity costs disproportionate stress. Discharge cutoff is around 2.5–3.0 V per cell depending on the manufacturer; a battery management system (BMS) enforces these limits per cell, not just for the whole pack.

## The flat voltage curve problem

LFP voltage barely moves across the middle of the charge range: roughly 3.30 V at rest from 20 to 80 percent state of charge, rising steeply only near full and falling steeply near empty. A rested-voltage reading therefore cannot distinguish 30 percent from 70 percent. State of charge must be estimated by coulomb counting — integrating current over time — corrected occasionally at the steep ends of the curve. Coulomb counters drift with sensor offset: a 0.1 A offset integrated over 30 days is 0.1 × 24 × 30 = 72 Ah of phantom charge, comparable to a whole small battery. Good systems recalibrate at full charge, which is one reason lithium batteries still benefit from occasional complete charges despite having no sulfation-like memory effect.

The flat curve has a second consequence: paralleling or series-connecting cells and packs is unforgiving. Two LFP packs at 3.30 V and 3.32 V per cell may differ greatly in state of charge, and connecting them in parallel drives a large equalising current through low internal resistances. Manufacturers specify matching state of charge before paralleling, and a BMS per pack.

## Performance numbers

Round-trip energy efficiency for LFP is typically 92–96 percent at moderate rates, against 75–85 percent for lead-acid. Usable depth of discharge is routinely 80–90 percent of nameplate, against about 50 percent for lead-acid, so a 12.8 V, 100 Ah LFP battery (1.28 kWh nameplate) delivers about 1.15 kWh usable, roughly double a 12 V, 100 Ah lead-acid battery's 0.6 kWh. Cycle life at 80 percent depth of discharge is commonly rated 3000–6000 cycles to 80 percent remaining capacity — 8 to 16 years of nightly cycling, at which point calendar ageing, not cycling, may dominate. Self-discharge is low, around 1–3 percent per month including BMS consumption. Charge acceptance is high: 0.5C charging (50 A into 100 Ah) is routine, where lead-acid prefers about 0.1–0.2C in absorption.

Limits matter as much as capabilities. Charging LFP below 0 °C plates metallic lithium onto the graphite anode, permanently losing capacity and creating a safety hazard; BMS units block or heat below freezing. Sustained operation above about 45 °C accelerates ageing sharply. Overcharge beyond 3.65 V per cell decomposes electrolyte and can vent flammable gas. These are enforced by electronics, which means the BMS is part of the battery, not an accessory: its current rating, low-temperature cutoff, and balancing function belong in any specification. Passive balancing bleeds charge from high cells through resistors, typically at 50–200 mA, adequate only if cells start well matched.

A useful mental model is two shelves at slightly different heights. Lithium ions occupy sites in the graphite anode when charged and sites in the iron-phosphate cathode when discharged, and the voltage is the energy difference per ion between the shelves, divided by the elementary charge. Because both hosts have many similar sites, that difference stays nearly constant until one shelf is almost full or almost empty, which is exactly the flat curve with steep ends. The model also explains the strict voltage ceiling: pushing ions onto an already full shelf forces side reactions with the electrolyte instead of storage, generating gas and heat. Capacity fade then has two distinct forms — loss of cyclable lithium to surface films, and loss of host sites themselves — which age the battery in measurably different ways.

> **Misconception:** Lithium batteries are drop-in replacements that need no changes, and their voltage shows how full they are. The voltage curve is too flat for that, charge voltages and float behaviour differ from lead-acid profiles, low-temperature charging must be blocked, and a lead-acid equalisation charge applied to LFP would drive cells far beyond 3.65 V and destroy or ignite the pack. Compatibility is a settings and BMS question, not a terminal-shape question.

## Worked examples

**Example 1 — Usable energy comparison.** LFP: 51.2 V, 100 Ah, 90 percent usable: 51.2 × 100 × 0.90 ≈ 4608 Wh. Lead-acid: 48 V, 100 Ah, 50 percent usable: 48 × 100 × 0.50 = 2400 Wh. Same ampere-hour label, nearly double the usable energy; matching the LFP usable energy with lead-acid needs about 192 Ah nameplate.

**Example 2 — Coulomb-counting drift.** A current sensor has a +50 mA offset. Over 14 days the integrated error is 0.05 × 24 × 14 = 16.8 Ah. On a 100 Ah battery that is a 17 percent state-of-charge error if never recalibrated at a known full or empty point.

**Example 3 — Lifetime delivered energy.** An LFP battery delivers 4.6 kWh usable per cycle for 4000 cycles: total ≈ 18 400 kWh. A lead-acid bank delivering 2.4 kWh for 800 cycles gives 1920 kWh per bank, so about ten lead-acid banks match one LFP bank's lifetime throughput — the correct denominator for cost-per-kilowatt-hour comparisons, before discounting and price changes.

## Exercises

1. A 25.6 V LFP battery (8 cells) has maximum cell voltage 3.65 V and recommended absorption 3.50 V per cell. Find both pack voltages.
2. A 12.8 V, 200 Ah LFP battery is used between 10 and 95 percent state of charge. Find usable ampere-hours and kilowatt-hours.
3. Round-trip efficiency is 95 percent. How much energy must the array supply to deliver 5 kWh from storage nightly, and how much is lost as heat?
4. A BMS balances at 100 mA. One cell in a 100 Ah pack is 2 Ah ahead of the others. How long must balancing run to remove the excess, ignoring charge current?
5. Two 12.8 V packs differ by 0.4 V and are paralleled through total loop resistance 20 mΩ. Find the initial equalising current.
6. An LFP battery is rated 5000 cycles at 80 percent depth of discharge, 10 kWh nameplate. Estimate lifetime delivered energy. Compare with a lead-acid bank of the same nameplate at 50 percent depth and 1000 cycles.

## Solutions

1. Maximum = 8 × 3.65 = 29.2 V; absorption = 8 × 3.50 = 28.0 V.
2. Usable fraction 85 percent: 0.85 × 200 = 170 Ah; energy ≈ 12.8 × 170 ≈ 2176 Wh ≈ 2.18 kWh.
3. Input = 5/0.95 ≈ 5.26 kWh; loss ≈ 0.26 kWh per night.
4. Time = 2 Ah/0.1 A = 20 hours of balancing — which is why badly matched cells cannot be fixed by small passive balancers quickly.
5. I = 0.4/0.020 = 20 A, flowing until voltages converge; with flatter curves the charge transferred can be large.
6. LFP: 10 × 0.8 × 5000 = 40 000 kWh. Lead-acid: 10 × 0.5 × 1000 = 5000 kWh, one eighth as much.

## Essay prompts

1. Compare LFP and lead-acid for stationary PV storage across usable energy, efficiency, cycle life, temperature limits, maintenance, and failure modes. Under what conditions does lead-acid still win?
2. Explain why LFP state of charge cannot be read from voltage, how coulomb counting works, how it drifts, and how a BMS combines limits, balancing, and estimation into one safety-critical device.
