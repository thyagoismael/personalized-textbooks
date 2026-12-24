# Topic 5 — Common Failure Modes and Their Signatures

Photovoltaic systems fail in patterned ways. Connectors overheat, bypass diodes fail, inverters age, cables chafe, modules crack or delaminate, shading grows, and water finds paths. Each failure mode has a signature in monitoring data, visual inspection, or alarm history, a typical timescale, and a consequence ranging from lost energy to fire risk. Knowing the catalogue converts symptoms into short hypothesis lists. This topic surveys the catalogue quantitatively where possible; repair of electrical faults is professional work.

## Connection and cable failures

Loose, mismatched, or corroded DC connectors develop contact resistance; at string current near 10 A, an excess 0.5 Ω dissipates about 50 W in a few cubic centimetres — melting, arcing, and fire risk from a component costing little. Signatures: intermittent generation, thermal discolouration, voltage drop under load, eventual open circuit. Cable insulation chafed on sharp edges or degraded by UV leads to earth faults, often rain-correlated. These failures dominate fire statistics in photovoltaic systems generally, which is why connector quality, correct crimping with matched parts, cable routing, and inspection (Topic 3) carry safety weight far beyond their cost share.

## Module and diode failures

Cell cracks from impact, handling, or thermal stress reduce output and can create hot spots; delamination admits moisture, corroding interconnects; backsheet degradation exposes live parts. Bypass diodes protect shaded substrings by carrying string current around them; a diode failed short removes a substring's voltage permanently (string voltage deficit signature), while a diode failed open removes hot-spot protection silently until shading stresses the cells — dissipating of order I × substring voltage, over 100 W, in shaded cells. Potential-induced degradation, in susceptible module/system combinations, reduces output progressively and may partially recover. Module failures are usually gradual energy losses; their danger is the hot-spot and moisture pathways they open.

## Inverter and balance failures

Inverters fail by fan and capacitor ageing, thermal stress, surge damage, and firmware or sensor faults; signatures range from total outage with error code to noon tripping (thermal or voltage-window), reduced efficiency, or earth-fault alarms. Surge protection devices sacrifice themselves and need replacement indication checks after storms. Mounting corrosion and loosening progress mechanically toward storm displacement. Monitoring itself fails — sensor drift, communication loss — manufacturing false alarms or masking real ones. Each mode's signature, read against Topics 1–4 data, points to its test; the catalogue's value is shortening that path and pricing downtime while it is travelled.

## Quantitative toolkit

- Connector heating P = I²R_excess; 10 A through 0.5 Ω ≈ 50 W localised — fire risk, not just loss.
- Hot-spot dissipation ≈ string current × substring voltage, order 100 W in shaded cells if bypass fails open.
- Diode short: string voltage deficit ≈ one substring; diode open: silent loss of protection.
- Rain-correlated earth faults implicate water ingress and insulation damage.
- Noon tripping: thermal derating or voltage-rise window — distinguish by temperature and voltage logs.

## Judgement, limits, and trade-offs

Failure-mode knowledge directs preventive spending: quality connectors and crimping, cable protection, surge devices with indicators, ventilation for inverters, corrosion-appropriate mounting. Each is cheap at installation and expensive as retrofit. The trade-off is against gold-plating: not every component needs premium grade, but components whose failure is dangerous or inaccessible deserve it. Design for the failure catalogue, not only for the sunny-day datasheet.

> **Misconception:** Modules are the fragile part and everything else is trivial. In practice connectors, cables, inverters, and mounting cause a large share of failures and nearly all the dangerous ones. The glass panel is often the most reliable component in the system.

## Checks before you trust a number

- Which failure modes does this system's monitoring actually detect?
- Are surge devices indicating healthy after storms?
- Any connector discolouration, cable chafe, or mounting corrosion at inspection?
- What signature would a bypass-diode failure show in string data?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how common failure modes and their signatures interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** A DC cable loop carrying 14 A has measured loop resistance 0.35 Ω where about 0.10 Ω was expected from length and cross-section. Find voltage drop and power dissipated in the loop, and interpret the excess.

ΔV = IR = 14 × 0.35 = 4.9 V. Dissipation = I²R = 14² × 0.35 ≈ 69 W. If most excess resistance sits in one connector, most of that power is released in a few cubic centimetres — a hot spot and fire risk, not merely an efficiency loss. Localised heating, discolouration, or a warm connector under load warrants prompt professional attention.

**Example 2.** A shaded cell substring forces string current 14 A through a bypass diode clamping about 16 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.

P ≈ IV = 14 × 16 ≈ 224 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.

**Example 3.** A fleet of 140 identical components suffers 6 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

Exposure = 140 × 5 = 700 component-years. Rate = 6/700 ≈ 0.0086 per component-year. MTBF ≈ 1/0.0086 ≈ 116.7 years per component. Small counts give wide uncertainty: 6 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

## Exercises

1. An array has 5 equal parallel strings and would produce 1,600 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
2. Insulation resistance from a DC circuit at 300 V to earth is measured (by a qualified professional with suitable instruments) as 2 MΩ. Estimate leakage current and state why a falling trend matters more than one reading.
3. A 7 kWp system yields about 4 kWh/kWp/day. A fault disables a fraction 75% of capacity for 16 days before repair. Estimate lost energy.
4. A string has 14 modules with V_mp = 40 V and V_oc = 48 V at standard conditions. Voltage temperature coefficient is about −0.30%/°C. Find string V_mp and V_oc at standard conditions, and V_mp when cells run 35 °C hotter. (Awareness calculation only; string measurements at these voltages are professional work.)
5. A 8 kWp array receives plane-of-array irradiation of 170 kWh/m² in a 30-day month (so 170 equivalent peak-sun hours per kWp) and delivers 29,621 kWh AC. Find the performance ratio and specific yield for the month.
6. Clean monthly output would be 900 kWh. Soiling reduces output by 9%. At a generic value of R$ 0.85/kWh, find lost energy and lost value per month.

## Solutions

1. Lost ≈ 1,600/5 ≈ 320 kWh, a drop of about 20%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
2. I = V/R = 300/(2 × 10⁶) ≈ 0.15 mA. A single value within limits is reassuring; a trend falling month by month signals moisture ingress, damaged insulation, or deteriorating connectors before it becomes a trip, shock risk, or fire. Insulation testing itself is professional work with the array treated as live whenever illuminated.
3. Daily output ≈ 7 × 4 = 28 kWh/day. Lost ≈ 28 × 0.75 × 16 ≈ 336 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.
4. String V_mp = 14 × 40 = 560 V; V_oc = 14 × 48 = 672 V. Hot V_mp ≈ 560 × (1 − 0.0030 × 35) ≈ 501.2 V. Comparing a measured string voltage with the temperature-corrected expectation is a powerful fault clue; a deficit near one module's voltage suggests a bypassed or failed module or substring.
5. Idealised energy at nameplate efficiency = 8 × 170 = 40,800 kWh. PR = 29,621/40,800 ≈ 0.73. Specific yield = 29,621/8 = 3,703 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.
6. Lost energy = 900 × 0.09 = 81 kWh/month. Lost value ≈ 81 × 0.85 ≈ R$ 68.85/month. Whether cleaning pays depends on cleaning cost, how fast soiling returns, and rain; a percentage alone does not justify a cleaning contract.

## Essay prompts

1. Build a failure-mode table: mode, signature, timescale, consequence, detection method, prevention. Rank by risk.
2. Explain connector thermal failure quantitatively and why it dominates fire risk relative to its cost.
