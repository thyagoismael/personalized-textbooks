# Topic 8 — When to Call a Professional: Limits, Lifecycle, and Repowering

The final maintenance skill is knowing the boundary of owner competence and acting on it promptly. Electrical faults, roof work, damaged modules or cables, water ingress, and any burning smell, arcing sound, or heat discolouration are professional matters, some of them urgent. Beyond faults, systems age into lifecycle decisions: repair, partial upgrade, repowering with modern modules, or decommissioning. This topic sets escalation rules and lifecycle economics, closing the sprint where maintenance meets replacement.

## Escalation rules

Call a professional promptly for: inverter earth-fault or insulation alarms, especially rain-correlated; visible cable or connector damage, discolouration, or melting; cracked modules; water ingress into equipment; repeated tripping; PR loss unexplained by soiling, shading, or weather after owner checks; any smell of burning, buzzing/arcing sounds, or hot equipment — the last group urgently, isolating only via clearly labelled owner-operated isolators if documentation so instructs, and treating the array as live in daylight regardless. The owner's report should carry the quantitative symptom package from Topic 4. Delay is the expensive option when faults are thermal or water-driven: both progress, and both convert repairable damage into replacement or fire risk.

## Repair versus replace

Component decisions compare repair cost and remaining life against replacement cost and new life, including matching constraints: a replacement module must suit string voltage/current and physical mounting; a replacement inverter must suit array, grid approval, and monitoring. Age of the whole system frames the choice — major repair in year three is obvious, in year twenty-three it competes with repowering. Warranty status changes who pays, not what is technically right, and warranty labour exclusions often leave owner costs. Get the diagnosis first (Topic 6), then price options against recovered energy value over remaining life, discounted as in PV-020. Sentiment about original equipment has no line in that arithmetic.

## Repowering and end of life

Repowering replaces modules (and often inverter) on existing mounting, wiring, and connection, exploiting modern module efficiency to raise capacity per area — subject to approval, structural, and electrical limits, which must be rechecked, not assumed inherited. It competes with continued operation, whose marginal cost is only maintenance, and with full replacement. Decommissioning requires safe removal, recycling or disposal routes for modules and electronics under current rules, and roof restoration. Planning end-of-life while the system still earns — reserve, records, disposal route — prevents the common failure of an abandoned, deteriorating array whose owner has moved or lost documentation. Lifecycle thinking is maintenance extended to the asset's whole story.

## Quantitative toolkit

- Urgent escalation: burning smell, arcing sounds, heat discolouration, melting — professional immediately.
- Rain-correlated earth faults and insulation alarms are professional diagnostics, not owner resets.
- Repair vs replace: compare discounted recovered value over remaining life, including matching constraints.
- Repowering rechecks structure, wiring, inverter, and approval; limits are not inherited automatically.
- End-of-life: removal, recycling/disposal under current rules, roof restoration — plan and reserve early.

## Judgement, limits, and trade-offs

Escalation timing trades call-out cost against fault progression. Calling for every cloudy-day PR dip wastes money and credibility; waiting on thermal or water faults invites damage multiplication. Quantitative symptom reports and monitoring thresholds (Topic 1) calibrate the boundary: data decides which anomalies are weather and which are faults. Lifecycle decisions similarly balance remaining value against new capital, with discounting preventing both premature replacement and zombie operation of a system whose maintenance exceeds its output value.

> **Misconception:** Resetting an earth-fault alarm until it stays away is a repair. Protective alarms report conditions — moisture, insulation damage — that progress whether or not the alarm is acknowledged. Repeated resetting without diagnosis converts a warning into an incident and may void warranty and insurance.

## Checks before you trust a number

- Which symptoms trigger urgent, prompt, and routine professional calls for this system?
- Is the symptom-report package ready: PR trend, alarms, photographs, timing?
- For the next major repair, what is remaining-life recovered value versus replacement?
- What is the end-of-life plan, reserve, and disposal route under current rules?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how when to call a professional: limits, lifecycle, and repowering interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A 11 kWp system yields about 5 kWh/kWp/day. A fault disables a fraction 75% of capacity for 14 days before repair. Estimate lost energy.

Daily output ≈ 11 × 5 = 55 kWh/day. Lost ≈ 55 × 0.75 × 14 ≈ 577.5 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.

**Example 2.** A fleet of 140 identical components suffers 4 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

Exposure = 140 × 5 = 700 component-years. Rate = 4/700 ≈ 0.0057 per component-year. MTBF ≈ 1/0.0057 ≈ 175 years per component. Small counts give wide uncertainty: 4 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

**Example 3.** Insulation resistance from a DC circuit at 600 V to earth is measured (by a qualified professional with suitable instruments) as 16 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.

I = V/R = 600/(16 × 10⁶) ≈ 0.037 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.

## Exercises

1. A DC cable loop carrying 14 A has measured loop resistance 0.2 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.
2. A shaded cell substring forces string current 13 A through a bypass diode clamping about 16 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.
3. Weather-normalised performance ratio was 0.8 at commissioning and degrades at 0.3%/year. Estimate PR after 4 years, and state what must be controlled before attributing a PR fall to degradation.
4. A 10 kWp array receives plane-of-array irradiation of 170 kWh/m² in a 30-day month (so 170 equivalent peak-sun hours per kWp) and delivers 34,920 kWh AC. Find the performance ratio and specific yield for the month.
5. An array has 2 equal parallel strings and would produce 1,200 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
6. A string has 10 modules with V_mp = 40 V and V_oc = 48 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 25 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)

## Solutions

1. ΔV = IR = 14 × 0.2 = 2.8 V. Dissipation = I²R = 14² × 0.2 ≈ 39 W. If most excess resistance sits in one connector, most of that power is released in a few cubic centimetres — a hot spot and fire risk, not merely an efficiency loss. Localised heating, discolouration, or a warm connector under load warrants prompt professional attention.
2. P ≈ IV = 13 × 16 ≈ 208 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.
3. PR ≈ 0.8 × (1 − 0.003)^(4) ≈ 0.79. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.
4. Idealised energy at nameplate efficiency = 10 × 170 = 51,000 kWh. PR = 34,920/51,000 ≈ 0.68. Specific yield = 34,920/10 = 3,492 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.
5. Lost ≈ 1,200/2 ≈ 600 kWh, a drop of about 50%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
6. String V_mp = 10 × 40 = 400 V; V_oc = 10 × 48 = 480 V. Hot V_mp ≈ 400 × (1 − 0.0030 × 25) ≈ 370 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.

## Essay prompts

1. Write escalation rules for a household system, distinguishing urgent, prompt, and routine professional calls with quantitative triggers.
2. Evaluate repair, repowering, and continued operation for a 20-year-old system with stated faults, using discounted recovered value.
