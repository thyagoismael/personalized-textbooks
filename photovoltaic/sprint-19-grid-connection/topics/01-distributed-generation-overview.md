# Topic 1 — Distributed Generation: Actors, Boundaries, and Scale

A rooftop photovoltaic system connected to the public network is distributed generation: a generator embedded in the distribution system, on the customer's side of the meter, sized in kilowatts rather than megawatts. That single sentence contains the whole sprint. The system is a generator, so the network operator cares about its behaviour; it is embedded, so it interacts with local voltage and protection; and it sits behind a meter, so energy accounting, not just physics, decides its value. In Brazil, as elsewhere, the detailed rules are set by regulation and by the local utility, and they change over time. This sprint therefore teaches the generic structure — compensation credits, utility approval, bidirectional metering, protection — and the arithmetic that survives rule changes. Any specific number, deadline, or eligibility condition must be checked against current regulation before it is relied on.

## Who the actors are

Four roles recur in every distributed-generation scheme. The owner-generator invests, consumes, and exports. The distribution utility owns the wires, transformer, and meter, and must keep voltage and protection within limits for everyone on the feeder, including neighbours who generate nothing. The regulator sets the compensation framework: what exported energy is worth, how credits may be used, and what technical requirements apply. The installer or designer is responsible for a system that matches its approved description. Confusing these roles causes most misunderstandings: the utility is not buying your energy as a merchant would, and the regulator's credit is an accounting rule, not a physical storage of your electrons.

## Scale: kilowatts against a feeder

A house exporting 5 kW is trivial against a national grid of tens of gigawatts and significant against a 75 kVA street transformer serving a few dozen homes. If twenty houses on that transformer each export 4 kW at noon while local load is 15 kW, net export through the transformer is about 65 kW — near its rating, in the reverse direction from its design assumption. Distributed generation is therefore a local phenomenon first. National energy balances barely notice one rooftop; the feeder, the transformer, and the protection scheme notice all of them together. Design and approval are correspondingly local: the same system can be unproblematic on a short, stiff feeder and unacceptable at the end of a long, weak one.

## Behind the meter

The meter is the legal and accounting boundary. Energy generated and consumed simultaneously on the premises never crosses it, is never billed, and earns no credit: it simply avoids an import. Only the surplus crosses the meter outward, and only deficits cross inward. This is why instantaneous matching matters as much as monthly totals. A system generating exactly as much in a month as the house consumes can still import every evening and export every noon, with the bill depending on how the compensation rule values that exchange. Monthly netting of totals, without the import/export split, hides the quantity the rule actually prices.

## Quantitative toolkit

- Self-consumed energy = generation − exported energy, instant by instant; monthly figures are sums of instants.
- Export current (single phase) I ≈ P/V; 5 kW at 220 V ≈ 23 A.
- Transformer loading: compare simultaneous export minus local load with transformer kVA rating.
- DC/AC ratio = array kWp ÷ inverter kW; values above 1 trade noon clipping for morning/evening energy.
- Always state whether a kilowatt figure is DC nameplate, AC rating, or an approved export limit — they are three different numbers.

## Judgement, limits, and trade-offs

The central tension is between private optimum and network capacity. The owner wants the largest system the roof and budget allow; the feeder has finite hosting capacity set by voltage rise, thermal ratings, and protection. Compensation rules mediate the tension economically — crediting export below the retail tariff, for example, rewards self-consumption and smaller, load-matched systems — while approval processes mediate it technically. Neither mediation is a conspiracy against solar; both are what happens when a network designed for one-way flow hosts many generators. A designer who understands both mediations sizes systems that are approved quickly and remain valuable when rules evolve, instead of optimising against one year's rule and being stranded by the next.

> **Misconception:** Exported energy is stored by the grid and returned later, like a battery. Physically, exported energy is consumed by nearby loads at that instant or flows upstream; nothing is stored for you. A compensation credit is an accounting entry created by regulation, with a value, conditions, and possibly an expiry that regulation sets. Treating the grid as a free, lossless, infinite battery leads to oversized systems and surprise when credit rules change.

## Checks before you trust a number

