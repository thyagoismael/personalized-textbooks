# 6. Power in AC circuits and power factor

A motor draws 10 A from 220 V. The naive product is 2,200 W. The electricity meter, however, bills for less — perhaps 1,760 W — while the wires, breaker, and transformer must still carry the full 10 A. The difference between what the wires carry and what the meter bills is the subject of this topic. It explains utility penalties for poor power factor, why correction capacitors exist in every factory, and why a generator is rated in kVA, not kW.

## 6.1 Instantaneous and average power

Instantaneous power is p(t) = v(t)i(t). With v = V_psin(ω t) and i = I_psin(ω t - φ) (current lagging by φ), the average over a cycle is:

$$ P = V_rms I_rms cos φ $$

P is **average power** (also called real or active power), in watts. It is the power that does work or makes heat, the power the meter bills, the power that must come from fuel or falling water. cos φ is the **power factor**, a number between 0 and 1 for passive loads. φ is the phase angle from Topic 4: voltage angle minus current angle.

Check the extremes. Pure resistor: φ = 0, cos φ = 1, P = V_rmsI_rms. Pure inductor or capacitor: φ = ± 90°, cos φ = 0, P = 0. Energy flows in for a quarter cycle and back out the next; average zero, exactly as Topic 3 claimed. A motor is between: part resistive (work and losses), part inductive (magnetizing field), so φ is perhaps 30–45° lagging and power factor 0.7–0.87.

Note also that p(t) for a reactive load goes negative part of each cycle: the load returns energy to the source. The grid must absorb and re-supply this sloshing energy. It does no net work, but it requires current, and current heats wires.

## 6.2 Apparent and reactive power; the power triangle

Three quantities, one triangle:

- **Apparent power** S = V_rmsI_rms, in volt-amperes (VA). It sizes wires, breakers, transformers, generators.
- **Real power** P = Scos φ, in watts (W). It does work; it is billed as energy (kWh).
- **Reactive power** Q = Ssin φ = V_rmsI_rmssin φ, in volt-amperes reactive (var). It measures the sloshing rate. Sign convention: inductive loads absorb positive Q (lagging); capacitors supply Q (leading).

They satisfy S² = P² + Q². This **power triangle** has the same angle φ as the impedance triangle of Topic 4, scaled by I² or by V I. One angle controls everything.

Worked example. Load: 220 V, 10 A, power factor 0.8 lagging. S = 2200 VA. P = 2200 × 0.8 = 1760 W. φ = arccos(0.8) ≈ 36.9°, sin φ = 0.6, Q = 2200 × 0.6 = 1320 var inductive. Check: √(1760² + 1320²) = √(3097600 + 1742400) = √(4840000) = 2200. Correct. The 3-4-5 triangle appears again: 1320-1760-2200 is 3-4-5 scaled by 440.

Second example. Motor on 127 V drawing 5 A at power factor 0.7: S = 635 VA, P = 444.5 W, Q = 635√(1-0.49) ≈ 453 var. A generator supplying only this motor must be rated at least 635 VA even though the work done is 445 W. That is why generators and transformers carry kVA ratings: their windings heat by current, indifferent to phase.

## 6.3 Power factor correction

Inductive loads (motors, transformers, fluorescent ballasts) drag power factor down. Utilities in Brazil charge industrial consumers for reactive energy beyond a limit (reference power factor 0.92). The cure is a capacitor in parallel with the load: it supplies leading reactive power locally, so the line carries less current for the same real power. The load itself is unchanged; the sloshing now happens between motor inductance and correction capacitor, locally, instead of through kilometers of wire.

Worked example. Correct the 1,760 W load above from power factor 0.8 to 1.0 at 220 V, 60 Hz. Required capacitor reactive power: Q_C = 1320 var. A capacitor across voltage V supplies Q_C = V²/X_C = ω C V², so C = Q_C/(ω V²) = 1320/(377 × 220²) ≈ 72.3 µF. Line current falls from 10 A to P/V = 1760/220 = 8.0 A. Wire heating, proportional to I², falls by factor (8/10)² = 0.64: a 36% loss reduction in the supply wiring, from one capacitor.

Larger example. Load P = 2400 W at 220 V, power factor 0.6 lagging, corrected to 0.95. Q_1 = Ptan(arccos 0.6) = 2400 × 1.333 = 3200 var. Q_2 = 2400tan(arccos 0.95) ≈ 2400 × 0.329 ≈ 789 var. Capacitor must supply 3200 - 789 ≈ 2411 var, so C = 2411/(377 × 220²) ≈ 132 µF. Line current: before 2400/(220 × 0.6) ≈ 18.2 A; after 2400/(220 × 0.95) ≈ 11.5 A. If supply wiring resistance is 2 Ω total, losses fall from 18.2² × 2 ≈ 661 W to 11.5² × 2 ≈ 264 W. Correction is not bookkeeping; it is hundreds of watts not heating wires.

