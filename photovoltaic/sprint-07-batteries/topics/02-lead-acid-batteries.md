# Topic 2 — Lead-Acid Batteries

Lead-acid is the oldest rechargeable chemistry still in mass production, invented in 1859, and it remains common in photovoltaic (PV) storage because it is cheap per nameplate kilowatt-hour, tolerant of crude charging, and available everywhere. Its weaknesses — weight, limited usable depth of discharge, and sensitivity to being left discharged — follow directly from its chemistry, so the chemistry is worth understanding rather than memorising rules.

## The reaction

On discharge, both electrodes convert to lead sulfate:

- Negative: Pb + HSO_{4}^{-} → PbSO_{4} + H^{+} + 2e^{-}
- Positive: PbO_{2} + HSO_{4}^{-} + 3H^{+} + 2e^{-} → PbSO_{4} + 2H_{2}O
- Overall: Pb + PbO_{2} + 2H_{2}SO_{4} → 2PbSO_{4} + 2H_{2}O

Sulfuric acid is a reactant. A fully charged cell has electrolyte specific gravity around 1.265–1.285; fully discharged, around 1.10–1.12. Because acid concentration and open-circuit voltage move together, rested voltage indicates state of charge: roughly 12.70 V full, 12.50 V at 75 percent, 12.30 V at 50 percent, 12.10 V at 25 percent, and 11.90 V empty for a 12 V battery at 25 °C. These are teaching values; manufacturers' tables differ by a few hundredths of a volt, and voltage must be measured after several hours of rest, since a recently charged battery carries a surface charge that inflates the reading.

Charging reverses the reaction, but only up to a point. As the battery approaches full charge, an increasing share of the current electrolyses water instead: 2H_{2}O → 2H_{2} + O_{2}. This gassing begins around 2.35–2.40 V per cell (14.1–14.4 V for 12 V) at 25 °C and grows rapidly with voltage. In a flooded battery the lost water can be replaced; the evolved hydrogen is flammable, which is why battery enclosures need ventilation and why sparks near charging flooded batteries are a genuine ignition hazard. The gassing reaction is also, usefully, what stirs the electrolyte and prevents acid stratification, the settling of dense acid to the bottom of tall cells.

## Construction variants

A flooded (wet) battery has liquid electrolyte and removable caps. It is the cheapest and, if watered and equalised correctly, long-lived in stationary service, but it needs maintenance, ventilation, and upright mounting. Absorbent glass mat (AGM) batteries immobilise the electrolyte in fibreglass separators; valve-regulated lead-acid (VRLA) construction recombines most evolved gas internally and vents only under excess pressure. AGM tolerates vibration and mounting on its side, charges somewhat faster, and needs no watering — but water lost through venting cannot be replaced, so chronic overcharge dries it out permanently. Gel batteries thicken the electrolyte with silica; they tolerate deep discharge and heat moderately well but accept charge slowly and are easily damaged by high charging voltage. Stationary or "solar" lead-acid batteries use thick plates with more active material, trading starting current for cycle life; automotive starter batteries use many thin plates for high cranking current and survive only a few dozen deep discharges. Using a starter battery for nightly PV cycling is a category error that destroys it within months.

Plate grids are lead alloys. Antimony hardens the grid but increases gassing and self-discharge as the battery ages; calcium alloys reduce water loss and self-discharge and dominate maintenance-free designs. Self-discharge of a healthy lead-acid battery is roughly 3–5 percent per month at 25 °C, doubling for roughly every 10 °C rise. A battery stored discharged sulfates: the soft, fine lead sulfate formed on discharge recrystallises into large, hard crystals that charging cannot fully reconvert, permanently removing capacity. Sulfation is the single most common cause of premature lead-acid death in PV systems, and the cure is boring: recharge promptly and fully, regularly.

## Numbers that govern design

Nominal cell voltage is 2.0 V; practical charging voltages at 25 °C are about 2.40–2.45 V per cell for absorption (14.4–14.7 V at 12 V) and 2.25–2.30 V per cell for float (13.5–13.8 V). Charging voltage must be temperature-compensated by about −3 to −4 mV/°C per cell: a 12 V battery at 35 °C needs roughly 0.24 V less absorption voltage than at 25 °C, and failing to compensate in a hot enclosure boils water and accelerates corrosion. Round-trip energy efficiency is typically 75–85 percent: of 1 kWh pushed in, about 0.8 kWh comes back, the rest heating the battery and electrolysing water. Coulombic (ampere-hour) efficiency is higher, around 90–95 percent, because charge voltage exceeds discharge voltage; the energy figure is the one that sizes the array.

