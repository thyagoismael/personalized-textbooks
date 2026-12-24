# Topic 5 — Voltage Rise from Photovoltaic Export

When a photovoltaic system exports more than the building consumes, current flows backward through service cable, low-voltage feeder, and distribution transformer. Every ohm in that path raises the inverter's terminal voltage above the upstream voltage. If the rise pushes voltage beyond the permitted band, inverters must reduce output or disconnect, wasting energy and, in the worst case, tripping many systems at once on a sunny midday. Voltage rise, not panel area, is frequently the binding constraint on rooftop photovoltaic capacity in residential streets.

## The rise equation and its terms

For single-phase export P at unity power factor through resistance R, voltage rise is approximately ΔV = (P/V)·R, or in percentage ΔV/V ≈ P·R/V². Three levers follow: reduce exported power (self-consumption, storage, curtailment), reduce resistance (larger conductors, shorter runs, connection nearer the transformer), or raise the voltage level of connection (three-phase instead of single-phase spreads power across phases). Reactive power adds a term through X: absorbing reactive power (inverter operating at lagging power factor as seen by the grid, drawing vars) can offset part of the rise where X is significant, at the cost of higher current and losses. In resistive low-voltage networks X is small, so volt-var control has limited authority and volt-watt curtailment is the stronger tool.

## Where the rise accumulates

Rise is cumulative along the path. The customer's own cable from inverter to meter contributes; the service cable contributes; the shared feeder contributes in proportion to the aggregate export of all systems beyond each point; the transformer contributes through its impedance. A system at the far end of a feeder therefore experiences its own rise plus the rise caused by neighbours between it and the transformer. This sharing explains a fairness problem: early adopters export freely, later adopters face the voltage headroom already consumed. It also explains why midday is critical — solar output peaks while residential load is often low — and why a street with high photovoltaic penetration can hit voltage limits at total export well below transformer thermal rating. Thermal capacity and voltage capacity are different limits; either can bind first.

## Voltage bands and inverter response

Supply voltage must remain within a regulated band around nominal; equipment is designed for that band, and sustained overvoltage stresses insulation, lamps, and electronics. Grid codes therefore require inverters to respond to rising voltage: typically absorbing reactive power first (volt-var), then reducing real power (volt-watt), then disconnecting above a threshold, with exact settings set by the applicable Brazilian standards and utility requirements. These functions protect the network but convert a network constraint into lost generation for the owner. Estimating rise before installation — from feeder data where available, or from measured impedance and expected export — is part of competent design. A system sized to the roof without a voltage-rise estimate is sized to the wrong constraint.

## Mitigations compared

Mitigations act on different terms. Self-consumption and battery charging reduce net export at midday without reducing generation. Export limiting caps injection at a set value, sacrificing peak energy but preserving most annual yield, since peaks are brief. Larger service conductors cut the customer's own share of resistance. Three-phase connection divides current among phases and reduces neutral effects. Transformer tap adjustment lowers the whole feeder voltage profile, creating headroom at midday but risking undervoltage at evening peak load — a direct conflict that on-load tap changers and, increasingly, smart inverter coordination address. Curtailment by volt-watt is the last resort: effective, automatic, and wasteful. Choosing among these is an economic comparison of lost kilowatt-hours against hardware cost, made with the rise equation, not by rule of thumb.

The working relations are:

$$ ΔV ≈ (P R + Q X)/V,     ΔV/V ≈ (P R + Q X)/V^2 \ (single-phase, sign by direction) $$

with Q positive for reactive power injected. Absorbing vars (negative Q) reduces rise where X is appreciable. For balanced three-phase export, use per-phase quantities: P/3 per phase at phase voltage, with per-phase resistance. A numerical feel: 5 kW single-phase at 220 V through total R = 0.4 Ω gives ΔV ≈ (5000/220) × 0.4 ≈ 9.1 V, about 4.1 percent — already a large share of a typical voltage band, before neighbours' export is added. The same 5 kW three-phase at 380 V, per-phase current about 7.6 A through 0.4 Ω per phase, rises only about 3.0 V per phase (1.4 percent of 220 V phase voltage).

## Quantitative checks and limits

