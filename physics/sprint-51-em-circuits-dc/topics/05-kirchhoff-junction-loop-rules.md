# Topic 5 — Kirchhoff's Junction and Loop Rules

Series and parallel rules solve many circuits, but not all. A car has a battery, an alternator, loads, and charging paths meeting at junctions; a bridge circuit refuses to reduce into series and parallel pairs. Two general rules handle every DC circuit, however tangled. They are not new physics. One is charge conservation. The other is energy conservation. Kirchhoff stated them in 1845, and every circuit simulator since, including the ones used to design phones and power grids, is built on them plus component laws like Ohm's law.

## Definitions: node, branch, loop

A **node** (junction) is a point where three or more conductors meet. A **branch** is a path between two nodes containing components in series, carrying one current. A **loop** is any closed path through branches returning to its start. These are bookkeeping words. They let you say precisely where currents split and where voltages must sum. Ideal connecting wires are assumed to have zero resistance, so all points on one wire are the same node at the same voltage. When that assumption fails, the wire becomes a resistor in the diagram, as you did with cable resistance in Topic 4.

## Junction rule: charge conservation

**Kirchhoff's junction rule** (current law): at any node, the sum of currents entering equals the sum of currents leaving. Equivalently, the algebraic sum of currents at a node is zero, with sign by direction. Reason: charge does not accumulate at a node in steady operation. If more charge entered than left, the node's charge and voltage would grow without bound, which does not happen in a normal circuit. Capacitors are the controlled exception where charge accumulates on plates, Topic 7, and even there the rule holds for the circuit as a whole when displacement current is counted, a Maxwell-level refinement you met in earlier sprints.

**Worked example 1 — splitting current.** At a junction, 5.0 A enters from the supply. One branch leaving carries 2.0 A to a lamp. A second branch carries current I to a motor. Then 5.0 = 2.0 + I, so I = 3.0 A. Trivial arithmetic, but sign discipline is the real content. If you guess a direction for an unknown current and the answer comes out negative, the current actually flows opposite to your guess, with that magnitude. Negative is information, not an error. Many students erase correct negative answers; do not.

## Loop rule: energy conservation

**Kirchhoff's loop rule** (voltage law): around any closed loop, the algebraic sum of voltage changes is zero. Reason: voltage is energy per charge. Carry a test charge around a loop back to its starting point; its potential energy must return to the starting value, so gains and losses cancel. Traversing a resistor in the direction of current, potential drops by IR: write −IR. Traversing against the current, potential rises: +IR. Traversing a source from − to +, potential rises by ε: write +ε. From + to −, −ε. Pick a traversal direction, apply signs mechanically, and the algebra does the thinking.

**Worked example 2 — one loop, two sources opposing.** A loop contains a 12 V battery, a 4.0 Ω resistor, and a 6.0 V battery connected opposing the first (positive terminals facing each other through the resistor), plus a 2.0 Ω resistor. Net EMF around the loop: 12 − 6.0 = 6.0 V. Total resistance 6.0 Ω. Current I = 6.0/6.0 = 1.0 A, in the direction the 12 V battery drives it. The 6.0 V battery is being charged by this current, absorbing power εI = 6.0 W, plus heating if it has internal resistance. Check with the loop rule clockwise: +12 − I(4.0) − 6.0 − I(2.0) = 12 − 4.0 − 6.0 − 2.0 = 0. Correct. This is the structure of jump-starting, charging, and any circuit where sources fight. The stronger source wins; the weaker one may be charged whether it likes it or not.

**Worked example 3 — voltage between two points.** In a series chain fed by 24 V: 2.0 Ω, then node A, then 4.0 Ω, then node B, then 6.0 Ω back to the source. Total R = 12 Ω, I = 2.0 A. Voltage from A to B is the drop across the 4.0 Ω resistor: 8.0 V, A positive relative to B. Voltage from B to the negative terminal: drop across 6.0 Ω, 12 V. The loop rule is also a path rule: voltage between two points is independent of the path you compute it along, as long as signs are right. If two paths disagree, you made an error. Use that as a check.

> **Misconception:** "Kirchhoff's rules are extra laws that sometimes override Ohm's law." No. They constrain different things. Ohm's law relates V and I for one component. Kirchhoff's rules relate the components to each other, from conservation of charge and energy. You always use both together. A circuit solution must satisfy every component law and both Kirchhoff rules simultaneously; that is what "solving a circuit" means.

## Setting up equations without drowning

Procedure for a circuit with unknown branch currents. One: label each branch current with an arrow; direction is a guess. Two: write junction equations; for n nodes you need n − 1 independent ones. Three: write loop equations for loops that each add a new branch; total independent equations must equal the number of unknown currents. Four: solve, then interpret signs. Five: check with power balance: total power supplied equals total power dissipated and stored. Power balance catches sign and arithmetic errors that equation-solving hides.

Ground, the reference node at 0 V, is a choice, not a physical requirement in a small circuit. Choosing ground fixes what "voltage at a node" means. In house wiring and electronics, ground also has safety and noise roles, Topic 8, but in circuit analysis it is first a reference. Changing the reference shifts all node voltages by a constant and changes no current. If a result depends on where you put ground, you made an error.

