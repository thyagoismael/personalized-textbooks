# Topic 7 — Voltage Rise, Export Limits, and Hosting Capacity

Exporting power raises local voltage. On a strong feeder the rise is negligible; at the end of a long, thin feeder with several generators, it becomes the binding constraint on how much generation can connect — the feeder's hosting capacity. This topic quantifies voltage rise, export limits, and the design responses: smaller systems, phase selection, reactive power, volt-watt curtailment, storage, and load matching. It is the technical counterpart of the compensation arithmetic: credits decide what export is worth, hosting capacity decides how much export is possible.

## The physics of voltage rise

Model the connection as a voltage source (the transformer) behind an impedance. Load current flowing outward drops voltage along the feeder; export current flowing inward raises it. For a resistive loop, ΔV ≈ I·R; with reactance and reactive power, ΔV ≈ (R·P + X·Q)/V in the usual approximation. Numbers discipline intuition: 5 kW at 220 V is about 23 A; through a 0.5 Ω loop that is an 11 V rise, 5% of nominal, before neighbours contribute. Feeders were designed so voltage at the far end stays within limits under load; generation reverses the gradient, and the far end — where voltage was lowest under load — becomes highest under export. Hosting capacity is reached when noon voltage, starting from an already-high light-load grid voltage, hits the upper limit.

## Hosting capacity and screens

Utilities estimate hosting capacity with screens and studies: transformer rating relative to connected generation, feeder impedance, existing penetration, phase balance. A screen that passes a system quickly is deliberately conservative; failing a screen means study, not necessarily refusal. Hosting capacity is also shared and dynamic: the first systems connect freely, later ones face limits, and load growth or network reinforcement can restore capacity. This first-come dynamic is a policy problem as much as an engineering one, addressed variously by export limits, flexible connections, and planned reinforcement. For the designer, the practical moves are to ask about local constraints early, consider phase allocation for single-phase systems, and treat an export limit as a design parameter rather than a rejection.

## Living with an export limit

An export limit caps power crossing the meter, enforced by inverter settings or a certified limiting device measuring at the connection point. Behind the limit, generation above load plus limit is curtailed unless storage or flexible load absorbs it. Curtailment energy is concentrated in sunny midday hours, so its annual fraction is usually far smaller than the peak clipping suggests: limiting export to half of peak may lose only a few percent of annual energy, especially with daytime load. Compute it from a generation profile, not from peak ratios. Design responses in order of cost: shift loads into the constrained hours, orient part of the array away from noon, add storage sized to the curtailed energy, and only then accept curtailment as the price of connection.

## Quantitative toolkit

- Voltage rise ΔV ≈ I·R (resistive) or (R·P + X·Q)/V; sign reverses between import and export.
- Hosting capacity (voltage) ≈ voltage headroom ÷ sensitivity (V per kW).
- Curtailment energy = integral of max(generation − load − limit, 0) over time; peaks mislead, integrals decide.
- Reactive absorption (Q negative in export convention) can offset rise where X is significant, at current-capacity cost.
- Phase choice matters: export on the least-loaded phase raises that phase least relative to neighbours.

## Judgement, limits, and trade-offs

Hosting capacity can be expanded by reinforcing the network, by smarter inverters (volt-var, volt-watt), by storage and flexible load, or by accepting curtailment — each with a different payer. Reinforcement socialises cost across all customers; curtailment privatises it to the generator; smart-inverter functions cost little but require standards and settings governance. The efficient frontier is usually a mixture: modest export limits and volt-watt functions unlock far more capacity than their small energy cost suggests. Designers should present owners the curtailment arithmetic honestly: a limited connection now often beats an unlimited connection after years of waiting for reinforcement.

> **Misconception:** If the transformer rating exceeds total connected generation, voltage cannot be a problem. Thermal rating and voltage rise are separate constraints; a long feeder can hit voltage limits at a fraction of transformer capacity. Conversely, a short stiff feeder may host generation well beyond naive screens. Impedance and position decide, not rating alone.

## Checks before you trust a number

- What is the estimated voltage sensitivity at this connection point, in V/kW?
- What is light-load grid voltage before export adds its rise?
- If an export limit applies, what annual energy is curtailed, integrated over a profile?
- Which phase is least loaded, for a single-phase connection?

Work through these checks in order and write down the answer to each, with units. A calculation whose inputs cannot be traced to a measurement, a datasheet, a bill, or an explicitly stated assumption is not yet engineering; it is arithmetic in search of premises. Where a check cannot be answered, the honest output is a range or a sensitivity, not a single confident figure. This discipline matters more than any individual formula in this topic, because formulas are easy to copy and premises are where real designs succeed or fail.

Uncertainty deserves explicit handling in this topic. Separate inputs into measured, datasheet, assumed, and regulatory categories, because each fails differently: measurements drift, datasheets describe reference conditions, assumptions embed judgement, and regulatory parameters change by decision rather than physics. A result dominated by a regulatory parameter needs a robustness check; a result dominated by a measurement needs instrument scrutiny; a result dominated by an assumption needs the assumption defended or replaced. Lumping all uncertainty into one percentage conceals which defence is required.

## Worked examples

