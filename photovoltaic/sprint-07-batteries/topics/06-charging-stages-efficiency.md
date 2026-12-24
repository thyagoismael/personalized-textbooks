# Topic 6 — Charging Stages and Efficiency

Charging is controlled electrolysis in reverse, and the control problem is the same for every chemistry: push charge in as fast as the battery can accept it, without exceeding voltage, current, or temperature limits that cause damage. The classical solution is a staged profile — bulk, absorption, float — with chemistry-specific voltages and termination rules. Charge controllers and inverter-chargers implement these stages; this topic explains what they are implementing and why.

## Bulk, absorption, float

In **bulk**, the charger delivers its maximum available current (limited by array, charger rating, and battery acceptance) while battery voltage rises. For lead-acid, bulk typically carries the battery to about 80 percent SoC. In **absorption**, voltage is held at the absorption setpoint (about 14.4 V for 12 V lead-acid at 25 °C; about 13.8–14.2 V for 12.8 V LFP) and current tapers as the battery fills. Absorption ends on a timer, a tail-current threshold (current below roughly 1–2 percent of capacity), or both. In **float**, voltage drops to a maintenance level (about 13.5–13.8 V lead-acid) that offsets self-discharge without significant gassing. LFP often uses no float, or a low float near 13.5 V for a 12.8 V battery, since holding lithium at full voltage accelerates calendar ageing; many systems charge to 90–95 percent and stop.

Equalisation is a deliberate, occasional overcharge for flooded lead-acid only — about 15.5–16 V for a 12 V battery for a few hours — to gas the electrolyte, mix stratification, and bring lagging cells to full. It must never be applied to sealed lead-acid beyond manufacturer limits, and never to lithium. Its existence in charger menus is a hazard when chemistry settings are wrong.

Charge acceptance limits how fast bulk can go. Lead-acid accepts roughly 0.1–0.2C in bulk without excessive gassing (10–20 A per 100 Ah); LFP commonly accepts 0.5C or more. An oversized array on a small lead-acid bank does not charge it proportionally faster; the controller curtails, and the extra array energy is simply not harvested unless loads consume it directly. Conversely, an undersized array may never finish absorption, the chronic-undercharge failure of Topic 5.

## Efficiency through the charge

Coulombic efficiency — ampere-hours out divided by ampere-hours in — is high early in bulk and collapses near full charge for lead-acid, where an increasing fraction of current electrolyses water. The last 10 percent of charge may take as long as the first 50 percent and at poor efficiency. Energy efficiency additionally penalises the voltage gap between charge and discharge. Representative round-trip energy efficiencies: flooded lead-acid 75–85 percent, AGM similar or slightly better, LFP 92–96 percent. These figures apply to energy that passes through storage; energy consumed directly from the array while the sun shines avoids the storage loss entirely, which is why daytime load shifting is worth real kilowatt-hours.

Charging from a generator or grid through an inverter-charger adds that device's conversion efficiency, typically 85–92 percent. A generator-to-battery-to-load path might deliver 0.88 × 0.80 × 0.92 ≈ 0.65 of the generated energy to an AC load through lead-acid storage. Fuel-based charging should therefore bulk-charge at high current and stop before the inefficient absorption tail, letting solar finish the charge — a standard hybrid-system strategy.

## Temperature, voltage, and time

Absorption voltage for lead-acid falls with temperature at about −3 to −4 mV/°C per cell (Topic 2); controllers need a battery temperature sensor, not an internal guess, especially when batteries sit in hot enclosures. LFP voltage setpoints are usually not temperature-compensated, but charging must be blocked or reduced below 0 °C and reduced at high temperature. Charge time estimation is integral arithmetic: replacing 100 Ah at an average net 20 A takes five hours of bulk alone, plus absorption taper; a winter day with four peak sun hours cannot refill a deeply discharged large bank whatever the controller settings say. Energy balance, not charger marketing, sets recovery time after cloudy spells.

Termination errors cut both ways. Ending absorption early leaves lead-acid sulfating and coulomb counters unsynchronised. Holding absorption too long wastes water, corrodes positive grids, and heats the battery. Tail-current termination adapts to actual battery condition better than fixed timers, provided loads do not corrupt the measured current — a reason charge controllers with battery-current sensing outperform those measuring only their own output.

