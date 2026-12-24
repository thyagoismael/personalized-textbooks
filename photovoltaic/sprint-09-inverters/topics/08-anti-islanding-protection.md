# Topic 8 — Anti-Islanding, Synchronisation, and Protection

When the utility grid disconnects — for a fault, maintenance, or storm damage — a grid-tie inverter must stop energising the network. An unintentional island, where local generation sustains a section of supposedly dead grid, endangers line workers who expect dead conductors, damages equipment when grid reconnects out of phase, and leaves voltage and frequency uncontrolled. Anti-islanding protection is therefore a certified safety function, not a feature. This topic explains detection methods, synchronisation, and the wider protection suite, at awareness level; grid connection work belongs with qualified professionals and utility approval.

## The islanding problem

Consider a street transformer disconnected by a fuse, with rooftop inverters still connected to house loads. If generation roughly matches load, voltage and frequency can remain near normal, and passive detection sees nothing wrong. The island can persist, back-feeding through the transformer to higher voltage levels — a 220 V island can energise a medium-voltage line through transformer ratio. Workers treating the line as dead face lethal voltage. Reconnection of the grid to a live island at arbitrary phase causes current surges damaging inverters, motors, and transformers.

Detection must therefore work even when generation matches load, the non-detection zone of passive methods. Standards require disconnection within a specified time, commonly 2 seconds, under tested balanced-load conditions.

## Passive and active detection

Passive methods monitor voltage magnitude, frequency, rate of change of frequency, and phase jumps. If load and generation mismatch, island voltage or frequency drifts outside windows and the inverter trips. Windows are set by grid code, balancing nuisance tripping against detection speed. Passive methods alone have a non-detection zone near perfect balance.

Active methods perturb output slightly — frequency shift, reactive-power variation, impedance measurement — and observe response. Connected to a stiff grid, perturbations are absorbed; islanded, they drive frequency or voltage away until passive limits trip. Frequency-shift methods bias output frequency upward or downward each cycle; in an island the bias accumulates (positive feedback) and frequency runs to the trip threshold, while grid connection holds frequency fixed. Active methods shrink the non-detection zone to negligible size at the cost of minute waveform perturbation, coordinated so multiple inverters do not cancel each other's perturbations; standards and certification testing verify behaviour, including multi-inverter cases.

## Synchronisation and reconnection

Before connecting, the inverter measures grid voltage, frequency, and phase, waits a specified observation period for stable grid, then ramps output gradually. Phase-locked loops track grid angle continuously; current injection references that angle. After a disturbance, reconnection delays (often minutes) prevent fleets of inverters reconnecting simultaneously into a recovering grid and causing a second disturbance. Ramp-rate limits similarly smooth return of generation.

Fault ride-through requirements pull the other way for brief disturbances: large fleets tripping simultaneously on a voltage dip can collapse a grid that would otherwise recover. Modern codes require inverters to stay connected through defined voltage-time envelopes, inject reactive current to support voltage, and disconnect only for sustained or severe abnormality — while anti-islanding still requires prompt disconnection of a true island. Distinguishing grid fault from island is the protection engineer's core problem, solved by tested combinations of passive windows, active methods, and ride-through curves.

## Wider protection suite

Inverter protection includes over/under-voltage and frequency, DC injection limits (direct current into AC grid saturates distribution transformers), residual-current monitoring for transformerless designs, insulation resistance monitoring of the array, arc-fault detection in some jurisdictions, over-temperature derating and shutdown, and reverse-polarity and surge protection. Battery and hybrid inverters add battery over/under-voltage, charge limits, backup-output overload and short-circuit control, and transfer interlocking so backup output never back-feeds the grid connection. Earthing, surge protective devices, and disconnects complete the installation protection, covered in wiring and safety sprints.

Certification testing verifies these functions against standards; in Brazil, INMETRO certification and utility requirements apply to grid-connected inverters. Settings such as voltage windows and reconnection delays are grid-code parameters, sometimes utility-specified, not user preferences.

Testing regimes reproduce islanding in laboratories with resonant loads tuned to balance generation at unity power factor — the hardest detection case — across power levels and load quality factors. Multi-inverter tests check that active methods reinforce rather than cancel. Certification marks attest that a specific hardware and firmware version passed; firmware updates affecting protection require re-verification discipline from manufacturers, and installers must not defeat or misconfigure protection settings.

