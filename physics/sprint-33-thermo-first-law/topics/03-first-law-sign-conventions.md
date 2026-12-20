# Topic 3 — The First Law and Sign Conventions

In the 1840s James Joule hung falling weights on a paddle wheel inside an insulated water tank and measured, over and over, how much mechanical work it took to warm the water by one degree. The ratio never changed: a fixed amount of work always produced the same temperature rise. Heat was not a fluid being squeezed out of the water, as many then believed. Heat and work were two currencies for the same thing, energy, at a fixed exchange rate. The first law of thermodynamics is that discovery, stated as accounting.

**The first law:** the change in internal energy of a system equals heat transferred into the system minus work done by the system.

$$ΔU = Q − W$$

with the sprint convention, repeated because everything depends on it: **Q positive into the system, W positive done by the system** (expansion). U is a state function (Topic 1); Q and W are path quantities (Topic 2); the equation says their difference is not.

## Reading the equation

Think of U as a bank balance. Q is deposits from the surroundings when heat flows in, withdrawals when it flows out (Q negative). W is money the system spends pushing pistons; when the surroundings compress the gas, W is negative, which means the system receives a deposit, since subtracting a negative adds. Every term is in joules. There are no other entries: if energy crosses the boundary as heat or work, it appears; if it does not cross, U cannot change. That is energy conservation, applied to systems whose insides are too complicated to track molecule by molecule.

Four sign combinations cover most of life. Heating at constant volume: Q positive, W = 0, ΔU positive — the bottle in the sun. Expansion with heat inflow: both Q and W positive; ΔU is whichever wins — a steam engine cylinder. Compression with cooling: W negative, Q negative — a refrigerator compressor squeezing gas that then dumps heat. Adiabatic expansion (Topic 6): Q = 0, W positive, ΔU negative — the gas pays for its own expansion out of internal energy and cools.

The other convention, common in chemistry, defines W_on, work done on the system, and writes ΔU = Q + W_on. Since W_on = −W, the physics is identical. Trouble starts only when a formula is copied from one convention into a calculation using the other. Defence: before using any borrowed formula, test it on expansion. In this sprint, expansion must give W positive. If the borrowed formula gives negative work for expansion, it is written in the other convention; flip its sign or translate. Ten seconds of testing beats an hour of debugging signs.

> **Misconception:** "The first law says energy is conserved, so a cyclic engine can convert all the heat it absorbs into work, as long as the books balance." The books do balance for that imaginary engine: ΔU = 0 over a cycle, Q_in = W_out. The first law permits it. It is the second law (next sprint) that forbids it. Knowing which law forbids what is not pedantry; it tells you where to look when a claimed invention fails. A perpetual-motion machine of the first kind creates energy and violates this law. One of the second kind merely converts heat fully to work in a cycle, obeys this law, and is still impossible.

## Cycles and the first law

Over any complete cycle the system returns to its starting state, so ΔU = 0 exactly, and the first law collapses to

$$Q_net = W_net$$

Net heat absorbed equals net work done by the system. For a clockwise p–V loop (Topic 2), W_net is the enclosed area, positive, so the engine must absorb net heat: it takes in more heat on the hot part of the cycle than it rejects on the cold part, and the difference leaves as work. For a counterclockwise loop, W_net is negative: net work is done on the system and net heat is expelled. That is a refrigerator or heat pump. No cycle creates or destroys energy; it only moves and converts it. When someone shows you an engine diagram, the first audit is always: does Q_net equal the enclosed area? If not, the diagram is lying.

## Worked checks

**Check 1.** A gas absorbs Q = +500 J of heat and does W = +200 J of work expanding. ΔU = 500 − 200 = +300 J. For 1 mol of diatomic gas that is ΔT = ΔU/(nCv) = 300/20.79 ≈ 14 K. Check plausibility: most of the heat stayed inside, temperature rose modestly. If instead the gas had done 700 J of work while absorbing 500 J, ΔU = −200 J and it would cool by about 10 K while expanding — possible, and exactly what happens in Topic 6 with no heat at all.

**Check 2.** A gas is compressed, surroundings doing 400 J of work on it, while 150 J of heat leaks out. Translate first: W = −400 J (done by gas is negative), Q = −150 J. ΔU = Q − W = −150 − (−400) = +250 J. The gas warms despite losing heat, because compression pumped in more than leaked out. This is why a bicycle pump barrel warms in your hands. The classic student error is ΔU = −150 − 400; the translation step, writing signs before substituting, prevents it.

