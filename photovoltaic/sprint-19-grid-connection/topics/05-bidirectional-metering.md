# Topic 5 — Bidirectional Metering and Reading a Bill

A bidirectional meter records energy flowing in each direction, replacing the one-way meter that assumed consumption only. It is the physical instrument behind the compensation ledger: imports and exports are registered separately, possibly by time period, and the bill is computed from those registers under the compensation rules. Reading a bill quantitatively — reconciling registers, credits, fixed charges, and tariffs — is a core skill: it verifies that the system performs as designed and that credits are applied as expected. Generic structure is taught here; tariff components and rules change and must be checked currently.

## Registers, not netting

A bidirectional meter typically maintains separate import and export registers, sometimes split by tariff period. It does not simply run backwards. The distinction matters: separate registers let the compensation rule value exports differently from imports, apply expiry, and audit both flows. Instantaneous netting still occurs physically behind the meter — self-consumption never registers — but the meter sees only the residual import or export at each moment, accumulated into registers. A month's registers therefore encode timing: high export with high import means poor coincidence, whatever the totals. Comparing registers with inverter generation logs yields self-consumption by subtraction: self-consumed = generated − exported, provided both measurements cover the same period.

## Anatomy of a bill

A generic bill under compensation contains: imported energy by period, exported energy, credits earned, credits used, credit balance carried, billed energy after offset, tariff components applied to billed energy, and fixed or minimum charges that credits do not remove. Reconciling a bill means reproducing its arithmetic from the registers. Discrepancies have mundane causes — reading dates that differ from inverter log dates, estimated readings, credit expiry applied, a tariff change mid-period — and occasionally real errors worth disputing with evidence. The discipline is the same as any measurement audit: define the period, list the registers, apply the stated rule, compare. Owners who cannot reconcile a bill cannot tell whether their system, or the billing, is underperforming.

## Metering limits and data

Meters have accuracy classes, current ratings, and sometimes export limits enforced by configuration. Interval data, where available, transforms design: fifteen-minute import/export profiles reveal self-consumption, evening peaks, and the value of storage or load shifting far better than monthly totals. Privacy and data access rules govern who may see interval data; generically, the account holder should obtain their own data for design purposes. Where only monthly registers exist, inverter logs plus a plug-in energy monitor on major loads can approximate the profile. Design with the data you can get, and state the uncertainty that remains.

## Quantitative toolkit

- Self-consumed = generated (inverter log) − exported (meter register), same period.
- Self-consumption fraction s = self-consumed ÷ generated; export fraction = 1 − s.
- Bill check: billed = max(imports − credits used, 0); total = billed × tariff + fixed charges.
- Register growth rates: export register advancing faster than generation implies a wiring or metering error.
- Align periods before comparing: meter reading dates rarely match calendar months or inverter reports.

## Judgement, limits, and trade-offs

Metering sophistication trades cost against information and fairness. Simple monthly registers are cheap and sufficient for one-for-one compensation; time-differentiated compensation, export limits, and demand charges all require interval metering, whose cost must be recovered from someone. More data also creates more disputes and privacy questions. The engineering trend is toward interval data because timing value (Topic 3) cannot be priced without it. For the designer, the practical point is to extract full value from whatever metering exists: registers plus inverter logs already yield self-consumption, performance checks, and bill reconciliation.

> **Misconception:** The meter spins backwards and the bill is simply net energy times tariff. Modern bidirectional metering registers each direction separately, compensation applies its own fraction and conditions, and fixed charges remain. Netting is a billing rule that may or may not be granted, not a property of the meter.

## Checks before you trust a number

- Do import and export registers reconcile with inverter generation over the same period?
- Which charges on the bill are fixed or non-compensable?
- What credit balance is carried, and when does it expire under current rules?
- Is interval data available for design, and who may access it?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

Consider how bidirectional metering and reading a bill interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A bidirectional meter records 250 kWh imported and 200 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.7 kWh of imports, energy costs R$ 1/kWh, and fixed/non-compensable charges are R$ 65. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)

Offset = min(250, 200 × 0.7) = 140 kWh. Billed energy = 250 − 140 = 110 kWh. Bill = 110 × 1 + 65 ≈ R$ 175. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.

**Example 2.** In one month a system generates 440 kWh, of which 240 kWh is consumed on site at the moment of generation. The meter records 380 kWh imported, and 60 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.

Exported = 440 − 240 = 200 kWh. Credits available = 200 + 60 = 260 kWh against imports of 380 kWh. Billed energy = max(380 − 260, 0) = 120 kWh; credit carried out = 0 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.

**Example 3.** A system generates 500 kWh in a month. A fraction 40% is self-consumed, avoiding a generic tariff of R$ 1.05/kWh. Exported energy earns credit worth a fraction 80% of that tariff in this teaching example. Find the monthly value and compare with the value if all energy were self-consumed.

Self-consumed = 500 × 0.4 = 200 kWh; exported = 300 kWh. Value = 200 × 1.05 + 300 × 1.05 × 0.8 = R$ 462. All self-consumed it would be 500 × 1.05 = R$ 525. The gap, R$ 63, is the cost of exporting rather than using energy on site under these assumed rules; the assumed credit fraction is the sensitivity to state.

## Exercises

1. A system exports a net surplus of 150 kWh per month after offsetting imports (generation 500 kWh, offset use 350 kWh). If credits in a hypothetical scheme expired after 9 months and nothing changed, how large would the stranded credit balance become, and what design lesson follows?
2. Single-phase exports on three phases are 7 kW, 7 kW, and 6 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.
3. A balanced three-phase inverter exports 15 kW at line voltage 380 V and power factor 0.96. Find line current, apparent power, and reactive power magnitude.
4. A single-phase system exports 5 kW at 220 V through a service loop whose effective resistance is 0.4 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.
5. A design uses 20 modules rated 500 Wp each and an inverter rated 4 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
6. An export limit of 6 kW applies. On a clear day unconstrained export would peak at 12 kW and exceed the limit for about 2 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.

## Solutions

1. Surplus accumulates at 150 kWh/month; over 9 months that is 1,350 kWh of credit at risk of expiry. Lesson: oversizing beyond what consumption (present and credibly future) can absorb converts capital into expiring paper. Actual validity periods are regulatory details that change; check current regulation before sizing on credit banking.
2. Mean = (7 + 7 + 6)/3 = 6.7 kW. Largest deviation = 0.7 kW, i.e. 10% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.
3. S = P/pf = 15/0.96 ≈ 15.6 kVA. I = S/(√3 V_LL) = 15,625/(1.732 × 380) ≈ 23.7 A. Q = √(S² − P²) ≈ 4.4 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.
4. I ≈ P/V = 5,000/220 ≈ 22.7 A. ΔV ≈ IR = 22.7 × 0.4 ≈ 9.1 V, which is 4.1% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.
5. DC capacity = 20 × 500 W = 10 kWp. DC/AC ratio = 10/4 ≈ 2.5. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
6. Peak excess = 12 − 6 = 6 kW. Mean excess ≈ 0.70 × 6 = 4.2 kW over 2 h, so curtailed energy ≈ 8.4 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.

## Essay prompts

1. Reconcile a generic month: given generation, import, and export registers, compute self-consumption, credits, and bill under two compensation fractions. Explain each discrepancy you would investigate.
2. What metering is required to price timing fairly, and who should pay for it? Discuss accuracy, interval length, privacy, and cost recovery.
