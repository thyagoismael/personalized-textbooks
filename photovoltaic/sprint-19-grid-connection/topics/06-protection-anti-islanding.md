# Topic 6 — Protection Requirements and Anti-Islanding

A grid-connected inverter must behave safely when the grid misbehaves: disconnect during outages so it cannot energise a circuit workers believe is dead, ride through or disconnect during voltage and frequency excursions as standards require, limit fault contribution, and reconnect only when the grid is stable. These behaviours are implemented in certified equipment and verified by type testing; the designer's job is to select certified equipment, provide the required isolation and protection around it, and never defeat its safeguards. This topic explains the concepts and arithmetic. It gives no instructions for work on live mains; that is qualified professional work.

## Islanding and why it is forbidden

An island forms when a section of network, disconnected from the main grid by a fault or switching, remains energised by local generators. Islanding endangers line workers, can damage customer equipment when voltage and frequency drift uncontrolled, and makes reconnection hazardous if phases have drifted apart. Grid-tie inverters therefore detect loss of grid — by monitoring voltage, frequency, and impedance signatures — and cease energising within a time set by standards, generically of order a second or less for the detection-and-disconnect function in many regimes; exact requirements must be checked in current standards. The energy delivered during that interval is trivial; the safety function is everything. Intentional islanding is a different, engineered mode (hybrid systems with transfer equipment, PV-023), never an accidental state of a grid-tie inverter.

## Voltage and frequency windows

Inverters operate within a voltage and frequency window and disconnect outside it, with possible ride-through requirements for brief disturbances so that thousands of inverters do not trip simultaneously and worsen a grid event. As penetration rises, standards evolve from 'disconnect immediately on any abnormality' toward 'support the grid through disturbances, disconnect for genuine islands' — a harder detection problem, solved by certified algorithms, not installer settings. The designer must not adjust protection settings outside approved ranges: settings are part of the certified behaviour the utility approved. Nuisance tripping on a weak feeder (voltage rise pushing the inverter over its upper limit at noon) is a design signal — reduce export, improve the connection, or use approved volt-watt functions — not a reason to widen limits informally.

## Isolation, labelling, and fault levels

Around the inverter, the installation provides accessible isolation points, overcurrent protection sized to conductors, surge protection where required, earthing, and durable labelling warning that the premises has a generator and where to isolate it. Fault contribution from an inverter is electronically limited, typically to little above rated current, unlike a rotating machine or the grid itself, which can deliver kiloamperes into a short circuit. Protection coordination therefore relies on the grid side for fault clearing and on the inverter ceasing to energise. DC-side faults are different again: a photovoltaic array is a current-limited source that cannot be switched off in sunlight, which is why DC isolation, arc-fault considerations, and professional installation standards exist (PV-012, PV-018).

## Quantitative toolkit

- Export current I ≈ P/V (single phase) or P/(√3·V_LL·pf) (three phase) sizes isolation and protection.
- Energy during disconnect delay E = P·t; at 5 kW and 1 s, about 1.4 Wh — safety, not energy, is the issue.
- Inverter fault current is typically limited near rated current; grid fault current can be kiloamperes.
- Voltage window: noon voltage rise plus high grid voltage can reach the upper trip limit on weak feeders.
- Certified settings are part of approval; do not alter protection parameters outside approved ranges.

## Judgement, limits, and trade-offs

Protection settings balance two failure modes: disconnecting too readily, so mass tripping destabilises the grid during disturbances, and disconnecting too reluctantly, so islands persist. Modern standards thread this needle with ride-through curves and active anti-islanding detection, at the cost of complexity that only type testing can verify. The designer's trade-off is simpler: certified equipment, correct settings, accessible isolation, honest labelling. Any saving from uncertified equipment or defeated protection is bought with other people's safety and the owner's liability.

> **Misconception:** During a blackout, a grid-tie solar system keeps the house powered. It does not: anti-islanding shuts it down precisely when the grid fails, unless the system is a hybrid with battery, transfer switch, and an island-capable inverter designed and approved for backup operation. Expecting backup from a plain grid-tie system is the most common and most consequential misunderstanding in distributed generation.

