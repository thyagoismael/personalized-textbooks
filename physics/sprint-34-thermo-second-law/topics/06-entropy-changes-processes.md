# Topic 6 — Entropy Changes in Real Processes

A blacksmith quenches a glowing horseshoe in a bucket of water. Steam hisses, the shoe cools to the water's temperature, and the bucket warms a little. Topic 5 gave the tool; this topic does the accounting for real, irreversible processes like this one, and shows that the total entropy change is always positive, by an amount that measures exactly how irreversible the process was. The method never changes: compute ΔS for each part along a reversible path between its actual endpoints, add the parts, and inspect the total.

**Heat conduction between two reservoirs.** Let Q flow from hot reservoir T_h to cold reservoir T_c (Topic 1, Check 3). The hot reservoir loses entropy Q/T_h; the cold gains Q/T_c. Total: ΔS_total = Q(1/T_c − 1/T_h), which is positive whenever T_h exceeds T_c. With Q = 1000 J, T_h = 400 K, T_c = 300 K: ΔS_total = 1000 × (1/300 − 1/400) = 0.83 J/K created. This is not entropy moved; it is entropy *generated* by the irreversibility. Engineers call the generated amount **entropy generation**, S_gen, and for any process ΔS_total = S_gen, with S_gen = 0 only in the reversible limit. Minimising S_gen for a given duty is a precise statement of good thermal design.

**Mixing two bodies.** Drop 1 kg of water at 350 K into 1 kg at 300 K, insulated overall. Final temperature 325 K (equal masses and heat capacities). Hot part: ΔS = mc ln(325/350) = 4186 × (−0.0741) = −310 J/K. Cold part: ΔS = 4186 × ln(325/300) = 4186 × 0.0800 = 335 J/K. Total: +25 J/K. The cold side gains more than the hot side loses, always, because ln is concave — the mathematics and the physics say the same thing. Note the final temperature is the arithmetic mean, but entropy cares about ratios, hence the asymmetry.

**Free expansion.** One mole of ideal gas free-expands isothermally (in effect) from V to 2V in an insulated rigid container: Q = 0, W = 0, ΔU = 0. The reversible path between the same endpoints is the isothermal expansion of Topic 5, giving ΔS = nR ln 2 = 5.76 J/K, all of it generated, since the surroundings exchange nothing. This is the cleanest proof that entropy is not Q/T with actual Q. It also quantifies the lost opportunity: reversibly, that expansion could have delivered W = TΔS = 300 × 5.76 = 1730 J of work at 300 K. Irreversibility destroyed 1730 J of work potential, and T₀ × S_gen (with T₀ the environment temperature) is the general formula for **destroyed exergy** — work potential destroyed — used in serious plant analysis.

**Friction and stirring.** A paddle wheel stirs 1 kg of water in an insulated tank, doing 4186 J of work, raising the temperature by 1 K, say from 300 K to 301 K. ΔS = mc ln(301/300) = 4186 × 0.00333 = 13.9 J/K, all generated. Work, which carries no entropy, was degraded into internal energy, which does. Every friction loss, every throttling valve, every electrical resistance does the same degradation. Conversely, work input is the only way to *reduce* a system's entropy without exporting heat — and even then the surroundings pay.

**Throttling** deserves a mention because every refrigerator and air conditioner uses it: fluid squeezes through a narrow valve, pressure drops, no work is extracted, enthalpy is roughly constant, entropy rises. A turbine would extract work from the same pressure drop; the valve throws that work away for cheapness and simplicity. The entropy generated in the valve is the receipt for the thrown-away work.

> **Misconception:** "If ΔS_total is positive, something must have gone wrong; good processes keep it zero." Only reversible processes keep it zero, and they take forever. Every real process generates entropy. The engineering question is never "zero or not" but "how much, where, and was it worth it." A process generating far more entropy than a competitor for the same duty is wasting work potential, and S_gen tells you how much, in joules via T₀S_gen.

> **Misconception:** "Entropy generation is just heat loss by another name." A well-insulated throttling valve loses no heat at all and still generates entropy and destroys work potential. Heat loss is an energy leak; entropy generation is a quality degradation. Plants can be perfectly insulated and still wasteful.

## Worked checks

**Check 1 — quenching the horseshoe.** Simplify: 1 kg of iron (c = 450 J/(kg·K)) at 800 K dropped into 10 kg of water (c = 4186) at 300 K, insulated. Energy balance: 450 × (800 − T_f) = 41,860 × (T_f − 300), giving T_f = 305.3 K. Iron: ΔS = 450 ln(305.3/800) = 450 × (−0.963) = −433 J/K. Water: ΔS = 41,860 ln(305.3/300) = 41,860 × 0.0175 = 733 J/K. Total: +300 J/K generated. The shoe's large entropy decrease is outweighed by the water's increase. Reversing this — water cooling below 300 K while the shoe reheats to 800 K — would require ΔS_total = −300 J/K, which the second law forbids. That number is the precise size of the impossibility.

**Check 2 — heat exchanger trade-off.** Transferring 10 kW from a stream at 400 K to one at 300 K generates entropy at rate 10,000 × (1/300 − 1/400) = 8.33 W/K, destroying work potential at T₀ = 300 K of 2500 W. Halving the temperature gap (400 K to 350 K) cuts generation to 10,000 × (1/350 − 1/400) = 3.57 W/K. But a smaller gap needs a larger exchanger area for the same duty, costing money and space. Entropy generation turns "bigger exchanger versus wasted potential" into arithmetic.

