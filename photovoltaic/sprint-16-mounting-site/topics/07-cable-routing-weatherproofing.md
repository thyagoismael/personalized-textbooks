# Topic 7 — Cable Routing and Weatherproofing

Cables connect modules to each other, strings to inverter or controller, and the system to the building. Outdoors, for decades, they face ultraviolet light, heat, water, rodents, abrasion on sharp edges, and movement in wind. Most cable failures are routing failures: cable left lying on a hot roof surface, draped across a sharp tile edge, pinched under a module, entering a box from above so water follows it in, or run without slack so thermal movement pulls connectors apart. This topic teaches routing and weatherproofing principles at awareness level. Making electrical connections, especially on energised DC strings, is qualified work (PV-017, PV-018).

**Support and protection.** DC string cables are clipped to rails or run in conduit/tray, never left resting on roof covering where they abrade, overheat and trap debris and water. Clips are UV-stable and sized to the cable; cable ties that embrittle in sun are a known failure. Where cable crosses sharp edges — tile edges, metal sheet cut edges, rail ends — it is protected by conduit, grommets or edge guards. Minimum bend radius (commonly about 4–6 times cable diameter for flexible solar cable; manufacturer data governs) is respected; tight bends damage insulation and conductors invisibly.

**Water management.** Water follows cables by gravity and capillarity. Entries into junction boxes and enclosures are from below where possible, with drip loops — a downward U in the cable before entry — so water drips off instead of running in. Glands are sized to the cable and tightened to seal; spare entries are blanked, not left open for insects and rain. Roof penetrations for cable entry use flashed, sealed fittings appropriate to the covering, positioned to shed water, never a hole with sealant smeared around a cable as the only defence. Sealant is a maintenance item with a finite life; flashing geometry is the durable defence.

**Connectors.** Module connectors are mated pairs from the same manufacturer and series; mixing brands that merely fit is a documented cause of overheating and arcing, because contact geometry and materials differ. Connectors are kept off the roof surface, out of standing water, and not under tension. Each mated pair is a potential failure point, which is an argument for minimising connector count and for documenting string layout so a faulty pair can be found. DC arcs at a failing connector do not self-extinguish like AC arcs (PV-018); connector quality is fire safety, not tidiness.

**Routing geometry and losses.** Route length sets voltage drop and cost. A string home run of 18 m each way at 13.25 A in 6 mm² copper: round-trip resistance about 36 m × 0.0031 ohm/m = 0.112 ohm; drop = 13.25 × 0.112 = 1.48 V on a 330 V string, 0.45% — acceptable. The same current on a low-voltage battery cable at 48 V would drop 3% and dissipate 20 W as heat. Routing should be as short as safely possible, avoid unnecessary loops, and keep positive and negative conductors together, which minimises loop area and thus induced voltage from nearby lightning strikes. Separation from other services, and identification of DC cables so future workers recognise them, follow current standards and are part of professional installation.

**Thermal and environmental ratings.** Outdoor DC cable is specified for UV resistance, temperature range and voltage (commonly 1,500 V DC rated solar cable). Ordinary building wire without UV rating degrades in sunlight within years. Cable under modules runs hot; ampacity is derated for temperature and grouping per standards. In rodent-prone areas, conduit or armoured routes protect against gnawing, a real cause of earth faults in rural installations. Birds nesting under arrays foul cables and modules; mesh guards around array perimeters are sometimes fitted, balanced against ventilation and access.

**Documentation.** The as-built cable route, string map (which modules form which string, in which order), connector locations and entry points are recorded with photographs before modules cover the evidence. Fault-finding in year 10 — a string at half voltage, an insulation fault after rain — is hours of work with a string map and days without one. Routing design therefore ends on paper: route drawing, cable sizes and lengths, voltage-drop calculation, and photographs filed with the design basis.

Inspection completes what routing design begins. At commissioning and periodic professional inspection, cable support, clip condition, connector seating, gland sealing, entry points and signs of abrasion, rodent damage or water tracking are checked against the as-built record. Thermal imaging under load finds high-resistance joints before they arc. Insulation resistance trending finds water ingress before earth faults trip the system on wet mornings. These inspections are cheap relative to array removal or fire damage, and they are scheduled in the maintenance plan at handover (PV-017, Topic 8). Owners contribute by reporting visible damage from ground level — fallen cables, displaced conduit, bird nesting, storm debris — and never by handling cables themselves. Routing quality is thus a lifecycle property: designed, installed, photographed, inspected and maintained, with each stage verifying the last.

