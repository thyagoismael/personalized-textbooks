# Topic 1 — Shock Hazard and Body Current

Electric shock injures through current passing through the body, its path, and its duration. Voltage matters because it drives current through body resistance; the same voltage is far more dangerous with wet skin, large contact area, or a path across the chest than with dry skin and a fingertip contact. This sprint teaches hazard recognition and respect for qualified work. It does not teach anyone to work on live circuits: the correct response to exposed live conductors is distance, isolation by qualified persons, and emergency services where someone is hurt.

Body resistance varies enormously. Dry skin contact can present tens of thousands of ohms; wet or broken skin, firm grip and large area can fall to about 1,000 ohms or less, and internal body resistance hand-to-hand is of order 500–1,000 ohms once skin is bypassed or broken down by voltage. Ohm's law gives the scale. At 220 V across 10,000 ohms (dry, light contact): current = 22 mA. Across 1,000 ohms (wet, firm contact): 220 mA. At 127 V across 1,000 ohms: 127 mA. At a PV string voltage of 450 V DC across 1,000 ohms: 450 mA. These are not survivable-or-safe distinctions at the top end; they show why mains and string voltages demand insulation, earthing, protection and qualified procedure rather than careful fingers.

Physiological thresholds, approximate and person-dependent: perception around 0.5–1 mA AC; painful shock and muscle contraction at several mA; inability to let go (tetanic grip) roughly in the 10–20 mA range for many adults, which prolongs contact; respiratory difficulty and ventricular fibrillation risk rising steeply with currents of tens to hundreds of mA sustained across the chest. Duration multiplies danger: protection devices exist to disconnect quickly, because a current survivable for 0.1 s may kill in 2 s. Residual-current devices (RCDs) rated 30 mA are designed to disconnect earth-leakage faults within tens of milliseconds, greatly reducing fibrillation risk — but an RCD does not protect against contact between live and neutral where no leakage to earth occurs, and it is not a licence to touch conductors.

DC shock differs in detail, not in seriousness. DC tends to cause a single strong contraction at make or break and sustained heating at contact points; let-go thresholds are higher than AC, but burns, falls from ladders after a shock, and cardiac effects at high current remain. PV strings add a specific trap: they are live whenever illuminated, cannot be switched off at the source, and present hundreds of volts between conductors that look like harmless cables. Battery banks add low voltage but enormous fault current and burn/arc hazard (Topic 2).

Secondary injury kills as often as current itself: falls from roofs and ladders after a shock or startle, burns from arcs and heated conductors, and injuries during rescue attempts by untrained bystanders touching a victim still in contact. Emergency response begins with not becoming the second victim: isolate supply if it can be done safely from a switch, call emergency services, and only touch the victim once separated from the source, following current first-aid guidance from trained responders.

Design and installation controls layer against shock: insulation and enclosures preventing contact, earthing and bonding so faults trip protection, RCDs where specified, correct polarity and identification, labelling and shutdown procedures, and qualified persons performing work with risk assessment and PPE. No single layer is trusted alone. The owner's controls are simpler and absolute: never open enclosures, never unplug module connectors, never work on wiring, keep damaged cables and equipment out of reach, and call qualified professionals for faults. Curiosity about a buzzing inverter or a damaged cable is resolved by telephone, not by screwdriver.

Protection coordination against shock combines several devices with different jobs. Earthing and bonding ensure faults to exposed metalwork draw large current and disconnect quickly. Overcurrent devices disconnect overloads and short circuits. Residual-current devices detect leakage to earth at milliampere levels and disconnect fast. Insulation and enclosures prevent contact in the first place. No device covers every scenario: RCDs miss live-to-neutral contact, overcurrent devices ignore milliampere leakage through a person, earthing fails if bonds corrode uninspected. Layering is therefore not redundancy for its own sake; each layer covers failure modes the others miss. Design, installation and periodic testing by qualified persons keep the layers real rather than nominal.

Children, visitors and future occupants change the exposure calculation. Labelling, locked enclosures, protected cable routes and household instruction assume people who did not attend handover will encounter the system. Battery and inverter locations should not invite tampering; damaged equipment is isolated and repaired promptly rather than left accessible. The safest household system is boring: closed enclosures, intact cables, clear labels, working protection, documented maintenance, and adults who treat alarms as professional call-outs. Excitement around electrical equipment is a hazard indicator.

