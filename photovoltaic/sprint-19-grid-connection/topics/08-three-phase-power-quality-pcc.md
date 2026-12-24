# Topic 8 — Three-Phase Connection and Power Quality at the Point of Connection

Larger systems connect three-phase, spreading export across phases, reducing current per conductor, and avoiding the imbalance single-phase systems create. At the point of common coupling — where the premises meets the public network — power quality obligations apply: voltage within limits, harmonic distortion bounded, power factor controlled, flicker and imbalance constrained. Certified inverters meet these by design; the designer's task is correct sizing, phase allocation, and recognising when a site needs study rather than standard connection. Generic concepts and arithmetic follow; specific limits live in current standards and utility requirements.

## Three-phase arithmetic

Balanced three-phase power is P = √3·V_LL·I·pf. At 380 V line voltage, 10 kW at unity power factor draws about 15 A per line, versus about 45 A single-phase at 220 V — smaller conductors, less voltage rise per kilowatt, no neutral current when balanced. Imbalance, whether from single-phase loads or generation, drives neutral current and unequal phase voltages; utilities therefore allocate single-phase systems across phases and may require three-phase connection above a capacity threshold set by current rules. The threshold value is regulatory; the arithmetic showing why it exists is not. Neutral conductors must be sized for imbalance and harmonic currents, not assumed idle.

## Harmonics and distortion

Inverters synthesise sinusoidal current by high-frequency switching and filtering; residual harmonic distortion is specified as total harmonic distortion (THD) of current or voltage. Modern certified inverters achieve low THD at rated power, with percentage distortion often higher at low power though absolute harmonic currents remain small. Distortion matters because harmonic currents heat transformers and neutrals (triplen harmonics add in the neutral), disturb sensitive equipment, and interact with capacitor banks and network resonances. The designer's checks are equipment certification, correct earthing and neutral sizing, and suspicion when many inverters share a weak connection with existing distortion. Power quality is a shared-medium problem: each device must be clean enough that the sum stays clean.

## Power factor and reactive support

Inverters can inject or absorb reactive power within their apparent-power rating, providing volt-var support that offsets voltage rise or supports voltage under load. The cost is current capacity: at pf 0.95, real power is capped at 95% of kVA rating. Fixed power factor, volt-var curves, and watt-var modes are standardised functions whose settings are part of connection approval. For the owner, reactive support is usually invisible except as slight clipping at full sun; for the network, aggregated across thousands of inverters, it is a significant voltage-control resource. Design must state the mode and settings assumed, and economics must not count real power the inverter cannot deliver while providing the required reactive support.

## Quantitative toolkit

- Balanced three-phase: P = √3 · V_LL · I · pf; S = P/pf; Q = √(S² − P²).
- Single-phase 10 kW at 220 V ≈ 45 A; three-phase at 380 V ≈ 15 A per line.
- Imbalance metric: largest phase deviation from mean, as a percentage of mean.
- THD = √(sum of harmonic squares) ÷ fundamental; assess absolute harmonic current as well as percentage.
- Reactive support consumes kVA: P_max = S_rated × pf at the chosen operating point.

## Judgement, limits, and trade-offs

Three-phase connection costs more in switchboard and inverter terms and saves in conductors, losses, imbalance, and approval friction; the crossover depends on capacity, distance, and existing supply. Power-quality obligations similarly trade equipment cost against shared-medium cleanliness. The recurring principle is that the point of common coupling is a commons: behaviour that is harmless from one system — a little distortion, a little imbalance, aggressive reactive settings — aggregates. Standards exist to keep the aggregate acceptable without studying every rooftop. Choosing certified equipment and standard settings is how a designer discharges a share of that collective obligation.

> **Misconception:** Power factor correction by the inverter is free energy or free capacity. Reactive power does no net work, but it occupies current capacity, heats conductors, and at full sun can displace real power. It is a valuable grid service with a real, computable cost — neither free nor useless.

## Checks before you trust a number

- Is export balanced across phases, and what neutral current results?
- What THD does the certified inverter specify, at what power?
- What reactive mode and settings are approved, and what real power remains at full sun?
- Does capacity or imbalance trigger a three-phase requirement under current rules?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how three-phase connection and power quality at the point of connection interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A balanced three-phase inverter exports 15 kW at line voltage 380 V and power factor 1. Find line current, apparent power, and reactive power magnitude.

S = P/pf = 15/1 ≈ 15 kVA. I = S/(√3 V_LL) = 15,000/(1.732 × 380) ≈ 22.8 A. Q = √(S² − P²) ≈ 0 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.

**Example 2.** Single-phase exports on three phases are 9 kW, 3 kW, and 6 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.

Mean = (9 + 3 + 6)/3 = 6 kW. Largest deviation = 3 kW, i.e. 50% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.

**Example 3.** An inverter with apparent-power rating equal to its output at power factor 0.96 while delivering 12 kW is asked to also provide reactive support. Find its apparent and reactive power now, and the real power available if power factor is set to 0.95 at the same apparent-power limit.

S = 12/0.96 ≈ 12.5 kVA; Q = √(S² − P²) ≈ 3.5 kvar. At pf 0.95 and the same S, P = 0.95 × 12.5 ≈ 11.88 kW. Reactive support is not free: it consumes current capacity, so providing it at full sun can require curtailing real power unless the inverter is oversized.

## Exercises

1. A single-phase system exports 3 kW at 220 V through a service loop whose effective resistance is 0.4 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.
2. At a connection point the voltage headroom before an assumed upper limit is 13 V, and each additional kW of export raises voltage by about 1.4 V/kW. Existing export is 2 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
3. An inverter exporting 3 kW ceases energising 1.5 s after a grid disturbance in a teaching scenario. How much energy is delivered in that interval, and how many cycles of a 60 Hz grid does the interval contain?
4. A design uses 24 modules rated 600 Wp each and an inverter rated 7 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
5. An export limit of 4 kW applies. On a clear day unconstrained export would peak at 8 kW and exceed the limit for about 2 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.
6. A bidirectional meter records 625 kWh imported and 500 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.7 kWh of imports, energy costs R$ 1/kWh, and fixed/non-compensable charges are R$ 65. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)

## Solutions

1. I ≈ P/V = 3,000/220 ≈ 13.6 A. ΔV ≈ IR = 13.6 × 0.4 ≈ 5.5 V, which is 2.5% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.
2. Total capacity ≈ headroom/sensitivity = 13/1.4 ≈ 9.3 kW. Remaining ≈ 9.3 − 2 = 7.3 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
3. E = Pt = 3 kW × 1.5 s = 4 kJ = 0.0013 kWh. Cycles = 60 × 1.5 = 90. The energy is tiny; the point of fast, reliable disconnection is safety and equipment protection during abnormal grid conditions, not energy accounting. Actual required times are set by current standards and utility rules, which must be checked, not assumed from this example.
4. DC capacity = 24 × 600 W = 14.4 kWp. DC/AC ratio = 14.4/7 ≈ 2.06. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
5. Peak excess = 8 − 4 = 4 kW. Mean excess ≈ 0.70 × 4 = 2.8 kW over 2 h, so curtailed energy ≈ 5.6 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.
6. Offset = min(625, 500 × 0.7) = 350 kWh. Billed energy = 625 − 350 = 275 kWh. Bill = 275 × 1 + 65 ≈ R$ 340. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.

## Essay prompts

1. Compare single-phase and three-phase connection of a 10 kW system: currents, conductor implications, voltage rise, imbalance, and approval considerations.
2. Explain harmonics, THD, and neutral loading with numbers. Why do standards limit each device rather than only the aggregate?
