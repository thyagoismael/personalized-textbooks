# Topic 3 — Self-Consumption, Load Matching, and the Value of Timing

Two systems with identical annual generation can differ in value by a third, purely through timing. Energy consumed at the instant of generation avoids the full tariff; exported energy earns the compensation value; energy imported in the evening costs the full tariff again. Self-consumption — the fraction of generation used on site instantaneously — is therefore a design variable, influenced by array orientation, system size relative to daytime load, load scheduling, and storage. This topic quantifies timing so that design choices can be compared in money, not slogans.

## The arithmetic of timing

Let generation be G, self-consumption fraction s, tariff t, and credit fraction f. Value per period is G·t·[s + (1−s)f]. With t = R$ 0.90/kWh and f = 0.6, raising s from 0.4 to 0.7 raises value per generated kWh from R$ 0.684 to R$ 0.792, a 16% gain with no additional panels. Conversely, enlarging a system beyond daytime load mostly adds exported energy at value f·t, so marginal panels earn less than average panels — the economic signature of oversizing. Every design lever in this topic is a way of buying s: shifting loads into solar hours (free), splitting array orientation east–west to flatten the curve (small yield cost), or adding storage (capital cost, round-trip losses). Compare them in reais per additional self-consumed kilowatt-hour.

## Load profiles and coincidence

Self-consumption is determined by the overlap of two curves: generation, a bell peaking near noon, and load, which for a house absent during the day may dip exactly then. A house consuming 600 kWh/month with a 150 W daytime base load self-consumes little of a 5 kWp system's noon peak of 4 kW; most is exported. The same house with a home office, daytime water heating on a timer, and a pool pump scheduled at noon may self-consume most of it. Monthly consumption totals cannot distinguish these houses; interval data can. Where interval metering is unavailable, estimate daytime load honestly from appliance schedules, and treat the resulting s as uncertain — then sensitise the economics to it, because s is usually the least-known input.

## Orientation and size as timing tools

An equator-facing array maximises annual yield per panel but concentrates it at noon. Splitting capacity between morning- and afternoon-facing orientations reduces total yield by a few percent while broadening the curve, often raising self-consumed energy and value despite lower generation. Similarly, a smaller system matched to daytime load can have higher value per real invested than a larger one, even though the larger produces more energy. The correct objective is not maximum kilowatt-hours but maximum value net of cost, under the compensation parameters assumed — with robustness to those parameters changing. Generation is an intermediate quantity; value is the product.

## Quantitative toolkit

- Value = G · t · [s + (1−s) f]; marginal exported kWh earns f·t, marginal self-consumed kWh earns t.
- Raising s by Δs gains G·t·(1−f)·Δs per period.
- Daytime base load caps instantaneous self-consumption: export ≈ generation − load whenever generation exceeds load.
- East–west split: a few percent yield loss can buy a materially higher s.
- Storage value per cycle ≈ energy shifted × t × (1 − f) minus round-trip losses and degradation.

## Judgement, limits, and trade-offs

Maximising self-consumption can become its own fallacy. Running loads wastefully at noon to avoid export destroys value; storage bought to raise s may cost more per shifted kilowatt-hour than the tariff gap it captures; orientation compromises sacrifice yield that would have earned credit. The optimum is where the marginal cost of raising s equals the marginal gain G·t·(1−f) per unit s — and that optimum moves with f. If compensation is generous, timing hardly matters and yield maximisation wins; if compensation is poor, timing dominates. State f, compute both, and choose the design that degrades gracefully across the plausible range.

> **Misconception:** A bigger system is always better because panels are cheap. Beyond daytime load, marginal generation earns only the credit value, may strand expiring credits, and may hit export or approval limits. Cheap panels attached to a mismatched load profile produce cheap exported energy of low value; the system optimum is set by load and compensation, not panel price alone.

## Checks before you trust a number

