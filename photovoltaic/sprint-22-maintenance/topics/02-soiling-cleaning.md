# Topic 2 — Soiling Losses and Cleaning Economics

Dust, pollen, bird fouling, salt, and industrial deposits reduce the light reaching cells. Soiling losses range from negligible in rainy climates to severe near dust sources, and they are uneven: partial fouling can cost more than its area suggests through mismatch and hot spots. Cleaning restores output at a cost in money, water, time, and risk. This topic quantifies soiling, derives cleaning break-even, and sets safe cleaning practice. Roof work and work near live DC circuits are professional activities; this topic's practical work is ground-level only.

## Measuring soiling

Soiling loss is measured by comparing output before and after cleaning under similar irradiation, by a soiling station (paired clean and dirty reference devices), or by PR trend through a dry spell recovering after rain. Generic teaching values: a few percent in temperate rainy sites, 5–15% after long dry dusty periods, worse locally under bird fouling. The time pattern matters: soiling accumulates roughly linearly between rains, so average loss over a dry season is about half the end-of-season loss. Rain is a cleaning event of variable quality — light rain can cement dust into mud spots that shade cells unevenly. Record PR before and after significant rain to learn the site's own soiling rate instead of importing generic percentages.

## Cleaning break-even

Cleaning pays when recovered energy value exceeds full cleaning cost. Recovered energy is the triangle: initial restoration rate decaying as soiling returns. Restoring 120 kWh/month initially, decaying to zero over eight weeks, recovers about 110 kWh; at R$ 0.85/kWh effective value, about R$ 94 — the maximum justifiable cleaning cost on energy alone. Professional cleaning of a rooftop often costs more than that for small systems, which is why many residential systems are cleaned rarely or by rain, while large ground-mounted plants in dusty regions clean on schedule: scale spreads fixed costs and downtime value differs. Water cost, access risk, and module warranty conditions on cleaning methods enter the full cost. Compute before scheduling; do not clean by calendar superstition.

## Safe cleaning practice

Modules are glass over live DC circuits: cleaning must avoid abrasive tools, harsh chemicals, high-pressure jets that force water into seals, and walking on modules. Thermal shock from cold water on hot glass, and electrical risk from damaged modules or cables in wet conditions, are real. Ground-level small panels can be cleaned by owners with soft brush, water, and the system treated respectfully; rooftop arrays, steep pitches, and any damaged equipment belong to professionals with fall protection and electrical competence. Bird fouling and lichen may need targeted treatment. If cleaning reveals cracked glass, delamination, or damaged cables, stop and call a professional — cleaning has become inspection, and inspection has found a fault.

## Quantitative toolkit

- Soiling loss % = 1 − PR_dirty/PR_clean at similar irradiation and temperature.
- Average loss over accumulation period ≈ half the end-of-period loss, if accumulation is linear.
- Recovered energy ≈ ½ × initial restoration rate × weeks until resoiled ÷ 4.33 (kWh, rate per month).
- Break-even cleaning cost = recovered kWh × effective value/kWh.
- Uneven fouling costs more than its area fraction through mismatch; inspect pattern, not only average.

## Judgement, limits, and trade-offs

Cleaning frequency balances energy recovered against cost, water, wear, and risk. Over-cleaning wastes money and can damage anti-reflective coatings with abrasive methods; under-cleaning in dusty sites forfeits significant energy and risks hot spots under heavy local fouling. The optimum is site-specific and measurable: learn the soiling rate from PR data, compute break-even, and let arithmetic set the interval. Contracts sold on fixed monthly cleaning regardless of climate invert that logic and should be challenged with the triangle calculation.

> **Misconception:** Panels must be cleaned monthly or they lose most of their output. In rainy climates soiling losses are often a few percent and rain resets them; monthly paid cleaning can cost more than the energy recovered. Measure the site's soiling rate and compute break-even before buying a schedule.

## Checks before you trust a number

- What soiling rate has this site shown, measured how?
- What recovered energy and value does one cleaning buy here?
- What is full cleaning cost including access, water, and risk?
- Are cleaning methods compatible with module warranty?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how soiling losses and cleaning economics interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** Clean monthly output would be 1,100 kWh. Soiling reduces output by 7%. At a generic value of R$ 1/kWh, find lost energy and lost value per month.

