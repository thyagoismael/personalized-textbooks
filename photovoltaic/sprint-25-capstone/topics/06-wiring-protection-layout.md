# Topic 6 — Wiring, Protection, and Layout Plan

Components chosen: six 550 Wp modules in one string, 3 kW hybrid inverter, 7.68 kWh LFP battery, backed-up essential-load panel. This topic turns the component list into a physical plan: where things sit, how cables run, what protects each circuit, and what the installer must verify. It is a planning document, not installation instructions: mains and battery work is for qualified professionals under applicable Brazilian norms and manufacturer manuals. The designer's job is to specify quantities, ratings, and checks so that installation quality can be verified rather than trusted.

## Layout: roof, inverter, battery

Modules occupy about 15.6 m² in two rows of three, equator-facing, tilt near latitude, with access paths and setbacks from roof edges, clear of the water-tank shadow path checked for morning and afternoon sun angles. Mounting rails fix to roof structure with sealed penetrations; modules clamp with the manufacturer's specified zones and torque. Ventilation gap behind modules limits temperature loss (Topic 2). Expansion space for up to four additional modules is kept clear and recorded on the drawing — future capacity that exists only if nobody installs a skylight there meanwhile.

The inverter mounts on a shaded, ventilated wall near the distribution board, respecting manufacturer clearances, protected from direct rain and flooding, with cable entries sealed. The battery sits adjacent, on a non-combustible surface or wall bracket per manufacturer instructions, clear of escape routes, with working space in front. Short DC cable runs between array combiner point, inverter, and battery reduce losses and fault energy; every metre of cable is a decision with a voltage-drop and cost consequence, computed below.

## Cable sizing by drop and by ampacity

Cables must satisfy both current-carrying capacity (ampacity, with installation-method and temperature derating) and voltage drop. DC string: I_mp = 13.2 A, design current with 1.25 factor about 17.4 A. Assume a 10 m one-way run, 20 m loop, 4 mm² copper (resistivity 0.0175 Ω·mm²/m): loop resistance = 0.0175 × 20/4 ≈ 0.088 Ω. Voltage drop at 13.2 A ≈ 1.16 V against string voltage near 250 V — 0.46 percent, acceptable. Power loss = I²R ≈ 15 W at full sun. A 6 mm² cable would cut loss to about 10 W; the saving over a year is a few kilowatt-hours, weighed against copper cost — 4 mm² is adequate here, and the calculation, not habit, says so.

Battery cables carry the largest currents: up to about 56 A discharge (Topic 4), more in surge. Short runs (2 m loop assumed) in 25 mm² copper: resistance = 0.0175 × 2/25 = 0.0014 Ω, drop at 56 A ≈ 0.08 V, loss about 4.4 W. Ampacity and termination quality dominate here, not drop; lugs crimped with the correct tool and torqued to specification, because a loose battery terminal at 56 A is a heater. AC output cable: 3 kW at 220 V is 13.6 A; a 15 m one-way run (30 m loop) in 6 mm² gives R ≈ 0.088 Ω, drop about 1.2 V (0.54 percent), loss about 16 W at full output. All drops sit near or below 1 percent, the usual design target for each segment.

## Protection plan per circuit

Each circuit gets a named protective device with a rating derived from the calculations, recorded in a schedule:

- **PV string:** DC isolator rated above cold V_oc (311 V) and string current, for safe maintenance isolation; surge protective device (SPD) on the DC side where lightning exposure warrants, coordinated with AC-side SPD. No string fuse needed for a single string (no parallel reverse current); revisit if a second string is added.
- **Battery:** fuse or DC breaker close to the battery terminal, rated above maximum continuous current (56 A) and below cable ampacity — a 80–100 A class device per manufacturer guidance — with interrupt rating adequate for battery short-circuit current, which for LFP can reach kiloamperes. This fuse protects the cable against the battery, the highest fault-energy source in the house.
- **AC grid connection:** breaker sized to inverter output and cable, residual-current protection per applicable rules, SPD at the distribution board.
- **Backup output and essential panel:** breaker and RCD protection for the sub-panel circuits, each final circuit protected as in any installation; essential circuits labelled at the panel and at outlets, so nobody plugs a heater into a backup socket during an outage and trips the inverter.
- **Earthing and bonding:** module frames, mounting structure, inverter chassis, and battery enclosure bonded to the earthing system per applicable norms; continuity verified by measurement at commissioning.

Protection coordination from PV-024 applies in miniature: device ratings step down from board to final circuits, fault current on the backup output is inverter-limited (about 1.5× rated, roughly 20 A), so final-circuit protection on the essential panel relies on RCDs and correctly rated breakers rather than magnetic trips that may never see utility-scale fault current. The schedule states this explicitly so a future electrician does not "upgrade" breakers into blindness.

## Documentation and commissioning checks

The plan closes with paper: single-line diagram, layout drawing with dimensions and shadow checks, cable schedule (type, section, length, route), protection schedule (device, rating, location), settings record (export limit, reserve floor, volt-var if required), and commissioning checklist — polarity and open-circuit voltage of the string against prediction (about 299 V at standard conditions, corrected for temperature and irradiance), insulation resistance, earth continuity, RCD trip tests, inverter grid-connection settings verified, backup transfer test by simulating outage, battery charge/discharge test, monitoring configured and owner account handed over. Each check compares a measurement with a predicted number from this design; a commissioning without predictions is a ceremony.