Utility practice adds its own layers: visible disconnect switches where required, labelling at service entrances warning of dual supply, and work procedures treating conductors as live until proven dead. Anti-islanding electronics are one layer in a safety system that includes switching, earthing, labelling, and human procedure. No single layer is trusted alone, which is the correct engineering posture for a hazard that can kill.

Hybrid backup systems must prove their transfer interlocking cannot back-feed: mechanical or monitored electrical interlocks, fail-safe states on control-power loss, and periodic self-test. The intentional island is safe precisely because separation is verified, not assumed.

Settings records — voltage and frequency windows, delays, ramp rates — form part of the connection agreement and should be documented at commissioning.

Periodic functional testing, where standards or utilities require it, verifies protection still operates years after commissioning.

> **Misconception:** Anti-islanding is a bureaucratic obstacle and a competent inverter could simply keep powering the house. Uncontrolled islands kill line workers, damage equipment on reconnection, and provide poor voltage quality. Intentional islanding is legitimate only in designed hybrid systems that disconnect from grid by interlocked transfer equipment before forming a local supply.

## Worked examples

**Example 1 — Balanced island.** House load 3 kW resistive, inverter generating 3 kW at 220 V. Grid disconnects; load voltage remains near 220 V because generation matches load. Passive voltage detection sees no abnormality. Active frequency shift biases frequency by, say, 0.1 Hz per cycle of positive feedback; within a second frequency drifts beyond the trip window and the inverter disconnects. Balance defeats passive methods, not active ones.

**Example 2 — Back-feed voltage.** An island at 220 V connects through a distribution transformer with ratio 13.8 kV/220 V, about 63:1. Back-fed medium-voltage line voltage ≈ 220 × 63 ≈ 13.9 kV. A conductor expected dead carries distribution voltage: the lethal core of the islanding hazard.

**Example 3 — Reconnection surge.** Grid reconnects to an island 180° out of phase: voltage difference across reconnecting switch approaches 2 × 311 ≈ 622 V peak, driving surge current limited only by network impedance. At 1 Ω loop impedance, peak current approaches 622 A, damaging equipment and tripping protection. Synchronisation and verified disconnection prevent the scenario.

## Exercises

1. Island load 4 kW, generation 3.6 kW. Estimate island voltage if load is resistive and inverter behaves as current source maintaining power, using V ∝ √P scaling from 220 V at balance.
2. Transformer ratio 11 kV/380 V three-phase. Island line voltage 380 V back-feeds to what medium voltage?
3. Frequency trip window is 59.5–60.5 Hz. Active shift adds 0.05 Hz per cycle at 60 Hz in an island. How many cycles and how long to trip from 60.0 Hz, ignoring load effects?
4. Reconnection delay 5 minutes, ramp rate 10 percent of rated power per minute. A 6 kW inverter reconnects; how long to full output after delay, and why limit ramp?
5. DC injection limit is 0.5 percent of rated current. Rated current 25 A. Maximum DC injection? Why does DC injection matter?
6. Distinguish intentional islanding in a hybrid system from unintentional islanding, listing interlocking and control differences.

## Solutions

1. V ≈ 220 × √(3.6/4.0) ≈ 220 × 0.949 ≈ 209 V, inside many voltage windows: passive detection may not trip promptly, illustrating the non-detection zone.
2. Ratio ≈ 28.9; back-feed ≈ 380 × 28.9 ≈ 11 kV, full distribution voltage.
3. Need 0.5 Hz shift: 10 cycles, about 0.17 s, well within 2 s requirements; real systems include filtering and confirmation delays.
4. Ramp to full takes 10 minutes after the 5-minute delay. Ramp limits prevent simultaneous fleet reconnection from disturbing recovering grid voltage and frequency.
5. Maximum DC = 0.005 × 25 = 0.125 A. DC saturates distribution transformer cores, causing heating, distortion, and protection misoperation.
6. Intentional: transfer switch physically disconnects grid before backup output energises local loads; inverter grid-forms with voltage/frequency control and overload protection; reconnection only after grid verification and synchronisation. Unintentional: inverter keeps energising grid conductors without isolation, control, or permission.

## Essay prompts

1. Explain the islanding hazard, non-detection zone, passive and active detection, and certification testing. Why is balanced load the hardest case?
2. Anti-islanding and fault ride-through pull in opposite directions. Analyse the protection compromise in modern grid codes, including reconnection delay and ramp limits.