A useful habit with voltage rise caused by exported power is to test the limiting cases before trusting a detailed model. When voltage rise caused by exported power tends toward zero, the result should approach no export and no rise; when it becomes large, inverter curtailment or disconnection should intervene. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: a few volts of rise on a 220 V service. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** Voltage rise is caused by the inverter 'pushing too hard' and can be fixed by a better inverter alone. Rise is Ohm's law applied to shared network resistance; the inverter merely reveals it. Controls can mitigate by absorbing vars or curtailing watts, but the underlying constraint is conductor and transformer impedance relative to exported power.

## Worked examples

**Example 1 — Single-phase rise.** A system exports 4.0 kW net at 220 V through total loop resistance 0.35 Ω. Current is 4000/220 ≈ 18.2 A; rise ≈ 6.4 V, about 2.9 percent. If self-consumption rises by 1.5 kW at midday, net export falls to 2.5 kW and rise falls proportionally to about 4.0 V. Load timing is a voltage-control measure.

**Example 2 — Three-phase comparison.** The same 4.0 kW exported balanced three-phase at 380 V line-to-line: line current = 4000/(√3 × 380) ≈ 6.1 A. With 0.35 Ω per phase, phase voltage rise ≈ 2.1 V on 220 V phase voltage, about 1.0 percent — roughly a third of the single-phase rise. Phase spreading is powerful because both current per conductor and the relevant voltage change.

**Example 3 — Volt-var authority.** Suppose R = 0.35 Ω, X = 0.15 Ω, export 5 kW at 220 V. Resistive rise term: P·R/V = 5000 × 0.35/220 ≈ 8.0 V. Absorbing Q = 2 kvar gives Q·X/V = −2000 × 0.15/220 ≈ -1.4 V, cancelling only about 17 percent of the rise while increasing current magnitude from 22.7 A to 24.5 A. In resistive networks, vars are a weak lever.

## Exercises

1. Net export 6 kW at 220 V through R = 0.25 Ω. Find voltage rise in volts and percent.
2. How much must net export fall, from 6 kW, to keep rise at or below 5 V through R = 0.25 Ω at 220 V?
3. Balanced three-phase export 9 kW at 380 V, per-phase R = 0.30 Ω. Find per-phase rise and percent of 220 V.
4. With R = 0.30 Ω, X = 0.30 Ω, P = 4 kW, find Q absorption needed to cancel voltage rise fully at 220 V. Comment on current increase.
5. A feeder section carries aggregate export from 10 houses each net-exporting 3 kW single-phase on the same phase at 220 V through shared R = 0.10 Ω. Estimate shared rise component.
6. Annual yield is 7,500 kWh; volt-watt curtailment removes 4 percent. Find lost energy and, at a generic value of R$0.80/kWh, lost value per year.

## Solutions

1. Current = 6000/220 ≈ 27.3 A. Rise = 6.8 V, about 3.1 percent.
2. Maximum current = 5/0.25 = 20 A, so P_max = 220 × 20 = 4400 W. Export must fall by 1600 W, to 4.4 kW.
3. Line current = 9000/(√3 × 380) ≈ 13.7 A. Rise per phase ≈ 4.1 V, about 1.9 percent.
4. Cancel P·R with Q·X: Q = −P·R/X = −4000 × 0.30/0.30 = −4000 var (absorb 4 kvar). Apparent power becomes √(4² + 4²) ≈ 5.66 kVA, current rises by factor √2 ≈ 1.41, losses double. Usually impractical; curtailment or conductor upgrade is preferable.
5. Aggregate current = 30,000/220 ≈ 136 A (same phase, worst case). Shared rise ≈ 13.6 V. Phase balancing across houses would cut this roughly threefold per phase.
6. Lost energy = 0.04 × 7500 = 300 kWh/year. Value = 300 × 0.80 = R$240 per year.

## Essay prompts

1. Derive the voltage-rise relation and compare mitigations — self-consumption, storage, export limiting, three-phase connection, conductor upgrade, tap change, volt-var, volt-watt — in terms of which term each acts on and what it costs.
2. Voltage rise is a shared-resource problem on a feeder. Explain the accumulation along the feeder, the early/late adopter asymmetry, and how connection policy might allocate hosting capacity fairly.