**Check 3 — compression with cooling.** Compress 1 mol of ideal gas isothermally at 300 K from 2V to V, but irreversibly, using 2000 J of work input instead of the reversible 1730 J. Gas: ΔS = nR ln(1/2) = −5.76 J/K (state function, path-independent). Heat rejected to reservoir: by first law, Q_out = W_in = 2000 J (ΔU = 0), so reservoir ΔS = +2000/300 = 6.67 J/K. Total generated: 6.67 − 5.76 = 0.90 J/K. The extra 270 J of work became extra heat; 270/300 = 0.90 J/K. Every account reconciles. If your entropy accounting does not reconcile like this, an arithmetic or sign error is hiding somewhere.

Sign discipline is the main practical skill: ΔS for a part is positive if its temperature or volume (for gas) rises, negative if they fall, computed by reversible formulas; S_gen is the total, never negative. Do the parts separately, then add. Never guess the total's sign from one part.

## Calculation exercises

1. 5000 J flows from a reservoir at 600 K to one at 300 K. Find ΔS of each and S_gen. Work potential destroyed if T₀ = 300 K?
2. 2 kg of water at 360 K mixes adiabatically with 2 kg at 300 K. Find final T, ΔS of each part, and total.
3. One mole of ideal gas free-expands from 10 L to 40 L at 300 K. Find ΔS and the work that a reversible expansion would have delivered.
4. A 0.50 kg block of copper (c = 385 J/(kg·K)) at 400 K is dropped into 2.0 kg of water at 300 K, insulated. Find T_f and total ΔS. (Water c = 4186.)
5. An insulated tank of 5 kg water at 300 K is stirred with 10,000 J of paddle work. Find final T and ΔS generated.
6. Heat is transferred at 20 kW across a gap from 500 K to 450 K. Find the entropy generation rate and destroyed work potential rate at T₀ = 300 K. Repeat for a gap from 500 K to 300 K and compare.
7. A gas is compressed isothermally at 350 K from V to V/4, 1 mol, irreversibly with work input 4500 J. Find ΔS_gas, heat rejected, ΔS_reservoir, S_gen. (Reversible work would be nRT ln 4.)
8. Ice melting irreversibly: 1 kg of ice at 273.15 K melts in a room at 300 K, absorbing 334,000 J from the room. Find ΔS_ice/water, ΔS_room, and S_gen. Compare with reversible melting using a reservoir at 273.15 K.

## Essay prompts

1. Explain the reversible-path method to a sceptic who says inventing a path you did not take is cheating. Use free expansion as your example.
2. A plant manager says: "Our process is fully insulated, so it wastes nothing." Use throttling and entropy generation to explain what insulation does and does not guarantee.
3. Where in a refrigerator does entropy generation occur, part by part? For each location, say what design change would reduce it and what that change costs.

## Solutions

1. Hot: −5000/600 = −8.33 J/K. Cold: +5000/300 = 16.67 J/K. S_gen = 8.33 J/K. Destroyed work potential = 300 × 8.33 = 2500 J, half the heat transferred — heat degraded from 600 K to 300 K loses half its work value, matching Carnot.
2. T_f = 330 K. Hot part: 2 × 4186 × ln(330/360) = 8372 × (−0.0870) = −729 J/K. Cold part: 8372 × ln(330/300) = 8372 × 0.0953 = 798 J/K. Total +69 J/K.
3. ΔS = nR ln 4 = 11.5 J/K. Reversible work = TΔS = 300 × 11.5 = 3460 J, all destroyed by free expansion.
4. Energy: 0.5 × 385 × (400 − T_f) = 2.0 × 4186 × (T_f − 300). 192.5(400 − T_f) = 8372(T_f − 300), so T_f = 302.2 K. Copper: 192.5 ln(302.2/400) = 192.5 × (−0.280) = −53.9 J/K. Water: 8372 ln(302.2/300) = 8372 × 0.00731 = 61.2 J/K. Total +7.3 J/K.
5. ΔT = 10,000/(5 × 4186) = 0.478 K, T_f = 300.48 K. ΔS = 5 × 4186 × ln(300.48/300) = 20,930 × 0.00159 = 33.3 J/K generated. Check: approximately W/T = 10,000/300 = 33.3 J/K. Work degraded at temperature T generates about W/T of entropy.
6. Gap 500 to 450: rate = 20,000 × (1/450 − 1/500) = 20,000 × 0.000222 = 4.44 W/K; destroyed potential = 300 × 4.44 = 1330 W. Gap 500 to 300: 20,000 × (1/300 − 1/500) = 26.7 W/K; destroyed = 8000 W. Six times worse for the larger gap, same heat duty.
7. ΔS_gas = nR ln(1/4) = −11.5 J/K. ΔU = 0, so heat rejected = 4500 J. ΔS_reservoir = 4500/350 = 12.86 J/K. S_gen = 12.86 − 11.53 = 1.33 J/K. Reversible work = 8.314 × 350 × 1.386 = 4030 J; excess 470 J; 470/350 = 1.34 J/K. Reconciles.
8. ΔS_melting = +334,000/273.15 = +1223 J/K. ΔS_room = −334,000/300 = −1113 J/K. S_gen = +110 J/K. Reversible melting from a 273.15 K reservoir: reservoir ΔS = −1223 J/K, total zero. Melting in a warm room generates 110 J/K because heat crossed a 27 K gap.

## Summary

Entropy generation S_gen is the total entropy change of system plus surroundings: zero only reversibly, positive for every real process, and T₀S_gen is the work potential destroyed. Compute each part's ΔS by reversible formulas between its real endpoints, then add. Heat conduction, mixing, free expansion, friction, stirring, and throttling all generate entropy by identifiable amounts. You can now audit a process and locate its irreversibility in joules. Forward: Topic 7 states the second law as ΔS_universe ≥ 0 and examines, carefully, what it does and does not say about time and the cosmos.