**Example 1.** A single-phase system exports 3 kW at 220 V through a service loop whose effective resistance is 0.3 Ω. Estimate export current, voltage rise at the connection point, and the rise as a percentage of 220 V, neglecting reactance and power-factor effects.

I ≈ P/V = 3,000/220 ≈ 13.6 A. ΔV ≈ IR = 13.6 × 0.3 ≈ 4.1 V, which is 1.9% of 220 V. Export raises local voltage because current flows from the premises toward the transformer, reversing the usual voltage drop. Reactance, reactive power, and neighbouring generators change the exact value, so this is a screening estimate, not a connection study.

**Example 2.** At a connection point the voltage headroom before an assumed upper limit is 12 V, and each additional kW of export raises voltage by about 1.2 V/kW. Existing export is 3 kW. Estimate total hosting capacity on voltage grounds alone and the remaining capacity.

Total capacity ≈ headroom/sensitivity = 12/1.2 ≈ 10 kW. Remaining ≈ 10 − 3 = 7 kW. Thermal limits, protection, phase imbalance, and transformer capacity can bind earlier; voltage headroom is only one constraint, and sensitivity itself depends on feeder impedance and where along the feeder the system connects.

**Example 3.** An export limit of 7 kW applies. On a clear day unconstrained export would peak at 9 kW and exceed the limit for about 3 h, with mean excess about 70% of the peak excess. Estimate curtailed energy that day.

Peak excess = 9 − 7 = 2 kW. Mean excess ≈ 0.70 × 2 = 1.4 kW over 3 h, so curtailed energy ≈ 4.2 kWh. Shifting loads into those hours or charging storage recovers part of it; simply enlarging the array does not, because the limit binds exactly when output is highest.

## Exercises

1. An inverter with apparent-power rating equal to its output at power factor 0.94 while delivering 8 kW is asked to also provide reactive support. Find its apparent and reactive power now, and the real power available if power factor is set to 0.95 at the same apparent-power limit.
2. Single-phase exports on three phases are 4 kW, 7 kW, and 5 kW at one instant. Find mean phase export, the largest deviation from the mean, and that deviation as a percentage of the mean.
3. A balanced three-phase inverter exports 6 kW at line voltage 380 V and power factor 0.98. Find line current, apparent power, and reactive power magnitude.
4. A design uses 14 modules rated 600 Wp each and an inverter rated 7 kW AC. Find DC nameplate capacity and the DC/AC ratio. State one benefit and one cost of a ratio above one.
5. An inverter exporting 7 kW ceases energising 1.5 s after a grid disturbance in a teaching scenario. How much energy is delivered in that interval, and how many cycles of a 60 Hz grid does the interval contain?
6. A system generates 550 kWh in a month. A fraction 65% is self-consumed, avoiding a generic tariff of R$ 1/kWh. Exported energy earns credit worth a fraction 80% of that tariff in this teaching example. Find the monthly value and compare with the value if all energy were self-consumed.

## Solutions

1. S = 8/0.94 ≈ 8.51 kVA; Q = √(S² − P²) ≈ 2.9 kvar. At pf 0.95 and the same S, P = 0.95 × 8.51 ≈ 8.09 kW. Reactive support is not free: it consumes current capacity, so providing it at full sun can require curtailing real power unless the inverter is oversized.
2. Mean = (4 + 7 + 5)/3 = 5.3 kW. Largest deviation = 1.7 kW, i.e. 31% of the mean. Imbalance drives neutral current and unequal phase voltages even when total power is modest, which is why utilities care about which phase a single-phase system connects to, not only its total kilowatts.
3. S = P/pf = 6/0.98 ≈ 6.1 kVA. I = S/(√3 V_LL) = 6,122/(1.732 × 380) ≈ 9.3 A. Q = √(S² − P²) ≈ 1.2 kvar. The sign of Q depends on whether the inverter absorbs or injects reactive power; the magnitude is what heats conductors and uses inverter capacity.
4. DC capacity = 14 × 600 W = 8.4 kWp. DC/AC ratio = 8.4/7 ≈ 1.2. Benefit: more energy in mornings, evenings, and cloudy periods for a given inverter and connection capacity. Cost: clipping near solar noon on clear days, when available DC power exceeds what the inverter can convert, plus higher module and mounting cost per AC kilowatt.
5. E = Pt = 7 kW × 1.5 s = 10 kJ = 0.0029 kWh. Cycles = 60 × 1.5 = 90. The energy is tiny; the point of fast, reliable disconnection is safety and equipment protection during abnormal grid conditions, not energy accounting. Actual required times are set by current standards and utility rules, which must be checked, not assumed from this example.
6. Self-consumed = 550 × 0.65 = 357.5 kWh; exported = 192.5 kWh. Value = 357.5 × 1 + 192.5 × 1 × 0.8 = R$ 511.5. All self-consumed it would be 550 × 1 = R$ 550. The gap, R$ 38.5, is the cost of exporting rather than using energy on site under these assumed rules; the assumed credit fraction is the sensitivity to state.

## Essay prompts

1. Derive voltage rise for export through a resistive-reactive feeder and show how reactive power absorption can offset it. When is that worthwhile?
2. A feeder reaches hosting capacity. Compare reinforcement, export limits with curtailment, storage, and volt-watt control in cost, energy lost, and who pays.
