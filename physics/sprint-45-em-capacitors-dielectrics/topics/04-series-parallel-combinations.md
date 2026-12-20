# Topic 4 — Series and Parallel Combinations

A power supply needs 4700 μF at 35 V; the parts bin has 1000 μF capacitors. A high-voltage supply needs a capacitor that survives 2000 V; the available parts are rated 450 V each. A radio filter needs 2.2 nF and the stock values are 1.0 nF and 1.2 nF. Real design constantly combines capacitors to get a value, a voltage rating, or a current capability that no single part provides. Two connection patterns cover everything: **parallel**, where capacitors share the same two nodes, and **series**, where they form a single chain. The rules are opposite to the resistor rules, and mixing them up is guaranteed if you memorise without deriving. Derive once, from charge conservation and common voltage, and the rules become obvious.

## Parallel: same voltage, charges add

Connect capacitors C₁, C₂, ... between the same two nodes. Each sees the same voltage V. Charges are Q₁ = C₁V, Q₂ = C₂V, and total separated charge Q = Q₁ + Q₂ + ... = (C₁ + C₂ + ...)V. The combination behaves as one capacitor with

$$ C_{eq} = C_1 + C_2 + \cdots \qquad \text{(parallel)} $$

Physically, paralleling plates is just making a bigger plate: areas add, so capacitance adds, exactly as C = ε₀A/d predicts. Voltage rating of the combination is the lowest rating among the parts, since each sees full voltage. Current capability and ripple handling add, which is why power supplies parallel electrolytics.

## Series: same charge, voltages add

Connect capacitors in a chain across a supply. The conductor joining C₁ to C₂ is isolated: it started neutral and no charge can leave it, so the plate charges facing that node must cancel. The result is that every capacitor in the chain carries the same magnitude of charge Q. (Each capacitor's positive plate charge equals the next one's negative plate magnitude, by neutrality of each internal node.) Voltages add: V = V₁ + V₂ + ... = Q/C₁ + Q/C₂ + ..., so

$$ 1/C_{eq} = 1/C_1 + 1/C_2 + \cdots \qquad \text{(series)} $$

The equivalent capacitance is always smaller than the smallest in the chain. Physically, series connection increases the effective plate separation: two gaps in a row. For two capacitors, C_eq = C₁C₂/(C₁ + C₂), the product-over-sum form.

Voltage divides inversely with capacitance: V₁ = Q/C₁, so the smaller capacitor takes the larger share of voltage. With C₁ = 4.0 μF and C₂ = 12 μF in series across 16 V: C_eq = 3.0 μF, Q = C_eqV = 48 μC on each, V₁ = 48/4.0 = 12 V, V₂ = 48/12 = 4.0 V. The small capacitor is stressed three times more. This is the central hazard of series strings: unequal capacitances (or unequal leakage in real parts) concentrate voltage on one unit until it fails, then the rest see even more and cascade. High-voltage capacitor banks use balancing resistors across each unit to force even sharing despite leakage differences.

> **Misconception:** "Series capacitors add like series resistors." They do the opposite. Resistors in series add because the same current flows and voltages add with V = IR. Capacitors in series share charge, and V = Q/C, so reciprocals add. Parallel capacitors add; parallel resistors use reciprocals. If you derive from what is common (V in parallel, Q in series) you cannot get it backwards.

A second misconception: "In series, each capacitor gets half the voltage." Only if capacitances are equal. Voltage share is inverse to capacitance. Assuming equal sharing in an unequal string is how parts get destroyed on first power-up.

## Reducing networks

Mixed networks reduce stepwise: find a group that is purely parallel or purely series, replace it with its equivalent, redraw, repeat. Keep track of what you ultimately need. Equivalent capacitance alone does not give individual voltages; after reducing, work backwards: total charge from C_eq and total V, then unfold each stage using common-Q (series) or common-V (parallel) at that stage. Most exam and design errors happen in the unfolding, not the reduction. Label every node voltage and every capacitor charge as you go.

Also remember the initial-charge caveat. The series rule "same Q on each" assumed internal nodes started neutral. If a capacitor enters the string pre-charged, internal node charge is not zero and charges differ by that initial amount. In practice, discharge before assembling strings, and in problems, check whether initial charge is stated.

## Why combine at all?

Three engineering reasons recur. First, value: stock values are discrete (1.0, 1.2, 1.5, 2.2, 3.3, 4.7, 6.8, 10 in each decade), so combinations hit intermediate targets. Second, voltage rating: series strings survive voltages no single part tolerates, at the cost of reduced capacitance and the balancing problem. Third, non-ideal behaviour: a large electrolytic (big C, poor high-frequency response) in parallel with a small ceramic (small C, excellent high-frequency response) covers a wide frequency range. That third reason belongs to the AC circuits sprint, but the topology is the parallel rule you now own.

Energy bookkeeping also follows the combination: total stored energy is the sum over parts, ½C_iV_i², and equals ½C_eqV² for the whole network. Use that as a check (Topic 5 develops it).

## Worked checks

**Check 1 — parallel bank.** Three capacitors 1000 μF, 1000 μF, 2200 μF in parallel across 24 V. C_eq = 4200 μF. Total Q = 4200 × 10⁻⁶ × 24 ≈ 0.10 C. Individual charges: 24 mC, 24 mC, 53 mC; sum 101 mC, matching. Each part must be rated above 24 V; the bank rating is the minimum part rating.