Usable capacity is the other governing number. Cycle life falls steeply with depth of discharge (Topic 5): a good deep-cycle flooded battery might deliver about 1500 cycles at 30 percent depth of discharge, 800 at 50 percent, and 400 at 80 percent. Designing for 50 percent maximum depth of discharge is the traditional compromise, which means a 12 V, 200 Ah battery (2.4 kWh nameplate) is really a 1.2 kWh usable store. Cost comparisons that ignore this flatter lead-acid by a factor of two.

> **Misconception:** A lead-acid battery that reads 12.0 V is "half full" because 12 is halfway to 24, or because the label says 12 V. The useful rested-voltage window is only about 11.9–12.7 V; 12.0 V is roughly 10–20 percent state of charge, and under load the terminal voltage is lower still. The same error in reverse — treating 14.4 V during charging as overcharge — confuses charging voltage, which must exceed open-circuit voltage to drive current in, with the rested voltage that indicates state of charge.

## Worked examples

**Example 1 — State of charge from rested voltage.** A 24 V bank (12 cells) rests at 24.6 V after a night with no load. Per 12 V equivalent that is 12.30 V, about 50 percent state of charge. If the bank is 200 Ah, roughly 100 Ah remain, and only about 50 Ah should be used before reaching a 25 percent floor — at 24 V, about 1.2 kWh of further usable energy.

**Example 2 — Temperature compensation.** Absorption is set to 14.4 V at 25 °C for a 12 V battery, compensation −4 mV/°C per cell, six cells: −24 mV/°C for the battery. At a battery temperature of 40 °C the correct absorption voltage is 14.4 − 0.024 × 15 = 14.4 − 0.36 = 14.04 V. Charging at an uncompensated 14.4 V in that heat is equivalent to overcharging by 0.36 V, with heavy gassing.

**Example 3 — Energy efficiency.** A battery accepts 100 Ah at an average charging voltage of 14.0 V and later delivers 92 Ah at an average of 12.2 V. Energy in = 1400 Wh; energy out = 92 × 12.2 ≈ 1122 Wh. Round-trip efficiency ≈ 1122/1400 ≈ 80 percent, while ampere-hour efficiency is 92 percent. An array must therefore generate about 1.25 kWh for every 1 kWh the load draws from storage.

## Exercises

1. A 48 V lead-acid bank has how many cells? Give absorption and float voltages using 2.42 V and 2.27 V per cell.
2. A 12 V battery rests at 12.10 V. Estimate state of charge and remaining ampere-hours if it is a 150 Ah battery.
3. Battery temperature is 10 °C; absorption at 25 °C is 14.4 V, compensation −24 mV/°C. Find the compensated voltage.
4. A flooded battery loses water by electrolysis. If 10 Ah of overcharge current goes entirely to splitting water, how many moles of electrons is that, and roughly what volume of hydrogen at standard conditions results? (2 electrons per H_{2} molecule; molar gas volume ≈ 22.4 L.)
5. A 12 V, 200 Ah battery is cycled to 50 percent depth of discharge nightly. How much usable energy per night, and how many nights to accumulate 1000 kWh delivered?
6. Self-discharge is 4 percent per month at 25 °C, doubling per 10 °C. A battery sits full for 3 months at 35 °C. Estimate remaining charge fraction, compounding monthly.

## Solutions

1. 24 cells. Absorption = 24 × 2.42 ≈ 58.1 V; float = 24 × 2.27 ≈ 54.5 V.
2. About 25 percent state of charge; remaining ≈ 0.25 × 150 ≈ 38 Ah, of which little should be used without recharging.
3. ΔT = −15 °C, so voltage rises by 0.024 × 15 = 0.36 V: about 14.76 V.
4. 10 Ah = 36 000 C, which is 36 000/96 485 ≈ 0.373 mol of electrons, giving 0.187 mol H_{2}, about 0.187 × 22.4 ≈ 4.2 L of hydrogen — a flammable volume from a modest overcharge.
5. Usable = 12 × 200 × 0.5 = 1200 Wh = 1.2 kWh per night. For 1000 kWh: 1000/1.2 ≈ 833 nights, about 2.3 years of nightly cycling.
6. At 35 °C, about 8 percent per month. Remaining after 3 months ≈ 0.92³ ≈ 0.78, about 78 percent — and it should be recharged well before that to avoid sulfation.

## Essay prompts

1. Trace the lead-acid reaction through charge and discharge and explain sulfation, gassing, stratification, and self-discharge as consequences of the chemistry. Which of these does each construction variant (flooded, AGM, gel) mitigate, and at what cost?
2. Lead-acid is cheap per nameplate kilowatt-hour and expensive per delivered kilowatt-hour over life. Build the quantitative case both ways, including usable depth of discharge, round-trip efficiency, and replacement interval.