- What is the estimated daytime load profile, and how was it obtained?
- What self-consumption fraction is assumed, with what uncertainty?
- What does the marginal panel earn, as distinct from the average panel?
- Which load shifts are free, and have they been taken before buying hardware?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Consider how self-consumption, load matching, and the value of timing interacts with the rest of the system rather than in isolation. A change here propagates: into sizing, into economics, into maintenance burden, and into the approval or safety case. Tracing one change through those four destinations, with numbers at each step, is the difference between topic knowledge and design competence. Where the propagation cannot be quantified with available data, name the missing measurement and estimate its value: what decision would it change, and what is that decision worth? That estimate tells you whether to measure, assume conservatively, or proceed.

## Worked examples

**Example 1.** A system generates 750 kWh in a month. A fraction 65% is self-consumed, avoiding a generic tariff of R$ 1.05/kWh. Exported energy earns credit worth a fraction 75% of that tariff in this teaching example. Find the monthly value and compare with the value if all energy were self-consumed.

Self-consumed = 750 × 0.65 = 487.5 kWh; exported = 262.5 kWh. Value = 487.5 × 1.05 + 262.5 × 1.05 × 0.75 = R$ 718.6. All self-consumed it would be 750 × 1.05 = R$ 787.5. The gap, R$ 68.91, is the cost of exporting rather than using energy on site under these assumed rules; the assumed credit fraction is the sensitivity to state.

**Example 2.** In one month a system generates 740 kWh, of which 220 kWh is consumed on site at the moment of generation. The meter records 280 kWh imported, and 20 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.

Exported = 740 − 220 = 520 kWh. Credits available = 520 + 20 = 540 kWh against imports of 280 kWh. Billed energy = max(280 − 540, 0) = 0 kWh; credit carried out = 260 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.

**Example 3.** An export limit of 8 kW applies. On a clear day unconstrained export would peak at 11 kW and exceed the limit for about 2 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.

Peak excess = 11 − 8 = 3 kW. Mean excess ≈ 0.70 × 3 = 2.1 kW over 2 h, so curtailed energy ≈ 4.2 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.

## Exercises

1. A bidirectional meter records 375 kWh imported and 150 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.65 kWh of imports, energy costs R$ 0.8/kWh, and fixed/non-compensable charges are R$ 35. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)
2. A system exports a net surplus of 325 kWh per month after offsetting imports (generation 600 kWh, offset use 275 kWh). If credits in a hypothetical scheme expired after 9 months and nothing changed, how large would the stranded credit balance become, and what design lesson follows?
3. A design uses 12 modules rated 500 Wp each and an inverter rated 9 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
4. A single-phase system exports 6 kW at 220 V through a service loop whose effective resistance is 0.35 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.
5. At a connection point the voltage headroom before an assumed upper limit is 6 V, and each additional kW of export raises voltage by about 2 V/kW. Existing export is 3 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
6. A balanced three-phase inverter exports 6 kW at line voltage 380 V and power factor 0.98. Find line current, apparent power, and reactive power magnitude.

## Solutions

1. Offset = min(375, 150 × 0.65) = 98 kWh. Billed energy = 375 − 98 = 277.5 kWh. Bill = 277.5 × 0.8 + 35 ≈ R$ 257. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.
2. Surplus accumulates at 325 kWh/month; over 9 months that is 2,925 kWh of credit at risk of expiry. Lesson: oversizing beyond what consumption (present and credibly future) can absorb converts capital into expiring paper. Actual validity periods are regulatory details that change; check current regulation before sizing on credit banking.
3. DC capacity = 12 × 500 W = 6 kWp. DC/AC ratio = 6/9 ≈ 0.67. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
4. I ≈ P/V = 6,000/220 ≈ 27.3 A. ΔV ≈ IR = 27.3 × 0.35 ≈ 9.5 V, which is 4.3% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.
5. Total capacity ≈ headroom/sensitivity = 6/2 ≈ 3 kW. Remaining ≈ 3 − 3 = 0 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
6. S = P/pf = 6/0.98 ≈ 6.1 kVA. I = S/(√3 V_LL) = 6,122/(1.732 × 380) ≈ 9.3 A. Q = √(S² − P²) ≈ 1.2 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.

## Essay prompts

1. Compare three ways to raise self-consumption — load shifting, east–west orientation, storage — in cost per additional self-consumed kilowatt-hour for a stated house and compensation fraction.
2. Show how the optimal system size for a given house changes as the compensation fraction f varies from 1.0 to 0.3. What design is robust across that range?