> **Misconception:** Wiring and protection are installer details beneath design attention. Cable sections, fuse ratings, and panel allocation decide losses, fire safety, and whether backup works at 19:00 during an outage. A design that specifies modules to three significant figures and wiring not at all has specified the easy half.

## Worked examples

**Example 1 — DC cable loss economics.** String cable 4 mm² loses about 15 W at full sun; annualised at roughly 1500 equivalent full-sun hours, about 23 kWh/year. Upgrading to 6 mm² saves about a third, roughly 8 kWh/year worth R$7/year. If the upgrade costs R$120 in cable and labour, payback exceeds 15 years: keep 4 mm². The same arithmetic on a 30 m run would reverse the answer.

**Example 2 — Battery fuse coordination.** Maximum continuous discharge 56 A, surge perhaps 80 A briefly, cable 25 mm² ampacity well above 100 A depending on installation method. A 100 A fuse at the battery protects the cable against short circuit while ignoring normal and surge currents; its interrupt rating must exceed battery prospective short-circuit current, verified from the battery datasheet, not assumed.

**Example 3 — Essential panel loading.** Essential circuits coincident peak 2.55 kW against inverter 3 kW continuous: headroom 0.45 kW (15 percent). Labelling and a load-management relay that sheds the pump if total backup load exceeds 2.8 kW protect that margin. The calculation and the relay setpoint both go in the dossier.

## Exercises

1. The DC string run lengthens to 18 m one-way. Recompute loop resistance, voltage drop, and full-sun loss for 4 mm² and 6 mm² cable at 13.2 A and 250 V string voltage. Choose a section and justify.
2. Battery cables are 3 m one-way (6 m loop) in 16 mm². Find resistance, drop at 56 A, and loss. Compare with 25 mm² and state what else besides drop governs the choice.
3. AC backup cable run is 25 m one-way in 4 mm², carrying 13.6 A at 220 V. Find drop in volts and percent, and loss. Does it meet a 1 percent drop target? What section does?
4. A second string is added in parallel (two strings of six). State every protection and cable change required, with currents: combined I_sc, design current, reverse current, and fuse decision (module maximum series fuse 25 A).
5. Essential panel peak is 2.55 kW; a 1.2 kW heater is plugged into a backup outlet during an outage. What happens, quantitatively, and what three design measures prevent or mitigate it?
6. String open-circuit voltage measured at commissioning is 285 V at cell temperature about 40 °C. Predict V_oc from the design (298.8 V at 25 °C, coefficient −0.27 percent/°C) and assess whether the measurement is consistent. What discrepancy would trigger investigation?

## Solutions

1. Loop length 36 m. 4 mm²: R = 0.0175 × 36/4 ≈ 0.158 Ω; drop = 13.2 × 0.158 ≈ 2.08 V (0.83 percent of 250 V); loss = 13.2² × 0.158 ≈ 27.5 W. 6 mm²: R ≈ 0.105 Ω; drop ≈ 1.39 V (0.55 percent); loss ≈ 18.3 W. Either meets a 1 percent target; 6 mm² saves about 9 W at full sun, roughly 14 kWh/year — choose on installed cost difference, stated explicitly.
2. 16 mm²: R = 0.0175 × 6/16 ≈ 0.0066 Ω; drop at 56 A ≈ 0.37 V; loss ≈ 20.6 W. 25 mm²: R = 0.0042 Ω; drop ≈ 0.24 V; loss ≈ 13.2 W. Ampacity, termination size, fault withstand, and manufacturer minimums govern alongside drop; battery cables are sized generously because fault energy is highest here.
3. Loop 50 m, 4 mm²: R = 0.0175 × 50/4 ≈ 0.219 Ω; drop = 13.6 × 0.219 ≈ 2.98 V, 1.35 percent — above target; loss ≈ 40.5 W. 6 mm²: R ≈ 0.146 Ω, drop ≈ 1.98 V (0.90 percent), meets target. Choose 6 mm² (or shorten the route).
4. Combined I_sc = 27.8 A, design current about 34.8 A: DC cable, isolator, and inverter input current rating must be rechecked (inverter MPPT input limit may bind). Reverse current into a faulted string ≤ 13.9 A (17.4 A with factor), below 25 A module limit, so string fuses still commonly omitted with two strings; combiner, SPD ratings, and labelling updated; dossier trigger condition discharged and recorded.
5. Total backup load = 2.55 + 1.2 = 3.75 kW against 3 kW continuous: inverter overloads, alarms, and trips after its overload delay, dropping all essential loads — the heater defeats the refrigerator. Measures: labelled backup outlets and owner instruction; load-management relay shedding non-priority backup circuits; essential panel restricted to hardwired essential loads where practical, with general sockets kept grid-only.
6. Predicted V_oc at 40 °C: factor 1 − 0.0027 × 15 = 0.9595; 298.8 × 0.9595 ≈ 286.7 V. Measured 285 V is consistent within irradiance and temperature-estimate error. A discrepancy beyond about 5 percent (roughly 14 V), or a step near one module voltage (about 48 V, suggesting a disconnected or bypassed module), triggers investigation before energising.

## Essay prompts

1. Produce the protection schedule for the stated design as a table — circuit, device, rating, basis of rating — and defend each rating from the currents and fault levels calculated in this sprint, including inverter-limited fault current on the backup panel.
2. Layout is engineering: argue the placement of array, inverter, and battery for the stated case across yield, losses, safety, maintenance access, and expansion, and list what the layout drawing must show for an installer and an inspector.
