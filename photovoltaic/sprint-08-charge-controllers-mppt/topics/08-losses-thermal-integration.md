# Topic 8 — Losses, Thermal Behaviour, and System Integration

A charge controller is one link in an energy chain, and its losses interact with cable losses, battery efficiency, and inverter behaviour. This topic assembles the sprint into system-level accounting: where energy goes between module terminals and AC load, how heat limits electronics, and how controllers coordinate with inverters, generators, and battery management systems in hybrid architectures.

## The loss chain

From array maximum power to AC load through storage, representative factors multiply: tracking and conversion 0.97, cable 0.98, battery round-trip 0.80 (lead-acid) or 0.95 (LFP), inverter 0.92. Combined: lead-acid path ≈ 0.97 × 0.98 × 0.80 × 0.92 ≈ 0.70; LFP path ≈ 0.83. Energy used directly in daytime skips the battery factor: about 0.88–0.90 through controller and inverter, or higher with DC loads. Two design lessons follow. First, daytime load shifting is worth 10–25 percent of shifted energy. Second, battery chemistry dominates the chain; controller efficiency differences of 1 percent are minor beside storage losses, though they still matter as heat.

Cable loss deserves its own arithmetic because it is chosen by the installer. Loss is I²R; voltage drop is IR. A 60 A charging current through cable loop resistance 20 mΩ drops 1.2 V and wastes 72 W. Worse, voltage drop between controller and battery corrupts regulation: the controller senses its own terminals, so the battery receives absorption voltage minus drop, undercharging chronically. Remote voltage sensing, short thick battery cables, and controllers mounted near batteries are the remedies. Array-side cables at high voltage and low current lose little, another dividend of MPPT string design.

## Thermal behaviour

Every watt of conversion loss heats the enclosure. A controller converting 3 kW at 97 percent dissipates 90 W, comparable to a bright incandescent lamp in a sealed box. Derating curves, mounting orientation, clearance, and ambient temperature decide sustained output; dust on heatsinks and blocked vents quietly reduce it further. Batteries and electronics also have opposite thermal preferences in one respect: electronics derate when hot, lead-acid batteries need temperature-compensated voltage when hot, and lithium batteries must not charge when cold. A single enclosure serving both must satisfy all three, or separate them thermally.

Failure modes follow heat and transients: electrolytic capacitors age with temperature, MOSFETs fail from voltage spikes when batteries disconnect under charge, terminals loosen and heat under thermal cycling. Torque checks, surge protection on array lines, and never disconnecting the battery under charge are operational defences. Lightning-induced surges on long array cables are a leading cause of controller death in rural systems; surge protective devices and earthing, covered in later sprints, belong in the design from the start.

## Coordination in hybrid systems

In hybrid systems the controller shares the battery with an inverter-charger and possibly a generator. Charge sources must agree on voltage setpoints or one will curtail while another overcharges; synchronised settings and shared sensing are required, as with parallel controllers. Generator charging should bulk-charge efficiently and stop before the absorption tail, letting solar finish, per the previous sprint. Inverter low-voltage cutoffs must coordinate with battery discharge limits and controller load disconnects so protection acts in the intended order. Communications buses let battery management systems impose dynamic limits on all chargers simultaneously; loss of communication must default to conservative settings, not unlimited operation.

Monitoring closes the loop: daily harvest, stage durations, battery voltage extremes, and clipping hours reveal whether array, controller, and battery remain matched as loads grow and batteries age. A system that stops reaching float, clips longer each year, or shows rising battery temperature is announcing a mismatch before it becomes a failure.

Earthing and surge protection integrate the controller into the building's electrical safety system. Array frames, controller chassis, and battery negative bonding follow the earthing design for the whole installation; improvised separate earth rods can create dangerous potential differences during faults and lightning events. Surge protective devices on array and battery lines clamp transients that would otherwise destroy input stages, and their status indicators belong on the inspection list. These topics return in the wiring and safety sprints; the point here is that controller selection includes its protection ecosystem, not only its conversion stage.

Commissioning measurements verify integration: absorption voltage at battery terminals, charging current against array expectation, temperature rise after an hour at high power, stage transitions, alarm and disconnect behaviour, and logged data sanity. An hour of measurement at handover prevents years of silent underperformance.

The quantitative habit to retain is checking the operating point actually achieved against the operating point available, at the temperature, state of charge, and load condition of the moment, rather than comparing nameplate figures measured under unrelated conditions.

