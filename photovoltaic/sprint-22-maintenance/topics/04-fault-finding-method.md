# Topic 4 — Fault-Finding Method at Safe Points

Fault-finding is hypothesis testing under safety constraints. Photovoltaic DC circuits are live whenever illuminated, string voltages reach hundreds of volts, and AC connection points are mains — so the owner's method is observation, monitoring data, and inverter information, while intrusive electrical measurement belongs to qualified professionals with suitable instruments and procedures. This topic teaches the diagnostic logic and the arithmetic behind professional measurements, so owners can brief professionals intelligently and judge reports critically. It gives no instructions for live work.

## Method: symptom, hypothesis, test

State the symptom quantitatively: PR down 12% since March, one string at zero current, inverter tripping at noon, earth-fault alarm after rain. List candidate causes ranked by likelihood and test cost. Choose the test that splits the candidate set most cheaply — monitoring data before site visit, visual inspection before electrical measurement, string comparison before module-level tests. Change one variable at a time and record results, including negative ones. This is experimental method (required-knowledge file) applied to a power system, and it prevents the commonest maintenance waste: replacing components by guess until the symptom moves.

## Comparative measurements

Equal strings under equal irradiance should carry near-equal current; a string at 60% of its siblings localises the fault to that string. String open-circuit voltage, temperature-corrected, compared with expectation (modules × V_oc) reveals bypassed substrings or failed modules by deficits of roughly one substring or module voltage. Insulation resistance to earth, measured professionally, trending downward signals moisture or damage before protective tripping. Earth-fault and residual-current alarms after rain point to water ingress paths. Each comparative measurement needs its expectation computed in advance — Topic 6 arithmetic — because a number without an expectation is not yet diagnosis.

## Safety boundaries

The array cannot be switched off in daylight; DC arcs sustain readily and connectors must never be separated under load. String voltage measurement, insulation testing, and any work inside switchboards or inverters are professional tasks with rated instruments, protective equipment, and procedures (PV-018). Owner-safe actions are: reading monitoring and inverter displays, visual inspection from safe vantage, operating clearly labelled isolators only where documentation instructs owner operation, and calling a professional with a quantitative symptom report. A good symptom report — PR trend, alarm codes, timing, weather correlation, photographs — can halve diagnostic time and is the owner's highest-value contribution to repair.

## Quantitative toolkit

- Symptom quantified first: magnitude, onset, timing, weather correlation.
- Equal strings, equal current: asymmetry localises faults.
- Expected string V_oc = modules × V_oc, temperature-corrected; deficits count failed substrings/modules.
- Insulation resistance trend matters more than one reading; testing is professional work.
- Never separate DC connectors under load; array is live in daylight.

## Judgement, limits, and trade-offs

Diagnostic depth trades against downtime and call-out cost. Replacing a suspect inverter immediately restores generation if the guess is right and wastes thousands if wrong; systematic testing costs days of partial output and buys certainty. The optimum depends on downtime value (Topic 1 arithmetic) and component cost: test thoroughly before replacing expensive parts, swap cheap suspect parts freely. Monitoring data that localises the fault before the visit is the cheapest diagnostic of all, which closes the loop with Topic 1.

> **Misconception:** A multimeter on the string terminals is a harmless owner check. String open-circuit voltage can be several hundred volts DC, sustained by sunlight, with arc risk on connection and disconnection. Measurement at those points is professional work with rated instruments and procedures, however simple it looks in videos.

## Checks before you trust a number

- Is the symptom stated quantitatively with onset and correlation?
- What do string comparisons and PR trend already localise?
- What expectation will the next measurement be compared against?
- Is the next step owner-safe, or professional work?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how fault-finding method at safe points interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A string has 18 modules with V_mp = 34 V and V_oc = 42 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 35 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)

String V_mp = 18 × 34 = 612 V; V_oc = 18 × 42 = 756 V. Hot V_mp ≈ 612 × (1 − 0.0030 × 35) ≈ 547.7 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.

**Example 2.** An array has 3 equal parallel strings and would produce 1,400 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.

Lost ≈ 1,400/3 ≈ 466.7 kWh, a drop of about 33%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.

**Example 3.** A DC cable loop carrying 10 A has measured loop resistance 0.4 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.

ΔV = IR = 10 × 0.4 = 4 V. Dissipation = I²R = 10² × 0.4 ≈ 40 W. If most excess resistance sits in one connector, most of that power is released in a few cubic centimetres — a hot spot and fire risk, not merely an efficiency loss. Localised heating, discolouration, or a warm connector under load warrants prompt professional attention.

## Exercises

1. Insulation resistance from a DC circuit at 400 V to earth is measured (by a qualified professional with suitable instruments) as 5 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.
2. A 10 kWp array receives plane-of-array irradiation of 170 kWh/m² in a 30-day month (so 170 equivalent peak-sun hours per kWp) and delivers 32,645 kWh AC. Find the performance ratio and specific yield for the month.
3. A 10 kWp system yields about 4 kWh/kWp/day. A fault disables a fraction 50% of capacity for 21 days before repair. Estimate lost energy.
4. A shaded cell substring forces string current 9 A through a bypass diode clamping about 16 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.
5. A fleet of 40 identical components suffers 6 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.
6. Weather-normalised performance ratio was 0.84 at commissioning and degrades at 0.5%/year. Estimate PR after 4 years, and state what must be controlled before attributing a PR fall to degradation.

## Solutions

1. I = V/R = 400/(5 × 10⁶) ≈ 0.08 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.
2. Idealised energy at nameplate efficiency = 10 × 170 = 51,000 kWh. PR = 32,645/51,000 ≈ 0.64. Specific yield = 32,645/10 = 3,264 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.
3. Daily output ≈ 10 × 4 = 40 kWh/day. Lost ≈ 40 × 0.5 × 21 ≈ 420 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.
4. P ≈ IV = 9 × 16 ≈ 144 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.
5. Exposure = 40 × 5 = 200 component-years. Rate = 6/200 ≈ 0.03 per component-year. MTBF ≈ 1/0.03 ≈ 33 years per component. Small counts give wide uncertainty: 6 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.
6. PR ≈ 0.84 × (1 − 0.005)^(4) ≈ 0.823. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.

## Essay prompts

1. Work a complete diagnosis: PR down 15%, one string at half current, worse after rain. Rank hypotheses and tests, with safety boundaries.
2. Write the ideal owner symptom report for a professional call-out, and explain how each element reduces diagnostic cost.
