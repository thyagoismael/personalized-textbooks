# Topic 4 — Resistors in Series and Parallel

A house has many lamps and outlets, all fed at the same voltage, each switchable independently. A string of old Christmas lights had the opposite behaviour: one bulb failed and the whole string went dark. Those are the two basic ways to connect components, parallel and series, and almost every circuit you will ever analyse is built by combining them. This topic gives the equivalent-resistance rules, but the rules are consequences of two facts you already own: charge conservation and energy per charge. Derive them once and you will not need to memorise which formula goes where.

## Series: same current, voltages add

Components are in **series** when they form a single path, so the same current I passes through each. Connect resistors R₁, R₂, R₃ in series across a source. The voltage drops are V₁ = IR₁, V₂ = IR₂, V₃ = IR₃. Going around the loop, the source voltage equals the sum of drops:

$$ V = I(R_1 + R_2 + R_3), \qquad R_eq = R_1 + R_2 + R_3 $$

Series resistances simply add. The equivalent resistance is larger than any single one. Voltage divides in proportion to resistance: the largest resistor takes the largest share of voltage. This is a **voltage divider**, used everywhere from sensor interfaces to setting a reference voltage. If a resistor fails open in a series string, current stops everywhere. That is the Christmas-light failure, and also why a single bad connection can kill a whole series path in a machine.

**Worked example 1 — series divider.** Resistors 2.0 Ω, 4.0 Ω, and 6.0 Ω in series across 12 V. R_eq = 12 Ω, I = 12/12 = 1.0 A. Drops: 2.0 V, 4.0 V, 6.0 V, summing to 12 V. Power in each: I²R = 2.0 W, 4.0 W, 6.0 W, total 12 W = VI. Checks: units and energy both close. Limiting case: if one resistor grows toward infinity, I → 0 and almost all voltage appears across that resistor. That is exactly what happens at an open switch or a broken filament: full supply voltage across the gap, no current.

## Parallel: same voltage, currents add

Components are in **parallel** when both ends connect to the same two nodes, so each has the same voltage V across it. Branch currents are I₁ = V/R₁, I₂ = V/R₂, I₃ = V/R₃. Charge conservation at the junction says total current is the sum:

$$ I = V(1/R_1 + 1/R_2 + 1/R_3), \qquad 1/R_eq = 1/R_1 + 1/R_2 + 1/R_3 $$

Reciprocals add. The equivalent resistance is smaller than the smallest branch, because you added another path for charge. Current divides in inverse proportion to resistance: the smallest resistor takes the largest current. For exactly two resistors there is a shortcut, product over sum: R_eq = R₁R₂/(R₁ + R₂). For two equal resistors, R_eq is half of one.

**Worked example 2 — same resistors, parallel.** Put 2.0 Ω, 4.0 Ω, 6.0 Ω in parallel across 12 V. Conductances: 1/2 + 1/4 + 1/6 = 11/12 S, so R_eq = 12/11 ≈ 1.09 Ω. Total current I = 12/1.09 = 11 A. Branch currents: 6.0 A, 3.0 A, 2.0 A, summing to 11 A. Power: 72 W + 36 W + 24 W = 132 W = 12 V × 11 A. Compare with series: same three resistors, same source, 12 W versus 132 W. Connection topology is not a detail; it changes power by an order of magnitude. Houses use parallel so each load gets full voltage and independent switching, at the price of total current adding up, which is why breakers exist.

> **Misconception:** "Adding a resistor always increases resistance and reduces current." In series, yes. In parallel, adding a resistor adds a path, lowers equivalent resistance, and increases total current drawn from the source. The current through the original branch, at fixed voltage, does not change. What the source feels and what one branch feels are different questions.

## Mixed networks: reduce step by step

Most textbook and many real networks reduce by repeated combination. Find a pair that is purely series or purely parallel, replace it with its equivalent, redraw, repeat. Keep track of what each equivalent represents so you can work backwards to branch currents and voltages at the end. The backwards pass is where marks and real answers live: equivalent resistance gives total current, then each reduction step is undone using divider rules.

**Worked example 3 — mixed.** A 4.0 Ω resistor in series with the parallel pair 6.0 Ω and 3.0 Ω, across 12 V. Parallel pair: R_p = (6 × 3)/(6 + 3) = 2.0 Ω. Total: 4.0 + 2.0 = 6.0 Ω. Total current through the 4.0 Ω resistor: I = 12/6.0 = 2.0 A. Drop across 4.0 Ω: 8.0 V. Remaining voltage across the parallel pair: 4.0 V. Branch currents: 4.0/6.0 = 0.67 A and 4.0/3.0 = 1.33 A, summing to 2.0 A. Power check: 4 Ω resistor dissipates I²R = 16 W; pair dissipates V²/R_p = 16/2 = 8.0 W; total 24 W = 12 V × 2.0 A. Every number cross-checks by two routes. Build that habit now; Topic 5 generalises it.

