# Topic 2 — Frequency Control and Power Balance

Voltage is local; frequency is global. In a synchronous AC system every generator and motor turns in lockstep, so frequency is a single number for the whole interconnected grid — 60 Hz in Brazil — and it is the visible residue of the instantaneous balance between generation and load. Generate slightly more than is consumed and the surplus accelerates every rotating machine, raising frequency. Consume more and the machines pay the deficit from their kinetic energy, slowing down. Frequency control is therefore energy accounting performed in real time, and a mini-grid with a few tens of kilowatts feels every kettle that a national grid would never notice.

## The swing equation in one line

For a synchronous machine or an aggregate system with inertia constant H (seconds) on base power S_base, the initial rate of change of frequency after a power imbalance ΔP (generation minus load) is

$$ \frac{df}{dt} = \frac{f_0 \, \Delta P}{2 H S_{base}} $$

H is the stored kinetic energy at rated speed divided by rated apparent power: a diesel genset might have H ≈ 2–4 s, a large steam turbine 4–7 s. A 100 kVA mini-grid genset with H = 3 s stores 300 kJ of kinetic energy. A sudden 10 kW load step (ΔP = −10 kW) gives df/dt = 60 × (−10)/(2 × 3 × 100) = −1.0 Hz/s initially. Left uncorrected for half a second, frequency would fall about 0.5 Hz. That is the timescale on which governors, battery inverters, or load shedding must act; human operators are not part of this loop.

Photovoltaic inverters and batteries have no inherent rotating inertia. A grid-following inverter measures the existing frequency and injects current accordingly; it contributes nothing to H. A grid-forming inverter with a battery can emulate inertia by injecting power proportional to df/dt, but only within its current limit and only while the battery has charge headroom in the needed direction. "Virtual inertia" is a control law backed by stored energy, not a free property of software.

## Primary control: droop

The first stabilising response is droop: each generator reduces output as frequency rises, following P = P_set − (1/R_droop)(f − f_set) in suitable units. Droop is conventionally quoted as the percentage frequency change that moves output across its full range. A 4 percent droop on a 60 Hz machine means full output swing over 2.4 Hz. A 50 kW unit with 4 percent droop therefore changes output by 50/2.4 ≈ 20.8 kW per hertz. Two such units sharing a 10 kW load increase settle where their combined response supplies 10 kW: Δf = −10/(2 × 20.8) ≈ −0.24 Hz, so frequency rests near 59.76 Hz until slower control restores it. Droop deliberately leaves a steady-state frequency error; that error is the signal that shares load between machines without any communication between them.

Load itself helps. Many loads draw less power as frequency (and usually voltage) falls — motors slow, resistive loads are frequency-insensitive but voltage-sensitive. A combined load-damping coefficient of order 1–2 percent of load per percent of frequency change is a common planning figure. On a 60 kW mini-grid, 1.5 percent per 0.6 Hz (1 percent) is about 1.5 kW/Hz of free stabilising response — small next to governor droop, but always present and instantaneous.

## Secondary and tertiary control

Primary droop arrests the fall; it does not restore 60.00 Hz. Secondary control (automatic generation control on large grids, a slower integral loop or operator adjustment on a mini-grid) shifts setpoints to bring frequency back and, on interconnected systems, restores scheduled interchange with neighbours. Its timescale is tens of seconds to minutes. Tertiary control, minutes to hours, redispatches units economically and restores reserves consumed by the first two layers. The layering is a general pattern in this sprint: fast local physics first, slower optimisation later, each layer assuming the previous one held.

Reserves are the fuel of all three layers. A unit at full output has no upward reserve whatever its droop setting says. A PV plant at maximum power point likewise cannot increase output on command; it can only curtail downward, or be deliberately operated below maximum (deloaded) to hold headroom, trading energy for reserve. A battery held at 50 percent state of charge with 20 kW of inverter headroom is 20 kW of upward and downward reserve until its energy runs out: at 20 kW, 5 kWh of usable margin is fifteen minutes. Power reserve and energy reserve must both be specified; confusing them is a standard mini-grid design error.

## Frequency limits and protection

Equipment tolerates only a band. Sustained operation far from nominal overheats motors and transformers (flux rises as V/f rises), and protective relays disconnect generators and loads at thresholds — underfrequency load shedding, for example, drops blocks of load in steps as frequency falls through settings such as 59.5, 59.0, 58.5 Hz on a 60 Hz system (exact settings are operator-specific). Load shedding is not a failure of design philosophy; it is the designed last layer, sacrificing some load to save the island. The design failure is needing it for routine events because reserves were never procured.

Rate of change of frequency (RoCoF) is its own limit. Relays and some inverter anti-islanding functions trip on |df/dt| above a threshold, historically around 0.5–2 Hz/s depending on the code. A low-inertia mini-grid that experiences −1.0 Hz/s from a routine motor start can trip its own PV inverters, converting a manageable dip into a collapse. Raising effective inertia, soft-starting large motors, and coordinating RoCoF settings with realistic event sizes are one problem, not three.

