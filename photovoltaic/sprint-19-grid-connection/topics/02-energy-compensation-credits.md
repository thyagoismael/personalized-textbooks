# Topic 2 — Energy Compensation: How Credits Are Earned and Spent

Energy compensation — commonly called net metering in generic terms — is the accounting system by which exported kilowatt-hours offset imported kilowatt-hours on a bill. The details vary by jurisdiction and change over time: the offset may be one-for-one or fractional, credits may expire, fixed charges and some tariff components may be non-compensable, and credits may or may not be transferable between accounts or premises. This topic teaches the generic arithmetic with explicit parameters, so that any specific scheme can be evaluated by inserting its current parameters. Rules change; check current regulation before relying on any parameter value used here.

## The credit ledger

Model compensation as a ledger with three flows: imports I, exports E, and a credit balance B carried between months. In a generic scheme, exported energy earns credit at rate f (kWh of offset per kWh exported, possibly f = 1, possibly less, possibly varying with tariff components). Credits offset imports up to the import total; any remainder carries forward, subject to expiry. Billed energy is max(I − fE − B_in, 0) in the simplest model, and the bill adds fixed and non-compensable charges that credits cannot remove. Writing the ledger explicitly, month by month, exposes what slogans hide: a system can generate more than it consumes annually and still receive bills every month, because fixed charges remain and because credits earned in sunny months may expire before winter imports can absorb them.

## What a credit is worth

A self-consumed kilowatt-hour avoids the full retail tariff, including energy, network, and tax components bundled into it. An exported kilowatt-hour earns only what the compensation rule grants, which may exclude some components. The ratio between credit value and tariff is therefore the single most important economic parameter of a grid-connected system after yield itself. If credits are worth 60% of tariff, shifting a load from evening to noon — running the washing machine when the sun shines — gains 40% of tariff per kilowatt-hour shifted, for free. Load shifting, orientation choices that flatten the generation curve, and storage all derive their value from this gap. When the gap is zero (perfect one-for-one compensation with no expiry), timing stops mattering; as the gap widens, timing dominates design.

## Expiry, transfer, and stranded credits

Credits are a wasting asset if they expire. A system oversized relative to consumption accumulates credits that may never be spent, converting capital into expiring paper. Transfer rules — whether credits can offset another meter or premises under the same ownership — change the effective consumption available to absorb generation, and therefore the sensible system size. Both parameters are regulatory, both change, and both must be verified for any real design. The robust design principle survives all parameter values: size primarily against consumption you can demonstrate, treat credit banking as a buffer for seasonal mismatch, and require a specific, credible future load before sizing for export.

## Quantitative toolkit

- Billed energy ≈ max(imports − f × exports − credits in, 0), with f the generic compensation fraction.
- Credit value ratio = value of exported kWh ÷ retail tariff; the gap prices load shifting and storage.
- Self-consumption fraction = self-consumed ÷ generated; value per generated kWh = tariff × [s + (1−s)f].
- Stranded-credit risk grows when monthly surplus × months exceeds consumption available before expiry.
- Fixed and non-compensable charges set a floor under the bill that no amount of generation removes.

## Judgement, limits, and trade-offs

Compensation design balances three goals that pull against each other: rewarding investment in generation, recovering network costs that do not disappear when a customer self-generates, and fairness to customers without systems who still pay for the shared network. One-for-one compensation at full retail tariff maximises the first and strains the other two, because the retail tariff bundles network costs that exported energy does not avoid. Fractional compensation or non-compensable components shift the balance. The engineer does not set this policy, but must design systems whose economics are robust across plausible policy movement: high self-consumption, modest oversizing, and payback that does not depend on the most generous parameter values.

> **Misconception:** If annual generation equals annual consumption, the electricity bill becomes zero. Fixed charges, non-compensable components, fractional credit value, and credit expiry each independently prevent that. A zero energy balance is not a zero bill, and marketing that implies otherwise is using the monthly-total fallacy from Topic 1.

## Checks before you trust a number

- What compensation fraction f is assumed, and is it a teaching value or checked current regulation?
- Which bill components are non-compensable in the assumed scheme?
- When do credits expire, and can they transfer between meters?
- Does the design still make sense if f falls by a third?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

