# Topic 6 — Standby, Duty Cycle and Appliance Behaviour

Appliances rarely draw nameplate power continuously. Compressors cycle, heaters thermostat, washing machines sequence through phases, electronics idle in standby, inverter air conditioners modulate. Audit accuracy lives in these behaviours: average power over representative time, energy per cycle or service, standby floor, and surge. This topic catalogues behaviour patterns and the measurement or estimation method each demands.

## Cycling loads: refrigeration and heating

Refrigerators, freezers, water heaters, ovens, and conventional air conditioners cycle between on-power and off/standby under thermostat control. Duty cycle rises with ambient temperature, door openings, load, and setpoint. Energy is on-power times duty times hours, with duty measured over days. A refrigerator duty rising from 40 percent in mild weather to 65 percent in hot weather raises daily energy proportionally; audit season matters. Faults announce themselves as duty approaching 100 percent: compressor never rests, energy doubles, food temperature still marginal. Duty cycle is thus both audit input and diagnostic.

## Sequenced loads: washing, dishwashing, cooking

Washing machines and dishwashers draw high power briefly for water heating, moderate power for motors and pumps, low power for controls, in a programme sequence. Energy per cycle, measured by plug meter over complete cycles, is the audit unit; programme choice (temperature, eco mode) changes it severalfold. Cooking loads combine element cycling with user behaviour. Nameplate power describes the heating element, not the cycle average. Audit records cycles per week, programme, and energy per cycle, enabling both total energy and scheduling flexibility: sequenced loads are prime candidates for solar-hours shifting because service timing is flexible within the day.

## Modulating loads: inverter drives

Inverter air conditioners, variable-speed pumps, and modern refrigerators modulate compressor speed to match load, drawing continuously varying power rather than cycling. Average power depends on setpoint, ambient, and sizing; oversized units may cycle anyway at minimum speed. Measurement over representative days remains the method, with ambient conditions recorded. Modulating loads are gentler on peak demand and backup inverters (soft starting, no large surge) and often more efficient at part load. Audit notes drive type because it changes peak, surge, and efficiency conclusions drawn from the same nominal capacity.

## Standby and networked idle

Standby power ranges from under 0.5 W for compliant modern devices to tens of watts for older entertainment, computing, and network clusters. Individually trivial, collectively a base load: twenty devices averaging 3 W standby draw 60 W continuously, 526 kWh/year. Networked standby — devices maintaining Wi-Fi, updates, quick-start — draws more than simple off-mode. Audit inventories always-on devices explicitly, measures cluster standby at the power strip, and distinguishes services actually wanted (router, security) from pure waste (displays, chargers, idle consoles). Switching, scheduling, and replacement each address different standby categories.

Behaviour arithmetic:

$$ P_{avg} = P_{on} × duty + P_{standby} × (1-duty),     E_{cycle} = ∫_{cycle} P\,dt $$

$$ E_{standby,year} = P_{standby} × 8760/1000\ kWh\ (P\ in\ W) $$

Example: freezer on-power 130 W, duty 55 percent in hot ambient, standby/control 4 W. Average ≈ 130 × 0.55 + 4 × 0.45 ≈ 73 W; daily energy ≈ 1.76 kWh. In mild ambient duty 35 percent: average ≈ 48 W, 1.15 kWh/day. Same appliance, same nameplate, 53 percent energy difference from conditions — audit without ambient and season notes cannot be interpreted.

## Quantitative checks and limits

Quantitative work on average appliance power over its real duty cycle should always carry its assumptions in the open. The calculation above assumes duty cycle measured over representative ambient and use. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move average appliance power over its real duty cycle by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around average appliance power over its real duty cycle. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** Appliance energy equals nameplate watts times hours plugged in, and standby is negligible because each device draws little. Duty cycle, sequencing, modulation, and aggregated standby each invalidate the shortcut in different directions. Measured average power over representative time is the audit quantity.

## Worked examples

**Example 1 — Washing cycle energy.** Plug meter records a wash cycle: heating phase 2,000 W for 12 min, motor/pump average 250 W for 40 min, controls 10 W for 8 min. Energy = 2.0 × 0.2 + 0.25 × 0.667 + 0.01 × 0.133 ≈ 0.57 kWh per cycle. Nameplate 2,200 W times one hour would claim 2.2 kWh, nearly four times the measured cycle.

**Example 2 — Standby cluster.** Entertainment cluster standby measured 38 W; computing cluster 27 W; network equipment wanted always-on 14 W. Waste standby 65 W costs 569 kWh/year, about R$512 at R$0.90/kWh. Switching strips eliminate most waste while preserving wanted network service — audit separates the categories before prescribing.

**Example 3 — Modulating air conditioner.** Inverter unit rated cooling 3.5 kW thermal, electrical input range 0.25–1.3 kW. Logged hot-day average input 0.78 kW over 9 h: energy 7.0 kWh. A fixed-speed unit of same capacity cycling at 1.15 kW input, duty 68 percent, averages 0.78 kW, similar energy but higher peak and starting surge. Audit records both energy and peak behaviour.

## Exercises

1. Refrigerator on-power 160 W, duty 48 percent, standby 5 W. Find average power and daily energy.
2. Dishwasher cycle: heater 1,800 W for 15 min, pump 180 W for 50 min, controls 8 W for 10 min. Find energy per cycle.
3. Standby inventory: 14 devices averaging 2.5 W, plus wanted always-on 18 W. Find total standby power, annual waste energy (excluding wanted), and cost at R$0.88/kWh.
4. Freezer duty rises from 40 to 70 percent in heatwave, on-power 120 W. Find daily energy in both conditions (neglect standby).
5. Why is energy per cycle the correct audit unit for washing machines, and what else must be recorded?
6. Inverter pump input varies 200–900 W, logged average 420 W over 5 h/day. Find daily energy and state peak implication versus fixed-speed equivalent.

## Solutions

1. P_avg = 160 × 0.48 + 5 × 0.52 ≈ 79 W. Daily energy ≈ 0.079 × 24 ≈ 1.91 kWh.
2. E = 1.8 × 0.25 + 0.18 × 50/60 + 0.008 × 10/60 ≈ 0.60 kWh per cycle.
3. Waste standby = 14 × 2.5 = 35 W; total with wanted = 53 W. Waste annual = 0.035 × 8760 ≈ 307 kWh, cost ≈ R$270/year.
4. Mild: average 48 W, daily 1.15 kWh. Heatwave: average 84 W, daily 2.02 kWh, increase 75% (75 percent).
5. Power varies by programme phase, so only integrated cycle energy, with programme, temperature setting, load size, and cycles per week recorded, predicts consumption and scheduling flexibility.
6. Daily energy = 0.42 × 5 = 2.1 kWh. Peak input 900 W with soft starting, versus fixed-speed unit drawing full rated power in cycles with starting surge; backup inverter and peak demand see the difference.

## Essay prompts

1. Appliance behaviour taxonomy — cycling, sequenced, modulating, standby — with measurement method and audit unit for each.
2. Standby and base load hunt: inventory, measurement, wanted versus waste, elimination measures, and effect on off-grid autonomy.
