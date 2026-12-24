# Topic 2 — Off-Grid Systems

An off-grid (stand-alone) system supplies loads with no utility connection: array, charge controller, battery bank, and usually an inverter form a complete power system whose reliability is whatever the design provides. Energy not generated cannot be imported; energy generated beyond battery capacity is discarded. Sizing is therefore governed by worst-period resource, load criticality, and acceptable loss-of-load probability, not by annual averages. Off-grid design is where photovoltaic engineering most resembles power-system planning in miniature.

## Energy balance and the worst month

Daily load energy must be met by daily generation averaged over the design period, with battery storage bridging nights and cloudy sequences. Sizing to annual-average insolation guarantees failure in the worst month; sizing to the worst month wastes capacity in the best. The design choice states an autonomy target — days of load supplied from storage without generation — and a loss-of-load expectation. A remote dwelling might design for worst-month balance with two to three days autonomy and a backup generator; a garden light designs for a few nights and tolerates darkness. Load audit accuracy, treated in the next sprint, dominates: an underestimated load cannot be compensated by optimism elsewhere.

## Battery as the system centre

In off-grid architecture the battery is not an accessory but the bus around which everything is organised. Charge controller protects it from overcharge, inverter or load disconnect protects from over-discharge, and battery voltage (12, 24, 48 V, higher in large systems) sets cable currents and equipment classes. Usable energy is nominal capacity times allowed depth of discharge, divided by discharge and inverter efficiencies. Cycle life at chosen depth of discharge sets replacement interval, often the dominant lifecycle cost. Temperature, charge acceptance at high state of charge, and equalisation requirements for lead-acid all enter. Lithium iron phosphate systems integrate battery management that enforces limits electronically; the design arithmetic of usable energy and autonomy is unchanged.

## Curtailment and dump loads

When batteries are full and load is low, charge controllers curtail array output by moving off the maximum power point; potential energy is simply not harvested. Oversizing the array relative to battery improves cloudy-day charging and winter performance at the cost of summer curtailment — often a rational trade where modules are cheaper than storage. Dump loads (water heating, ice making, pumping to elevated tanks) convert surplus into stored services. System efficiency in off-grid context therefore means service delivered per lifecycle cost, not maximum harvest: curtailed noon energy in summer may be worthless, while a winter kilowatt-hour that avoids generator fuel is precious.

## Backup generation and hybridisation

Many nominally off-grid systems include a fuel generator for extended cloudy periods, battery equalisation, and peak loads. Generator sizing, fuel logistics, noise, and maintenance enter the design; running a generator at efficient loading to charge batteries in bulk, then letting photovoltaics finish absorption, minimises fuel per kilowatt-hour. The architecture spectrum is continuous: pure off-grid, off-grid with generator, hybrid with weak grid, grid-tie with backup. Naming the architecture matters less than stating which source meets which load under which conditions, with energy and power balances for the worst credible week.

Core sizing relations, developed fully in the sizing sprint, are:

$$ E_{array,day} ≈ P_{kWp} × PSH × PR,     E_{usable} = C_{Ah} × V × DoD × η_{dis} $$

$$ autonomy\ days = E_{usable}/E_{load,day} $$

where PSH is peak sun hours in the design month and PR a performance ratio accounting for temperature, controller, battery, and inverter losses (often 0.55–0.75 for off-grid systems with battery round-trip). Example: load 4 kWh/day, worst-month PSH 3.5 h, PR 0.65. Required array ≈ 4/(3.5 × 0.65) ≈ 1.76 kWp. Two days autonomy needs usable storage 8 kWh; at 50 percent depth of discharge and 90 percent discharge efficiency, nominal battery energy ≈ 8/(0.5 × 0.9) ≈ 17.8 kWh. Storage, not array, dominates cost and volume — the usual off-grid result.

## Quantitative checks and limits

Quantitative work on autonomy and worst-month energy balance should always carry its assumptions in the open. The calculation above assumes worst-month peak sun hours and stated performance ratio. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move autonomy and worst-month energy balance by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

> **Misconception:** Off-grid sizing uses annual-average sun hours, and a bigger battery fixes any shortfall. Averages hide the worst month that determines failure, and batteries only shift energy in time; a sustained generation deficit empties any bank. Array, storage, load, and autonomy are sized together against worst-period balance.

## Worked examples

**Example 1 — Worst-month array sizing.** Load 6 kWh/day, worst-month PSH 3.2 h, performance ratio 0.62. Array = 6/(3.2 × 0.62) ≈ 3.02 kWp. In the best month, PSH 5.8 h, the same array could generate 10.9 kWh/day before curtailment — far above load. The surplus is curtailed or dumped; that is the price of winter reliability.

**Example 2 — Battery bank arithmetic.** Nominal bank 48 V, 300 Ah = 14.4 kWh. Usable at 80 percent depth of discharge (lithium) and 95 percent discharge efficiency: 10.9 kWh. Against load 5 kWh/day, autonomy ≈ 2.2 days. The same nominal bank in lead-acid at 50 percent DoD gives usable 6.5 kWh, autonomy 1.3 days. Chemistry enters through allowed DoD and efficiency.

**Example 3 — Generator charging logic.** Battery needs 10 kWh of charge energy. A generator delivering 4 kW to charger at 90 percent charger efficiency supplies 3.6 kW to battery; bulk charging time ≈ 10/3.6 ≈ 2.8 h, ignoring taper. Running the generator lightly loaded for 10 h instead would burn more fuel per kilowatt-hour and foul the engine; loading it properly for under 3 h is the efficient pattern.

## Exercises

1. Load 3.5 kWh/day, worst-month PSH 3.8 h, PR 0.65. Find required array kWp.
2. Battery 24 V, 400 Ah, DoD 50 percent, discharge efficiency 90 percent. Find usable energy and autonomy at 4 kWh/day load.
3. Array 2.5 kWp, PSH 5.0 h, PR 0.68. Find daily energy. Load is 6 kWh/day; state surplus/deficit.
4. Why does doubling battery capacity not fix a system whose array is undersized for the worst month? Answer in two sentences with the energy balance.
5. Nominal battery 10 kWh lithium, usable fraction 0.85 after DoD and efficiency. Load 2.8 kWh/day. Find autonomy days.
6. Generator charger delivers 3 kW to battery; 12 kWh needed. Find charging time ignoring taper, and state why taper extends it.

## Solutions

1. Array = 3.5/(3.8 × 0.65) ≈ 1.42 kWp.
2. Nominal = 24 × 400/1000 = 9.6 kWh. Usable = 9.6 × 0.5 × 0.9 = 4.32 kWh. Autonomy = 4.32/4 ≈ 1.1 days.
3. Energy = 2.5 × 5.0 × 0.68 = 8.5 kWh/day. Surplus over load = 2.5 kWh/day, curtailed or dumped once batteries fill.
4. Batteries shift energy in time but create none. If daily generation is below daily load through the worst month, state of charge trends downward until disconnect, however large the bank; only more generation, less load, or backup energy closes the balance.
5. Usable = 8.5 kWh. Autonomy = 8.5/2.8 ≈ 3.0 days.
6. Time ≈ 12/3 = 4 h bulk. Near full charge, charge acceptance falls and current tapers, so the last portion takes disproportionately long; photovoltaic finishing or accepting partial charge is often more fuel-efficient.

## Essay prompts

1. Off-grid design against worst-month balance: array, battery, autonomy, curtailment, and loss-of-load expectation. Why do annual averages mislead?
2. Compare lead-acid and lithium iron phosphate banks in off-grid service through usable energy, cycle life, charging behaviour, and lifecycle cost structure.