Solar charging adds a daily rhythm that grid charging lacks. The array current follows irradiance, so bulk may be interrupted by clouds, absorption may span the afternoon at declining current, and float may never be reached on short winter days. Controllers therefore use timers that accumulate only while absorption voltage is actually held, and some restart absorption after voltage falls below a re-bulk threshold. A load switched on during absorption draws current that would otherwise finish the charge, extending the stage or preventing completion; energy management that defers large discretionary loads to bulk hours, when surplus array power exists, protects both battery health and harvested energy. The charge profile is thus a negotiation among array, battery, and loads, repeated daily under variable weather.

> **Misconception:** A charger rated 60 A charges a battery twice as fast as a 30 A charger, and float charging keeps any battery healthiest at 100 percent. Acceptance and absorption taper cap the benefit of charger size, and for lithium, dwelling at full charge ages the battery faster than cycling moderately. "Full" is a lead-acid requirement and a lithium compromise; the same profile cannot serve both.

## Worked examples

**Example 1 — Charge time.** A 48 V, 200 Ah lead-acid bank is at 50 percent SoC; 100 Ah must be replaced, plus about 10 percent coulombic loss, so roughly 110 Ah in. Array delivers net 25 A average during bulk for 3 hours (75 Ah), then absorption tapers averaging 8 A. Remaining 35 Ah at 8 A takes about 4.4 hours. Total exceeds a typical solar day: the bank will not reach full today, and repeated days like this sulfate it.

**Example 2 — Generator charging strategy.** A generator charges through an 88 percent efficient charger. Bulk charging at high acceptance returns, through 80 percent round-trip storage and 92 percent inverter, about 0.88 × 0.80 × 0.92 ≈ 65 percent of generated energy to loads. In the absorption tail, coulombic efficiency may fall to 50 percent, roughly halving that figure; stopping the generator at 80–85 percent SoC and letting solar finish is the efficient pattern.

**Example 3 — Float power.** A 12 V, 200 Ah flooded battery on float at 13.6 V draws 0.4 A. Float power is 5.4 W, about 130 Wh/day, mostly replacing self-discharge and minor gassing. Over a year that is roughly 47 kWh — small, but not zero, and a reason float voltage should not be set higher than needed.

## Exercises

1. A 24 V lead-acid bank needs absorption at 2.42 V/cell and float at 2.27 V/cell. Find both voltages. An LFP bank of 8 cells uses 3.50 V/cell absorption: find its voltage and explain why equalisation must be disabled.
2. Replace 60 Ah into a battery with coulombic efficiency 90 percent. How many ampere-hours must the charger deliver? At net 15 A average, how long?
3. Round-trip efficiency is 80 percent (lead-acid) versus 95 percent (LFP). For 10 kWh/day delivered from storage, find daily input energy for each and the annual difference.
4. A 100 Ah lead-acid battery accepts 0.15C in bulk. An array can supply 40 A at battery voltage. How much current is curtailed in bulk if no loads run?
5. Tail-current termination is set at 1.5 percent of a 300 Ah bank. Find the threshold current. Loads draw 6 A from the battery bus during absorption; why does this corrupt termination if only charger output is measured?
6. Float current is 0.8 A at 54.5 V for a 48 V bank. Find float power and monthly energy.

## Solutions

1. Lead-acid: absorption 12 × 2.42 ≈ 29.0 V, float 12 × 2.27 ≈ 27.2 V. LFP: 8 × 3.50 = 28.0 V. Equalisation voltages (about 2.6 V/cell lead-acid equivalent) would drive LFP cells far beyond their 3.65 V maximum.
2. Input = 60/0.90 ≈ 66.7 Ah. Time = 66.7/15 ≈ 4.4 hours, excluding taper slowdown near full.
3. Lead-acid input = 10/0.80 = 12.5 kWh/day; LFP = 10/0.95 ≈ 10.53 kWh/day. Difference ≈ 1.97 kWh/day, about 720 kWh/year of extra array energy.
4. Acceptance = 15 A; curtailed ≈ 25 A unless loads absorb it. Array oversizing beyond acceptance helps only with daytime loads or cloudy-day yield.
5. Threshold = 0.015 × 300 = 4.5 A into the battery. Charger output = battery current + load current, so output may read 10.5 A when battery current is 4.5 A, delaying or preventing termination.
6. Power = 0.8 × 54.5 = 43.6 W; monthly ≈ 43.6 × 24 × 30 ≈ 31.4 kWh.

## Essay prompts

1. Explain bulk, absorption, float, and equalisation physically: what limits current in each stage, what damage each stage risks, and how termination criteria should adapt to chemistry and to loads on the bus.
2. Efficiency is a chain, not a number. Trace energy from array or generator through charger, storage, and inverter to an AC load for lead-acid and LFP, and identify where design choices recover the most energy.
