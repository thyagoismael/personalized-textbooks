# Topic 2 — Arc Flash, DC Arcs and Stored Energy

An electric arc is current flowing through ionised air: a plasma channel at thousands of degrees, emitting intense light, heat, molten metal and pressure. Arc flash injures people who never touch a conductor. PV systems add two arc-relevant features: DC arcs that do not self-extinguish, and batteries that store large energy and deliver enormous fault currents. Understanding arcs explains connector discipline, DC-rated switchgear, battery fusing and why fault alarms demand professional response.

AC arcs benefit from current zero crossings 100–120 times per second (50/60 Hz), which give the arc repeated chances to extinguish if the gap and cooling suffice. DC has no zero crossing: once struck across a small gap — a separating connector under load, a loose terminal, damaged insulation carbonising into a track — a DC arc can sustain itself at string voltage, eroding contacts and igniting nearby material. A 450 V string delivering 13 A into an arc dissipates up to roughly 450 × 13 = 5,850 W in the arc region, concentrated in cubic centimetres. Even a fraction of that power, sustained for seconds, ignites cable insulation and roofing materials. This is why module connectors must never be unplugged under load by anyone, why matched latched connectors matter (PV-017, Topic 4), and why DC isolators are purpose-rated devices with arc control, not AC switches repurposed.

Series arcs and parallel arcs differ. A series arc — loose joint or separating connector in a current-carrying path — carries load current, so overcurrent protection sees nothing abnormal; the joint heating calculation from PV-017 (watts in a connector) is the precursor. Arc-fault detection, where fitted, listens for arc signatures. A parallel arc — between conductors or to earth through damaged insulation — can draw fault current limited by source and loop resistance. On the grid side, fault currents reach kiloamperes and arc energy is enormous; switchboard work is correspondingly restricted to qualified persons with arc-rated PPE determined by risk assessment.

Batteries concentrate stored energy. A 48 V, 10 kWh bank stores 36 MJ of energy (10 kWh × 3.6 MJ/kWh). Its short-circuit current, limited by internal and cable resistance of order 0.01–0.02 ohm, reaches 2,400–4,800 A. A spanner across terminals, a crushed cable or a failed connection can release energy as arc, molten metal and fire faster than any human reaction. Battery protection — fusing close to the bank, correct cable sizing and routing, insulated tools, terminal covers, ventilation where chemistry requires — is engineered against fault energy, not normal operating current. Lithium batteries add thermal-runaway considerations: damaged or abused cells can self-heat and ignite, which is why manufacturer installation clearances, temperature limits and certified equipment matter, and why swollen, damaged or water-exposed batteries are professional-handling items, never household experiments.

Capacitors store smaller but still hazardous energy in inverters and power supplies, retaining charge after isolation for a time specified by manufacturers. Waiting periods and discharge verification are part of qualified procedure; enclosures stay closed to owners regardless.

Arc prevention layers: sound insulation and routing (PV-016, Topic 7), matched latched connectors, specified torque, DC-rated isolation and protection, battery fusing, arc-fault detection where specified, thermal inspection, insulation monitoring, and immediate professional response to alarms, smells of burning, discoloration or buzzing. Arc protection for workers — rated PPE, distance, de-energised work wherever possible — is determined by qualified risk assessment under current standards. The owner's layer is recognition and retreat: burning smell, scorch marks, crackling sounds or repeated earth-fault alarms mean keep distance, isolate only if a clearly labelled switch can be operated safely without approaching the fault, and call qualified professionals or emergency services.

Arc-rated PPE and approach boundaries are determined by incident-energy assessment in professional work: available fault current, clearing time, working distance and equipment configuration produce an energy estimate that selects clothing and face protection. Owners need only the awareness that arc protection is calculated, not improvised, and that ordinary clothing can ignite and worsen burns. The presence of arc-rated PPE during switchboard or battery work signals professional practice; its absence during such work is a warning sign. Distance is itself a control: remote operation, barriers and keeping bystanders clear reduce exposure without relying on clothing.

Fire development from electrical faults often smoulders before flaming: overheated joints carbonise insulation over weeks, producing smell, discoloration and intermittent alarms before ignition. Early reporting of burning smells, buzzing, scorch marks or repeated protection operation interrupts that progression at the cheap stage. Thermal inspection, insulation trending and alarm response are therefore fire prevention, not merely performance maintenance. A system that trips repeatedly is communicating; resetting without investigation converts communication into ignition risk. The correct owner response to electrical smell or sound is distance, isolation from safety where instructed, and professional or emergency call.

