# Topic 4 — Capacity, C-Rate, and Rate Effects

Capacity sounds like a property of a battery, like its mass. It is not: measured capacity depends on discharge rate, temperature, cutoff voltage, and age. A datasheet ampere-hour figure is meaningless without its conditions, and much storage disappointment comes from comparing numbers measured under different conditions. This topic defines the conventions and the corrections.

## Ampere-hours, watt-hours, and C-rate

Capacity in ampere-hours is charge: Q = ∫I dt from full to a stated cutoff voltage. Energy in watt-hours is ∫V I dt, approximately nominal voltage times ampere-hours. The C-rate expresses current relative to capacity: a 100 Ah battery discharged at 10 A is at 0.1C (or C/10), at 100 A it is at 1C, and charged at 50 A it is charging at 0.5C. C-rate normalises across sizes: 0.2C means the same relative stress on a 10 Ah and a 1000 Ah battery, and ideally a five-hour discharge. Manufacturers rate lead-acid capacity conventionally at the 20-hour rate (C/20) and sometimes also at C/10 or C/100; lithium capacity is often rated at 0.2C or 0.5C. Comparing a lead-acid C/100 figure with an LFP 0.5C figure without correction is a rigged comparison.

Reserve capacity, used for starter batteries, is minutes at 25 A until voltage falls to 10.5 V; it is a cranking-endurance figure, not a storage figure. Cold cranking amps is current deliverable for 30 seconds at −18 °C. Neither belongs in PV sizing.

## Peukert's law and why fast discharge gives less

In lead-acid batteries, capacity shrinks markedly as discharge current rises. Peukert's law models this empirically:

$$ I^{k} t = \text{constant} $$

where t is discharge time to cutoff and k, the Peukert exponent, is about 1.1–1.3 for lead-acid (1.0 would mean capacity independent of rate). If capacity is C_{20} at the 20-hour rate, capacity at current I is approximately

$$ C_I = C_{20} (I_{20}/I)^{k-1} $$

The mechanism is transport: at high current, acid inside the plate pores depletes faster than diffusion replenishes it, voltage sags to cutoff while much active material remains unused. Rest the battery and voltage recovers; the "lost" capacity was inaccessible, not destroyed. LFP has a Peukert exponent close to 1.01–1.05, so its delivered capacity is nearly rate-independent at PV-relevant rates, though internal-resistance heating still grows with I².

Worked magnitude: a 100 Ah (C/20) lead-acid battery, k = 1.25. At C/20 the current is 5 A. At 20 A (nominally C/5), delivered capacity ≈ 100 × (5/20)^{0.25} = 100 × 0.707 ≈ 71 Ah, lasting about 3.5 hours, not 5. At 50 A, capacity ≈ 100 × (5/50)^{0.25} = 100 × 0.562 ≈ 56 Ah. A system whose evening load draws 50 A from this battery gets little more than half the nameplate charge before cutoff. Sizing must use capacity at the actual discharge rate, which pushes design toward larger banks or higher voltage (lower current for the same power).

## Temperature and cutoff effects

Capacity also falls with temperature, mainly through slower kinetics and higher internal resistance. A lead-acid battery delivering 100 Ah at 25 °C might deliver about 85 Ah at 0 °C and 65 Ah at −20 °C at moderate rates; LFP loses less capacity on discharge but must not be charged below freezing. Heat raises apparent capacity slightly while accelerating ageing — a bad trade, quantified in Topic 7. Cutoff voltage defines the endpoint: discharging a 12 V lead-acid battery to 10.5 V extracts more ampere-hours than stopping at 11.5 V, at the cost of cycle life. Capacity figures quoted to 1.75 V per cell (10.5 V) describe near-total discharge that PV design should never use routinely.

Ageing reduces capacity from the first cycle. End of life is conventionally defined at 80 percent of rated capacity. A bank sized with no margin delivers its design energy only when new; sizing with a 20 percent ageing margin, or accepting reduced autonomy later, is an explicit design choice.

## Power capability

Energy and power are separate constraints. A battery may hold enough kilowatt-hours yet be unable to supply a motor's starting surge without voltage collapsing below the inverter's cutoff. Maximum sensible continuous current is often around 0.2–0.3C for lead-acid storage banks and 0.5–1C for LFP, limited by BMS rating in the lithium case. Voltage sag ΔV = I R_{int} decides surge behaviour: a 48 V lead-acid bank with R_{int} = 20 mΩ sagging under a 200 A surge drops 4 V instantly, before any capacity is consumed. Inverter low-voltage cutoffs must be coordinated with these sags, or the system trips on loads the energy budget says are fine.