- Which figures are DC nameplate, AC rating, and approved export limit?
- What fraction of generation is self-consumed instantaneously, not just monthly?
- What is the local transformer rating and existing generation on the feeder?
- Which compensation assumptions are generic teaching values, and which have been checked against current regulation?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

## Worked examples

**Example 1.** A design uses 24 modules rated 525 Wp each and an inverter rated 4 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.

DC capacity = 24 × 525 W = 12.6 kWp. DC/AC ratio = 12.6/4 ≈ 3.15. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.

**Example 2.** In one month a system generates 460 kWh, of which 200 kWh is consumed on site at the moment of generation. The meter records 400 kWh imported, and 0 kWh of compensation credit is carried in. Assuming exported energy earns credit one-for-one in this teaching example, find exported energy, billed energy, and credit carried out.

Exported = 460 − 200 = 260 kWh. Credits available = 260 + 0 = 260 kWh against imports of 400 kWh. Billed energy = max(400 − 260, 0) = 140 kWh; credit carried out = 0 kWh. Fixed charges and any non-compensable tariff components are separate and are not removed by energy credits in this generic model.

**Example 3.** A balanced three-phase inverter exports 27 kW at line voltage 380 V and power factor 0.94. Find line current, apparent power, and reactive power magnitude.

S = P/pf = 27/0.94 ≈ 28.7 kVA. I = S/(√3 V_LL) = 28,723/(1.732 × 380) ≈ 43.6 A. Q = √(S² − P²) ≈ 9.8 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.

## Exercises

1. A single-phase system exports 4 kW at 220 V through a service loop whose effective resistance is 0.35 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.
2. At a connection point the voltage headroom before an assumed upper limit is 11 V, and each additional kW of export raises voltage by about 3 V/kW. Existing export is 4 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.
3. Single-phase exports on three phases are 8 kW, 7 kW, and 4 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.
4. A system generates 550 kWh in a month. A fraction 70% is self-consumed, avoiding a generic tariff of R$ 0.8/kWh. Exported energy earns credit worth a fraction 65% of that tariff in this teaching example. Find the monthly value and compare with the value if all energy were self-consumed.
5. A bidirectional meter records 525 kWh imported and 150 kWh exported in a month. In this generic teaching tariff, each exported kWh offsets 0.7 kWh of imports, energy costs R$ 0.8/kWh, and fixed/non-compensable charges are R$ 45. Find billed energy and the bill. (Rules change; this is not a statement of current regulation.)
6. An export limit of 8 kW applies. On a clear day unconstrained export would peak at 10 kW and exceed the limit for about 3 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.

## Solutions

1. I ≈ P/V = 4,000/220 ≈ 18.2 A. ΔV ≈ IR = 18.2 × 0.35 ≈ 6.4 V, which is 2.9% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.
2. Total capacity ≈ headroom/sensitivity = 11/3 ≈ 3.7 kW. Remaining ≈ 3.7 − 4 = 0 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.
3. Mean = (8 + 7 + 4)/3 = 6.3 kW. Largest deviation = 2.3 kW, i.e. 37% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.
4. Self-consumed = 550 × 0.7 = 385 kWh; exported = 165 kWh. Value = 385 × 0.8 + 165 × 0.8 × 0.65 = R$ 393.8. All self-consumed it would be 550 × 0.8 = R$ 440. The gap, R$ 46.2, is the cost of exporting rather than using energy on site under these assumed rules; the assumed credit fraction is the sensitivity to state.
5. Offset = min(525, 150 × 0.7) = 105 kWh. Billed energy = 525 − 105 = 420 kWh. Bill = 420 × 0.8 + 45 ≈ R$ 381. Note the two registers are not simply subtracted unless the compensation fraction is exactly one and fixed charges are ignored.
6. Peak excess = 10 − 8 = 2 kW. Mean excess ≈ 0.70 × 2 = 1.4 kW over 3 h, so curtailed energy ≈ 4.2 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.

## Essay prompts

1. Explain, with numbers, why distributed generation is a local network phenomenon even though its national energy contribution is the sum of many small systems. Use a transformer and feeder example.
2. Distinguish the physical flow of exported energy from the accounting of compensation credits. What design errors follow from confusing them?
