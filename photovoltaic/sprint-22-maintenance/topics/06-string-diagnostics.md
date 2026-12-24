# Topic 6 — String Comparison and I–V Diagnostics in Concept

When monitoring localises a fault to a string, professional diagnostics compare strings against each other and against expectation: current under known irradiance, open-circuit voltage temperature-corrected, insulation resistance, and, where justified, full current–voltage curve tracing whose shape fingerprints specific faults. This topic teaches the concepts and arithmetic so reports can be read critically. Performing these measurements on live strings is professional work with rated instruments; nothing here authorises owner measurement at string terminals.

## Expected values first

Diagnosis is comparison with expectation. Expected string current scales with irradiance: I ≈ I_sc,STC × G/1000, adjusted for temperature and soiling. Expected open-circuit voltage is modules × V_oc, corrected by the voltage temperature coefficient (about −0.3%/°C generic): a 14-module string at 41 V per module expects about 574 V at standard conditions, roughly 520 V with cells 30 °C hotter. A measured deficit near one module voltage implicates a bypassed or failed module; near one substring (a third of a module, commonly), a shorted bypass diode. Without the temperature correction, healthy hot strings look faulty and faulty cold strings look healthy. Compute expectation, with uncertainty, before the instrument comes out.

## I–V curve fingerprints

A traced I–V curve (PV-004) compared with the expected curve shape distinguishes faults that single-point measurements blur: reduced short-circuit current implicates soiling, shading, or degradation; reduced open-circuit voltage implicates bypassed substrings; a stepped curve implicates partial shading with bypass action; a sloped plateau implicates series resistance from connections or interconnects; a sloped rise near short circuit implicates shunt paths or moisture. Curve tracing requires professional equipment that sweeps the string under load and irradiance/temperature references to translate curves to standard conditions. Its value is discriminating power per site visit, justifying cost when simpler comparisons leave ambiguity that expensive replacements would otherwise resolve by guess.

## From diagnosis to decision

Diagnostic results feed repair economics: replace a module, a connector set, a string's cables, or the inverter, each with cost, downtime, and remaining-life context. A single failed module in a fifteen-year-old array raises matching questions — replacement module electrical characteristics must suit the string, and physical fit and warranty interact. Sometimes the correct decision is monitored inaction: a small, stable, safe loss whose repair cost exceeds recovered energy value. Diagnosis earns its cost when it changes the decision; the report should state the decision each possible result would trigger, before measurement, to avoid expensive curiosity.

## Quantitative toolkit

- Expected I_sc ≈ I_sc,STC × G/1000; compare strings at the same irradiance.
- Expected string V_oc = n × V_oc × [1 + β(T_cell − 25)], β ≈ −0.003/°C generic.
- Voltage deficit in units of substring/module voltage counts bypassed sections.
- I–V shape: current loss, voltage loss, steps, series slope, shunt slope fingerprint different faults.
- State the decision each diagnostic outcome triggers before paying for measurement.

## Judgement, limits, and trade-offs

Diagnostic depth trades against repair-by-replacement. Curve tracing and module-level testing cost professional time; replacing suspect components costs parts and may miss the cause. The balance shifts with component price and downtime value: diagnose deeply before replacing an inverter, swap a suspect connector set on suspicion. Age matters too — extensive diagnosis of an end-of-life array may cost more than the remaining energy justifies, making monitored decline or repowering the rational choice.

> **Misconception:** A string voltage reading alone proves health. Voltage without temperature correction, irradiance context, and current under load misses series-resistance, soiling, and intermittent faults. Diagnosis is a set of comparisons, not a single number.

## Checks before you trust a number

- What are expected string current and voltage, corrected for conditions?
- What deficit pattern does the measurement show, in substring units?
- Would an I–V trace change the repair decision enough to justify its cost?
- Is monitored inaction economically defensible for this fault?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how string comparison and i–v diagnostics in concept interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A string has 12 modules with V_mp = 32 V and V_oc = 40 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 30 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)

String V_mp = 12 × 32 = 384 V; V_oc = 12 × 40 = 480 V. Hot V_mp ≈ 384 × (1 − 0.0030 × 30) ≈ 349.4 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.

**Example 2.** An array has 7 equal parallel strings and would produce 2,400 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.

Lost ≈ 2,400/7 ≈ 342.9 kWh, a drop of about 14%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.

**Example 3.** A 6 kWp array receives plane-of-array irradiation of 180 kWh/m² in a 30-day month (so 180 equivalent peak-sun hours per kWp) and delivers 22,813 kWh AC. Find the performance ratio and specific yield for the month.

Idealised energy at nameplate efficiency = 6 × 180 = 32,400 kWh. PR = 22,813/32,400 ≈ 0.7. Specific yield = 22,813/6 = 3,802 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.

## Exercises

1. A DC cable loop carrying 14 A has measured loop resistance 0.15 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.
2. Insulation resistance from a DC circuit at 600 V to earth is measured (by a qualified professional with suitable instruments) as 4 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.
3. A shaded cell substring forces string current 10 A through a bypass diode clamping about 12 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.
4. Weather-normalised performance ratio was 0.86 at commissioning and degrades at 0.3%/year. Estimate PR after 8 years, and state what must be controlled before attributing a PR fall to degradation.
5. A 8 kWp system yields about 5 kWh/kWp/day. A fault disables a fraction 50% of capacity for 15 days before repair. Estimate lost energy.
6. A fleet of 120 identical components suffers 6 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

## Solutions

1. ΔV = IR = 14 × 0.15 = 2.1 V. Dissipation = I²R = 14² × 0.15 ≈ 29 W. If most excess resistance sits in one connector, most of that power is released in a few cubic centimetres — a hot spot and fire risk, not merely an efficiency loss. Localised heating, discolouration, or a warm connector under load warrants prompt professional attention.
2. I = V/R = 600/(4 × 10⁶) ≈ 0.15 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.
3. P ≈ IV = 10 × 12 ≈ 120 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.
4. PR ≈ 0.86 × (1 − 0.003)^(8) ≈ 0.84. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.
5. Daily output ≈ 8 × 5 = 40 kWh/day. Lost ≈ 40 × 0.5 × 15 ≈ 300 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.
6. Exposure = 120 × 5 = 600 component-years. Rate = 6/600 ≈ 0.01 per component-year. MTBF ≈ 1/0.01 ≈ 100 years per component. Small counts give wide uncertainty: 6 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

## Essay prompts

1. Given string data for four strings under stated conditions, diagnose each anomaly quantitatively and recommend action.
2. Explain I–V curve fingerprints for five fault types, with sketches described in words and expected magnitudes.
