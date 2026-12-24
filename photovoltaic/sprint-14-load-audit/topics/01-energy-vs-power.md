# Topic 1 — Energy versus Power

Power is a rate, measured in watts; energy is power accumulated over time, measured in kilowatt-hours. Confusing them is the most common error in load audit and system sizing: a 2 kW heater run for fifteen minutes uses 0.5 kWh, while a 100 W load run all day uses 2.4 kWh. Photovoltaic array rating (kWp) is power under standard conditions; yield is energy. Battery capacity is energy; inverter rating is power. Every sizing equation in this course keeps the two apart, and this topic makes the distinction operational.

## Definitions and units

Instantaneous power P(t) in watts; energy E = ∫P dt, in joules (watt-seconds) or kilowatt-hours (1 kWh = 3.6 MJ, the energy of 1 kW for one hour). Average power over an interval is energy divided by duration. A household consuming 450 kWh in a 30-day month averages 450/(30 × 24) = 0.625 kW, yet its peak demand may reach 6 kW when shower, cooking, and air conditioning coincide. Both numbers are true and answer different questions: energy sizes array and battery; peak power sizes inverter, cables, and protection. Utility bills charge mainly for energy (kWh) in residential tariffs, sometimes plus demand (kW) for larger consumers; the audit must report both.

## Duty cycle and nameplate traps

Nameplate power is maximum or rated input, not average consumption. A refrigerator rated 150 W with compressor duty cycle 40 percent averages 60 W, using about 1.44 kWh/day. A washing machine rated 2 kW (heater element) may average 500 W over a one-hour cycle, 0.5 kWh per wash. Air conditioner nameplate cooling capacity in BTU/h is thermal power, not electrical input; electrical input is cooling divided by coefficient of performance, and inverter-driven units modulate continuously. Multiplying nameplate watts by hours plugged in overestimates most loads and underestimates none systematically — it is simply the wrong method. Duty cycle, measured or carefully estimated, converts rating to energy.

## Load factor and coincidence

Load factor is average power divided by peak power over a period. A house averaging 0.6 kW with 6 kW peak has load factor 0.10; a factory averaging 80 kW with 100 kW peak has 0.80. Low load factor means infrastructure sized for peaks that rarely occur — the economic opening for peak shaving, load shifting, and right-sized inverters. Coincidence factor describes how much of individual maxima occur simultaneously; diversity is its inverse. Sum of appliance nameplates might be 15 kW while measured house peak is 6 kW, coincidence 0.4. Sizing backup inverter to nameplate sum wastes money; sizing to measured coincident peak plus surge and margin is engineering.

## Energy services, not kilowatt-hours

People want services — cold food, hot showers, lit rooms, washed clothes — not kilowatt-hours. The same service can require very different energy: heating shower water electrically at point of use versus solar thermal with electric backup; cooling a shaded insulated room versus a sun-baked one. Load audit therefore records service, appliance, power, duty, and timing, so efficiency substitutions can be evaluated service by service. This framing also prevents a subtle sizing error: generating energy to serve waste that efficiency would remove more cheaply. The audit's product is a ranked list of energy services with costs, from which generation is sized last, not first.

Core relations:

$$ E = ∫P\,dt ≈ Σ P_i Δt_i,     P_{avg} = E/Δt,     load\ factor = P_{avg}/P_{peak} $$

$$ E_{day} = Σ_{appliances} P_{rated} × duty × hours_{on} $$

Scale anchors: 1 W continuous for a year is 8.76 kWh. A 10 W standby load costs about 88 kWh/year. A 5 kW electric shower, 10 minutes daily, uses 0.83 kWh/day, about 300 kWh/year — comparable to a refrigerator. Small continuous loads and large brief loads meet in the same annual total, which is why audit must capture both ends of the power-duration plane.

## Quantitative checks and limits

A useful habit with energy as the integral of power over time is to test the limiting cases before trusting a detailed model. When energy as the integral of power over time tends toward zero, the result should approach no load and no energy; when it becomes large, peak coincidence should size power equipment. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: hundreds of kilowatt-hours per month, kilowatts peak. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

Quantitative work on energy as the integral of power over time should always carry its assumptions in the open. The calculation above assumes duty cycles and durations as stated. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A 2,000 W appliance 'uses 2,000 watts per hour' and therefore dominates the bill, while a 50 W device is negligible. Energy is power times time: the 2 kW appliance for 15 minutes uses 0.5 kWh; the 50 W device running continuously uses 1.2 kWh/day. Duration decides, and 'watts per hour' is not a unit of consumption.

## Worked examples

**Example 1 — Monthly bill to average power.** Consumption 620 kWh in 31 days. Average power = 620/(31 × 24) ≈ 0.83 kW. If measured peak is 7.5 kW, load factor ≈ 0.11. The house is, energetically, a 830 W continuous load with occasional 7.5 kW excursions — array sized from energy, inverter from peak.

**Example 2 — Duty cycle energy.** Refrigerator compressor 140 W, duty 45 percent, plus controls/fans averaging 10 W. Average = 140 × 0.45 + 10 = 73 W. Daily energy = 0.073 × 24 ≈ 1.75 kWh. Nameplate-times-24 would give 150 × 24/1000 = 3.6 kWh, double the duty-corrected figure.

**Example 3 — Shower versus standby.** Electric shower 5.5 kW, two 8-minute showers daily: energy = 5.5 × 16/60 ≈ 1.47 kWh/day. Entertainment standby cluster 35 W continuous: 0.84 kWh/day. The invisible standby is more than half the shower's energy. Audit finds both only if it looks for both.

## Exercises

1. Consumption 390 kWh in 30 days. Find average power. Peak demand 5.2 kW; find load factor.
2. A pump rated 750 W runs 40 minutes daily. Find daily and monthly (30-day) energy.
3. Air conditioner electrical input averages 900 W over 8 h/day in summer. Find daily energy. Cooling capacity is 12,000 BTU/h (≈3.52 kW thermal); estimate COP at rated conditions if electrical input then is 1.05 kW.
4. A 15 W router runs continuously. Find annual energy. At R$0.90/kWh, annual cost?
5. Appliance nameplates sum to 18 kW; measured coincident peak is 6.3 kW. Find coincidence factor.
6. Washing machine cycle uses 0.65 kWh, five cycles/week. Find weekly and annual energy.

## Solutions

1. P_avg = 390/(30 × 24) ≈ 0.54 kW. Load factor = 0.542/5.2 ≈ 0.10.
2. Daily = 0.75 × 40/60 = 0.5 kWh. Monthly ≈ 15 kWh.
3. Daily electrical energy = 0.9 × 8 = 7.2 kWh. COP ≈ 3.52/1.05 ≈ 3.35.
4. Annual = 0.015 × 8760 = 131 kWh. Cost ≈ 131 × 0.90 ≈ R$118/year.
5. Coincidence factor = 6.3/18 = 0.35.
6. Weekly = 5 × 0.65 = 3.25 kWh. Annual ≈ 3.25 × 52 = 169 kWh.

## Essay prompts

1. Energy versus power through a household audit: definitions, duty cycle, load factor, coincidence, and which quantity sizes which component.
2. Nameplate power misleads. Develop duty-cycle and service-based accounting with refrigerator, washing machine, air conditioner, and shower examples.
