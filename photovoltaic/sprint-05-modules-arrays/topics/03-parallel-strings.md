# Topic 3 — Parallel Strings and Array Building

Parallel connection is the dual of series: voltage is common, currents add. Strings of equal length connected in parallel at a combiner or inverter input sum their currents at the string voltage. Ten strings of 13.4 A give 134 A at about 850 V for a 114 kW array section. Parallel connection scales power while holding voltage in the inverter's window; series connection reaches the window, parallel fills it. The I–V curve of a parallel combination adds currents at equal voltage. Identical strings scale cleanly; strings at different voltages — different lengths, orientations or temperatures — force a common voltage and each operates off its own maximum-power point, losing the difference. Parallel strings should therefore match in length and orientation, or use separate MPPT inputs, which modern inverters provide in multiples precisely for roofs with several orientations.

Mismatch in parallel is gentler than in series. A shaded string in parallel with unshaded strings simply contributes less current; its voltage is held by the others, and blocking behaviour of its own cells prevents large reverse currents in normal operation. The loss is roughly the shaded string's share, not the whole array's. This asymmetry — series shares fate, parallel shares only voltage — guides layout: shade-prone modules grouped into their own string on their own MPPT input lose only their contribution, while the same modules sprinkled through every series string throttle everything. Array layout is loss allocation decided in advance.

Protection requirements arise from parallel fault currents. If a string develops a short circuit, the other parallel strings can drive reverse current into it: with N strings, fault current approaches (N − 1) × I_sc. Module maximum series fuse rating, commonly 20–30 A, bounds tolerable reverse current. With I_sc = 13.9 A, two strings in parallel can drive at most about 13.9 A into a faulted string, within a 25 A fuse rating, so string fuses may be omitted; three strings can drive 27.8 A, exceeding it, so each string needs a fuse rated between 1.25 × I_sc and the module maximum. Exact rules belong to installation standards and qualified design; the physics is current addition into a fault. Blocking diodes were the historical alternative to fuses; fuses are preferred for lower loss and clearer fault indication, while blocking diodes retain niche uses.

Current scaling drives component ratings. Combiner boxes, DC switchgear, inverter input current per MPPT and cable sizes must carry summed string currents with safety factors for irradiance above 1000 W/m². Inverter MPPT inputs have both maximum operating current and maximum short-circuit current ratings; paralleling strings must respect both, using module I_sc corrected for conditions. Oversizing the array relative to inverter AC rating (DC/AC ratio 1.1–1.4 in many designs) clips midday peaks slightly in exchange for more morning, evening and cloudy energy; the clipping calculation belongs to inverter and sizing sprints, but its array-side input is parallel current addition.

Grounding, insulation monitoring and arc-fault detection watch the parallel array for faults that current addition makes energetic. A ground fault in a large parallel array can draw substantial current through unintended paths; insulation resistance monitoring and residual-current detection interrupt operation. These protections are system topics; at array level the principle is that parallel energy sources feed faults as willingly as loads, and protection design scales with total parallel current.

Layout arithmetic closes the topic. An array of 600 modules, strings of 25, gives 24 strings; at I_mp = 13.4 A total current if all paralleled is 322 A, divided among inverter MPPT inputs as design requires; power is 600 × 570 W = 342 kWp. Row layout, orientation groups and MPPT allocation partition those strings so that shade, orientation and maintenance isolation align with electrical boundaries. The array is not a pile of modules but a network whose topology decides loss behaviour under every non-ideal condition.

Parallel design interacts with inverter architecture. Central inverters aggregate many strings through combiners into few MPPT inputs, suiting uniform utility arrays and concentrating maintenance. String inverters distribute MPPT inputs across the array, suiting varied orientation and terrain and limiting fault scope. Microinverters and optimisers move conversion or tracking to module level, eliminating parallel-string design almost entirely at higher component count. The choice is economic and operational, but the underlying quantities are those of this topic: summed currents, fault energy, voltage matching and monitoring granularity. Architecture names change; current addition does not.

