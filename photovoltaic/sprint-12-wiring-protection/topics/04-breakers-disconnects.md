# Topic 4 — Breakers, Disconnects and Isolation

Circuit breakers combine switching and overcurrent protection in a resettable device; disconnects (isolators) provide a visible, lockable separation point for maintenance. Photovoltaic systems need both functions on DC and AC sides, with ratings matched to voltage, current, fault level, and the direction power can flow. A breaker that is correct in amperes but wrong in voltage class, trip curve, or breaking capacity is wrong. Work on fixed installations, including selection and replacement of these devices, belongs to qualified professionals under NR-10; this topic is literacy for design review and specification.

## Thermal-magnetic tripping

A miniature circuit breaker (MCB) trips two ways: a bimetal element for sustained overload (inverse-time, seconds to minutes) and a magnetic element for short circuit (near-instantaneous above a multiple of rated current). Trip curves B, C, D set magnetic thresholds around 3–5, 5–10, and 10–20 times rated current respectively, trading nuisance-trip immunity for motor inrush against sensitivity for fault detection. Earth-fault loop impedance must be low enough that fault current reaches the magnetic threshold for fast disconnection where required; otherwise thermal tripping may be too slow for shock protection, and residual-current devices provide the missing sensitivity. Curve selection is therefore part of fault-loop design, not a preference for fewer trips.

## DC breakers and polarity

DC breakers use arc chutes, magnetic blow-out, and often series-connected poles to stretch and extinguish the arc; many are polarity-sensitive, with marked +/− terminals, because the blow-out magnet direction depends on current direction. Installing a polarised DC breaker reversed can defeat arc extinction. Voltage rating per pole and in series combination must exceed maximum circuit voltage, including cold string V_oc. Where a breaker serves as the photovoltaic DC disconnect, it must be load-break rated at full DC voltage and current, or be interlocked/labelled as no-load isolation only. AC breakers must never be substituted on DC circuits on the argument that amperes match; arc physics does not accept the argument.

## Residual-current devices

A residual-current device (RCD, called DR in Brazil) compares current leaving and returning; imbalance above its threshold (30 mA for additional protection of persons in many applications, higher values for fire/equipment protection) indicates leakage to earth and trips rapidly. Type matters with modern electronics: type AC detects sinusoidal residual current only; type A adds pulsating DC; type B detects smooth DC residual current, relevant where inverters and chargers can produce it. Inverter manufacturers and standards specify required RCD type, or state that internal residual-current monitoring performs the function. Nuisance tripping from cumulative leakage of many electronic loads is a design quantity: standing leakage should remain well below trip threshold, commonly budgeted under about a third of it.

## Isolation, labelling, and lockout

Safe maintenance needs isolation that is identifiable, lockable, and labelled, with warnings that photovoltaic arrays remain live in daylight even when isolated from the inverter — the DC side of the disconnect is energised whenever light falls on modules. Dual-supply warnings apply where grid, photovoltaic, and battery sources meet. Lockout/tagout procedure, verification of absence of voltage with a rated tester proved before and after, and earthing where required are NR-10 professional practices. Design contributes by providing accessible disconnects, clear labels, single-line diagrams at the switchboard, and no hidden sources. A system that cannot be made demonstrably safe to work on is badly designed however well it generates.

Key checks are inequalities:

$$ I_{load} ≤ I_{device} ≤ I_{cable,allowable},     I_{fault,min} ≥ I_{magnetic\ trip},     V_{rating,DC} ≥ V_{oc,cold} $$

$$ breaking\ capacity ≥ prospective\ fault\ current\ at\ device\ location $$