Equipment placement mitigates arc and fire consequences: inverters and batteries sited with manufacturer clearances, away from escape routes and combustible storage, accessible to responders, labelled, and protected from vehicle impact, flooding and tampering. Garages and utility areas accumulate fuels, solvents and clutter over years; periodic owner housekeeping around electrical equipment, without touching it, preserves the clearances installation established. Placement is a design decision whose benefits depend on occupants respecting it for decades.

Detection technology continues to develop: arc-fault detection, insulation monitoring, thermal monitoring and battery management alarms each watch a different failure precursor. Their value depends on correct specification, configuration and response. An alarm ignored is a sensor wasted; an alarm investigated professionally is a fire prevented at the smouldering stage. Owners should know which detection their system has, what its alarms mean, and who responds, as part of handover instruction.

> **Misconception:** "Low voltage cannot arc dangerously." Arc sustainability depends on voltage, current and gap; a few hundred volts DC at string current sustains an arc dissipating kilowatts. Battery voltage is lower still, yet kiloampere fault current makes terminal arcs violent. Voltage alone never settles arc risk; available energy does.

## Worked examples

**Example 1 — Series arc power.** String 400 V, current 13 A, arc voltage drop across a failing connector estimated 40 V (rest dropped across modules/load): arc dissipation = 40 × 13 = 520 W in the connector. Sustained for 60 s, energy = 31 kJ into grams of plastic and metal — ignition territory. Overcurrent protection sees normal 13 A and does not trip.

**Example 2 — Battery fault energy.** Fault current 3,200 A at 48 V: power = 153.6 kW until protection operates. If a fuse clears in 10 ms, energy released ≈ 1,536 J concentrated at the fault — enough for severe burns and molten metal spray. Correct fusing speed and rating are life-safety parameters.

**Example 3 — Stored energy comparison.** 10 kWh battery = 36 MJ. Heating 10 kg of water by 36 MJ raises it by 36,000/(10 × 4.186) ≈ 860 °C equivalent — a scale intuition for why battery faults are fires, not sparks. A 5 kWp array in full sun delivers 5 kW continuously; a sustained arc fed by it receives 300 kJ per minute until isolated or the sun sets.

## Exercises

1. DC arc across a loose terminal: arc drop 30 V, current 13.25 A. Power and energy in 30 s.
2. Battery 48 V, fault resistance 0.012 ohm. Fault current and fault power. Fuse clearing in 5 ms: energy?
3. Why does overcurrent protection not detect a series arc? What detection or prevention addresses it?
4. Stored energy in a 5.12 kWh battery, in MJ. Compare with energy delivered by a 3 kW load in one hour.
5. A connector is unplugged under load on a 450 V string. Explain arc formation and why DC sustains it. Correct practice?
6. Owner hears crackling from an inverter and smells burning. Correct actions and actions to avoid?

## Solutions

1. Power = 30 × 13.25 = 398 W. Energy in 30 s = 11.9 kJ.
2. Fault current = 48/0.012 = 4,000 A. Power = 192 kW. Energy in 5 ms = 960 J.
3. Series arc current equals load current, within fuse/breaker rating. Prevention: matched latched connectors, torque, routing, thermal inspection. Detection: arc-fault detection devices where specified, insulation monitoring for parallel faults.
4. Energy = 5.12 × 3.6 = 18.4 MJ. A 3 kW load for one hour uses 3 kWh = 10.8 MJ. The battery stores more than that hour of load energy, releasable in milliseconds into a fault.
5. Separating contacts draw current through ionising air; DC has no zero crossing to extinguish the plasma, and string voltage sustains it across the growing gap, eroding contacts and igniting material. Correct practice: never unplug under load; isolation only by qualified persons using rated DC isolators and procedure.
6. Keep distance, do not open the enclosure, operate a clearly labelled external isolator only if safely reachable without approaching the fault, call qualified professionals/emergency services if fire risk. Avoid water on electrical fire, touching equipment, or repeated resetting.

## Essay prompts

1. DC arcs versus AC arcs: physics, series versus parallel faults, connector and isolator discipline, and detection layers. Quantify arc power.
2. Batteries as stored-energy hazards: fault current, fusing, thermal runaway awareness and installation controls. Why does normal operating current mislead risk assessment?