A useful exercise before the worked examples is to predict each answer's order of magnitude before computing it. Estimation first converts arithmetic into a check on itself: if the computed result differs from the estimate by a factor of ten, one of them contains a unit or premise error, and finding it now is the cheapest debugging available. Engineers who estimate first rarely ship factor-of-ten mistakes; engineers who compute first often rationalise them. Form the habit here, where the numbers are friendly, and it will hold where they are not.

## Worked examples

**Example 1.** In one month a system generates 360 kWh, of which 240 kWh is consumed on site at the moment of generation. The meter records 320 kWh imported, and 160 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.

Exported = 360 − 240 = 120 kWh. Credits available = 120 + 160 = 280 kWh against imports of 320 kWh. Billed energy = max(320 − 280, 0) = 40 kWh; credit carried out = 0 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.

**Example 2.** A bidirectional meter records 350 kWh imported and 350 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.55 kWh of imports, energy costs R$ 1.05/kWh, and fixed/non-compensable charges are R$ 35. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)

Offset = min(350, 350 × 0.55) = 192.5 kWh. Billed energy = 350 − 192.5 = 157.5 kWh. Bill = 157.5 × 1.05 + 35 ≈ R$ 200.4. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.

**Example 3.** A system generates 550 kWh in a month. A fraction 45% is self-consumed, avoiding a generic tariff of R$ 1.1/kWh. Exported energy earns credit worth a fraction 55% of that tariff in this teaching example. Find the monthly value and compare with the value if all energy were self-consumed.

Self-consumed = 550 × 0.45 = 247.5 kWh; exported = 302.5 kWh. Value = 247.5 × 1.1 + 302.5 × 1.1 × 0.55 = R$ 455.3. All self-consumed it would be 550 × 1.1 = R$ 605. The gap, R$ 149.7, is the cost of exporting rather than using energy on site under these assumed rules; the assumed credit fraction is the sensitivity to state.

## Exercises

1. A system exports a net surplus of 500 kWh per month after offsetting imports (generation 800 kWh, offset use 300 kWh). If credits in a hypothetical scheme expired after 9 months and nothing changed, how large would the stranded credit balance become, and what design lesson follows?
2. A single-phase system exports 3 kW at 220 V through a service loop whose effective resistance is 0.45 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.
3. A design uses 10 modules rated 475 Wp each and an inverter rated 9 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
4. An export limit of 8 kW applies. On a clear day unconstrained export would peak at 11 kW and exceed the limit for about 5 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.
5. At a connection point the voltage headroom before an assumed upper limit is 6 V, and each additional kW of export raises voltage by about 1 V/kW. Existing export is 0 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
6. Single-phase exports on three phases are 5 kW, 6 kW, and 7 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.

## Solutions

1. Surplus accumulates at 500 kWh/month; over 9 months that is 4,500 kWh of credit at risk of expiry. Lesson: oversizing beyond what consumption (present and credibly future) can absorb converts capital into expiring paper. Actual validity periods are regulatory details that change; check current regulation before sizing on credit banking.
2. I ≈ P/V = 3,000/220 ≈ 13.6 A. ΔV ≈ IR = 13.6 × 0.45 ≈ 6.1 V, which is 2.8% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.
3. DC capacity = 10 × 475 W = 4.75 kWp. DC/AC ratio = 4.75/9 ≈ 0.53. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
4. Peak excess = 11 − 8 = 3 kW. Mean excess ≈ 0.70 × 3 = 2.1 kW over 5 h, so curtailed energy ≈ 10.5 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.
5. Total capacity ≈ headroom/sensitivity = 6/1 ≈ 6 kW. Remaining ≈ 6 − 0 = 6 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
6. Mean = (5 + 6 + 7)/3 = 6 kW. Largest deviation = 1 kW, i.e. 17% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.

## Essay prompts

1. Model a household's credit ledger over twelve months with seasonal generation and consumption. Show how expiry and fractional compensation change the bill, and state every assumption.
2. Who pays for the distribution network when many customers self-generate under one-for-one compensation? Develop the fairness and cost-recovery arguments quantitatively.