> **Misconception:** Frequency is set by the generators' nameplates and stays at 60 Hz unless something breaks. Frequency is the integral of the power imbalance; it moves continuously, and its deviation is precisely the signal that droop control uses to share load. A system glued exactly to 60.00 Hz with no deviation has no primary control working at all.

## Worked examples

**Example 1 — Initial RoCoF.** A mini-grid has S_base = 200 kVA, aggregate H = 2.5 s, and loses a 30 kW PV infeed to a cloud edge faster than controls respond. df/dt = 60 × (−30)/(2 × 2.5 × 200) = −1.8 Hz/s. If battery response begins after 0.2 s, frequency has already fallen roughly 0.36 Hz (ignoring droop during the interval). The numbers argue for fast storage or PV ramp-rate limits, not bigger diesel governors alone.

**Example 2 — Droop sharing.** Unit A: 40 kW, droop 4 percent. Unit B: 80 kW, droop 4 percent. Sensitivities: A gives 40/2.4 ≈ 16.7 kW/Hz, B gives 80/2.4 ≈ 33.3 kW/Hz. A 15 kW load increase settles at Δf = −15/50 = −0.30 Hz, with A picking up 5 kW and B 10 kW — proportional to rating, as equal percentage droop intends.

**Example 3 — Reserve energy.** A battery must cover a 25 kW deficit for 12 minutes while a diesel starts and synchronises. Energy needed: 25 × 0.2 = 5.0 kWh delivered; at 92 percent discharge efficiency the battery must give up 5.0/0.92 ≈ 5.4 kWh of stored energy. If that margin must exist in both directions, state of charge must be held at least 5.4 kWh from each end of the usable window.

## Exercises

1. A 150 kVA genset has H = 3.5 s. A 12 kW load is switched on suddenly. Find the initial df/dt and the approximate frequency after 0.4 s if nothing responds.
2. A 60 kW unit has 5 percent droop. How many kW per hertz does it contribute? What steady frequency results if it alone absorbs a 9 kW load increase from a 60.00 Hz setpoint?
3. Two units, 30 kW at 3 percent droop and 60 kW at 6 percent droop, share a 12 kW increase. Find Δf and each unit's share. Comment on the sharing ratio versus ratings.
4. A battery inverter can inject 40 kW and the battery holds 8 kWh of usable energy above its minimum state of charge. For how long can it cover a 32 kW deficit at 94 percent efficiency?
5. Load damping is 2 percent of load per 1 percent frequency change on an 80 kW mini-grid. Express the damping in kW/Hz. What fraction of a 10 kW step does damping alone absorb at Δf = −0.5 Hz?
6. A PV plant of 50 kWp is deloaded to 90 percent of available power at solar noon to hold reserve. How much upward reserve exists, and how much energy is forgone in 4 hours if available power stayed at 50 kW?

## Solutions

1. df/dt = 60 × (−12)/(2 × 3.5 × 150) = −720/1050 ≈ −0.69 Hz/s. After 0.4 s, Δf ≈ −0.27 Hz, so about 59.73 Hz, before droop and damping (which would reduce the fall).
2. Full swing over 0.05 × 60 = 3.0 Hz, so 60/3.0 = 20 kW/Hz. Δf = −9/20 = −0.45 Hz; frequency settles near 59.55 Hz until secondary control acts.
3. Sensitivities: 30/(0.03 × 60) = 30/1.8 ≈ 16.7 kW/Hz; 60/(0.06 × 60) = 60/3.6 ≈ 16.7 kW/Hz. Total 33.3 kW/Hz, Δf = −12/33.3 = −0.36 Hz, each unit picks up 6 kW. Equal absolute response despite 2:1 ratings — the smaller unit is loaded proportionally twice as hard, which is why percentage droop is normally matched.
4. Deliverable energy = 8 × 0.94 = 7.52 kWh. Time = 7.52/32 ≈ 0.235 h ≈ 14 minutes.
5. One percent of 60 Hz is 0.6 Hz; 2 percent of 80 kW is 1.6 kW per 0.6 Hz, i.e. about 2.67 kW/Hz. At Δf = −0.5 Hz damping absorbs about 1.33 kW, roughly 13 percent of the step.
6. Reserve = 0.10 × 50 = 5 kW upward. Energy forgone = 5 kW × 4 h = 20 kWh, the explicit price of that reserve if it is never called.

## Essay prompts

1. A mini-grid replaces its diesel genset with PV and batteries. Trace what happens to inertia, RoCoF, droop response, and reserve energy, and specify what the battery inverter must do — with numbers — to replace each function the rotating machine provided for free.
2. Droop control leaves a steady-state frequency error on purpose. Explain why that error is a feature for load sharing, what secondary control adds, and what goes wrong if every unit tries to hold exactly 60.00 Hz independently.
