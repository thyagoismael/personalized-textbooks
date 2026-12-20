# 5. Gravitational and Elastic Potential Energy

Two stored-energy formulas will carry almost all of practical mechanics: mgh for height, and (1/2)kx² for a stretched spring. A water tank on a tower, a raised counterweight, a compressed bumper spring, a drawn bow — each is one of these two. This topic derives both from Topic 4's definition, states their limits, and drills the reference-level and sign discipline that makes them safe to use.

## Gravitational potential energy near Earth

Gravity near Earth's surface is nearly constant: force mg downward. Raise a mass m by height h and gravity does work −mgh, so by ΔU = −W,

U_gravity = mgh + constant.

Choose the constant by choosing where h = 0: floor, ground, tabletop, lowest point of a swing. With h measured upward from that reference, U = mgh. Below the reference, h and U are negative — allowed and harmless, because only differences matter. A mass at the bottom of a 3 m pit with ground as reference has U = −3mg relative to ground; lifting it to ground level still costs ΔU = +3mg. Negative potential energy is not negative energy in any alarming sense; it is bookkeeping relative to a chosen zero.

Limits: mgh assumes g constant, fine for heights tiny compared with Earth's radius (6371 km). For satellites and interplanetary work, gravity weakens with distance and U = −GMm/r (Topic: gravitation, mech-gravitation). Note the family resemblance: mgh is the local, linear approximation to that curve. Using mgh for a rocket to orbit would be a modelling error, not an arithmetic one.

Worked check: a 10 kg sack raised 3 m: ΔU = 10 × 9.8 × 3 = 294 J, whether lifted straight, ramped, or carried up stairs (Topic 4). If raised at constant speed, your work is +294 J and gravity's is −294 J, net zero, ΔK = 0 — consistent with Topic 3. If instead it falls 3 m from rest, ΔU = −294 J and, with no other work, it lands with K = 294 J, speed v = √(2×294/10) = √58.8 ≈ 7.67 m/s. Height trades against speed at a rate set by g alone; mass cancels in the speed, a fact Topic 6 exploits.

## Elastic potential energy

An ideal spring obeys Hooke's law, F = −kx, x from equilibrium (unstretched) length. Topic 2 integrated the stretching work: stored energy

U_spring = (1/2) k x²,

with U = 0 at equilibrium — here the reference is not arbitrary in practice, because x = 0 is physically special (force zero). Compression counts the same as stretch: x enters squared, so x = −0.2 m stores as much as x = +0.2 m. That symmetry is why bumpers, buffers, and suspension springs absorb energy in either direction of travel.

Numbers: k = 400 N/m, x = 0.20 m gives U = 0.5 × 400 × 0.04 = 8 J, and the spring force at that stretch is kx = 80 N. Doubling x to 0.40 m quadruples U to 32 J and doubles force to 160 N. Real springs deviate from Hooke's law when stretched too far (yield, permanent set) or compressed until coils touch; (1/2)kx² is the ideal-spring model, valid in the elastic range. Engineers specify that range; exceeding it is how springs fail.

Stretching further from an already stretched state costs the difference: from x₁ to x₂, ΔU = (1/2)k(x₂² − x₁²), not (1/2)k(x₂ − x₁)². From 0.10 m to 0.30 m with k = 200 N/m: ΔU = 100 × (0.09 − 0.01) = 8 J, whereas the naive (1/2)k(0.20)² = 4 J undercounts by half. The spring was already pulling hard at the start of that stretch; you pay for the force throughout, not just the extra distance. This is the most common spring-energy error; the difference-of-squares form prevents it.

## Springs under gravity: shifted equilibrium

Hang a mass m on a vertical spring. It settles where spring force balances weight: k x_eq = mg, so x_eq = mg/k. For m = 4 kg, k = 400 N/m: x_eq = 39.2/400 = 0.098 m, about 10 cm. Oscillations about that point behave as if gravity were absent, with potential (1/2)k(x − x_eq)² plus a constant — gravity shifts the equilibrium but does not change the stiffness or, later, the oscillation frequency. Vehicle suspension is this calculation with wheels: static deflection under load sets ride height, and a softer spring (smaller k) sags more. If a 400 kg corner of a car sits on a spring and sags 0.10 m, k ≈ mg/x = 400 × 9.8/0.10 ≈ 39,200 N/m. That order of magnitude — tens of kN/m — is a useful sanity anchor for suspension problems.

> **Misconception:** "U = mgh means a higher object always has more energy, and U = (1/2)kx² means a spring's energy depends on how far you moved it." Both halves need the reference discipline. mgh comparisons are meaningless unless both heights share one reference; shift the reference and both values shift together, differences intact. Spring energy depends on displacement from equilibrium, squared — moving from x = 0.3 to x = 0.1 releases energy even though you "moved it 0.2," and moving from −0.1 to +0.1 changes U not at all. State your reference and your x-origin every time; most sign errors die there.