A practical consequence is that autonomy calculations must state the load profile, not just daily energy. Two systems each drawing 3 kWh overnight behave differently if one draws 250 W for twelve hours and the other draws 1.5 kW for two hours: the second pulls six times the current, suffers far more Peukert loss in lead-acid, sags voltage further, and may hit inverter cutoff with charge still nominally remaining. Energy sizing and power sizing are separate checks, and a bank that passes one can fail the other. Datasheets that publish discharge tables at several rates and temperatures exist precisely so both checks use measured values rather than nameplate arithmetic.

> **Misconception:** Ampere-hours are ampere-hours: a 100 Ah battery delivers 100 Ah at any current, and two 100 Ah batteries are interchangeable. Rate, temperature, cutoff, and age each move the delivered figure by tens of percent for lead-acid. The nameplate is one point on a family of curves; engineering uses the curve value at the operating point.

## Worked examples

**Example 1 — Peukert correction.** A 200 Ah (C/20) battery, k = 1.2, supplies a steady 40 A. I_{20} = 10 A. Capacity at 40 A ≈ 200 × (10/40)^{0.2} = 200 × 0.758 ≈ 152 Ah, lasting 152/40 ≈ 3.8 hours. At 50 percent depth-of-discharge limit applied to the rate-corrected capacity, usable charge is about 76 Ah.

**Example 2 — C-rate and time.** A 51.2 V, 200 Ah LFP battery supplies a 3 kW load. Current ≈ 3000/51.2 ≈ 58.6 A, which is 58.6/200 ≈ 0.29C. Ideal runtime to empty is 200/58.6 ≈ 3.4 hours; to 10 percent remaining, about 3.1 hours, ignoring inverter losses.

**Example 3 — Surge sag.** A 12 V battery, R_{int} = 6 mΩ, rested at 12.5 V, starts a motor drawing 150 A surge. Instant sag = 150 × 0.006 = 0.9 V, terminal voltage 11.6 V before overpotential. If the inverter cuts off at 11.0 V, the start succeeds with margin; a second battery in parallel halves R_{int} and the sag.

## Exercises

1. A 150 Ah battery is discharged at 30 A. State the C-rate and ideal hours to empty.
2. A 100 Ah (C/20) lead-acid battery has k = 1.3. Estimate delivered capacity and runtime at 25 A.
3. The same battery at 2 A (C/50): estimate capacity. Why can slow discharge exceed the C/20 rating?
4. A 24 V, 300 Ah bank supplies 1.2 kW. Find current, C-rate, and hours to 50 percent depth of discharge, ignoring losses and Peukert.
5. Capacity at 0 °C is 85 percent of the 25 °C value. A bank must deliver 5 kWh usable at 0 °C with 50 percent depth limit at 24 V. Find required nameplate ampere-hours at 25 °C rating.
6. An LFP battery, R_{int} = 10 mΩ at 51.2 V, supplies 100 A. Find sag, terminal voltage from 52.0 V rested, and internal heating power.

## Solutions

1. 30/150 = 0.2C; ideal time 150/30 = 5 hours.
2. I_{20} = 5 A. C ≈ 100 × (5/25)^{0.3} = 100 × 0.617 ≈ 62 Ah; runtime ≈ 62/25 ≈ 2.5 hours.
3. C ≈ 100 × (5/2)^{0.3} = 100 × 1.32 ≈ 132 Ah. Slow discharge lets diffusion keep pore acid replenished, accessing more active material before cutoff.
4. I = 1200/24 = 50 A; C-rate = 50/300 ≈ 0.17C. Charge to 50 percent = 150 Ah; time = 150/50 = 3 hours.
5. Usable at 0 °C = 24 × Ah × 0.85 × 0.5 = 5000 Wh, so Ah = 5000/(24 × 0.425) ≈ 490 Ah nameplate.
6. Sag = 100 × 0.010 = 1.0 V; terminal ≈ 51.0 V. Heating = I²R = 10 000 × 0.010 = 100 W.

## Essay prompts

1. Capacity is a function, not a number. Explain the dependence on rate (Peukert), temperature, cutoff voltage, and age, with the physical mechanisms, and show how each dependence enters honest PV sizing.
2. Compare lead-acid and LFP rate capability and power capability. Why does raising bank voltage from 12 V to 48 V help both chemistries, and what new constraints appear?