Cable route length also affects fault behaviour and protection. Longer runs increase loop resistance, reducing fault current and slowing protective device operation; protection design accounts for the actual route, not the straight-line distance. Routes through hot roof voids derate ampacity; routes buried or in conduit have their own ratings and installation requirements. The as-built route record therefore serves electrical design verification as well as maintenance. Where routes must cross building elements, fire stopping and sealing are restored as standards require, by qualified persons. A cable route is an engineered path through a building, with thermal, mechanical, fire and fault implications at every metre.

> **Misconception:** "Cable is cable; if it carries the current on day one, routing does not matter." Outdoor cable fails by UV embrittlement, abrasion, water ingress, connector overheating and rodent damage over years, not by insufficient copper on day one. Routing, support, sealing and connector discipline decide whether the electrical design survives its environment.

## Worked examples

**Example 1 — Voltage drop.** String current 13.25 A, home run 25 m each way, 4 mm² copper at about 0.0046 ohm/m operating temperature. Round-trip resistance = 50 × 0.0046 = 0.23 ohm. Drop = 3.05 V; on 332 V string, 0.92%; power loss = 13.25 × 3.05 = 40 W at full sun. Upsizing to 6 mm² (0.0031 ohm/m) cuts drop to 2.05 V and loss to 27 W. Whether the copper cost is justified is a lifetime-energy calculation (PV-015, Topic 2 wiring factor).

**Example 2 — Drip loop and entry.** A cable enters an enclosure from above without a loop: rain running down the cable reaches the gland, and any seal imperfection admits water directly onto terminals. Re-routing to enter from below with a drip loop whose lowest point is 100 mm below the entry makes gravity work for the seal instead of against it. Cost: a few centimetres of cable. This is the cheapest reliability in the system.

**Example 3 — Connector count.** A 12-module array, two strings of 6: module interconnects 10 mated pairs, string home-run connections 4, total about 14 outdoor mated pairs. If each pair has an illustrative 0.1% annual failure probability, probability of at least one failure in a year ≈ 1 − 0.999^14 = 1.4%; over 20 years, about 24%. Minimising pairs, using matched connectors and keeping them dry and unstressed is statistical fire prevention.

## Exercises

1. String current 13.0 A, round-trip cable 40 m of 6 mm² (0.0031 ohm/m). Voltage drop, percentage on a 290 V string, power loss.
2. Same current and cable, but a 48 V battery circuit with 6 m round trip. Drop, percentage, loss. Conclusion?
3. A cable of diameter 6 mm has minimum bend radius 5 × diameter. Minimum radius? A route bends it around a 15 mm radius edge: acceptable?
4. List four routing defects visible in a hypothetical photograph: cable lying on tiles, connector in a puddle zone, entry from above without loop, mixed-brand connectors. State the failure each invites.
5. Home run length doubles from 15 m to 30 m each way because the inverter is sited far from the array. At 13.25 A, 6 mm², extra voltage drop and extra full-sun loss. Lifetime energy cost if full-sun-equivalent hours are 1,500/year?
6. Why are positive and negative conductors routed together? Give the electromagnetic reason and one practical reason.

## Solutions

1. Resistance = 40 × 0.0031 = 0.124 ohm. Drop = 13.0 × 0.124 = 1.61 V, 0.56% of 290 V. Loss = 13.0 × 1.61 = 21 W.
2. Resistance = 6 × 0.0031 = 0.0186 ohm. Drop = 0.24 V, 0.50% of 48 V. Loss = 3.1 W. Short low-voltage runs are acceptable; length is the enemy at low voltage, which is why batteries sit near inverters and strings run at high voltage.
3. Minimum radius = 30 mm. A 15 mm bend violates it; re-route with a sweep or protection, per manufacturer data.
4. Lying on tiles: abrasion, heat, debris/water trapping. Connector in puddle: water ingress, corrosion, earth fault. Entry from above: water follows cable into enclosure. Mixed connectors: poor contact, overheating, DC arc risk.
5. Extra round-trip length 30 m; extra resistance 0.093 ohm; extra drop = 13.25 × 0.093 = 1.23 V; extra loss = 16.3 W at full sun. Annual energy ≈ 16.3 W × 1,500 h = 24.5 kWh/year. Small but perpetual; inverter siting is an energy decision.
6. Together they minimise loop area, reducing induced voltage from lightning and switching transients (induced EMF scales with loop area and rate of change of magnetic flux). Practically, paired routing is identifiable, supportable and less likely to be damaged or misconnected.

## Essay prompts

1. Cable routing as reliability engineering: support, abrasion, water management, connectors, ratings and documentation. Which defects cause fires, which cause earth faults, and which merely lose energy?
2. Voltage drop, inverter siting and cable cost form one optimisation. Develop it with numbers for a string home run and a battery circuit.