## Combining potentials

When several conservative forces act, potential energies add: U_total = mgh + (1/2)kx² + … . A mass on a vertical spring has both; a pendulum bob on an elastic cord has both. Topic 6 adds kinetic energy to the sum and asks when the total is constant. The discipline is inventory: list every conservative force, assign its U with a stated reference, list every non-conservative force separately for Topic 7. Missing an inventory item is the dominant failure mode of energy methods — not calculus, not algebra.

## Stored energy densities and practical magnitudes

How much energy do these stores actually hold? Water raised 10 m stores mgh per kilogram = 98 J/kg; a cubic metre (1000 kg) stores 98 kJ, about 0.027 kWh. Pumped-storage plants therefore need enormous reservoirs and height differences to store grid-scale energy — the physics is sound, the density is low. A steel spring stores far less per kilogram before yielding, of order hundreds of joules per kilogram in good designs, which is why springs serve for brief, precise energy release (valves, clocks, launchers) rather than bulk storage. Compressed gas and flywheels do better; chemical fuels dwarf all of them, at tens of megajoules per kilogram. These magnitudes explain technology choices: gravity storage where geography gives height and volume cheaply, springs where cycle life and precision matter, chemistry where energy density dominates. When someone proposes storing a household's daily electricity (say 10 kWh = 36 MJ) in a raised mass or a spring, mgh and (1/2)kx² let you test the claim in one line — 36 MJ needs 1000 kg raised 3670 m, or a spring of k = 10⁶ N/m stretched 8.5 m. Order-of-magnitude refutation is a core engineering skill, and these two formulas are its simplest instruments.

## Exercises

1. Potential energy (relative to ground) of a 10 kg mass 3 m up. And 2 m below ground level in a pit, same reference?
2. A 2 kg mass drops 4 m. ΔU_gravity and work done by gravity?
3. Spring k = 300 N/m stretched 0.10 m from equilibrium. Stored energy and spring force?
4. Same spring compressed 0.20 m. Stored energy? Sign of x matter?
5. Spring k = 200 N/m stretched from x = 0.10 m to x = 0.30 m. ΔU? Compare with (1/2)k(0.20)².
6. A 4 kg mass hangs on a k = 400 N/m spring. Equilibrium stretch?
7. Lift a 20 kg crate 1.5 m at constant speed. Work by you, work by gravity, ΔU, ΔK.
8. Two springs in parallel, k₁ = 100 N/m and k₂ = 300 N/m, both stretched 0.20 m. Total stored energy? Equivalent single k?

## Solutions

1. U = mgh = 10 × 9.8 × 3 = 294 J. In the pit h = −2 m: U = −196 J relative to ground. Difference between the two positions: 490 J.
2. ΔU = −mgh = −2 × 9.8 × 4 = −78.4 J. Gravity's work W = −ΔU = +78.4 J.
3. U = 0.5 × 300 × 0.01 = 1.5 J. Force magnitude kx = 30 N.
4. U = 0.5 × 300 × 0.04 = 6 J. Sign of x irrelevant; squared.
5. ΔU = 100 × (0.09 − 0.01) = 8 J. The naive form gives 4 J — wrong, as warned.
6. x_eq = mg/k = 39.2/400 = 0.098 m ≈ 9.8 cm.
7. Your work +mgh = +294 J; gravity −294 J; ΔU = +294 J; ΔK = 0 (constant speed). Net work zero, consistent.
8. U = 0.5(100)(0.04) + 0.5(300)(0.04) = 2 + 6 = 8 J. Parallel springs add: k_eq = 400 N/m, and 0.5 × 400 × 0.04 = 8 J. Agrees.

## Essay prompts

1. Explain to a shopkeeper why a water tank on a tower stores energy, how much (per cubic metre per metre of height), and why the choice of ground level as zero does not change what the water can do.
2. A spring stretched from 0.1 m to 0.3 m gains more energy than one stretched from 0 to 0.2 m, same spring. Explain physically, without formulas first, then with them.
3. Where does mgh stop being a good model, and what replaces it? What physical fact about gravity does the replacement capture that mgh hides?

## Summary

Near Earth, U_gravity = mgh with a freely chosen reference; negative values are fine. For an ideal spring, U = (1/2)kx² with x from equilibrium, compression equal to stretch, and changes given by difference of squares. A hanging mass shifts spring equilibrium by mg/k. Potentials from several conservative forces add.

What you can now do: compute gravitational and elastic potential energies and changes, handle references and signs, and find static spring deflections.

Forward link: Topic 6 adds K to U and gets conservation of mechanical energy; gravitation (mech-gravitation) replaces mgh with −GMm/r.