## Checks before you trust a number

- Is the inverter certified for grid connection here, with approved protection settings?
- Where are the isolation points, and are they labelled for utility workers?
- Does noon voltage rise approach the inverter's upper voltage limit?
- Does the owner understand the system provides no backup unless it is a hybrid design?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how protection requirements and anti-islanding interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** An inverter exporting 5 kW ceases energising 1 s after a grid disturbance in a teaching scenario. How much energy is delivered in that interval, and how many cycles of a 60 Hz grid does the interval contain?

E = Pt = 5 kW × 1 s = 5 kJ = 0.0014 kWh. Cycles = 60 × 1 = 60. The energy is tiny; the point of fast, reliable disconnection is safety and equipment protection during abnormal grid conditions, not energy accounting. Actual required times are set by current standards and utility rules, which must be checked, not assumed from this example.

**Example 2.** A single-phase system exports 6 kW at 220 V through a service loop whose effective resistance is 0.8 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.

I ≈ P/V = 6,000/220 ≈ 27.3 A. ΔV ≈ IR = 27.3 × 0.8 ≈ 21.8 V, which is 9.9% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.

**Example 3.** A balanced three-phase inverter exports 24 kW at line voltage 380 V and power factor 0.98. Find line current, apparent power, and reactive power magnitude.

S = P/pf = 24/0.98 ≈ 24.5 kVA. I = S/(√3 V_LL) = 24,490/(1.732 × 380) ≈ 37.2 A. Q = √(S² − P²) ≈ 4.9 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.

## Exercises

1. An inverter with apparent-power rating equal to its output at power factor 0.94 while delivering 12 kW is asked to also provide reactive support. Find its apparent and reactive power now, and the real power available if power factor is set to 0.95 at the same apparent-power limit.
2. At a connection point the voltage headroom before an assumed upper limit is 14 V, and each additional kW of export raises voltage by about 1 V/kW. Existing export is 2 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
3. Single-phase exports on three phases are 8 kW, 3 kW, and 7 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.
4. A design uses 8 modules rated 600 Wp each and an inverter rated 3 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
5. An export limit of 8 kW applies. On a clear day unconstrained export would peak at 9 kW and exceed the limit for about 2 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.
6. In one month a system generates 500 kWh, of which 300 kWh is consumed on site at the moment of generation. The meter records 320 kWh imported, and 0 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.

## Solutions

1. S = 12/0.94 ≈ 12.77 kVA; Q = √(S² − P²) ≈ 4.36 kvar. At pf 0.95 and the same S, P = 0.95 × 12.77 ≈ 12.13 kW. Reactive support is not free: it consumes current capacity, so providing it at full sun can require curtailing real power unless the inverter is oversized.
2. Total capacity ≈ headroom/sensitivity = 14/1 ≈ 14 kW. Remaining ≈ 14 − 2 = 12 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
3. Mean = (8 + 3 + 7)/3 = 6 kW. Largest deviation = 3 kW, i.e. 50% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.
4. DC capacity = 8 × 600 W = 4.8 kWp. DC/AC ratio = 4.8/3 ≈ 1.6. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
5. Peak excess = 9 − 8 = 1 kW. Mean excess ≈ 0.70 × 1 = 0.7 kW over 2 h, so curtailed energy ≈ 1.4 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.
6. Exported = 500 − 300 = 200 kWh. Credits available = 200 + 0 = 200 kWh against imports of 320 kWh. Billed energy = max(320 − 200, 0) = 120 kWh; credit carried out = 0 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.

## Essay prompts

1. Explain islanding, its hazards, and how certified anti-islanding resolves the tension between worker safety and grid support during disturbances.
2. A system trips offline every sunny noon. Diagnose quantitatively: what measurements distinguish voltage-rise tripping from other causes, and what remedies are legitimate?