Lost energy = 1,100 × 0.07 = 77 kWh/month. Lost value ≈ 77 × 1 ≈ R$ 77/month. Whether cleaning pays depends on cleaning cost, how fast soiling returns, and rain; a percentage alone does not justify a cleaning contract.

**Example 2.** Cleaning restores 200 kWh/month of output initially, and the benefit decays roughly linearly to zero over 5 weeks as soiling returns. Value energy at R$ 1.05/kWh. Estimate total recovered value and hence the maximum cleaning cost that breaks even.

Mean recovered energy ≈ half the initial rate over 5 weeks: (200/2) × (5/4.33) ≈ 115.5 kWh. Value ≈ 115.5 × 1.05 ≈ R$ 242.5. Cleaning costing more than that loses money on energy alone, before counting risk and water. Triangle approximations like this are the right precision for the decision.

**Example 3.** Cleaning uses about 2 L/m² over 20 m² of modules. Water and consumables cost a generic R$ 0.06/L. Find water volume and consumable cost per clean.

Volume = 20 × 2 = 40 L. Consumable cost ≈ 40 × 0.06 ≈ R$ 2.4. Labour, access, and risk usually dominate consumables; where water is scarce, dry methods or less frequent cleaning may win even at some energy cost.

## Exercises

1. A 8 kWp array receives plane-of-array irradiation of 190 kWh/m² in a 30-day month (so 190 equivalent peak-sun hours per kWp) and delivers 36,697 kWh AC. Find the performance ratio and specific yield for the month.
2. A shaded cell substring forces string current 14 A through a bypass diode clamping about 14 V, or, if the diode has failed open, dissipates comparable power in the shaded cells. Estimate the power involved and explain the thermal consequence.
3. A 10 kWp system yields about 6 kWh/kWp/day. A fault disables a fraction 100% of capacity for 20 days before repair. Estimate lost energy.
4. Weather-normalised performance ratio was 0.78 at commissioning and degrades at 0.6%/year. Estimate PR after 8 years, and state what must be controlled before attributing a PR fall to degradation.
5. An array has 8 equal parallel strings and would produce 800 kWh in a month. One string is open-circuit all month. Estimate lost energy and the percentage drop, and say how monitoring would reveal it.
6. A fleet of 160 identical components suffers 9 failures in 5 years. Estimate failures per component-year and mean time between failures for one component.

## Solutions

1. Idealised energy at nameplate efficiency = 8 × 190 = 45,600 kWh. PR = 36,697/45,600 ≈ 0.8. Specific yield = 36,697/8 = 4,587 kWh/kWp for the month. PR removes most weather variation, so a falling PR at similar irradiation signals soiling, shading, degradation, or faults rather than clouds.
2. P ≈ IV = 14 × 14 ≈ 196 W. Concentrated in one or a few cells, that power can raise local temperature by tens of degrees, damaging encapsulant and backsheets and, in the limit, igniting material. Bypass diodes exist to move this dissipation out of the cells; a failed-open diode removes that protection silently.
3. Daily output ≈ 10 × 6 = 60 kWh/day. Lost ≈ 60 × 1 × 20 ≈ 1,200 kWh. Detection delay usually costs more than repair time, which is why monitoring alarms and a named person who reads them are maintenance equipment, not luxuries.
4. PR ≈ 0.78 × (1 − 0.006)^(8) ≈ 0.743. Before calling it degradation, control for soiling state, new shading, sensor drift or recalibration, inverter replacement, and changes in export limiting. Degradation is the residual after explainable causes are removed, not the first explanation.
5. Lost ≈ 800/8 ≈ 100 kWh, a drop of about 12%. String-current monitoring shows one string at zero while others track irradiance; without it, the loss hides inside weather variation unless PR is tracked. Equal strings should carry near-equal current under the same irradiance — asymmetry is information.
6. Exposure = 160 × 5 = 800 component-years. Rate = 9/800 ≈ 0.0112 per component-year. MTBF ≈ 1/0.0112 ≈ 89 years per component. Small counts give wide uncertainty: 9 failures is consistent with a true rate roughly half or double, so spares policy should not pretend precision the data lack.

## Essay prompts

1. Derive cleaning break-even for two sites — rainy temperate and dusty dry — and recommend intervals with numbers.
2. Explain why uneven soiling is worse than uniform soiling of the same average transmission, including hot-spot risk.
