# Topic 1 — Voltage Control and Reactive Power

A photovoltaic array can produce exactly the right number of kilowatt-hours and still be a bad neighbour. Power quality is about the shape, magnitude, and stability of voltage and current at the point of connection, not only about energy. In Brazil the nominal low-voltage supply is commonly 127/220 V or 220/380 V at 60 Hz, depending on the region and connection type, and equipment is designed for a band around nominal, often of order ±5 to ±10 percent for sustained operation. A rooftop system that pushes the local voltage from 220 V to 242 V at midday has not created free energy; it has created lamp stress, inverter tripping, and complaints. This topic treats voltage as a controlled variable with a budget, like current or temperature.

## Why voltage rises and falls along a feeder

A feeder is not an ideal voltage source. Between the distribution transformer and a house there is cable and transformer impedance, modelled for one phase as resistance R in series with reactance X. When a load draws active power P and reactive power Q at voltage V (single-phase equivalent, P and Q for that phase), the approximate voltage drop along the feeder is

$$ \Delta V \approx \frac{RP + XQ}{V} $$

with the sign convention that P and Q are positive when consumed. The approximation comes from projecting the impedance drop I(R + jX) onto the voltage phasor and keeping the first-order term; it is good when ΔV is small compared with V. Two consequences matter. First, voltage drop is proportional to power, so the worst sag usually coincides with the evening load peak. Second, export reverses the sign of P: a house exporting 3 kW through R = 0.40 Ω at 220 V raises its own terminal voltage by about (0.40 × 3000)/220 ≈ 5.5 V, or 2.5 percent, before any neighbour exports anything. Ten such houses on one feeder do not each get a private 2.5 percent; their currents share upstream impedance, so rises accumulate toward the far end of the feeder.

The ratio X/R decides which lever works. In low-voltage cables R often exceeds X, sometimes by a factor of three or more, so active power dominates the voltage change and reactive power is a weak lever. In medium-voltage lines and transformers X dominates, and reactive power is the classic voltage-control variable. A designer who memorises "reactive power controls voltage" without checking X/R will specify the wrong remedy for a rural low-voltage feeder.

## Reactive power, apparent power, and the inverter circle

Reactive power Q, measured in var, is the amplitude of energy sloshing between source and inductive or capacitive elements each cycle. It does no net work, but the current that carries it is real, heats cables, and occupies capacity. Apparent power S = √(P² + Q²) sets the current: I = S/V single-phase, or S/(√3 V_LL) three-phase. Power factor is P/S. An inverter rated 5 kVA delivering P = 4 kW can supply at most Q = √(25 − 16) = 3 kvar, and only if its control and thermal limits allow sustained reactive operation. At full active output, P = 5 kW, the reactive headroom is zero. This circle, P² + Q² ≤ S_rated², is the single most forgotten constraint in voltage-support claims: reactive support at solar noon, exactly when voltage rise is worst, requires either an oversized inverter or curtailing active power to make room.

Absorbing reactive power (acting inductively, Q negative in load convention) pulls voltage down where X is significant. To cancel the 5.5 V rise above through X = 0.15 Ω alone would need Q = −RP/X = −(0.40 × 3000)/0.15 = −8000 var, far beyond a 3–5 kVA inverter. The arithmetic is the lesson: on a resistive feeder, volt-var control helps at the margin but cannot repeal Ohm's law. Effective remedies are shorter or thicker conductors, a lower transformer tap, export limits, storage absorbing midday energy, or volt-watt curtailment as the last resort.

## The control toolbox

Distribution operators hold voltage with transformer tap changers (steps of roughly 1–2.5 percent each), capacitor banks that inject Q in blocks, and feeder design that keeps impedance low. Inverters add fast, local functions usually described as curves: volt-var (absorb or inject Q as local voltage leaves a deadband), volt-watt (reduce P above a voltage threshold), and fixed power-factor or fixed-Q modes. Speed differs by orders of magnitude: an inverter responds in cycles to seconds, a tap changer in tens of seconds to minutes, deliberately delayed so it does not hunt against fast devices. Coordination means the fast device handles transients and the slow device recentres the operating point; uncoordinated, they can fight, with the tap changer undoing the inverter until the inverter saturates.

Capacitor banks deserve a quantitative caution. Correcting a 10 kW load from power factor 0.80 to 0.95 needs Q_c = P(tan φ₁ − tan φ₂) = 10 × (0.750 − 0.329) ≈ 4.2 kvar. That reduces current from 10/(0.22 × 0.80) ≈ 57 A to about 48 A on a 220 V single-phase equivalent, cutting I²R feeder loss by roughly 29 percent. But a fixed bank left connected at light load overcompensates, raises voltage, and can resonate with system inductance at a harmonic frequency (Topic 5). Switched banks and inverter-based compensation exist precisely because Q demand is not constant.

## Voltage unbalance and neutral shift

Three-phase systems add a failure mode single-phase arithmetic hides: unbalance. If single-phase loads and single-phase PV units cluster on one phase, that phase sags or rises while others do the opposite, motors draw unbalanced currents and overheat, and the neutral conductor carries the residual. Voltage unbalance is often expressed as the ratio of negative-sequence to positive-sequence voltage; a few percent is already a concern for motors. The cheap fix is allocation: spread single-phase systems across phases at design time, which costs nothing, rather than compensating later with equipment. In a mini-grid with one 30 kVA transformer feeding twenty houses, phase allocation is a design document, not an afterthought.

