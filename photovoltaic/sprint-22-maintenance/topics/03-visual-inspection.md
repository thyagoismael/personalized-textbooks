# Topic 3 — Visual Inspection Routine

Most photovoltaic failures announce themselves visibly before they fail electrically: cracked glass, delamination, discoloured cells or backsheets, corroded frames and fasteners, damaged cables, loose connectors, vegetation shading, animal nesting, and mounting movement. A structured visual inspection — from safe vantage points, with photographs — catches these early, when repair is cheap. This topic sets the routine and its limits. It does not authorise roof work or opening equipment; inspection that requires either is professional work, and the owner's routine is designed around that boundary.

## What to look for

Modules: cracks, snail trails, delamination bubbles, yellowing, hot-spot discolouration, frame corrosion, loose clamps. Cables and connectors: UV damage, chafing, sagging into water, connectors not fully latched, cable ties failed. Mounting: corrosion, shifted rails, loose fasteners, roof membrane damage around penetrations, debris dams trapping water. Environment: new shading from growth or construction, bird nesting under arrays, vegetation contact, soiling pattern. Inverter and switchboard exterior: ventilation blocked, fan noise change, error indicators, water ingress signs, labelling legible. Each item maps to a failure mode in Topic 5; inspection is fault-finding with eyes before instruments, and its checklist should be written, dated, and photographed for trend comparison.

## Routine and records

A generic rhythm: owner visual check from ground and inverter display monthly, detailed inspection annually or after severe weather, professional inspection at intervals set by system size, age, and warranty or insurance requirements. Photograph the same viewpoints each time; dated photographs convert memory into evidence for warranty and insurance. Record PR at inspection, cleaning state, and any changes since last time. After storms, look for displaced modules, debris impact, and water paths before assuming normal operation; an inverter error after a storm is information, not inconvenience. Records live with the system documentation (PV-017) and transfer to a new owner — a maintained paper trail is part of the asset's value.

## Limits of visual inspection

Eyes cannot see insulation degradation inside cables, connector contact resistance rising toward thermal failure, cell microcracks without electroluminescence, or earth faults developing in wet junction boxes. Visual inspection complements electrical testing and monitoring; it does not replace them. Its economic role is triage: cheap, frequent, and sensitive to the mechanical and environmental failures that dominate early life, triggering professional investigation when it finds something. An inspection that finds nothing, recorded properly, is still valuable — it bounds when a later fault must have begun.

## Quantitative toolkit

- Inspect modules, cables/connectors, mounting, environment, inverter exterior — checklist, dated, photographed.
- Monthly owner check from safe vantage; annual detailed; professional at warranty/insurance intervals and after severe weather.
- Photograph identical viewpoints for trend and evidence.
- Record PR and cleaning state at each inspection to correlate visual and electrical health.
- Any cracked module, damaged cable, or water ingress: stop, photograph, call a professional.

## Judgement, limits, and trade-offs

Inspection frequency trades owner time and professional cost against early detection. Mechanical failures are cheap early and expensive late — a loose clamp becomes a displaced module in a storm; a chafed cable becomes an earth fault. The optimum is frequent cheap owner checks plus periodic professional depth, with storm-triggered extras. Systems that are hard to inspect safely were designed badly; access for inspection belongs in design (PV-016), and its absence should be priced into maintenance expectations honestly.

> **Misconception:** If the inverter shows generation, inspection is unnecessary. Generation coexists with cracked modules, corroding mounts, chafing cables, and nesting animals, each progressing toward costlier failure. Output is a lagging indicator; inspection is the leading one.

## Checks before you trust a number

- Is there a written checklist with dated photographs?
- When was the last detailed and professional inspection?
- Has shading, vegetation, or nesting changed since baseline?
- Are inverter vents clear and labelling legible?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how visual inspection routine interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** A fleet of 180 identical components suffers 7 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

Exposure = 180 × 5 = 900 component-years. Rate = 7/900 ≈ 0.0078 per component-year. MTBF ≈ 1/0.0078 ≈ 128.6 years per component. Small counts give wide uncertainty: 7 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

**Example 2.** A 6 kWp system yields about 5 kWh/kWp/day. A fault disables a fraction 50% of capacity for 11 days before repair. Estimate lost energy.

Daily output ≈ 6 × 5 = 30 kWh/day. Lost ≈ 30 × 0.5 × 11 ≈ 165 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.

**Example 3.** A 6 kWp array receives plane-of-array irradiation of 160 kWh/m² in a 30-day month (so 160 equivalent peak-sun hours per kWp) and delivers 22,956 kWh AC. Find the performance ratio and specific yield for the month.

Idealised energy at nameplate efficiency = 6 × 160 = 28,800 kWh. PR = 22,956/28,800 ≈ 0.8. Specific yield = 22,956/6 = 3,826 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.

## Exercises

1. A shaded cell substring forces string current 12 A through a bypass diode clamping about 12 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.
2. Insulation resistance from a DC circuit at 700 V to earth is measured (by a qualified professional with suitable instruments) as 17 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.
3. An array has 4 equal parallel strings and would produce 1,000 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
4. Clean monthly output would be 1,400 kWh. Soiling reduces output by 5%. At a generic value of R$ 1.05/kWh, find lost energy and lost value per month.
5. A string has 14 modules with V_mp = 42 V and V_oc = 50 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 15 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)
6. A DC cable loop carrying 12 A has measured loop resistance 0.2 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.

## Solutions

1. P ≈ IV = 12 × 12 ≈ 144 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.
2. I = V/R = 700/(17 × 10⁶) ≈ 0.041 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.
3. Lost ≈ 1,000/4 ≈ 250 kWh, a drop of about 25%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
4. Lost energy = 1,400 × 0.05 = 70 kWh/month. Lost value ≈ 70 × 1.05 ≈ R$ 73.5/month. Whether cleaning pays depends on cleaning cost, how fast soiling returns, and rain; a percentage alone does not justify a cleaning contract.
5. String V_mp = 14 × 42 = 588 V; V_oc = 14 × 50 = 700 V. Hot V_mp ≈ 588 × (1 − 0.0030 × 15) ≈ 561.5 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.
6. ΔV = IR = 12 × 0.2 = 2.4 V. Dissipation = I²R = 12² × 0.2 ≈ 29 W. If most excess resistance sits in one connector, most of that power is released in a few cubic centimetres — a hot spot and fire risk, not merely an efficiency loss. Localised heating, discolouration, or a warm connector under load warrants prompt professional attention.

## Essay prompts

1. Write a complete inspection checklist for a rooftop system, mapping each item to the failure it detects and the action on finding it.
2. How do inspection records create economic value beyond fault detection — warranty, insurance, resale?