Correction to exactly 1.0 is usually avoided: load varies, and over-correction (leading power factor) is also penalized and can raise voltage. Targets near 0.95 lagging, with switched capacitor steps, are standard. And recall Topic 5: correction capacitors plus supply inductance can resonate with harmonics; detuning reactors are part of competent design.

> **Misconception:** "Power factor correction saves energy in the motor and makes it run better." The motor sees the same voltage, draws the same current, does the same work. Correction reduces current only upstream of the capacitor connection point. It saves line losses and utility penalties and frees transformer capacity. Anyone selling a plug-in "power saver" capacitor for a home with resistive loads and a kWh meter is selling the misconception: residential meters bill real energy, and a capacitor does not reduce it.

## Summary

P = V_rmsI_rmscos φ (W, billed), S = V_rmsI_rms (VA, sizes equipment), Q = V_rmsI_rmssin φ (var, sloshing). S² = P² + Q². Inductive loads lag; parallel capacitors correct power factor, cutting line current and I²R losses without changing the load.

**What you can now do:** compute P, S, Q, and φ from any two; size a correction capacitor for a target power factor; explain kVA versus kW ratings; evaluate "power saver" claims quantitatively.

**Used later in:** Topic 8 (distribution), motor and generator nodes, industrial electrical installations (NR-10 context), and energy-cost analysis.

## Calculation exercises

1. Load: 220 V, 10 A, power factor 0.8 lagging. Find S, P, Q, φ.
2. Motor: 127 V, 5 A, power factor 0.7. Find S, P, Q.
3. A load consumes P = 1760 W at power factor 0.8. Find S and, at 220 V, the line current.
4. Correct exercise 1 to power factor 1.0 at 220 V, 60 Hz. Find capacitor var and capacitance, and new line current.
5. Load P = 2400 W, 220 V, power factor 0.6 corrected to 0.95. Find required capacitor var and capacitance.
6. For exercise 5, find line current before and after correction. With 2 Ω supply wiring, find loss before and after.
7. Pure capacitor: 220 V, X_C = 265 Ω. Find I, P, S, Q with sign. State leading or lagging.
8. A generator rated 5 kVA supplies a load at power factor 0.8. What is the maximum real power? What if power factor were 1.0?

## Solutions

1. S = 220 × 10 = **2200 VA**. P = 2200 × 0.8 = **1760 W**. φ = arccos 0.8 ≈ **36.9°**, Q = 2200 × 0.6 = **1320 var** inductive.
2. S = 127 × 5 = **635 VA**. P = 635 × 0.7 ≈ **445 W**. Q = 635√(1-0.49) ≈ **453 var**.
3. S = P/0.8 = **2200 VA**. I = S/V = 2200/220 = **10 A**. Same load as exercise 1, reached from the other direction.
4. Capacitor supplies **1320 var**. C = 1320/(377 × 220²) ≈ **72.3 µF**. New current = 1760/220 = **8.0 A**.
5. Q_1 = 2400tan(arccos 0.6) = 3200 var; Q_2 = 2400tan(arccos 0.95) ≈ 789 var; capacitor ≈ **2411 var**. C = 2411/(377 × 220²) ≈ **132 µF**.
6. Before: 2400/(220 × 0.6) ≈ **18.2 A**, loss 18.2² × 2 ≈ **661 W**. After: 2400/(220 × 0.95) ≈ **11.5 A**, loss ≈ **264 W**. Saving about 397 W in wiring.
7. I = 220/265 ≈ **0.83 A**. P = **0 W**. S = 220 × 0.83 ≈ **183 VA**. Q ≈ **−183 var** (supplied by capacitor), current **leading** 90°.
8. P_max = 5000 × 0.8 = **4.0 kW**. At power factor 1.0: **5.0 kW**. Same machine, 25% more useful power when the load is corrected.

## Essay prompts

1. Explain to a shopkeeper why the utility fines factories for low power factor even though the metered kWh is unchanged by correction. What does the utility actually have to build bigger?
2. A salesman offers a plug-in capacitor that "cuts your home electricity bill 30%." Using this topic, write the quantitative refutation for a home whose loads are a shower, lamps, and a refrigerator.
3. Why is reactive power not simply waste to be eliminated at the motor itself? What physical need does the magnetizing current serve, and why is supplying it locally with a capacitor the practical answer?