**Check 3.** An engine cycle absorbs 3000 J from a hot source and rejects 2100 J to a cold sink. Q_net = 3000 − 2100 = +900 J, so W_net = 900 J per cycle. Efficiency, previewed properly in Topic 8, is 900/3000 = 30 percent. Note the rejected 2100 J is not an engineering failure to be designed away to zero; the second law will show some rejection is mandatory.

A note on what counts as work: boundary work ∫p dV is one kind. Electrical work (a resistor inside the system, a battery being charged), shaft work (a stirrer, Joule's paddle), and surface work all cross boundaries too. The first law does not care about the kind; W is total work done by the system in all forms. Joule's experiment was precisely the statement that paddle work and heat are interchangeable entries in one ledger.

## Exercises — calculation

1. Q = +1200 J, W = +450 J. Find ΔU.
2. Q = −300 J, W = −800 J. Find ΔU and say in words what happened.
3. A gas expands doing 900 J of work and its internal energy falls by 250 J. Find Q, with sign, and interpret.
4. A rigid tank of gas is heated with 2000 J; no work is done. Find ΔU. If n = 2 mol diatomic, find ΔT.
5. A cycle absorbs 5000 J and rejects 3800 J. Find W_net. If the cycle repeats 20 times per second, find power output.
6. A refrigerator cycle has 600 J of work done on it per cycle and expels 2600 J of heat to the kitchen. How much heat does it extract from its interior per cycle? Use Q_net = W_net with signs.
7. Translate: a chemistry text says for some process ΔU = +100 J, Q = +350 J, W_on = −250 J. Give W in this sprint's convention and verify ΔU = Q − W.
8. An insulated (Q = 0) gas is compressed with 700 J of work done on it. Find ΔU and ΔT for 1 mol of monatomic gas.

## Exercises — essay

1. Explain Joule's paddle-wheel result to a sceptic who believes heat is a fluid contained in bodies. What exactly did the fixed ratio prove?
2. An inventor claims a cyclic engine absorbing 1000 J and producing 1000 J of work, rejecting nothing. Which law does it violate, if any? What measurement would you demand, and what do you expect to find?
3. Why is writing the sign convention down before calculating a professional habit rather than a student crutch? Give an example where two correct engineers, using different conventions, could each think the other made an error.

## Solutions to calculation exercises

1. ΔU = 1200 − 450 = +750 J.
2. ΔU = −300 − (−800) = +500 J. The gas was compressed (800 J in as work) and lost 300 J as heat; net gain 500 J, so it warmed.
3. Q = ΔU + W = −250 + 900 = +650 J. Heat flowed in, but not enough to cover the work output; the gas paid the rest from internal energy and cooled.
4. W = 0, so ΔU = +2000 J. ΔT = 2000/(2 × 20.79) ≈ 48 K.
5. W_net = Q_net = 5000 − 3800 = 1200 J per cycle. Power = 1200 × 20 = 24,000 W = 24 kW.
6. W_net = −600 J (work done by system negative). Q_net = −600 J. Heat in from interior Q_in plus heat out to kitchen (−2600 J) equals −600, so Q_in = +2000 J extracted per cycle. Note 2000 + 600 = 2600: the kitchen receives the extracted heat plus the work input. Energy conserved, kitchen warmed.
7. W = −W_on = +250 J (expansion). Q − W = 350 − 250 = +100 J. Matches.
8. W = −700 J, Q = 0, ΔU = 0 − (−700) = +700 J. ΔT = 700/12.47 ≈ 56 K.

## Summary

First law: ΔU = Q − W, Q positive into the system, W positive done by the system. The chemistry form ΔU = Q + W_on is the same law with W_on = −W; test borrowed formulas on expansion. Over a cycle ΔU = 0 and Q_net = W_net, the enclosed p–V area. Translate signs into words before substituting numbers.

**What you can now do:** audit any process or cycle for energy conservation; handle all four sign combinations; convert between conventions without error; distinguish first-law from second-law impossibility.

**Forward:** Topics 4–6 apply the law to the four standard processes. Thermo-second-law adds the direction rule this law lacks.
