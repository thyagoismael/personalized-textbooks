# Topic 8 — What the Grid Expects: Voltage, Frequency, and Measurement

A generator connecting to the grid joins a machine already running: voltage magnitude, frequency, phase sequence, waveform, and protection behaviour are specified, and the inverter must conform while contributing usefully. This topic summarises grid expectations — voltage regulation, frequency response, reactive support, power-quality limits, metering — connecting AC power theory to distributed generation practice in Brazil at awareness level.

## Voltage and frequency as system variables

Grid voltage at a connection point varies with load, generation, tap changers, and network impedance. Standards define nominal voltage and permitted variation bands; equipment must operate across the band and disconnect outside protection windows. Exporting power raises local voltage through feeder impedance: ΔV ≈ (P R + Q X)/V for export P, Q through resistance R and reactance X. On low-voltage feeders R dominates, so active-power export raises voltage strongly; volt-watt curtailment and volt-var reactive absorption counteract it. Long rural feeders with high impedance limit hosting capacity for rooftop generation unless conductors, transformers, or control settings adapt.

Frequency is a system-wide balance indicator: generation exceeding load raises frequency, deficit lowers it. Large generators govern frequency; small inverters historically disconnected on abnormal frequency, but modern codes require frequency-watt response — reducing active power as frequency rises above a threshold — so distributed generation helps stabilise rather than tripping en masse. Rate of change of frequency and phase jumps during faults test inverter control robustness.

## Reactive support and capability

Inverters supply or absorb reactive power within apparent-power capability, following volt-var curves or fixed power-factor settings required by utility. At high solar output and high local voltage, absorbing reactive power (inductive behaviour) reduces voltage rise, at the cost of current capacity that might otherwise export active power. Capability curves, priority settings, and oversizing decisions from earlier topics decide available support. Synchronous generators provide reactive power and fault current inherently; inverter-based generation provides fast controlled reactive response but limited fault current, changing protection practice as penetration grows.

## Power quality and protection expectations

Connection requirements cover harmonic current limits, DC injection, flicker, unbalance contribution, anti-islanding, fault ride-through, reconnection delay and ramp, and protection settings, verified by certification and commissioning. In Brazil, distributed generation follows ANEEL regulation and utility technical standards, with INMETRO-certified inverters; net-metering compensation credits exported energy against consumption under rules that have evolved over time and must be checked currently for any real project. Generic principles in this course do not replace utility approval, project design by qualified professionals, or NR-10 discipline.

Metering separates import and export, often with time-of-use registers. Bidirectional meters measure active energy each direction and sometimes reactive energy for larger consumers. Compensation arithmetic — credits, validity, tariff flags, minimum availability cost — is economics and regulation, treated in later sprints; the electrical foundation is accurate four-quadrant measurement: P import/export, Q supply/absorb.

## Measurement practice

Power-quality analysers record voltage, current, power, power factor, harmonics, flicker, dips, and transients over days to weeks, with statistics against standard limits. Clamp meters and multimeters suffice for spot checks of voltage, current, and continuity by qualified persons; oscilloscopes reveal waveform and transients but demand rated probes and safety discipline on mains circuits. Current-transformer ratio, phase error, and burden decide metering accuracy; reversed CT polarity is a classic commissioning error producing negative or implausible readings. Data sanity checks — power balance, phase rotation, neutral current plausibility — catch installation errors before they become billing or protection failures.

Hosting-capacity studies map how much distributed generation each feeder can accept before voltage, thermal, or protection limits bind, guiding reinforcement and connection queues. Smart-inverter functions raise hosting capacity without reconductoring, trading small curtailment or reactive absorption for many more connections. Planning, protection, and inverter firmware thus meet in one optimisation, and settings chosen at commissioning have network-level consequences when thousands of systems share them.

Resilience expectations grow alongside: backup capability during outages, black-start support in microgrids, and islandable critical facilities. Each function needs tested transfer, protection, and energy management, not only inverter nameplate claims. Owners should specify outage scenarios — duration, loads, solar availability — and verify by simulated disconnection under controlled conditions with qualified supervision.

Documentation closes the connection: single-line diagrams, protection settings, inverter certificates, meter records, and commissioning tests form the installation's evidence pack for utility, insurer, and future maintainers. Grid participation is documented engineering, maintained over the asset's life as rules, firmware, and network conditions change.