## Where the rules bend

The loop rule in this simple form assumes no changing magnetic flux through the loop except inside components like inductors, where it is accounted as a component voltage. In a rapidly changing field, the measured "voltage" between two points can depend on the path of the meter leads. That is Faraday's law, from the induction sprint, and it matters in power electronics and precision measurement. For DC steady circuits in this sprint, the simple rules are exact for the lumped-component model. Know the boundary; do not fear it.

## Calculation exercises

1. At a node, currents entering are 3.0 A and 1.5 A. Currents leaving are 2.0 A and an unknown I. Find I and state its direction relative to your assumption that it leaves.
2. A loop has a 9.0 V source, resistors 2.0 Ω and 4.0 Ω in series, and nothing else. Use the loop rule to find I, then each drop. Verify the sum.
3. A loop contains ε₁ = 15 V, ε₂ = 9.0 V opposing, and resistors 2.0 Ω and 1.0 Ω. Find I, its direction relative to ε₁, and the power absorbed or delivered by ε₂.
4. Series chain across 36 V: 3.0 Ω, node A, 6.0 Ω, node B, 9.0 Ω. Find I, V_A relative to the negative terminal, and V_B relative to the negative terminal. (Node order: source + , 3 Ω, A, 6 Ω, B, 9 Ω, source −.)
5. At a node, three branch currents are defined as leaving: I₁ = 4.0 A, I₂ = −1.0 A, I₃ unknown. Find I₃ and interpret the negative sign on I₂.
6. A rectangular loop: source 10 V, then clockwise a 5.0 Ω resistor carrying current I clockwise, then a second source of 4.0 V oriented to aid the first (traversed − to + clockwise), then a 5.0 Ω resistor. Write the loop equation and find I.
7. A junction feeds three parallel loads from a supply. Load currents are 2.0 A, 3.5 A, and 0.50 A. The supply cable has resistance 0.10 Ω in series with the combination and the source is 13.2 V ideal. Find supply current, cable drop, and voltage at the loads.
8. In a loop, traversing clockwise you meet: +ε₁, a drop of 8.0 V across a resistor, −ε₂ where ε₂ = 6.0 V, and a rise of 2.0 V across a resistor traversed against its current. Find ε₁. What does the 2.0 V rise tell you about that resistor's current direction relative to your traversal?

## Essay prompts

1. Derive both Kirchhoff rules from conservation laws in your own words. Which conservation law gives which rule, and what physical absurdity would follow if each rule failed?
2. A student solves a circuit and gets a negative branch current, then erases it as "impossible". Explain what the negative sign means and give a real circuit where a branch current genuinely flows opposite to the naive guess.
3. Ground is "just a reference" in analysis but a safety device in a house. Reconcile the two statements. What changes physically when a chassis is earthed, and what does not change in the circuit equations?

## Solutions

1. Entering total 4.5 A. Leaving: 2.0 + I = 4.5, so I = 2.5 A leaving, as assumed.
2. Loop: 9.0 − 2.0I − 4.0I = 0, so I = 1.5 A. Drops: 3.0 V and 6.0 V, sum 9.0 V.
3. Net EMF 15 − 9.0 = 6.0 V, total R = 3.0 Ω, I = 2.0 A in the direction ε₁ drives. ε₂ is charged: absorbs ε₂I = 18 W. Check power: ε₁ delivers 30 W; resistors dissipate I²(3.0) = 12 W; 18 + 12 = 30 W.
4. Total R = 18 Ω, I = 2.0 A. V_B is the drop across 9.0 Ω above the negative terminal: 18 V. V_A = drop across 6.0 Ω + 9.0 Ω = 2.0 × 15 = 30 V. Check from the top: 36 − drop across 3.0 Ω (6.0 V) = 30 V. Agrees.
5. Sum of leaving currents = 0: 4.0 − 1.0 + I₃ = 0, so I₃ = −3.0 A, meaning 3.0 A actually enters through branch 3. I₂ = −1.0 A leaving means 1.0 A actually enters through branch 2. Entering total 4.0 A, leaving 4.0 A. Balanced.
6. Clockwise: +10 − 5.0I + 4.0 − 5.0I = 0, so 14 = 10I, I = 1.4 A clockwise.
7. Supply current = 2.0 + 3.5 + 0.50 = 6.0 A. Cable drop = 6.0 × 0.10 = 0.60 V. Load voltage = 13.2 − 0.60 = 12.6 V.
8. Loop sum zero: ε₁ − 8.0 − 6.0 + 2.0 = 0, so ε₁ = 12 V. A rise traversing a resistor means you traversed against its current; its current flows counterclockwise relative to your clockwise traversal.

## Summary

The junction rule is charge conservation: currents entering a node sum to currents leaving. The loop rule is energy conservation: signed voltage changes around any closed loop sum to zero, with −IR traversing a resistor with its current and +ε traversing a source from − to +. Negative answers mean reversed direction. You can now set up equations for circuits that do not reduce to series and parallel, and check solutions by power balance. Forward: Topic 6 solves genuine multi-loop circuits and accounts for power and energy throughout (node em-circuits-dc).