**Check 2 — series string for voltage.** Four identical 10 μF, 450 V capacitors in series. C_eq = 10/4 = 2.5 μF. Ideal voltage capability 4 × 450 = 1800 V, with 450 V on each if sharing is perfect. At 1600 V total, Q = 2.5 × 10⁻⁶ × 1600 = 4.0 mC, and each capacitor sees Q/C = 400 V. Margin exists, but only if balancing forces equality; a 10% low capacitance unit would take about 10% more voltage. Design margin is not optional here.

**Check 3 — mixed network.** C₁ = 6.0 μF in series with the parallel pair C₂ = 4.0 μF, C₃ = 8.0 μF, across 24 V. Parallel pair: 12 μF. Series with 6.0: C_eq = (6.0 × 12)/(18) = 4.0 μF. Total Q through C₁: Q = 4.0 × 24 = 96 μC. V₁ = 96/6.0 = 16 V. Remaining 8.0 V across the pair. Q₂ = 4.0 × 8.0 = 32 μC, Q₃ = 8.0 × 8.0 = 64 μC; sum 96 μC, matching the series charge. Every conservation and common-voltage condition checks.

## Calculation exercises

1. Capacitors 2.0, 3.0, and 5.0 μF in parallel. Find C_eq and total Q at 10 V.
2. Capacitors 2.0, 3.0, and 6.0 μF in series. Find C_eq.
3. C₁ = 3.0 μF and C₂ = 6.0 μF in series across 18 V. Find C_eq, Q on each, and V₁, V₂.
4. The same two capacitors in parallel across 18 V. Find C_eq, Q₁, Q₂, total Q. Compare total charge with exercise 3 and explain.
5. A 4.0 μF and a 12 μF capacitor in series: which takes more voltage, and in what ratio? Verify with total voltage 16 V.
6. Network: 10 μF in parallel with a series pair of 10 μF and 10 μF. Find C_eq. If 30 V is applied, find the charge on each of the three capacitors.
7. You need about 2.0 μF rated at 1000 V. Available: 4.0 μF, 350 V parts. Design a series-parallel combination, state C_eq and ideal voltage capability, and name the practical precaution required.
8. Two capacitors, 5.0 μF charged to 20 V and 5.0 μF uncharged, are connected in parallel (positive to positive). Find final voltage and each charge. Then state what changes if instead the second capacitor had been charged to 20 V with opposite polarity before connection (positive plate to negative plate).

## Essay prompts

1. Derive both combination rules from scratch in your own words, stating explicitly what is common and what adds in each case. Then explain physically, with plate area and separation, why the rules have the form they do.
2. A series string of nominally identical capacitors fails one unit at a time over months. Explain the mechanism, including leakage, and how balancing resistors address it. What do the resistors cost?
3. "Equivalent capacitance is all you need to know about a network." Refute: give a case where C_eq is correct and sufficient for one question but dangerously insufficient for another.

## Solutions

1. C_eq = 10 μF. Q = 10 × 10⁻⁶ × 10 = 100 μC.
2. 1/C_eq = 1/2 + 1/3 + 1/6 = 1.0 μF⁻¹, so C_eq = 1.0 μF. Smaller than the smallest, as required.
3. C_eq = (3.0 × 6.0)/9.0 = 2.0 μF. Q = 2.0 × 18 = 36 μC on each. V₁ = 36/3.0 = 12 V, V₂ = 36/6.0 = 6.0 V. Sum 18 V.
4. C_eq = 9.0 μF. Q₁ = 54 μC, Q₂ = 108 μC, total 162 μC. Far more charge than series (36 μC) at the same voltage, because parallel adds area while series adds separation.
5. Smaller capacitor takes more: V₁/V₂ = C₂/C₁ = 3. At 16 V total: V₁ = 12 V, V₂ = 4.0 V (Q = 48 μC each).
6. Series pair: 5.0 μF. Parallel with 10 μF: C_eq = 15 μF. At 30 V: the single 10 μF carries 300 μC. The series branch has C = 5.0 μF across 30 V, so each series capacitor carries Q = 150 μC (and sees 15 V).
7. Three in series: C = 4.0/3 ≈ 1.33 μF, capability 1050 V — capacitance too low. Use two parallel strings of three series parts: C_eq = 2 × 1.33 ≈ 2.7 μF, capability 1050 V ideal. Or three strings for more margin on value. Precaution: balancing resistors across each part and voltage derating, because sharing is never perfect; do not run at the summed rating.
8. Initial Q = 100 μC. Common V = 100 μC/(10 μF) = 10 V; each holds 50 μC. Opposite-polarity case: joined-node charges are +100 μC and −100 μC, net zero, so final voltage is 0 V and both capacitors discharge through the connection. The lesson: signs and node bookkeeping, not just magnitudes.

## Summary

Parallel: common V, charges add, C_eq is the sum. Series: common Q (neutral internal nodes), voltages add, reciprocals sum, and the smallest capacitor takes the largest voltage share. Reduce networks stepwise, then unfold to get individual charges and voltages, checking conservation at each node. You can now compute equivalents, divide voltage correctly, and design simple banks with awareness of rating and balancing. Forward: Topic 5 computes the energy stored in these arrangements and where it resides — in the field itself.
