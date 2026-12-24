# Topic 7 — Mini-Grid Stability

A mini-grid is a power system small enough that every event is a large event. On a national grid, a 50 kW motor starting is invisible; on a 60 kW island it is most of the system. Stability in this context is not the abstract rotor-angle mathematics of transmission networks, though that exists too. It is the practical question of whether voltage and frequency stay inside equipment limits through the disturbances the site will actually produce: cloud edges, motor starts, the largest load switching, a generator tripping, and the daily choreography of batteries filling and emptying. This topic assembles Topics 1–6 into that system-level view.

## The disturbance budget

Design begins by listing credible disturbances with magnitudes and rates. A cloud edge can remove 70–90 percent of PV output in seconds; a 40 kWp array can fall from 36 kW to 8 kW in ten seconds, a 28 kW deficit arriving at about 2.8 kW/s. A 7.5 kW pump motor starting direct-on-line draws five to seven times rated current — 40 kVA of inrush, largely reactive — for a fraction of a second to a few seconds, sagging voltage through source impedance exactly as Topic 1 computes. The largest single load switching off is a surplus event: frequency rises, and if batteries are full and PV cannot curtail fast enough, overfrequency trips generation, converting surplus into deficit. Each disturbance needs an assigned responder with enough power, enough energy, and a fast enough loop. Unassigned disturbances assign themselves to the protection relays.

Reserve sizing follows directly. If the design event is losing 25 kW of PV for the 10 minutes a diesel needs to start, synchronise, and load, the battery must hold 25 kW of power headroom and 25 × (10/60) ≈ 4.2 kWh of deliverable energy above its minimum state of charge, at all times the PV is producing near that level. Holding that reserve has an opportunity cost — battery capacity not used for evening energy shifting — which belongs in the economics, not in a footnote. Alternatively the PV can be ramp-rate limited or partially curtailed, or deferrable loads (water pumping, ice making, water heating) can be shed in milliseconds by relay, trading a service interruption nobody notices for stability everybody needs.

## Voltage stability and motor loads

Motors are the demanding citizens of a mini-grid. Running, a motor draws lagging reactive power; starting, it draws several times rated current at low power factor; stalled by a voltage sag, it draws locked-rotor current until protection or burnout ends the experiment. Voltage sag and motor torque interact viciously: torque falls with V², so a 20 percent sag leaves 64 percent torque; a loaded pump may stall, drawing more current, deepening the sag — a local voltage collapse with a smell of hot insulation. Soft starters and variable-speed drives cut inrush to 1.5–3 times rated and are often the cheapest stability device on the site. Sequencing matters too: interlocks that prevent the two largest motors starting together cost relays and logic, not copper.

Reactive support placement follows Topic 1: near the motor, where it cancels reactive current before it crosses feeder impedance. A capacitor at the motor terminals, switched with the motor, is the classical answer, checked against resonance (Topic 5) and against self-excitation if the motor is disconnected while spinning with the capacitor attached.

## Frequency stability, revisited as a system

Topic 2's swing equation with mini-grid numbers is unforgiving. Aggregate H of a diesel-only island might be 3 s on 100 kVA; replace the diesel with grid-forming battery inverters and physical H falls toward zero, replaced by whatever virtual inertia and droop the controls implement, bounded by battery current and energy. The design quantities are: initial RoCoF for the largest credible step, frequency nadir (the lowest point before response catches up), and settling frequency under droop. A battery responding in 100 ms with full power is worth more than a larger battery responding in 2 s; control speed is a stability resource with units. Underfrequency load shedding remains the final layer, with blocks sized so that shedding the first block actually arrests the fall — shedding 5 percent of load against a 30 percent deficit is a gesture, not a layer.

Overfrequency deserves equal respect. When batteries reach full charge at midday and load is low, surplus PV must go somewhere: curtailment by frequency-watt response (inverters reducing output as frequency rises above a threshold, a standard grid-support function), dump loads, or export if a grid connection exists. A mini-grid that trips its PV on overfrequency at noon and its loads on underfrequency at 13:00 has an energy-management problem masquerading as two protection problems.

## Islanding transitions and black start

Planned and unplanned islanding are transitions between control regimes. When a grid-connected mini-grid separates, the forming source must pick up the instantaneous imbalance: if the site was importing 15 kW at separation, the battery inverter inherits a 15 kW step in the same cycle the switch opens. Designs limit pre-separation exchange, or size the forming unit for the worst credible exchange, or accept a brief interruption and restart loads in sequence. Black start reverses the process from dead: battery inverter energises the bus (possibly with transformer inrush to manage), loads connect in prioritised blocks, diesel synchronises if present, PV reconnects last under ramp limits. Each step is a disturbance the previous step must survive. Writing this sequence down, with numbers, and testing it annually is what separates a mini-grid from a collection of equipment sharing a fence.

## Monitoring: stability you cannot see

A mini-grid without logging is a rumour. Minimum instrumentation: bus voltage and frequency recorded at least once per second (faster event capture if available), per-source power, battery state of charge, and event logs from inverters and relays, retained for months. The diagnostic questions are quantitative: how often does frequency leave 59.5–60.5 Hz, what is the worst RoCoF and what caused it, how many hours is the battery at its limits, which protection operated and was it correct. Stability margins that are measured can be traded for fuel savings deliberately; margins that are imagined get spent accidentally.