Cable and busbar sizing follow summed current with temperature and grouping derating. A combiner output carrying 150 A DC needs conductor, terminals and switchgear rated accordingly, with voltage drop budgeted against energy loss. Aluminium conductors may replace copper at large sizes with appropriate terminations. These are qualified-design matters, but array designers must allocate space, ventilation and access for the equipment parallel currents require, rather than discovering at installation that combiners cannot be placed or cooled.

Parallel architecture decides how gracefully a plant degrades. Many small parallel units lose capacity in small increments; few large units lose it in blocks. Availability modelling — expected energy given failure rates and repair times — belongs in architecture comparison alongside efficiency. Redundancy is purchased with parallel granularity, and its value depends on revenue at risk per outage.

Monitoring granularity follows parallel topology: string-level current sensing finds missing strings, combiner-level sensing finds missing combiners, and module-level electronics find missing modules. Finer granularity costs more and localises faults faster; the trade is operational, and it is decided when parallel architecture is chosen.

Parallel topology also determines maintenance isolation: sections that can be disconnected independently keep the rest of the plant earning during repair. Availability value belongs in architecture comparison alongside first cost and efficiency.

> **Misconception:** Parallel strings are simply more of the same, with no new constraints. Currents add into faults as well as loads, forcing fuse and rating calculations, and voltage mismatch between paralleled strings wastes power unless MPPT inputs separate them.

## Worked examples

1. **Parallel ratings.** 8 strings, each V_mp = 850 V, I_mp = 13.4 A. Combined: 850 V, 107 A, P = 91 kW.
2. **Fault current.** 5 parallel strings, I_sc = 13.9 A. Reverse current into a shorted string ≈ 4 × 13.9 = 55.6 A, far above a 25 A module fuse rating: string fuses required.
3. **Fuse window.** I_sc = 13.9 A, module max fuse 30 A. Fuse rating must exceed 1.25 × 13.9 = 17.4 A and not exceed 30 A; a 20 or 25 A DC-rated fuse fits the window (final selection by qualified design to applicable standards).

## Exercises

1. 12 strings, V_mp = 780 V, I_mp = 13.2 A each. Find combined current and power.
2. How many strings of I_sc = 14.0 A can parallel without string fuses if module max fuse rating is 25 A? Use reverse current (N − 1)I_sc ≤ 25 A.
3. Two strings of different length, V_mp 850 V and 765 V, paralleled on one MPPT. Explain the loss mechanism and the remedy.
4. Array 480 modules of 570 W, strings of 24. Find string count, array power, and total I_mp if all paralleled (I_mp = 13.4 A per string).
5. Inverter MPPT max operating current 40 A, string I_mp = 13.4 A, I_sc = 13.9 A. How many strings by operating current? What second rating must be checked?
6. A shaded string contributes 40% of normal current; it is one of six parallel strings. Estimate array power loss fraction, and contrast with the same shading distributed as one module in each series string without bypass.

## Solutions

1. Current = 158 A. Power = 780 × 158 = 123 kW.
2. (N − 1) × 14.0 ≤ 25 gives N − 1 ≤ 1.79, so N ≤ 2 strings without fuses.
3. Common voltage forces at least one string off its maximum-power point; the shorter string may be pushed toward or beyond its V_oc. Remedy: equal string lengths or separate MPPT inputs.
4. Strings = 20. Power = 274 kWp. Total I_mp = 20 × 13.4 = 268 A, divided among MPPT inputs in practice.
5. floor(40/13.4) = 2 strings (26.8 A); a third would give 40.2 A, marginally over. Also check maximum short-circuit current rating against 3 × 13.9 = 41.7 A if considering three.
6. Loss = (1 − 0.40)/6 = 10% of array power. Distributed in series without bypass, each string throttled toward the shaded module's current could lose several times more; bypass diodes convert it to substring losses instead.

## Essay prompts

1. Contrast series and parallel mismatch behaviour and derive layout rules for shade-prone and multi-orientation arrays.
2. Parallel fault currents: derive the (N − 1)I_sc rule, fuse window logic, and why protection scales with parallel count.