First-aid readiness is a household control: at least one person trained in current first aid and CPR, emergency numbers accessible, defibrillator location known where public devices exist, and isolator locations taught to adult occupants. Training refreshes as guidance updates. These measures do not authorise electrical work; they mitigate the minutes after an accident, when outcomes are decided. A household that knows isolation points, emergency sequence and first aid has layered its response as carefully as its protection devices.

Signage and household instruction reduce exposure before any device operates. Labels at switchboard, isolators, inverter and battery warn that multiple sources exist and array conductors are live in daylight. Adult occupants know isolator locations and emergency sequence; children are taught that electrical equipment is never touched or opened. These administrative controls cost little and address the person most likely to encounter the system unprepared: a household member who was absent at handover.

> **Misconception:** "127 V is safe-ish, and solar DC is gentle." At wet-contact resistance near 1,000 ohms, 127 V drives about 127 mA — well into potentially lethal territory if sustained across the chest. A 450 V string drives more. Voltage labels like "low voltage" in standards are regulatory categories, not promises of safety; current, path and duration decide injury.

## Worked examples

**Example 1 — Wet versus dry.** Contact resistance dry 20,000 ohms, wet 1,000 ohms, voltage 220 V. Dry current = 11 mA: painful, possibly unable to let go for some. Wet current = 220 mA: life-threatening if sustained. Same circuit, twentyfold current from contact conditions — why bathrooms, rain and sweat change risk categorically.

**Example 2 — RCD operation.** Earth fault leakage 100 mA through a person to earth; 30 mA RCD disconnects in, say, 40 ms. Charge passed = 0.1 A × 0.04 s = 4 mC, and duration is far below the seconds-scale danger zone. Without the RCD, the same contact sustained for 2 s passes fifty times the charge with fibrillation risk. Protection speed is protection.

**Example 3 — String voltage.** Two conductors of a 500 V string touched simultaneously, body path 1,500 ohms: current = 333 mA DC. Even at 5,000 ohms (dry, poor contact): 100 mA. There is no contact condition at string voltage that counts as safe to touch.

## Exercises

1. Current through 2,000 ohms at 127 V, 220 V and 450 V. Compare with let-go range 10–20 mA.
2. Body path 800 ohms, voltage 220 V. Current? If protection disconnects in 0.03 s versus 1 s, charge passed each?
3. Why does an RCD not protect against live-to-neutral contact? What controls protect there?
4. A worker on a ladder receives a non-lethal 15 mA shock and falls 4 m. Discuss injury mechanism and prevention layers.
5. Skin resistance falls as voltage rises and contact persists. Why does a calculation using initial dry resistance understate danger?
6. List owner-level controls against shock in a PV household, and three actions owners must never take.

## Solutions

1. 127/2,000 = 64 mA; 220/2,000 = 110 mA; 450/2,000 = 225 mA. All far above let-go range; sustained contact potentially lethal.
2. Current = 275 mA. Charge at 0.03 s = 8.25 mC; at 1 s = 275 mC. Fast disconnection is decisive.
3. Live-to-neutral current returns through neutral, balanced in the RCD sensor, producing no residual current to detect. Controls are insulation, enclosures, earthing of exposed metal, overcurrent protection for faults, and qualified work procedures — not the RCD.
4. Muscle contraction/startle causes loss of grip and fall; impact injury may exceed electrical injury. Prevention: fall protection, de-energised work by qualified persons, insulated tools/PPE where risk assessment requires, no lone work at height, rescue planning.
5. Skin breaks down electrically and heats, sweat and pressure improve contact, resistance collapses toward internal body values, current rises during contact. Initial dry resistance is the best case, not the sustained case.
6. Controls: keep enclosures closed, protect cables from damage, respect labels, maintain RCDs/professional inspection, call professionals for faults, teach household members. Never: open inverter/switchboard enclosures, unplug module connectors or handle string wiring, work on roof array or battery connections.

## Essay prompts

1. Shock injury as current, path and duration: quantify body resistance scenarios at 127 V, 220 V and PV string voltage, and explain protection layers including RCD limits.
2. Secondary injury and rescue: falls, burns and second victims. Design the household-level response and prevention culture.
