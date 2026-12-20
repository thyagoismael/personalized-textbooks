# Topic 3 — The Carnot Cycle

In 1824 Sadi Carnot, a French engineer, asked a question no one had answered: what is the maximum efficiency any heat engine can have, given a hot source and a cold sink? His answer, reached before the first law was even clearly stated, is still the ceiling for every steam turbine, diesel, and gas plant on Earth. The engine that achieves it is an idealised cycle of four reversible steps. It cannot be built exactly — reversible means infinitely slow — but every real engine is graded against it, the way a real bridge is graded against the loads physics allows.

A **Carnot cycle** for a gas in a cylinder with a movable piston consists of four reversible steps between a hot reservoir at T_h and a cold reservoir at T_c:

- **A to B, isothermal expansion at T_h.** The cylinder sits on the hot reservoir. The gas expands slowly, absorbing heat Q_h, doing work. Temperature constant, so for an ideal gas ΔU = 0 and Q_h equals the work done.
- **B to C, adiabatic expansion.** The cylinder is insulated. The gas expands further, doing work at the expense of its internal energy, cooling from T_h to T_c. No heat flows: Q = 0. **Adiabatic** means exactly that, no heat exchange.
- **C to D, isothermal compression at T_c.** The cylinder sits on the cold reservoir. Work is done on the gas, and heat Q_c is rejected to the cold reservoir, keeping temperature at T_c.
- **D to A, adiabatic compression.** Insulated again; compression warms the gas from T_c back to T_h, closing the cycle.

On a pressure–volume diagram the cycle is a closed loop; the enclosed area is the net work per cycle, W = Q_h − Q_c. Run backwards, the same loop is a Carnot refrigerator or heat pump, the most efficient possible.

## Efficiency of the Carnot engine

For the isothermal steps with n moles of ideal gas, Q_h = nRT_h ln(V_B/V_A) and Q_c = nRT_c ln(V_C/V_D) (magnitudes). For the adiabatic steps, TV^(γ−1) is constant, where γ = C_p/C_v is the heat-capacity ratio from the first-law sprint. Applying that to B to C and D to A gives V_B/V_A = V_C/V_D: the two volume ratios are equal, so the logarithms cancel in the ratio Q_c/Q_h, leaving the clean result

$$Q_c/Q_h = T_c/T_h, \qquad \eta_{Carnot} = 1 - T_c/T_h$$

with temperatures in kelvin, always. This is the most important formula in thermal engineering. Efficiency depends only on the two reservoir temperatures — not on the working substance, not on the size, not on cleverness. Steam, air, helium, or a magnetic material: a reversible engine between 600 K and 300 K has η = 0.50, and no engine of any kind between those reservoirs can exceed 0.50. That last claim is **Carnot's theorem**, proved by the coupling trick of Topic 2: if an engine beat Carnot, run a Carnot refrigerator backwards using part of its work and the combination would violate the Clausius statement. A corollary: all reversible engines between the same two reservoirs have the same efficiency. If one were better, coupling it to the other reversed would again break the law.

Read the formula as an engineer. To raise efficiency, raise T_h or lower T_c. T_c is usually set by the environment — river water, air, about 300 K — and cannot go much lower without spending work. So the whole history of power generation is a push for higher T_h: hotter steam, hotter turbine inlet gas, limited by materials that soften, creep, and oxidise. A steam plant with steam at 850 K rejecting at 300 K has a Carnot ceiling of 1 − 300/850 = 0.65; achieving 0.42 is respectable. A car engine's gas peaks near 2500 K in combustion but rejects heat over a range of temperatures, so its effective ceiling is lower than the naive 1 − 300/2500 = 0.88; real efficiency near 0.30 reflects irreversibilities plus that averaging. The formula also explains why waste heat at low temperature is nearly worthless: heat at 320 K with a 300 K sink has a Carnot ceiling of 1 − 300/320 = 0.0625. Recovering it as work is fighting for 6% at best, which is why low-grade waste heat is used for heating, if at all, not for power.

> **Misconception:** "Use Celsius, it is just a ratio." With T_h = 327 °C (600 K) and T_c = 27 °C (300 K), the Celsius calculation 1 − 27/327 = 0.92 is nonsense; the correct value is 0.50. The kelvin scale has a true zero (Topic 4), and only absolute temperature may enter thermodynamic formulas. This single error inflates every efficiency estimate it touches.

> **Misconception:** "A Carnot engine is the design goal; build one and you are done." A reversible engine runs infinitely slowly, so its power output is zero. Real design trades efficiency against power, size, and cost: a slightly irreversible engine that delivers megawatts beats a perfect engine that delivers nothing. Carnot gives the ceiling and the grading scale, not the blueprint.

## Worked checks

**Check 1 — power station ceiling.** Steam at 800 K, condenser at 300 K: η_Carnot = 1 − 300/800 = 0.625. A real plant at 0.40 is at 64% of the ceiling. The remaining gap is irreversibility: friction, finite temperature differences in the boiler and condenser, throttling, turbulence. Units check: kelvin over kelvin, dimensionless, as efficiency must be.

**Check 2 — refrigerator ceiling.** A fridge interior at 275 K, kitchen at 305 K. Reversed Carnot COP = T_c/(T_h − T_c) = 275/30 = 9.2. A real fridge COP near 2–3 is far below, because compressors, throttling valves, and heat exchangers with finite temperature gaps are strongly irreversible. The ceiling is generous when the temperature lift is small; that is why moving heat across a small gap is cheap in principle.