> **Misconception:** Reactive power is "fake power" that can be ignored because it does no work. The current carrying it is entirely real: it heats conductors, consumes inverter and transformer capacity inside the P² + Q² ≤ S² circle, and moves voltage wherever X is significant. Ignoring Q is how a system that balances on paper overloads in practice.

## Worked examples

**Example 1 — Midday voltage rise.** A house exports 3.0 kW through a service and feeder impedance R = 0.40 Ω, X = 0.15 Ω at 220 V, at unity power factor. ΔV ≈ RP/V = (0.40 × 3000)/220 ≈ 5.5 V rise (2.5 percent). If the transformer already delivers 231 V at light load (+5 percent), the house sees about 236.5 V before neighbours export. Absorbing 1.5 kvar reduces the rise by X|Q|/V = (0.15 × 1500)/220 ≈ 1.0 V — helpful, not decisive, because R > X.

**Example 2 — Inverter headroom.** A 5 kVA inverter is asked for P = 4.5 kW and Q = 2.5 kvar. S = √(4.5² + 2.5²) = √26.5 ≈ 5.15 kVA, above rating. Holding Q = 2.5 kvar caps P at √(25 − 6.25) ≈ 4.33 kW; holding P = 4.5 kW caps Q at √(25 − 20.25) ≈ 2.18 kvar. One of the two requests must yield.

**Example 3 — Feeder loss and power factor.** A 20 kW single-phase-equivalent load at 220 V, power factor 0.90, draws I = 20000/(220 × 0.90) ≈ 101 A. Through R = 0.20 Ω the loss is I²R ≈ 101² × 0.20 ≈ 2.04 kW, a tenth of the delivered power. Correcting to unity power factor cuts current to 91 A and loss to about 1.65 kW, saving roughly 0.39 kW continuously — about 3.4 MWh per year if the load ran constantly.

## Exercises

1. A house exports 4.0 kW through R = 0.30 Ω, X = 0.10 Ω at 220 V, unity power factor. Find the voltage rise in volts and percent. How much reactive absorption would cancel it entirely?
2. An inverter is rated 6 kVA. It must deliver P = 5.0 kW. Find the maximum |Q| available. If the grid code instead demands Q = 3.0 kvar absorbed, find the maximum P.
3. A load draws P = 15 kW at power factor 0.85 lagging. Find Q, S, and the capacitor size to correct to 0.98.
4. A feeder section has R = 0.25 Ω and carries 12 kW at 220 V, power factor 0.92. Estimate current, voltage drop (neglect X), and I²R loss as a percentage of delivered power.
5. Three houses at the far end of a feeder each export 3 kW. The shared upstream impedance is R = 0.20 Ω and each service adds R = 0.10 Ω (single-phase equivalent, 220 V). Estimate the rise at one house, separating shared and private contributions.
6. A tap changer has steps of 1.25 percent and a range of ±8 steps around 220 V. Find the voltage range it can set, and how many steps correct a sustained 242 V down to at most 231 V.

## Solutions

1. ΔV = RP/V = (0.30 × 4000)/220 ≈ 5.45 V, about 2.5 percent. Cancellation needs X|Q| = RP, so |Q| = RP/X = (0.30 × 4000)/0.10 = 12 kvar — implausible for a household inverter, confirming R-dominated feeders need other remedies.
2. |Q|max = √(36 − 25) = √11 ≈ 3.32 kvar. With Q = 3.0 kvar, Pmax = √(36 − 9) = √27 ≈ 5.20 kW.
3. tan φ₁ for pf 0.85 is √(1−0.85²)/0.85 ≈ 0.620, so Q = 15 × 0.620 ≈ 9.30 kvar and S = 15/0.85 ≈ 17.6 kVA. At pf 0.98, tan φ₂ ≈ 0.203, Q₂ ≈ 3.05 kvar, so capacitors must supply about 6.25 kvar.
4. I = 12000/(220 × 0.92) ≈ 59.3 A. ΔV ≈ RP/V = (0.25 × 12000)/220 ≈ 13.6 V (6.2 percent). Loss = 59.3² × 0.25 ≈ 879 W, about 7.3 percent of 12 kW.
5. Shared section carries 9 kW: rise = (0.20 × 9000)/220 ≈ 8.18 V. Private service carries 3 kW: (0.10 × 3000)/220 ≈ 1.36 V. Total ≈ 9.5 V (4.3 percent), mostly shared — one house curtailing alone fixes only its private part plus a third of the shared part.
6. Range: ±8 × 1.25 = ±10 percent, i.e. 198–242 V. Each step is 2.75 V; from 242 V to at most 231 V needs at least 11 V, i.e. 4 steps, landing exactly on 231 V.

## Essay prompts

1. On a resistive low-voltage feeder, volt-var control is weak and volt-watt curtailment wastes energy. Compare conductor reinforcement, transformer tap policy, storage, and export limits as remedies for midday voltage rise, with numbers for a feeder of your choosing. Who should pay for each?
2. Reactive support from inverters is often described as free. Using the P² + Q² ≤ S² circle and the timing of voltage problems, explain when it is nearly free, when it costs curtailed energy, and how an inverter oversizing decision should be made.