Owners have a role in grid expectations: keeping inverter settings as commissioned, reporting damage or repeated tripping, maintaining access to disconnects and meters, and not connecting uncertified equipment. Distributed generation works when thousands of small participants each honour the same technical rules that large generators follow.

Settings changes after commissioning — export limits, volt-var curves, protection windows — should follow utility approval and be recorded, since fleets of altered settings undermine network studies.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** The grid is an infinite sink that accepts any generation at fixed voltage and frequency. Feeder impedance makes export raise local voltage, frequency reflects system balance, and codes require inverters to support voltage and frequency, limit distortion, ride through faults, and disconnect for islands. Connection is participation under rules, not mere plugging in.

## Worked examples

**Example 1 — Voltage rise from export.** Feeder loop resistance to transformer 0.4 Ω, reactance 0.15 Ω, export 5 kW at unity power factor, voltage 220 V. ΔV ≈ P R/V = 5000 × 0.4/220 ≈ 9.1 V, about 4.1 percent rise. Absorbing 2 kvar (Q negative in export convention) changes ΔV by Q X/V term: reduction ≈ 2000 × 0.15/220 ≈ 1.4 V. Resistance dominance makes reactive absorption a weak lever on this feeder; volt-watt curtailment or conductor upgrade may be needed.

**Example 2 — Frequency-watt response.** Code example: above 60.2 Hz, reduce active power linearly to zero at 62 Hz. At 60.8 Hz, fraction remaining = (62 − 60.8)/(62 − 60.2) = 1.2/1.8 ≈ 0.67. A 6 kW inverter outputs about 4 kW, helping arrest frequency rise.

**Example 3 — Metering sanity.** Three-phase import measured P = 18 kW, Q = 6 kvar inductive, voltage 380 V. Expected current = √(18² + 6²) kVA/(√3 × 380) = 18.97 kVA/658 ≈ 28.8 A per phase if balanced. Clamp readings near 29 A each confirm metering; one phase at 5 A suggests CT or wiring error.

## Exercises

1. Export 7 kW through R = 0.3 Ω, X = 0.12 Ω at 220 V, unity PF. Voltage rise? Absorbing 3 kvar reduces rise by how much?
2. Volt-var: absorb reactive power linearly from 0 at 1.05 per-unit voltage to 44 percent of rating at 1.10 per-unit. Inverter 8 kVA, voltage 1.08 per-unit. Reactive absorption? Active power headroom within rating?
3. Frequency-watt: full power to 60.2 Hz, zero at 61.5 Hz. Output fraction at 60.9 Hz for 5 kW inverter?
4. Import 12 kW, export 4 kW in separate hours, reactive import 5 kvar average. Net active energy over the two hours and metering note.
5. Feeder voltage already 1.06 per-unit at noon, limit 1.10. Export rise sensitivity 0.8 percent per kW. Maximum additional export before limit?
6. CT ratio 200/5 A, meter reads secondary current 3.5 A. Primary current? Energy scaling error if ratio configured 100/5 instead?

## Solutions

1. Rise = 7000 × 0.3/220 ≈ 9.5 V (4.3 percent). Reactive absorption reduction = 3000 × 0.12/220 ≈ 1.6 V. Net rise about 7.9 V.
2. Fraction along curve = (1.08 − 1.05)/0.05 = 0.6. Q_absorb = 0.6 × 0.44 × 8 ≈ 2.11 kvar. Active headroom = √(64 − 4.46) ≈ 7.72 kW.
3. Fraction = (61.5 − 60.9)/(61.5 − 60.2) = 0.6/1.3 ≈ 0.46. Output ≈ 2.3 kW.
4. Net active = 12 − 4 = 8 kWh import over two hours, but bidirectional metering records 12 kWh import and 4 kWh export separately for compensation rules; netting inside meter depends on regulation.
5. Headroom 4 percent; export limit ≈ 4/0.8 = 5 kW additional.
6. Primary = 3.5 × 40 = 140 A. Configuring 100/5 (ratio 20 instead of 40) under-records energy by factor 2.

## Essay prompts

1. Voltage rise from export, volt-var and volt-watt control, frequency-watt response: explain feeder impedance physics and grid-support functions quantitatively.
2. What the grid expects from a generator: protection, power quality, metering, certification, and utility approval in generic Brazilian terms. Why is connection participation under rules?