> **Misconception:** Stability is a property of big transmission grids, while a mini-grid just needs enough kilowatts. The mini-grid's problem is precisely its smallness: disturbances are large fractions of capacity, inertia is scarce, and every protection setting interacts. Enough kilowatts with no reserve, no sequencing, and no fast response is an unstable system with adequate energy.

## Worked examples

**Example 1 — Cloud-edge reserve.** A 40 kWp array producing 34 kW falls to 9 kW in 8 s. Deficit = 25 kW. Battery inverter headroom must reach 25 kW within seconds; if diesel takes 12 minutes to assume the load, battery energy = 25 × 0.2 = 5.0 kWh deliverable. If the battery's usable window is 40 kWh, holding 5 kWh (12.5 percent) in reserve during PV hours is the price of riding through.

**Example 2 — Motor-start sag.** A 5.5 kW pump, rated current 11 A at 380 V three-phase, starts at 6× rated current: 66 A, power factor about 0.35. Inrush apparent power = √3 × 380 × 66 ≈ 43 kVA. Source short-circuit capacity is 250 kVA. Approximate voltage sag ≈ 43/(250 + 43) ≈ 15 percent, to about 323 V line-to-line during starting. Torque falls to roughly 0.85² ≈ 72 percent. A soft starter limiting to 2.5× current cuts inrush to about 18 kVA and sag to roughly 7 percent.

**Example 3 — Load-shed block sizing.** Island load 90 kW, generation after a unit trip 65 kW: deficit 25 kW (28 percent). Droop and damping recover perhaps 5 kW at Δf = −1 Hz. Load shedding must remove at least about 20 kW in its first two blocks to arrest the fall with margin — blocks of 10 kW at 59.2 Hz and 12 kW at 58.8 Hz, for example, chosen from deferrable loads. A single 5 kW block would leave a 15 kW deficit and frequency still falling through the next threshold.

## Exercises

1. PV output falls from 45 kW to 12 kW. Diesel assumes the deficit after 15 minutes. Find battery power headroom and deliverable energy required, assuming the battery carries the full deficit until then.
2. A motor rated 15 A starts at 6.5× rated current on a source with S_sc = 400 kVA, 380 V three-phase. Find inrush kVA and approximate percentage voltage sag. Repeat with a drive limiting start to 1.5× rated current.
3. An island has S_base = 120 kVA, H = 2.0 s. The largest load, 18 kW, trips off. Find initial RoCoF and frequency after 0.3 s without response. State two responses that should act within that window.
4. Batteries are full, load is 20 kW, PV available is 55 kW. Frequency-watt curtailment begins at 60.2 Hz and reaches zero PV output at 61.2 Hz, linear. At what frequency does PV output balance load, ignoring droop of other sources?
5. A deferrable water-heating load of 12 kW can be shed by relay in 100 ms. The design deficit event is 30 kW. How much battery power headroom remains necessary if shedding is credited, and what risk does crediting it introduce?
6. A grid-connected site imports 22 kW when the utility fails. Its forming battery inverter is rated 30 kW and was charging at 5 kW. Find the step the inverter must absorb at separation and its resulting output. Is the rating adequate, and what margin remains for a simultaneous motor start?

## Solutions

1. Deficit = 33 kW. Headroom at least 33 kW; energy = 33 × 0.25 = 8.25 kWh deliverable above minimum state of charge.
2. Inrush current = 97.5 A; S = √3 × 380 × 97.5 ≈ 64 kVA. Sag ≈ 64/(400 + 64) ≈ 14 percent. With drive: current 22.5 A, S ≈ 14.8 kVA, sag ≈ 14.8/414.8 ≈ 3.6 percent.
3. df/dt = 60 × 18/(2 × 2.0 × 120) = 1080/480 = 2.25 Hz/s upward. After 0.3 s, Δf ≈ +0.68 Hz, about 60.68 Hz. Responses: battery inverter absorbing power (charging) under droop/virtual inertia within cycles, and frequency-watt PV curtailment; both must be configured before the event, not improvised.
4. PV output falls linearly from 55 kW at 60.2 Hz to 0 at 61.2 Hz: slope 55 kW/Hz. Balance at 20 kW needs a reduction of 35 kW, Δf = 35/55 ≈ 0.64 Hz above 60.2, so about 60.84 Hz — high enough to check equipment limits and whether dump load or earlier curtailment is preferable.
5. Remaining headroom = 30 − 12 = 18 kW. Risk: the deferrable load may already be off (tank hot) when the event occurs, or the relay fails; crediting it converts a stability reserve into a probability. Mitigation: only credit load confirmed on, or hold battery reserve for the uncredited case.
6. At separation the inverter must swing from −5 kW (charging) to supplying the 22 kW import plus its own charging load disappears: net step = 22 + 5 = 27 kW, ending at +22 kW output. Rating 30 kW is adequate with 8 kW margin — not enough for a large motor start simultaneously; sequencing or load shedding must cover that coincidence.

## Essay prompts

1. Design the disturbance budget for a mini-grid serving a small village: list credible events with magnitudes and rates, assign responders, and size power and energy reserves. Identify which event, not average energy, sets the battery size.
2. Overfrequency at noon and underfrequency in the evening can be one energy-management failure. Explain the mechanism and compare frequency-watt curtailment, dump loads, storage scheduling, and deferrable-load control as remedies.
