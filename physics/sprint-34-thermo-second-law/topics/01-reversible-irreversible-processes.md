# Topic 1 — Reversible and Irreversible Processes

A bicycle pump gets warm when you inflate a tyre quickly. Push the handle slowly, wait, let the air cool, and the same final pressure is reached with less wasted effort. Now let air rush out of the tyre through the valve. The tyre goes flat in seconds. To restore it you must do work with the pump; the escaping air will not spontaneously rush back in and lift the handle for you. Both directions conserve energy. Only one happens by itself. This sprint is about that one-way character of real processes, and about the ideal limit against which real machines are measured.

We keep the sign convention of the first law sprint: **Q** is heat flowing *into* the system, **W** is work done *by* the system, and ΔU = Q − W. A **system** is the part of the world we choose to track; everything else is the **surroundings**. A **reservoir** is a body so large that giving or taking the heats in our problem does not change its temperature measurably: the air of a room for a cup of coffee, a river for a small engine, the cold space inside a refrigerator for one cycle of its compressor, approximately.

## Equilibrium, quasi-static change, and the reversible ideal

A system is in **equilibrium** when its macroscopic variables — pressure, volume, temperature, composition — are uniform and no longer changing. A gas that has just been compressed fast is not in equilibrium: near the piston it is hotter and denser than near the far wall, and pressure and temperature are not single numbers for the whole gas. A **quasi-static** process is one carried out so slowly that the system passes through a sequence of states each arbitrarily close to equilibrium. "Slowly" means slow compared with the system's own relaxation: sound crossing the cylinder, heat diffusing across it, turbulence dying out. A piston moved over minutes in a small cylinder is quasi-static; the same piston slammed in a millisecond is not, even though the start and end states may be identical.

A **reversible process** is stronger than quasi-static. It is a process that can be run backwards so that both the system *and* the surroundings return exactly to their original states, with no other change anywhere. That requires quasi-static motion *and* the absence of every dissipative effect: no friction, no turbulence, no unrestrained expansion, no heat flow across a finite temperature difference, no mixing of different substances, no electrical resistance heating, no hysteresis. A reversible process is an ideal limit, like a frictionless plane in mechanics. No real process is exactly reversible. The concept is still the most useful tool in this sprint, for two reasons. First, it sets the best possible performance: no engine between two reservoirs can beat a reversible one. Second, entropy (Topic 5) is defined by computing along a reversible path, even when the real process was irreversible.

An **irreversible process** is any process that is not reversible: running it backwards would leave a net change in the surroundings, usually requiring extra work input that ends as extra heat dumped somewhere. Friction is the clearest case. Slide a block across a rough floor and its kinetic energy becomes internal energy of block and floor. Reverse the film: the floor cools slightly and the block spontaneously accelerates. Energy is conserved in the reversed film too. It never happens. Heat conduction is equally one-way: a hot pan on a cold bench equalises temperature; the bench never spontaneously gives heat back to make the pan hot and itself colder. Free expansion — gas rushing into a vacuum when a partition is removed — is irreversible even though no friction and no heat flow need be involved: the gas will not spontaneously gather back into half the container.

Notice what irreversibility is not. It is not about energy being lost; the first law already forbids that. It is about energy becoming *less available* for doing work, and about states that can be reached in one direction but not retraced without cost. A useful shop-floor test: if you reverse the process in your head and the reversed version looks absurd — exhaust gas un-burning into fuel and oxygen, a shattered cup reassembling, perfume un-mixing from room air — the forward process was irreversible.

> **Misconception:** "Slow means reversible." Slowness removes only one source of irreversibility, departure from equilibrium. A piston moved infinitely slowly against dry friction is still irreversible: friction converts work to heat in both directions, so the round trip leaves the surroundings warmer and poorer in work. Heat leaking slowly across a thick wall from hot to cold is also irreversible. Reversible requires slow *and* dissipation-free.

> **Misconception:** "Irreversible means we cannot return the system to its start state." We usually can. The tyre can be re-inflated, the gas re-compressed, the water re-frozen in a freezer. What cannot be done is restoring system *and* surroundings together for free. The freezer restores the water but dumps extra heat into the kitchen and consumes electrical work. The bill appears in the surroundings.

## Worked checks

**Check 1 — friction bookkeeping.** A 2.0 kg block slides at 3.0 m/s and friction stops it. Kinetic energy lost: (1/2)mv² = 0.5 × 2.0 × 9.0 = 9.0 J. That 9.0 J is now internal energy spread through block and floor. To restore the block to 3.0 m/s you must supply at least 9.0 J of work, and the floor stays warmer than before. Units: kg·m²/s² = J. Limiting case: on a frictionless floor the block never stops and no such bill exists; that is the reversible limit.

**Check 2 — quasi-static compression work.** One mole of ideal gas at 300 K is compressed isothermally and reversibly from 24 L to 12 L. Work done by the gas is W = nRT ln(V₂/V₁) = 1 × 8.314 × 300 × ln(0.5) = −1730 J, so 1730 J of work is done *on* the gas, and because ΔU = 0 for isothermal ideal gas, 1730 J of heat leaves to the reservoir. Run it backwards reversibly and every joule returns. Compress instead by dropping a heavy weight on the piston: the gas overshoots, sloshes, and settles at 12 L having absorbed more work, with the excess leaving as extra heat. Same end state for the gas, worse surroundings. That difference is exactly what entropy will measure.

