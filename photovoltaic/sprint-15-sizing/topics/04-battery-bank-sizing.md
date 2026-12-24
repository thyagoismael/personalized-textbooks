# Topic 4 — Battery Bank Sizing

A battery bank is sized by usable energy, not by the number printed largest on the label. Nameplate capacity in ampere-hours (Ah) at a stated voltage gives nominal energy: E_nominal = V × Ah. A 48 V, 100 Ah bank stores nominally 4.8 kWh. But only a fraction may be used routinely — the allowed **depth of discharge** (DoD) — and conversion losses take a further share before energy reaches AC loads. Sizing works backwards from the load: required usable AC energy, divided by inverter efficiency, divided by allowed DoD, gives required nominal capacity.

Chemistry sets the usable fraction. Lithium iron phosphate (LFP) batteries are commonly cycled to 80–90% DoD with long cycle life. Lead-acid batteries, cycled daily, are usually limited to about 50% DoD to reach acceptable life, and their effective capacity also falls at high discharge rates and low temperature. The consequence is stark: to deliver 4 kWh AC through a 92%-efficient inverter needs 4 / 0.92 = 4.35 kWh from the battery. As LFP at 85% DoD, nominal capacity = 4.35 / 0.85 = 5.1 kWh. As lead-acid at 50% DoD, nominal = 4.35 / 0.50 = 8.7 kWh. The lead-acid bank must be 70% larger on paper to do the same job — before comparing price per nominal kWh, cycle life, and replacement cost, which usually widen the gap over a decade.

Voltage choice follows power and current. Current is power divided by voltage: a 2 kW load draws about 2,000 / 12 = 167 A from a 12 V bank (before efficiency), 83 A at 24 V, and 42 A at 48 V. High current means thick, expensive cables, larger voltage drops, and heavier protection devices. Small systems (a few hundred watts) can live at 12 V; household backup typically uses 48 V; very small lighting systems sometimes 12 V for component availability. The bank voltage also constrains how units are combined: series strings add voltage, parallel strings add Ah, and mixing ages or chemistries in one bank is poor practice because the weakest unit limits or is abused by the rest.

Capacity must also be checked against discharge rate. A 5.1 kWh LFP bank delivering 2 kW discharges at about 0.4C (power divided by energy capacity per hour); most LFP units accept 0.5–1C. The same energy in lead-acid at high rate delivers less than nameplate — the Peukert effect — so a bank that is adequate on energy may sag in voltage under a heavy load and trip the inverter's low-voltage cutoff while charge remains. Design checks both: total kWh for the night, and kW for the worst simultaneous load, against the battery's rated discharge capability and the inverter limits from Topic 3.

Ageing and reserve complete the sizing. Batteries lose capacity over years; a bank sized exactly to today's night load will fall short well before end of life. A common allowance is to size so the load is met at 80% of initial capacity, i.e. divide by 0.8, or state that runtime will shrink. Similarly, the load itself grows: the refrigerator is replaced by a larger one, a fan becomes air conditioning. Stating the design load, DoD, efficiency and ageing allowance in writing — as with array sizing — is what makes the bank size auditable.

Cost framing matters. Batteries are usually the most expensive and shortest-lived part of a storage system. A generic teaching comparison: LFP at, say, R$ 1,800 per nominal kWh, cycled daily at 85% DoD for 4,000 cycles, delivers lifetime energy per nominal kWh of 0.85 × 4,000 = 3,400 kWh, a wear cost near R$ 0.53/kWh stored. Lead-acid at R$ 700 per nominal kWh, 50% DoD, 800 cycles, delivers 0.50 × 800 = 400 kWh per nominal kWh, a wear cost near R$ 1.75/kWh. Prices move and must be quoted at purchase time; the structure of the comparison — price divided by (DoD × cycles) — is the durable lesson. It also explains why using the grid as storage, where compensation rules allow, is often cheaper than owning a battery, and why batteries are bought for autonomy and backup rather than for saving money on energy alone.

Safety boundaries belong in sizing too. Battery banks store enough energy to sustain dangerous fault currents; protection, cable sizing, ventilation for lead-acid, and installation belong to qualified professionals under current standards (PV-018). The designer's job at this level is correct energy and power arithmetic and honest assumptions, not improvised high-current wiring.

State of charge management links sizing to daily operation. A bank sized for 85% depth of discharge delivers its design energy only if charging actually refills it: array energy, charge-controller limits and absorption or finishing-charge requirements must return the bank to full regularly, especially for lead-acid, which sulphates when left partially charged. Lithium banks tolerate partial state of charge better but their management systems still need periodic full charges to calibrate state-of-charge estimation and balance cells. Sizing therefore checks the recharge side as well as the discharge side. Example: a 5.7 kWh nominal bank cycled 4.35 kWh DC nightly needs that energy replaced next day plus charging losses; at charge efficiency 0.95, input required is 4.58 kWh. If the array surplus after daytime loads is only 3.5 kWh on a winter day, state of charge walks downward day by day until loads fail, however correct the bank arithmetic was. Array, controller and bank form one energy system; sizing any element in isolation invites exactly this slow failure, which owners misdiagnose as a defective battery.