**Check 3 — heat pump in winter.** Outside 273 K, inside 293 K. Heating COP ceiling = T_h/(T_h − T_c) = 293/20 = 14.7. Real heat pumps achieve 3–4 in mild weather, falling as it gets colder outside, exactly as the formula's denominator grows. Even so, COP 3 beats resistance heating's effective 1 by a factor of three.

**Check 4 — cycle numbers.** One mole of ideal gas, T_h = 600 K, T_c = 300 K, isothermal expansion ratio V_B/V_A = 2. Q_h = RT_h ln 2 = 8.314 × 600 × 0.693 = 3460 J. Q_c = Q_h × T_c/T_h = 1730 J. W = 1730 J, η = 0.50. Every number is consistent with both the first law and the Carnot ratio; if a proposed cycle's numbers fail either check, it is wrong or impossible.

The Carnot cycle also defines what "temperature" means at the deepest level. Because Q_c/Q_h for a reversible engine depends only on the reservoirs, that ratio can *define* the ratio of absolute temperatures. Topic 4 takes that step.

## Calculation exercises

1. Find the Carnot efficiency between 900 K and 300 K; between 400 K and 300 K; between 310 K and 300 K. Comment on low-grade heat.
2. An engine operates between 700 K and 350 K, absorbing 2000 J per cycle. Find the maximum work per cycle and minimum rejected heat. A real version does 700 J of work; what fraction of the Carnot ceiling is that?
3. A Carnot refrigerator works between 260 K and 300 K. Find its COP. How much work extracts 800 J from the cold space, and how much heat is dumped?
4. A heat pump maintains a house at 295 K with outside air at 275 K, delivering 10 kW of heat. Find the Carnot COP and minimum electrical power. A real unit draws 3.0 kW; find its actual COP.
5. One mole of ideal gas runs a Carnot cycle between 500 K and 250 K with V_B/V_A = 3. Find Q_h, Q_c, W, η.
6. A power plant must reject heat to a river at 290 K and wants a Carnot ceiling of at least 0.60. What minimum steam temperature is required?
7. An inventor claims an engine between 600 K and 300 K with η = 0.55, absorbing 1000 J and rejecting 450 J per cycle. Show it violates the second law by coupling it to a Carnot refrigerator that restores the cold reservoir. (Compute the work the Carnot fridge needs to extract 450 J at 300 K and dump to 600 K.)
8. Ocean thermal energy: surface water 300 K, deep water 280 K. Find the Carnot efficiency. If a plant absorbs 100 MW of heat from surface water, what is the maximum power, and why are such plants marginal?

## Essay prompts

1. Prove Carnot's theorem in words: assume an engine more efficient than Carnot between the same reservoirs, couple it to a reversed Carnot engine, and show a second-law violation. State exactly what cancels.
2. Why has power engineering pushed mainly for higher hot-side temperatures rather than lower cold-side temperatures? Discuss environmental limits and materials limits.
3. "Efficiency is all that matters; the closer to Carnot, the better the engine." Attack this using power output, size, and cost. When is a less efficient engine the right choice?

## Solutions

1. 1 − 300/900 = 0.667. 1 − 300/400 = 0.25. 1 − 300/310 = 0.032. Heat barely above ambient can yield at most about 3% as work; low-grade heat is nearly worthless for power, however much of it there is.
2. η_Carnot = 1 − 350/700 = 0.50. Maximum work = 1000 J, minimum rejected = 1000 J. Real η = 700/2000 = 0.35, which is 70% of the ceiling.
3. COP = 260/(300 − 260) = 6.5. Work = 800/6.5 = 123 J. Dumped = 800 + 123 = 923 J.
4. COP_Carnot = 295/(295 − 275) = 14.75. Minimum power = 10/14.75 = 0.68 kW. Real COP = 10/3.0 = 3.3, about 23% of the ceiling, typical for real machines with throttling and finite heat-exchanger gaps.
5. Q_h = RT_h ln 3 = 8.314 × 500 × 1.099 = 4570 J. Q_c = Q_h × 250/500 = 2285 J. W = 2285 J. η = 0.50, matching 1 − 250/500.
6. 0.60 = 1 − 290/T_h gives T_h = 290/0.40 = 725 K. Materials must survive steam at 725 K (452 °C) under pressure for decades; that, not thermodynamics, is the hard part.
7. Carnot fridge COP = 300/(600 − 300) = 1.0, so extracting 450 J from the cold reservoir needs 450 J of work and dumps 900 J to the hot reservoir. The inventor's engine does 550 J of work; use 450 J for the fridge, leaving 100 J net work. Reservoirs: cold loses 450 J to fridge, gains 450 J from engine, net zero. Hot loses 1000 J to engine, gains 900 J from fridge, net loss 100 J. Sole result: 100 J of heat from a single (hot) reservoir converted to work. Kelvin violated. The claim is impossible.
8. η = 1 − 280/300 = 0.067. Maximum power = 6.7 MW from 100 MW of heat flow, requiring enormous heat exchangers and water flows for a small output, plus pumping losses eating into it. Marginal because the temperature difference nature offers is small.

## Summary

The Carnot cycle — two isothermal and two adiabatic reversible steps — is the most efficient engine between two reservoirs, with η = 1 − T_c/T_h in kelvin, depending on temperatures alone. No engine can beat it (Carnot's theorem, by coupling), and reversed it gives the best refrigerator and heat pump COPs. You can now compute ceilings, grade real machines against them, and expose impossible claims. Forward: Topic 4 shows how this cycle defines absolute temperature itself.