**Check 3 — heat across a finite difference.** 1000 J flows from a body at 400 K to one at 300 K. Nothing in the first law objects to the reverse. Experience objects absolutely. If the same 1000 J flowed between bodies at 300.1 K and 300.0 K, the process would be nearly reversible: an infinitesimal change would reverse it. Irreversibility grows with the temperature gap driving the flow, a fact Topic 6 turns into a number: ΔS = Q(1/T_cold − 1/T_hot) = 1000 × (1/300 − 1/400) = 0.83 J/K of entropy created.

Practical engineering reads this topic as a list of loss mechanisms to hunt down: friction in bearings and seals, throttling through valves, turbulence in pipes, heat transfer across large temperature differences in heat exchangers, mixing streams at different temperatures, unrestrained expansion. Each one destroys some ability to get work from energy. Good design does not eliminate irreversibility — a machine with zero irreversibility would run infinitely slowly and do nothing per hour — it buys the least irreversibility for the money, size, and time available. That trade-off, power versus efficiency, returns in the appendix.

## Calculation exercises

1. A 5.0 kg block sliding at 4.0 m/s is stopped by friction. How much internal energy is created in block plus floor? What minimum work restores the original speed?
2. One mole of ideal gas at 350 K expands reversibly and isothermally from 10 L to 30 L. Find W (by the gas) and Q.
3. The same gas instead free-expands from 10 L to 30 L in an insulated rigid container. Find W, Q, ΔU, and the final temperature.
4. 2000 J of heat flows from a reservoir at 500 K to one at 250 K. Using ΔS = Q(1/T_cold − 1/T_hot) (derived in Topic 6), find the entropy created. Repeat for flow from 260 K to 250 K and compare.
5. A piston compresses gas quasi-statically but with friction force 20 N over a stroke of 0.30 m, in each direction. How much work is dissipated per round trip?
6. An engine takes in 5000 J of heat per cycle and does 1500 J of work. How much heat is rejected? If a salesman claims the same engine, run backwards with no other change, restores everything, what is wrong?
7. Estimate whether a process is quasi-static: a gas cylinder 0.20 m long, sound speed 340 m/s. How long does a pressure disturbance take to cross it? Is a piston stroke lasting 0.010 s quasi-static? A stroke lasting 10 s?
8. A waterfall drops 1000 kg of water per second through 20 m; all the potential energy becomes internal energy of the water (c = 4186 J/(kg·K)). Find the power dissipated and the temperature rise of the water.

## Essay prompts

1. Explain to a shopkeeper, without equations, why a refrigerator can restore cold water from warm water but cannot restore the kitchen to its earlier state. Where does the bill appear?
2. "If I just do everything very slowly, my machine will be reversible." Attack or defend this claim, naming at least two dissipation mechanisms that slowness does not remove.
3. Why is a reversible process useful if it can never be built? Give two distinct uses, one about limits on machines and one about calculation.

## Solutions

1. (1/2)(5.0)(16) = 40 J created as internal energy. Minimum restoring work 40 J, supplied from outside; the floor remains warmer, so surroundings are not restored.
2. W = nRT ln(3) = 8.314 × 350 × 1.099 = 3200 J done by the gas. ΔU = 0, so Q = +3200 J absorbed from the reservoir.
3. W = 0 (nothing to push against), Q = 0 (insulated), ΔU = 0, so T stays 350 K for an ideal gas. Same end state as exercise 2 for the gas, but no work obtained and no heat absorbed: the opportunity was thrown away. Irreversible.
4. 2000 × (1/250 − 1/500) = 2000 × 0.002 = 4.0 J/K. For 260 K to 250 K: 2000 × (1/250 − 1/260) = 2000 × 0.000154 = 0.31 J/K. Same heat, thirteen times less entropy created when the temperature gap is small. Near-reversible transfer needs near-equal temperatures.
5. Friction dissipates F·d = 20 × 0.30 = 6.0 J each way, 12 J per round trip, ending as heat. Slowness does not help; the sign of friction flips with direction, so it never gives the work back.
6. Rejected heat = 5000 − 1500 = 3500 J per cycle. The claim violates the second law (Topic 2): a real engine cycle cannot be exactly undone without net change elsewhere; friction and finite-temperature-difference heat flow guarantee extra cost.
7. Crossing time = 0.20/340 = 5.9 × 10⁻⁴ s. A 0.010 s stroke is about 17 crossing times: pressure roughly uniform, marginally quasi-static mechanically, though heat flow may still lag. A 10 s stroke is about 17,000 crossing times: safely quasi-static. Check: the criterion is a ratio of timescales, not an absolute speed.
8. Power = mgh per second = 1000 × 9.8 × 20 = 196,000 W ≈ 196 kW. Temperature rise: ΔT = gh/c = 9.8 × 20/4186 = 0.047 K. Large power, tiny temperature rise, because water's heat capacity is large. Joule's original waterfall estimate made the same point.

## Summary

Reversible means system and surroundings can both be restored exactly; it requires quasi-static change with zero dissipation, and is an ideal limit, not a buildable machine. Irreversibility — friction, turbulence, free expansion, heat flow across a finite temperature difference, mixing — never destroys energy, but destroys its availability for work and leaves the surroundings changed. You can now classify processes, spot dissipation mechanisms, and compute simple dissipation bills. Forward: Topic 2 states the second law precisely, in the Kelvin and Clausius forms that this one-way behaviour forces on us.