Remote monitoring turns these checks into trends, provided sensors are calibrated and someone reviews them; unreviewed data logging is decoration, while a monthly glance at harvest, stage time, and extremes catches drift early.

Spares strategy follows criticality: a controller whose failure stops water pumping or communications justifies a shelf spare and documented swap procedure, while a lighting system can wait for delivery.

> **Misconception:** Controller efficiency is the main loss to optimise, and components that individually meet specification will cooperate automatically. Storage round-trip loss dwarfs conversion loss, cable voltage drop silently corrupts regulation, and unsynchronised charge sources fight. System integration — setpoints, sensing, thermal placement, protection order — decides performance more than any single datasheet efficiency.

## Worked examples

**Example 1 — Loss chain comparison.** Array delivers 10 kWh at maximum power. Through MPPT (0.97), cable (0.98), LFP storage (0.95), inverter (0.92): AC energy ≈ 10 × 0.83 = 8.3 kWh. Through lead-acid storage (0.80): ≈ 7.0 kWh. Used directly in daytime through controller and inverter: 10 × 0.97 × 0.98 × 0.92 ≈ 8.75 kWh. Daytime shifting beats even LFP storage.

**Example 2 — Cable drop corrupting regulation.** Charging current 50 A, cable loop 15 mΩ. Drop = 0.75 V; loss = 37.5 W. Controller holds 57.6 V at its terminals; battery sees 56.85 V, below intended absorption, so absorption current stays high, termination by tail current misreads, and the battery undercharges. Remote sensing or halving cable resistance fixes regulation, not just efficiency.

**Example 3 — Enclosure heat.** Controller loss 90 W in an enclosure with thermal resistance to ambient of 0.25 °C/W raises internal temperature 22.5 °C above ambient. At 35 °C ambient, internals reach about 57.5 °C, into derating for many units. Ventilation or a larger enclosure is a performance component.

## Exercises

1. Compute AC energy from 12 kWh array energy through factors 0.97, 0.99, 0.82, 0.93. Which factor dominates loss?
2. Charging current 80 A through 10 mΩ loop: find drop and loss. Battery absorption intended 28.8 V; what does the battery receive if the controller regulates its own terminals?
3. A controller converts 4 kW at 96.5 percent. Find heat dissipation. Enclosure thermal resistance 0.2 °C/W, ambient 30 °C: estimate internal temperature.
4. Two chargers share a battery: solar absorption 57.6 V, generator charger absorption 58.4 V. Describe behaviour and correct coordination.
5. Daytime shifting moves 3 kWh/day from stored LFP path (0.83 overall) to direct path (0.875). Find daily and annual energy saved.
6. A system that reached float by 13:00 in its first summer now rarely reaches float, with unchanged array. List three candidate causes and the logged evidence distinguishing them.

## Solutions

1. Combined factor = 0.97 × 0.99 × 0.82 × 0.93 ≈ 0.733; AC ≈ 8.8 kWh. Battery round-trip 0.82 dominates.
2. Drop = 0.8 V; loss = 64 W. Battery receives 28.8 − 0.8 = 28.0 V, chronically undercharged.
3. Loss = 4000 × 0.035/0.965 ≈ 145 W if 4 kW is output, or 140 W if input; accept about 140–145 W. Temperature rise ≈ 145 × 0.2 = 29 °C; internal ≈ 59 °C.
4. The generator charger drives voltage above solar setpoint, so solar curtails and the battery is held at the higher voltage longer than intended. Coordinate identical setpoints, shared sensing, and generator stop criteria before absorption tail.
5. Saving fraction per kWh shifted: energy required falls from 3/0.83 to 3/0.875, saving about 0.19 kWh/day of array energy, roughly 68 kWh/year. Accept equivalent framing.
6. Battery capacity fade or rising resistance; load growth; array soiling, shading, or module degradation; controller derating from heat or dust. Evidence: harvest kWh trend, stage durations, battery voltage extremes, peak power trend, temperature logs.

## Essay prompts

1. Assemble the full loss chain from array to AC load for lead-acid and LFP systems, direct and stored paths. Where should design effort go first, second, and third?
2. Integration failures — unsynchronised chargers, cable-drop regulation error, thermal derating, protection-order conflicts — rarely appear on datasheets. Analyse each with numbers and commissioning checks.
