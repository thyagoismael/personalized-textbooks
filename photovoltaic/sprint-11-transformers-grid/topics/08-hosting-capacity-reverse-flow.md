# Topic 8 — Hosting Capacity, Reverse Flow and Tap Changers

Hosting capacity is the amount of distributed generation a network can accept without violating voltage, thermal, protection, or power-quality limits. It is a property of a feeder and its operating conditions, not of a single roof. As photovoltaic penetration grows, power flow through distribution transformers reverses at midday, voltage profiles invert, and equipment designed for one-way flow — tap changers, regulators, protection — must be reconsidered. This topic assembles the sprint: impedance, rise, losses, fault level, and connections into a feeder-level view.

## Reverse power flow through the transformer

A transformer does not care which way power flows; losses and heating depend on current magnitude. Reverse flow becomes an issue through its effects: voltage rises toward the feeder end instead of falling, tap-changer controls that assume load current direction may act wrongly, and protection grading based on source location weakens. Quantitatively, reverse flow begins when aggregate generation exceeds aggregate load plus losses on that transformer. A 75 kVA unit serving houses with 20 kW midday load and 50 kW of photovoltaic generation exports about 30 kW upstream. Thermal rating is not exceeded, yet voltage at feeder ends may already be at the band edge. Monitoring that only watches transformer loading misses the binding constraint.

## Voltage profile along a feeder

Without generation, voltage falls monotonically from transformer to feeder end under load; utilities set transformer taps so the far end stays in band at peak load, which means near-end customers see higher voltage. With midday generation, the profile rises toward the end, and the far end can exceed the band while the transformer terminals remain normal. The conflict is structural: one tap setting must serve evening peak load (needs boost) and midday peak generation (needs buck). On-load tap changers with reverse-power-aware control, line voltage regulators, reconductoring, phase balancing, storage, and smart-inverter functions each relax the conflict differently. Estimating the profile requires feeder impedance per section and the spatial distribution of load and generation — aggregate totals alone cannot locate the worst point, which is usually, but not always, the electrical far end.

## Which limit binds first

Candidate limits include: voltage rise at any customer; transformer and conductor thermal rating under reverse flow; protection sensitivity and selectivity with generation connected; fault-level increase (small for inverter-based generation, larger for rotating machines); harmonic voltage distortion; and rapid voltage change from cloud transients. In residential low-voltage networks with rooftop photovoltaics, voltage rise commonly binds first, well before thermal limits, because conductors are resistive and voltage bands are narrow in percentage terms. In dense urban networks with short feeders, thermal or fault-level limits may bind instead. The engineering task is to identify the binding limit for the actual feeder, with numbers, rather than assume a universal percentage penetration rule. Rules of thumb such as a fixed percent of transformer rating are screening tools, not substitutes for study where penetration is high.

## Increasing hosting capacity, honestly costed

Options divide into network reinforcement (larger conductors, larger or additional transformers, feeder splitting, tap-changer upgrades), generation-side measures (export limiting, volt-var/volt-watt, storage, orientation diversity — east/west arrays flatten midday peak), and load-side measures (shifting flexible load to solar hours, pre-heating water, vehicle charging). Each has a cost per additional kilowatt hosted and per kilowatt-hour not curtailed. Orientation deserves emphasis: an east-west array of the same capacity produces less at noon and more in morning and afternoon, reducing peak export while losing only a modest share of annual energy — often a cheaper hosting measure than hardware. Honest comparison states annual energy effects, not only peak kilowatts, because customers buy kilowatt-hours while networks constrain kilowatts.

Feeder-level estimates combine earlier relations section by section:

$$ ΔV_{section} ≈ (P_{section} R_{section} + Q_{section} X_{section})/V,     P_{reverse} = P_{gen} - P_{load} - P_{losses} $$