> **Misconception:** "A 10 kWh battery gives me 10 kWh." Nominal capacity is not usable capacity. Allowed depth of discharge, inverter efficiency, discharge-rate effects and ageing each take a share. A 10 kWh lead-acid bank at 50% DoD through a 92% inverter delivers about 10 × 0.50 × 0.92 = 4.6 kWh AC when new, and less as it ages. Sizing from the label number without the fractions guarantees a system that runs out early.

## Worked examples

**Example 1 — Night load, LFP.** Essential night load 3.6 kWh AC, inverter efficiency 0.93, LFP DoD 0.85, ageing allowance to 80% capacity. Required nominal = 3.6 / (0.93 × 0.85 × 0.80) = 3.6 / 0.632 = 5.7 kWh. At 48 V that is 5,700 / 48 = 119 Ah, so a 48 V 120 Ah class bank (5.76 kWh nominal) fits.

**Example 2 — Same load, lead-acid.** DoD 0.50, other factors equal: nominal = 3.6 / (0.93 × 0.50 × 0.80) = 3.6 / 0.372 = 9.7 kWh, e.g. 48 V 200 Ah = 9.6 kWh, marginally under; 48 V 220 Ah = 10.6 kWh gives headroom. The lead-acid bank is about 1.7 times the nominal size for the same delivered energy.

**Example 3 — Current check.** A 48 V bank supplies a 3 kW inverter load at 92% efficiency. Battery current ≈ 3,000 / (48 × 0.92) = 68 A. At 24 V it would be 136 A, and at 12 V 272 A — cable and protection sizes that explain why multi-kilowatt systems standardise on 48 V. If the bank is 5.76 kWh, 3 kW is a 0.52C discharge; check the battery's rated continuous discharge current exceeds 68 A with margin.

## Exercises

1. A bank is 24 V, 200 Ah. Find nominal kWh. Usable AC energy at DoD 0.80 and inverter efficiency 0.92?
2. Night load 5 kWh AC. Size nominal LFP capacity at DoD 0.90, inverter 0.94, no ageing allowance. Then add an ageing allowance to 85% capacity.
3. Compare wear cost per delivered kWh: battery A R$ 2,000/nominal kWh, DoD 0.85, 5,000 cycles; battery B R$ 900/nominal kWh, DoD 0.50, 1,000 cycles. (Ignore inverter losses.)
4. A 12 V, 100 Ah lead-acid battery (DoD 0.50) supplies a 300 W AC load through a 90% inverter. How long does it run?
5. A 48 V LFP bank of 10 kWh nominal supplies 4 kW AC at 93% efficiency. Find battery current and C-rate. If the battery limits continuous discharge to 0.5C, is the load acceptable?
6. A designer sizes a bank for 6 kWh usable AC but forgets inverter efficiency (0.90) and ageing (0.85), using DoD 0.85 only. What nominal capacity results, what should it be, and what usable energy will the undersized bank actually deliver late in life?

## Solutions

1. Nominal = 24 × 200 = 4,800 Wh = 4.8 kWh. Usable AC = 4.8 × 0.80 × 0.92 = 3.53 kWh.
2. Nominal = 5 / (0.94 × 0.90) = 5.91 kWh. With ageing: 5.91 / 0.85 = 6.95 kWh.
3. A: lifetime delivered per nominal kWh = 0.85 × 5,000 = 4,250 kWh; wear cost = 2,000 / 4,250 = R$ 0.47/kWh. B: 0.50 × 1,000 = 500 kWh; 900 / 500 = R$ 1.80/kWh. A is far cheaper per delivered kWh despite higher purchase price.
4. Usable DC energy = 12 × 100 × 0.50 = 600 Wh. AC energy = 600 × 0.90 = 540 Wh. Runtime = 540 / 300 = 1.8 h.
5. Current = 4,000 / (48 × 0.93) = 90 A. C-rate = 4 kW / 10 kWh ≈ 0.4C (about 0.43C on the DC side). Below the 0.5C limit, acceptable with modest margin.
6. Designer's nominal = 6 / 0.85 = 7.06 kWh. Correct nominal = 6 / (0.85 × 0.90 × 0.85) = 9.23 kWh. The undersized bank late in life delivers 7.06 × 0.85 × 0.90 × 0.85 = 4.59 kWh — 24% short of the 6 kWh promise.

## Essay prompts

1. Explain why nominal capacity is the wrong number to compare batteries by. Build the comparison properly — usable fraction, cycle life, wear cost per delivered kWh — with numbers for LFP and lead-acid.
2. A household wants "a battery for the whole house, all night, including air conditioning." Use load arithmetic to show what that implies in kWh and cost, and propose a defensible essential-loads alternative.