Example: a 20 A C-curve breaker has magnetic trip between 100 and 200 A. At 220 V, guaranteed instantaneous trip needs fault-loop impedance below 220/200 = 1.1 Ω. If measured loop impedance is 2 Ω, fault current is 110 A, inside the uncertain band; disconnection time must then be verified from the thermal curve or protection redesigned. Numbers, not curve letters alone, decide.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around breaker trip characteristic relative to circuit duty. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with breaker trip characteristic relative to circuit duty is to test the limiting cases before trusting a detailed model. When breaker trip characteristic relative to circuit duty tends toward zero, the result should approach no fault current to interrupt; when it becomes large, breaking capacity and arc extinction should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: tens of amperes load, kiloamperes fault duty. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** Breakers and fuses of equal ampere rating are interchangeable, and AC devices serve on DC if current matches. Trip characteristic, DC voltage rating, polarity, breaking capacity, and residual-current type all differ. Interchangeability must be proved rating by rating, usually by a qualified professional against standards and manufacturer data.

## Worked examples

**Example 1 — Magnetic trip and loop impedance.** A 32 A C-curve breaker: magnetic band 5–10 × 32 = 160–320 A. Guaranteed instant trip at 220 V needs loop impedance ≤ 220/320 ≈ 0.69 Ω. Measured 0.9 Ω gives fault current 244 A, within the band but not guaranteed instantaneous; verification or redesign follows.

**Example 2 — DC disconnect voltage.** String V_oc,STC = 920 V, cold correction +10 percent gives 1012 V. A DC disconnect must be rated above this at the string current: a 1,000 V device is marginal-to-insufficient once margins apply; 1,500 V class photovoltaic switchgear is the common selection. Voltage rating is checked at cold open-circuit, the maximum the device must withstand and interrupt.

**Example 3 — RCD leakage budget.** A 30 mA RCD should see standing leakage well below threshold; budgeting one third gives 10 mA. If an inverter contributes 4 mA and household electronics 5 mA, total 9 mA is within budget. Adding equipment contributing another 8 mA approaches nuisance-trip territory and argues for splitting circuits across RCDs.

## Exercises

1. A 16 A B-curve breaker magnetic band is 3–5 × rated. Find the band and maximum loop impedance at 127 V for guaranteed instant trip.
2. A DC breaker is rated 500 V DC; string cold V_oc is 640 V. State the verdict and required action in principle.
3. Load current 18 A, cable allowable 24 A after corrections. Which device ratings satisfy I_load ≤ I_device ≤ I_cable from standard sizes 16, 20, 25, 32 A?
4. Standing leakage on a 30 mA RCD circuit measures 14 mA. Assess against a one-third budget and propose a remedy.
5. Explain in two sentences why a polarised DC breaker installed reversed is hazardous.
6. Prospective fault current at a switchboard is 10 kA; proposed breaker breaking capacity 6 kA, rated current correct. Verdict and remedy in principle.

## Solutions

1. Band 48–80 A. Guaranteed trip needs impedance ≤ 127/80 ≈ 1.59 Ω.
2. Under-rated in voltage; must not be used. Select DC switchgear rated above cold V_oc with applicable margins, by a qualified professional.
3. 20 A only: 16 A is below load, 25 A and 32 A exceed cable allowable 24 A.
4. One-third budget is 10 mA; 14 mA exceeds it, risking nuisance trips. Split circuits across additional RCDs or identify and remedy the largest leakage contributor; do not simply raise RCD threshold where 30 mA protection is required.
5. Arc blow-out magnets drive the arc into the chute only for the marked current direction. Reversed, the arc is driven away from extinction features, can sustain, and may destroy the breaker and ignite surroundings.
6. Breaking capacity insufficient despite correct rated current. Select device with breaking capacity above 10 kA at that location, or verified current-limiting backup, by a qualified professional.

## Essay prompts

1. Compare fuses, MCBs, DC breakers, disconnects, and RCDs as protection and isolation functions. Which ratings must match, and what failure follows each mismatch?
2. Design the isolation and labelling concept for a hybrid photovoltaic system with grid, array, and battery sources, at awareness level, referencing NR-10 professional practice without giving live-work procedures.