Summing ΔV over sections from transformer to the point of interest, with P_section the net flow in that section, gives the voltage profile. The method is approximate — it neglects angle differences and voltage dependence of load — but it locates the binding point and sizes mitigations correctly to first order. Full load-flow software refines the numbers; it does not change the structure. Any hosting-capacity claim should state which limit binds, at what penetration, under what load and generation coincidence assumptions.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around aggregate export relative to feeder and transformer capacity. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with aggregate export relative to feeder and transformer capacity is to test the limiting cases before trusting a detailed model. When aggregate export relative to feeder and transformer capacity tends toward zero, the result should approach no generation and a conventional falling voltage profile; when it becomes large, voltage band or thermal rating should bind. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: a street transformer exporting tens of kilowatts at noon. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** If the transformer is not overloaded, more photovoltaics can always connect. Thermal rating is only one limit; voltage rise on resistive feeders usually binds first, and protection or power-quality limits may bind before either. Hosting capacity is the minimum over all limits, evaluated at the worst point and hour, not a single nameplate comparison.

## Worked examples

**Example 1 — Reverse flow magnitude.** A transformer serves midday load 18 kW; connected photovoltaics generate 55 kW; losses about 1 kW. Reverse flow ≈ 55 − 18 − 1 = 36 kW upstream. On a 75 kVA unit this is 48 percent of rating in reverse — thermally comfortable. Voltage, not heat, is the likely problem.

**Example 2 — Profile estimate.** A feeder has three sections each R = 0.08 Ω per phase (single-phase equivalent at 220 V). Net exports beyond sections 1, 2, 3 are 30, 20, 10 kW on one phase equivalent. Currents are 136, 91, 45 A. Rises per section: 10.9 V, 7.3 V, 3.6 V; total at feeder end ≈ 21.8 V, about 9.9 percent. The first section contributes most because it carries everyone's export.

**Example 3 — Orientation effect.** Teaching values: a south-facing (equator-facing) 5 kWp array peaks at 4.6 kW net export at noon; the same capacity split east-west peaks at 3.6 kW with annual yield 6 percent lower. Peak export falls 22 percent while annual energy falls 6 percent. Where voltage rise binds, that trade can host more total capacity per street.

## Exercises

1. Midday load 25 kW, generation 70 kW, losses 1.5 kW, transformer 112.5 kVA. Find reverse flow and percent of rating.
2. A feeder end rise budget is 11 V (5 percent of 220 V). Shared resistance from transformer to end is 0.30 Ω single-phase equivalent. Find maximum aggregate net export current and power at 220 V, ignoring neighbours' distribution effects.
3. State four distinct hosting-capacity limits and which commonly binds first on resistive residential feeders.
4. East-west orientation cuts peak export 22 percent and annual yield 6 percent. For a voltage-limited street, explain the trade in one paragraph with the numbers.
5. A tap change lowers feeder voltage 2.5 percent. Evening peak voltage at feeder end was 0.95 pu; midday was 1.06 pu. Find both after the change and comment.
6. Storage charges at 3 kW during the solar peak on a house exporting 5 kW net. Find new net export and the fractional reduction in that house's voltage-rise contribution.

## Solutions

1. Reverse flow = 70 − 25 − 1.5 = 43.5 kW, about 39 percent of 112.5 kVA at unity power factor.
2. Maximum current = 11/0.30 ≈ 36.7 A; power ≈ 220 × 36.7 ≈ 8.1 kW aggregate at the end point equivalent. Real feeders distribute export along sections, so usable total is larger; the lumped estimate is conservative.
3. Voltage rise; thermal rating (transformer/conductors); protection sensitivity/selectivity; fault level; harmonics/rapid voltage change (any four). Voltage rise commonly binds first on resistive residential feeders.
4. Peak export, which sets voltage rise, falls 22 percent, so roughly 1/(1 − 0.22) ≈ 1.28 times the capacity fits the same rise budget, while each system yields 6 percent less energy. Street-level hosted energy can therefore rise despite lower per-system yield, where voltage is the binding limit.
5. Evening: 0.95 × 0.975 ≈ 0.926 pu. Midday: 1.06 × 0.975 ≈ 1.034 pu. The tap change fixes midday overvoltage but pushes evening voltage lower, possibly below band — the structural conflict in one line of arithmetic.
6. New net export = 5 − 3 = 2 kW. Rise contribution falls by 3/5 = 60 percent, proportionally to net export.

## Essay prompts

1. Assemble this sprint into a hosting-capacity assessment for a residential feeder: impedance, voltage profile, thermal, protection, and power quality. State assumptions and which limit is expected to bind, with numbers.
2. Compare network reinforcement, smart-inverter functions, storage, load shifting, and array orientation as hosting-capacity measures, costed per kilowatt hosted and per kilowatt-hour preserved.