Two warnings. First, not every network reduces this way. Bridge circuits, Topic 6, need Kirchhoff's rules in full. Recognising "this does not reduce" is a skill, not a failure. Second, real wires and source internal resistance are series resistors whether you drew them or not. A parallel bank of loads at the end of a long cable is really: source r, cable resistance, then the parallel combination. Under heavy load the series parts steal voltage from all branches together, which is why lights dim when a motor starts.

## Choosing values in practice

Resistors come in standard values, have power ratings, and tolerances. A 100 Ω, 0.25 W resistor across 12 V would dissipate V²/R = 1.44 W and destroy itself, although the resistance value is "correct". Every resistor calculation is incomplete without a power check. Series and parallel combinations are also how you synthesise a value you do not have, or spread power among several parts. Two 200 Ω, 0.25 W resistors in parallel make 100 Ω with 0.5 W total capacity, if current shares equally. Engineering is values plus ratings plus failure behaviour.

## Calculation exercises

1. Resistors 3.0 Ω, 5.0 Ω, and 7.0 Ω in series across 30 V. Find R_eq, I, and each voltage drop.
2. Resistors 6.0 Ω and 3.0 Ω in parallel across 12 V. Find R_eq, total current, and each branch current.
3. Three identical 12 Ω resistors: find R_eq all in series, then all in parallel. Across 12 V, what total power does each arrangement draw?
4. A voltage divider: 9.0 kΩ in series with 3.0 kΩ across 12 V. Find the voltage across the 3.0 kΩ resistor and the current. What power does each dissipate?
5. A 5.0 Ω resistor is in series with the parallel pair 10 Ω and 10 Ω, across 20 V. Find total current, voltage across the pair, and each branch current.
6. Two parallel branches, 4.0 Ω and 12 Ω, are fed through a 1.0 Ω series resistor (cable plus internal resistance) from a 16 V source. Find the voltage actually reaching the branches and the total current.
7. You need 50 Ω and have only 100 Ω resistors, each rated 0.50 W. The combination must dissipate 1.6 W total. Design a combination, state how many resistors, and check power per resistor.
8. A 2.0 Ω and an unknown resistor in parallel give R_eq = 1.2 Ω. Find the unknown. Check that your answer is larger than 1.2 Ω and explain why it must be.

## Essay prompts

1. Why are house loads wired in parallel rather than series? Answer in terms of voltage per load, independence, total current, and what a breaker must therefore do.
2. A series string of lamps: one lamp is replaced by a lamp of much lower resistance. Predict brightness changes for the new lamp and the others, and explain using voltage division.
3. "Equivalent resistance" replaces a network by one resistor. What information does the replacement preserve, and what does it throw away? When would the thrown-away information matter for safety?

## Solutions

1. R_eq = 15 Ω. I = 30/15 = 2.0 A. Drops: 6.0 V, 10 V, 14 V; sum 30 V.
2. R_eq = (6 × 3)/(9) = 2.0 Ω. I_total = 6.0 A. Branches: 12/6 = 2.0 A and 12/3 = 4.0 A.
3. Series: 36 Ω, P = V²/R = 144/36 = 4.0 W. Parallel: 12/3 = 4.0 Ω, P = 144/4 = 36 W. Same parts, nine times the power.
4. Total 12 kΩ, I = 12/12,000 = 1.0 mA. Voltage across 3.0 kΩ: 3.0 V. Powers: I²R: (10⁻³)² × 9000 = 9.0 mW and 3.0 mW. Total 12 mW = 12 V × 1.0 mA.
5. Pair: 5.0 Ω. Total 10 Ω, I = 2.0 A through the 5.0 Ω resistor. Voltage across pair: 20 − 2.0 × 5.0 = 10 V. Each branch: 10/10 = 1.0 A.
6. Parallel pair: (4 × 12)/16 = 3.0 Ω. Total with series 1.0 Ω: 4.0 Ω. I_total = 16/4 = 4.0 A. Branch voltage: 16 − 4.0 × 1.0 = 12 V. Branch currents 3.0 A and 1.0 A.
7. Two 100 Ω in parallel give 50 Ω but only 1.0 W capacity, not enough. Use four 100 Ω: two series pairs (200 Ω each) in parallel, or two parallel pairs in series; either gives 50 Ω. Total 1.6 W shared equally: 0.40 W per resistor, under the 0.50 W rating. Margin is thin; in a hot enclosure you would choose more or larger parts.
8. 1/R = 1/1.2 − 1/2.0 = 0.833 − 0.500 = 0.333 S, so R = 3.0 Ω. R_eq must be smaller than the smallest branch, so the unknown must exceed 1.2 Ω; 3.0 Ω does, and indeed R_eq = 1.2 Ω is below both 2.0 and 3.0 Ω.

## Summary

Series: same current, resistances add, voltage divides in proportion to R. Parallel: same voltage, reciprocals add, current divides in inverse proportion to R, and R_eq is below the smallest branch. Mixed networks reduce stepwise, then you work backwards for branch values, checking power at the end. You can now analyse dividers, house-load topology, and cable-plus-load combinations, and you know to check resistor power ratings. Forward: Topic 5 states the two conservation rules behind all of this, Kirchhoff's junction and loop rules (node em-circuits-dc).
