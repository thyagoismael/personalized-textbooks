# Topic 4 — The Utility Approval Process and the Connection Dossier

Connecting a generator to a public network requires the network operator's approval, obtained through a documented process whose exact steps, forms, and deadlines are set by current regulation and utility practice — and change. This topic teaches the generic anatomy of that process: what information a utility needs, why each item is needed, and how to assemble a dossier that answers the utility's questions before they are asked. It deliberately states no specific current deadlines or legal thresholds as fact. For any real connection, check current regulation and the utility's present requirements.

## Why approval exists

The utility must verify three things before a generator connects: that the installation is safe for its workers and the public, that it will not degrade voltage or protection for neighbours, and that metering and billing can account for it correctly. Approval is therefore not bureaucratic decoration; each document maps to a failure mode. Equipment certification addresses anti-islanding and power quality. Single-line diagrams address protection and isolation. Load and generation figures address transformer and feeder capacity. Inspection addresses the gap between the approved design and the built reality. Understanding the mapping lets a designer supply convincing evidence rather than merely completing forms, and lets an owner judge whether an installer is competent.

## Anatomy of a dossier

A generic connection dossier contains: identification of the premises and account; installed DC capacity, inverter AC rating, and any export limit; equipment make, model, and certification; a single-line diagram showing array, inverter, protection, isolation points, and meter position; earthing arrangement; estimated generation and consumption; and the responsible technical professional's sign-off where required. Numbers must agree across documents: a dossier claiming 5 kWp of modules, a 3 kW inverter, and 6 kW of export invites rejection or delay. The mock dossier in this sprint's practical project practises exactly this consistency. Treat the dossier as an engineering document that happens to be submitted to a utility, not as paperwork that happens to mention engineering.

## Sequence and failure modes

Generically, the sequence is: application with dossier, utility technical review, possible request for corrections or a connection study where the feeder is constrained, approval to install or connect, installation, inspection and meter exchange for a bidirectional meter, and authorisation to operate and earn credits. Common failure modes are inconsistent ratings, uncertified equipment, missing protection or labelling, generation grossly exceeding consumption or service capacity, and installing before approval where prior approval is required. Each failure costs weeks. The designer's defence is a checklist, consistent numbers, and equipment chosen from certified lists before purchase — not after. Where rules allow simplified routes for small systems, they simplify paperwork, not physics: voltage rise and protection still apply.

## Quantitative toolkit

- Check dossier consistency: module count × Wp = DC kWp; inverter kW and export limit stated separately.
- Service capacity check: export current I ≈ P/V must fit service and meter ratings with margin.
- Generation vs consumption: annual generation greatly exceeding consumption triggers credit-stranding and scrutiny.
- Single-line diagram must show isolation points a utility worker can find and operate.
- Never state a deadline or threshold from memory: cite the current regulation or utility document checked, with date.

## Judgement, limits, and trade-offs

Approval processes trade speed against network safety, and both sides have legitimate grievances: owners experience delay as pure cost, while utilities inherit the consequences of every badly connected generator on feeders they must keep safe for decades. Simplified, standardised routes for small certified systems are the usual resolution — standard equipment, standard diagrams, deemed approval within capacity limits — reserving detailed study for large or constrained connections. The designer's interest aligns with standardisation: a conventional design with certified equipment and consistent documents is approved fastest and is easiest to maintain, insure, and sell with the property.

> **Misconception:** Approval is a formality that can be sorted out after installation, and energising first is harmless if the system works. An unapproved generator can endanger line workers who believe a circuit is dead, may earn no credits, can void insurance, and may have to be disconnected or rebuilt to match an approved design. Sequence is part of safety.

## Checks before you trust a number

- Do all documents state the same DC capacity, AC rating, and export limit?
- Is every item of equipment certified for grid connection in this jurisdiction?
- Does the single-line diagram show protection, earthing, and isolation points?
- Has the current process been checked with the utility, rather than assumed from this text?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** A design uses 22 modules rated 575 Wp each and an inverter rated 7 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.

DC capacity = 22 × 575 W = 12.65 kWp. DC/AC ratio = 12.65/7 ≈ 1.81. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.

**Example 2.** A balanced three-phase inverter exports 9 kW at line voltage 380 V and power factor 0.92. Find line current, apparent power, and reactive power magnitude.

S = P/pf = 9/0.92 ≈ 9.8 kVA. I = S/(√3 V_LL) = 9,783/(1.732 × 380) ≈ 14.9 A. Q = √(S² − P²) ≈ 3.8 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.

**Example 3.** A single-phase system exports 5 kW at 220 V through a service loop whose effective resistance is 0.55 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.

I ≈ P/V = 5,000/220 ≈ 22.7 A. ΔV ≈ IR = 22.7 × 0.55 ≈ 12.5 V, which is 5.7% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.

## Exercises

1. At a connection point the voltage headroom before an assumed upper limit is 4 V, and each additional kW of export raises voltage by about 1.2 V/kW. Existing export is 4 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
2. Single-phase exports on three phases are 4 kW, 8 kW, and 6 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.
3. In one month a system generates 500 kWh, of which 140 kWh is consumed on site at the moment of generation. The meter records 340 kWh imported, and 60 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.
4. An inverter with apparent-power rating equal to its output at power factor 0.88 while delivering 8 kW is asked to also provide reactive support. Find its apparent and reactive power now, and the real power available if power factor is set to 0.95 at the same apparent-power limit.
5. An inverter exporting 8 kW ceases energising 1 s after a grid disturbance in a teaching scenario. How much energy is delivered in that interval, and how many cycles of a 60 Hz grid does the interval contain?
6. A bidirectional meter records 625 kWh imported and 450 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.8 kWh of imports, energy costs R$ 0.75/kWh, and fixed/non-compensable charges are R$ 55. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)

## Solutions

1. Total capacity ≈ headroom/sensitivity = 4/1.2 ≈ 3.3 kW. Remaining ≈ 3.3 − 4 = 0 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
2. Mean = (4 + 8 + 6)/3 = 6 kW. Largest deviation = 2 kW, i.e. 33% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.
3. Exported = 500 − 140 = 360 kWh. Credits available = 360 + 60 = 420 kWh against imports of 340 kWh. Billed energy = max(340 − 420, 0) = 0 kWh; credit carried out = 80 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.
4. S = 8/0.88 ≈ 9.09 kVA; Q = √(S² − P²) ≈ 4.32 kvar. At pf 0.95 and the same S, P = 0.95 × 9.09 ≈ 8.64 kW. Reactive support is not free: it consumes current capacity, so providing it at full sun can require curtailing real power unless the inverter is oversized.
5. E = Pt = 8 kW × 1 s = 8 kJ = 0.0022 kWh. Cycles = 60 × 1 = 60. The energy is tiny; the point of fast, reliable disconnection is safety and equipment protection during abnormal grid conditions, not energy accounting. Actual required times are set by current standards and utility rules, which must be checked, not assumed from this example.
6. Offset = min(625, 450 × 0.8) = 360 kWh. Billed energy = 625 − 360 = 265 kWh. Bill = 265 × 0.75 + 55 ≈ R$ 253.8. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.

## Essay prompts

1. Map each element of a generic connection dossier to the failure mode it prevents. Which elements would you keep even if regulation dropped them, and why?
2. Argue for and against deemed approval for small certified systems, using hosting-capacity and protection arguments with numbers.
