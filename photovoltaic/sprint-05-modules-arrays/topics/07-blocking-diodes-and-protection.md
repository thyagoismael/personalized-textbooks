# Topic 7 — Blocking Diodes, Fuses and Array Protection Concepts

Protection in an array answers a simple question: when something fails, where does the energy go, and what limits it? The devices are bypass diodes (Topic 5, inside modules), string fuses, blocking diodes, surge protection devices, earthing and insulation monitoring. This topic treats concepts and ratings at awareness level; selection and installation for real systems belong to qualified designers and installers under applicable standards and, in Brazil, NR-10. The physics, however, is accessible and determines the ratings.

A **blocking diode** in series with a string or module prevents reverse current into it: from parallel strings into a faulted string, or from a battery into an array at night in older off-grid designs. Its cost is continuous forward drop, about 0.5–0.9 V at string current, dissipating roughly 7–12 W per string and losing about 0.1% of string voltage at 850 V but a painful fraction in low-voltage battery systems — one reason modern charge controllers use MOSFET-based reverse protection with millivolt drops. For parallel-string fault protection, fuses have largely replaced blocking diodes: no standing loss, clear fault indication, and interruption of fault current rather than mere blocking. Blocking diodes remain where reverse current must be prevented without disconnecting, or in small systems where simplicity wins.

**String fuses** interrupt reverse fault current from parallel strings (Topic 3). Rating logic: fuse must carry normal string current with margin under maximum irradiance — commonly at least 1.25 × I_sc — and must not exceed module maximum series fuse rating, commonly 20–30 A, so that it opens before module conductors and junction boxes are damaged by reverse current. It must be DC-rated at full string voltage, with breaking capacity for prospective fault current. A fuse that opens silently converts a fault into lost production until monitoring notices the missing string current; string current monitoring in combiners or inverters is therefore part of protection, not luxury. Fuses in both poles may be required depending on earthing arrangement and standards.

**Surge protection devices (SPDs)** clamp transient overvoltages from lightning-induced surges and switching. PV arrays present large loop areas to induced surges; cable routing that minimises loop area, earthing of frames and structures, and SPDs at combiner and inverter DC inputs (and AC side) form layered defence. SPD selection — type, voltage rating above maximum string voltage, discharge current — is specialist design; awareness content is that surges are a leading cause of inverter and module damage in lightning-prone regions, generic Brazil included, and that an SPD without proper earthing path is decoration. Direct lightning protection of structures is a separate discipline with its own standards.

**Earthing and insulation**: module frames and mounting structures are earthed for fault and lightning equipotential bonding; the DC circuit itself is usually floating (unearthed) in modern transformerless systems, with insulation monitoring detecting first ground faults and residual-current monitoring detecting dangerous leakage. A first ground fault in a floating system draws little current but must be found before a second fault creates a short circuit through earth. Arc-fault detection, increasingly required in some jurisdictions, listens for the electrical signature of series arcs from damaged connectors — a leading fire cause — and shuts down the inverter. Rapid shutdown requirements in some codes force array voltage down when responders need roof access; module-level electronics often provide it.

Ratings arithmetic ties protection to array design. Prospective reverse current into a faulted string among N parallel strings is about (N − 1) × I_sc × 1.25 for irradiance margin. With I_sc = 13.9 A and N = 10 strings on one combiner without fuses, that is 156 A into a fault — enough to destroy module wiring. Hence fuses per string beyond two or three parallel strings, combiner busbars rated for summed currents, and DC switchgear rated for voltage and fault current. Protection is not an accessory added after layout; parallel count, fuse windows and monitoring are layout decisions.

Protection coordination extends to the AC side and the grid interface. Inverter anti-islanding, over/under-voltage and frequency trip settings, export limitation and fault ride-through are grid-protection functions treated in later sprints. DC protection and AC protection meet in the inverter, whose failure modes and certifications bound both. System design that treats DC array protection, inverter protection and grid requirements as one coordinated scheme avoids gaps at the interfaces, where faults historically hide.

Documentation is part of protection. Single-line diagrams showing string counts, fuse ratings, SPD locations, earthing arrangement and isolation points allow qualified maintainers to work safely and diagnose faults years later. Labels at combiners and inverters identify DC sources that remain live in daylight. Missing documentation converts routine maintenance into hazard. Protection engineering therefore includes information design, not only device selection.

Protection devices themselves fail and age: fuses corrode, surge devices degrade with each event and indicate end of life, diodes fail short or open. Inspection and replacement schedules are part of protection design. A protection scheme that cannot be inspected will silently expire, leaving the array defended on paper only. Maintainability is a protection property.

Protection design is reviewed whenever array topology changes: added strings, replaced inverters, new combiners. Fault currents and surge paths change with topology, and yesterday's adequate protection can become today's gap without any component failing.

Protection coordination is documented in single-line diagrams with ratings and isolation points, so qualified maintainers can work safely and diagnose faults years after the designers have left the project.

> **Misconception:** Fuses and diodes in PV arrays protect against the array's own normal current, like household circuits. Modules are current-limited; protection mainly limits reverse current from parallel strings and batteries into faults, plus surges and ground faults.

## Worked examples

1. **Fuse window.** I_sc = 14.05 A, module max fuse 30 A. Lower bound 1.25 × 14.05 = 17.6 A; choose 20 or 25 A DC fuse within window, final selection to standards by qualified designer.
2. **Blocking diode loss.** String 850 V, 13.4 A, diode drop 0.7 V: loss 9.4 W of 11.4 kW, 0.08%. In a 48 V battery system at 20 A, same diode loses 14 W of about 960 W, 1.5%, and voltage drop matters for charging.
3. **Prospective fault current.** N = 8 strings, I_sc = 13.9 A: reverse into fault ≈ 7 × 13.9 = 97 A; with 1.25 factor, 122 A design figure.

## Exercises

1. I_sc = 13.2 A, module max fuse 25 A. State fuse rating window and a suitable nominal choice.
2. N = 6 parallel strings, I_sc = 14.0 A. Prospective reverse fault current, with and without 1.25 factor.
3. Blocking diode drop 0.85 V at 18 A in a 600 V string. Loss watts and percentage of string power at I_mp = 17 A.
4. Why are fuses preferred over blocking diodes for parallel-string protection in large arrays? Give three reasons.
5. An SPD is installed but its earth lead is long and coiled. Why is protection compromised? Answer qualitatively.
6. A string fuse opens and no monitoring exists. Consequences for production and safety over following months.

## Solutions

1. Window: above 1.25 × 13.2 = 16.5 A, at most 25 A. Choose 20 A DC-rated fuse (subject to standards/design).
2. Reverse ≈ 5 × 14.0 = 70 A; with factor 87.5 A.
3. Loss = 0.85 × 18 = 15.3 W. String power ≈ 600 × 17 = 10.2 kW. Percentage ≈ 0.15%.
4. No standing forward-drop loss; interrupts fault and isolates string; fault indication via monitoring; blocking diode failure short removes protection silently, open removes string. Any three.
5. Lead inductance adds voltage L·di/dt during fast surge, so clamped voltage at equipment rises far above SPD rating; short, straight earth paths are essential.
6. Production loses one string indefinitely, undetected; the original fault remains uninvestigated and may worsen; monitoring converts protection operation into a maintenance event.

## Essay prompts

1. Compare bypass diodes, blocking diodes and string fuses: location, function, standing loss, failure modes and where each belongs.
2. Array protection as energy management: reverse fault currents, surges, ground faults and arcs, with the device answering each and the rating logic involved.
