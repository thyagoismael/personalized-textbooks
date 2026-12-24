# Topic 1 — Performance Ratio, Monitoring, and Baselines

Maintenance begins with knowing whether a system is performing as it should. Raw energy totals cannot answer that, because weather varies; performance ratio — actual output divided by the output expected from measured irradiation and nameplate capacity — removes most weather variation and exposes soiling, shading, degradation, and faults. This topic establishes baselines, monitoring discipline, and alarm thresholds. It assumes the measurement and data-analysis background referenced in the required-knowledge file, and it treats monitoring as maintenance equipment: an alarm nobody reads detects nothing.

## Performance ratio defined

PR = E_actual ÷ (H_POA × P_nameplate), where H_POA is plane-of-array irradiation in kWh/m² over the period (numerically peak-sun hours) and P_nameplate is DC kWp. A 6 kWp system receiving 165 kWh/m² in a month and delivering 792 kWh has PR = 792/(165 × 6) = 0.80. Typical PR values for well-built systems sit roughly in the 0.75–0.88 range depending on climate, temperature, and losses — a teaching range, not a guarantee. Temperature alone moves PR seasonally: hot months depress module voltage and PR, so compare like months or apply temperature correction before declaring a fault. Specific yield (kWh/kWp) complements PR where irradiation measurement is absent, at the cost of weather confounding.

## Baselines and trends

At commissioning, record PR, specific yield, string currents or voltages where available, and photographs of array and shading. That baseline converts later measurements into diagnosis: PR falling 8% against baseline at similar temperature demands explanation; PR stable within noise is health. Trend detection needs consistent instruments — a drifting or soiled irradiation sensor manufactures apparent PR changes, so sensor cleaning and calibration are part of the regime. Plot PR monthly with cleaning, faults, and shading changes annotated; the annotated trend is the system's medical record, and it is what makes warranty claims, insurance claims, and resale valuations credible years later.

## Alarms and response

Monitoring alarms should trigger on absence of generation in daylight, string imbalance, insulation faults reported by the inverter, and PR deviation beyond a threshold sustained over days — not on single cloudy hours. Each alarm needs a named responder and a response-time expectation, because downtime cost accumulates daily (Topic 5 arithmetic): a 6 kWp system losing half capacity loses roughly 15 kWh/day, and a month of ignored alarm costs more than most repairs. Alarm fatigue is the failure mode: thresholds so tight that weather triggers them teach responders to ignore all alarms. Tune thresholds to the system's own noise, review alarm history quarterly, and treat every ignored alarm as a process defect.

## Quantitative toolkit

- PR = E_actual ÷ (H_POA × kWp); compare at similar temperature or correct for it.
- Specific yield = E ÷ kWp (kWh/kWp) where irradiation is unmeasured; weather confounds it.
- Baseline at commissioning: PR, yield, string data, photographs, shading record.
- Downtime loss ≈ daily yield × fraction disabled × days undetected.
- Sensor soiling/drift mimics array faults; clean and check sensors with the array.

## Judgement, limits, and trade-offs

Monitoring sophistication trades cost against detection speed. Inverter built-in logging with alerts suffices for most small systems if someone reads it; revenue-grade irradiation sensors and string monitoring earn their cost on larger or remote systems where downtime is expensive. The worst purchase is elaborate monitoring with no responder. Budget first for the human process — who looks, how often, with what authority to call a professional — then for instruments that serve that process.

> **Misconception:** If monthly energy looks similar to last year, the system is healthy. Weather differences of 10% between years hide faults of similar size. Only weather-normalised comparison — PR against baseline — separates health from climate luck.

## Checks before you trust a number

- What is baseline PR, at what temperature, with what sensor?
- Who reads alarms, and within what time?
- Are sensor cleaning and calibration scheduled?
- Is the PR trend annotated with cleaning, faults, and shading changes?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how performance ratio, monitoring, and baselines interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A 12 kWp array receives plane-of-array irradiation of 150 kWh/m² in a 30-day month (so 150 equivalent peak-sun hours per kWp) and delivers 38,330 kWh AC. Find the performance ratio and specific yield for the month.

Idealised energy at nameplate efficiency = 12 × 150 = 54,000 kWh. PR = 38,330/54,000 ≈ 0.71. Specific yield = 38,330/12 = 3,194 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.

**Example 2.** A 13 kWp system yields about 5 kWh/kWp/day. A fault disables a fraction 100% of capacity for 13 days before repair. Estimate lost energy.

Daily output ≈ 13 × 5 = 65 kWh/day. Lost ≈ 65 × 1 × 13 ≈ 845 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.

**Example 3.** Weather-normalised performance ratio was 0.83 at commissioning and degrades at 0.3%/year. Estimate PR after 6 years, and state what must be controlled before attributing a PR fall to degradation.

PR ≈ 0.83 × (1 − 0.003)^(6) ≈ 0.815. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.

## Exercises

1. Clean monthly output would be 1,200 kWh. Soiling reduces output by 9%. At a generic value of R$ 1.05/kWh, find lost energy and lost value per month.
2. An array has 7 equal parallel strings and would produce 1,600 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
3. A fleet of 180 identical components suffers 9 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.
4. Cleaning restores 200 kWh/month of output initially, and the benefit decays roughly linearly to zero over 4 weeks as soiling returns. Value energy at R$ 0.95/kWh. Estimate total recovered value and hence the maximum cleaning cost that breaks even.
5. A string has 10 modules with V_mp = 32 V and V_oc = 40 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 35 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)
6. Insulation resistance from a DC circuit at 600 V to earth is measured (by a qualified professional with suitable instruments) as 16 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.

## Solutions

1. Lost energy = 1,200 × 0.09 = 108 kWh/month. Lost value ≈ 108 × 1.05 ≈ R$ 113.4/month. Whether cleaning pays depends on cleaning cost, how fast soiling returns, and rain; a percentage alone does not justify a cleaning contract.
2. Lost ≈ 1,600/7 ≈ 228.6 kWh, a drop of about 14%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
3. Exposure = 180 × 5 = 900 component-years. Rate = 9/900 ≈ 0.01 per component-year. MTBF ≈ 1/0.01 ≈ 100 years per component. Small counts give wide uncertainty: 9 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.
4. Mean recovered energy ≈ half the initial rate over 4 weeks: (200/2) × (4/4.33) ≈ 92 kWh. Value ≈ 92 × 0.95 ≈ R$ 175.5. Cleaning costing more than that loses money on energy alone, before counting risk and water. Triangle approximations like this are the right precision for the decision.
5. String V_mp = 10 × 32 = 320 V; V_oc = 10 × 40 = 400 V. Hot V_mp ≈ 320 × (1 − 0.0030 × 35) ≈ 286.4 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.
6. I = V/R = 600/(16 × 10⁶) ≈ 0.037 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.

## Essay prompts

1. Design a monitoring and baseline regime for a 6 kWp rooftop system, including alarm thresholds, responder, and quarterly review. Cost the downtime it prevents.
2. PR falls 9% over two months. List causes in order of likelihood and the measurement that distinguishes each.
