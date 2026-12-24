# Topic 7 — Preventive Maintenance Schedule, Spares, and Records

Preventive maintenance converts the previous topics into a calendar: what is checked, how often, by whom, with what records, and which spares are held against predictable failures. Done well, it minimises lifetime cost — energy recovered plus failures avoided minus maintenance spend — and produces the documentation that warranty, insurance, and resale reward. Done as ritual, it wastes money on calendar cleaning and unneeded visits. This topic builds the schedule from failure modes and economics, not habit.

## Building the schedule

Start from the failure catalogue (Topic 5) and detection methods (Topics 1, 3): monthly owner checks of monitoring, inverter status, and ground-level visual state; cleaning only when soiling economics trigger it (Topic 2); annual detailed visual inspection with photographs; professional electrical inspection and testing at intervals reflecting size, age, environment, and warranty/insurance terms; surge-device checks after storms; vegetation and shading review seasonally. Each task names its failure modes, its responder, and its record. Tasks without a failure mode are ritual and should be deleted; failure modes without a task are accepted risks and should be named as such. The schedule is a risk register with dates.

## Spares and response readiness

Spares policy follows failure rate and downtime cost: fuses and surge-device modules where owner-replaceable by design, otherwise held for the professional; a spare inverter only where downtime value justifies capital idle on a shelf; connector sets matched to the installed type for professional repair. More valuable than most spares is readiness: documentation accessible, isolators labelled, monitoring credentials working, professional contact agreed before the fault, warranty terms filed. Downtime arithmetic (Topic 1) prices readiness: halving detection-plus-response time halves most fault losses, usually for less than one spare component. Review readiness annually by simulating a fault report and timing the path to a booked professional.

## Records as an asset

The maintenance record — baseline, PR trends, inspections with photographs, cleaning, faults, repairs, component replacements with serial numbers — is the system's biography. It supports warranty claims (evidence of care and of performance), insurance (evidence of condition), resale (evidence of remaining life), and diagnosis (onset timing). Keep it with design documentation, backed up, transferable. Record costs too: lifetime maintenance spend against energy recovered is the feedback that tunes the schedule. A schedule never revised by its own records is superstition with dates; annual review against failure and cost history is what makes it engineering.

## Quantitative toolkit

- Every scheduled task maps to a failure mode; every failure mode maps to a task or an accepted risk.
- Downtime cost/day = daily yield × fraction disabled × effective value/kWh; prices readiness and spares.
- Cleaning by soiling trigger, not calendar: break-even from Topic 2.
- Record PR, photographs, faults, repairs, serial numbers, and costs; review schedule annually against records.
- Readiness test: simulate a fault and time detection-to-professional-booking.

## Judgement, limits, and trade-offs

Preventive intensity trades certain small costs against uncertain larger ones. Over-maintenance wastes money and can introduce faults through disturbance — every opened connector is a chance to remake it badly. Under-maintenance forfeits energy silently and lets cheap faults mature into expensive ones. The optimum is risk-based: frequent cheap observation, infrequent intrusive work, triggers from data rather than calendar where data exist. Age shifts the balance toward inspection as connectors, seals, and mounting accumulate environmental exposure.

> **Misconception:** More maintenance is always better. Intrusive work disturbs healthy connections, calendar cleaning wastes money in rainy climates, and unneeded component replacement discards remaining life. Maintenance is an optimisation, not a virtue contest.

## Checks before you trust a number

- Does every task map to a failure mode, and vice versa?
- What downtime cost per day justifies spares and readiness spending?
- Are records complete, backed up, and transferable?
- When was the schedule last revised against fault and cost history?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how preventive maintenance schedule, spares, and records interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A fleet of 120 identical components suffers 7 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

Exposure = 120 × 5 = 600 component-years. Rate = 7/600 ≈ 0.0117 per component-year. MTBF ≈ 1/0.0117 ≈ 86 years per component. Small counts give wide uncertainty: 7 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

**Example 2.** A 7 kWp system yields about 6 kWh/kWp/day. A fault disables a fraction 75% of capacity for 11 days before repair. Estimate lost energy.

Daily output ≈ 7 × 6 = 42 kWh/day. Lost ≈ 42 × 0.75 × 11 ≈ 346.5 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.

**Example 3.** Cleaning restores 100 kWh/month of output initially, and the benefit decays roughly linearly to zero over 7 weeks as soiling returns. Value energy at R$ 0.85/kWh. Estimate total recovered value and hence the maximum cleaning cost that breaks even.

Mean recovered energy ≈ half the initial rate over 7 weeks: (100/2) × (7/4.33) ≈ 81 kWh. Value ≈ 81 × 0.85 ≈ R$ 137.4. Cleaning costing more than that loses money on energy alone, before counting risk and water. Triangle approximations like this are the right precision for the decision.

## Exercises

1. A 10 kWp array receives plane-of-array irradiation of 190 kWh/m² in a 30-day month (so 190 equivalent peak-sun hours per kWp) and delivers 40,865 kWh AC. Find the performance ratio and specific yield for the month.
2. Clean monthly output would be 1,100 kWh. Soiling reduces output by 12%. At a generic value of R$ 1.05/kWh, find lost energy and lost value per month.
3. Weather-normalised performance ratio was 0.86 at commissioning and degrades at 0.5%/year. Estimate PR after 10 years, and state what must be controlled before attributing a PR fall to degradation.
4. An array has 7 equal parallel strings and would produce 2,200 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
5. Cleaning uses about 4 L/m² over 20 m² of modules. Water and consumables cost a generic R$ 0.03/L. Find water volume and consumable cost per clean.
6. Insulation resistance from a DC circuit at 600 V to earth is measured (by a qualified professional with suitable instruments) as 8 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.

## Solutions

1. Idealised energy at nameplate efficiency = 10 × 190 = 57,000 kWh. PR = 40,865/57,000 ≈ 0.72. Specific yield = 40,865/10 = 4,086 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.
2. Lost energy = 1,100 × 0.12 = 132 kWh/month. Lost value ≈ 132 × 1.05 ≈ R$ 138.6/month. Whether cleaning pays depends on cleaning cost, how fast soiling returns, and rain; a percentage alone does not justify a cleaning contract.
3. PR ≈ 0.86 × (1 − 0.005)^(10) ≈ 0.818. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.
4. Lost ≈ 2,200/7 ≈ 314.3 kWh, a drop of about 14%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
5. Volume = 20 × 4 = 80 L. Consumable cost ≈ 80 × 0.03 ≈ R$ 2.4. Labour, access, and risk usually dominate consumables; where water is scarce, dry methods or less frequent cleaning may win even at some energy cost.
6. I = V/R = 600/(8 × 10⁶) ≈ 0.075 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.

## Essay prompts

1. Build a risk-based maintenance schedule for a stated system, justifying each interval from failure modes and downtime economics.
2. Argue the economic value of records across warranty, insurance, diagnosis, and resale, with a worked example.
