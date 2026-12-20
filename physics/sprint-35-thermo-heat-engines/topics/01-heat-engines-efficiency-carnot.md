# Topic 1 — Heat Engines, Efficiency, and the Carnot Limit

A motorcycle engine burns fuel, gets hot, and turns a wheel. It also throws away most of the fuel energy through the exhaust and the cooling fins. That is not only bad engineering. Part of the loss is forced by physics. A **heat engine** is any cyclic device that takes heat from a hot place, converts part of it to work, and rejects the rest to a cold place. Steam turbines, petrol engines, diesel engines, and gas turbines are all heat engines, however different their hardware looks.

This sprint uses one sign convention throughout: **Q into the system is positive, W done by the system is positive, and ΔU = Q − W**. For magnitudes in engine formulas we write Q_h for heat absorbed from the hot reservoir and Q_c for heat rejected to the cold reservoir, both as positive numbers. Keep the two uses separate: signed Q in the first law, positive magnitudes Q_h and Q_c in efficiency formulas. Most sign errors in this subject come from mixing them.

## The energy account of one cycle

A **reservoir** is a body so large that giving or taking the heat in question barely changes its temperature. A river, the air outside, and a furnace held at fixed temperature are practical reservoirs. The working substance — gas, steam, refrigerant — goes around a **cycle**, meaning it returns to its starting state. Because internal energy U depends only on state, ΔU = 0 over a complete cycle. The first law then gives the central account:

$$W_{net} = Q_h - Q_c$$

Work out equals heat in minus heat rejected. Nothing else is possible. If an engine absorbs 1000 J and rejects 650 J per cycle, it does 350 J of work, whatever the inventor claims about magnets, catalysts, or special geometry.

**Thermal efficiency** η (eta) is what you get divided by what you pay for:

$$η = W_{net}/Q_h = 1 - Q_c/Q_h$$

Efficiency is dimensionless, between 0 and 1 for a real engine, often quoted as a percentage. A car engine at η = 0.30 turns 30% of fuel heat into shaft work. Note what efficiency is not: it is not power. **Power** is work per unit time, in watts. A tiny efficient engine and a huge inefficient one can deliver the same power; the inefficient one just burns more fuel and needs more cooling.

## Why Q_c cannot be zero

The second law, from PHYS-034, says no cyclic engine can convert heat from a single reservoir entirely into work. Some heat must be rejected. The quantitative ceiling is the **Carnot efficiency**, achieved only by a reversible engine operating between reservoirs at absolute temperatures T_h and T_c:

$$η_{Carnot} = 1 - T_c/T_h$$

Temperatures must be in kelvin. Between 600 K and 300 K, η_Carnot = 0.50. No engine between those reservoirs can exceed 50%, and a reversible one reaches exactly 50% while running infinitely slowly, hence at zero power. Real engines fall below for two distinct reasons that you should never merge. First, irreversibility: friction, turbulence, heat flowing across large temperature gaps, unrestrained expansion. Second, the heat is often not supplied at one temperature. Combustion gas cools as it expands, so its average temperature during heat addition is far below its peak. Engineers summarise this with a **mean temperature of heat addition**, defined so that Q_h = T_mean × ΔS for the heat-addition step. A cycle whose heat arrives at mean 900 K and leaves at mean 350 K cannot beat 1 − 350/900 = 0.61, even if peak gas temperature touches 2500 K. Quoting the peak temperature in the Carnot formula flatters every real engine.

Read the formula as a design instruction. Raise T_h or lower T_c. T_c is usually fixed by the environment, near 300 K near the equator, hotter on a still afternoon. So progress means hotter steam, hotter turbine gas, better alloys, better cooling of blades that live in gas hotter than their melting point. It also means waste heat near ambient temperature is nearly worthless for making work: heat at 330 K against a 300 K sink has a Carnot ceiling of 1 − 300/330 = 0.091. Nine percent at best, before any real loss. Use such heat for warming water, not for generating electricity.

> **Misconception:** "Efficiency above 100% is possible if we recover the exhaust heat too." Recovering exhaust heat for a second engine or for heating raises total fuel utilisation, but total work still cannot exceed the Carnot limit between the hottest and coldest temperatures involved. Adding stages approaches the ceiling; it never crosses it. Claims of η > 1 for a cyclic heat engine violate the first law; claims between Carnot and 1 violate the second.

> **Misconception:** "A more efficient engine is always the better engine." Efficiency ignores power, size, weight, cost, fuel price, and reliability. An aircraft engine is chosen largely for thrust per kilogram. A standby generator that runs ten hours a year should be cheap, not efficient. Efficiency matters most when fuel dominates lifetime cost, as in a power station or a truck fleet.

## Worked checks

**Check 1 — basic account.** An engine absorbs 2500 J per cycle and rejects 1750 J. W = 750 J, η = 750/2500 = 0.30. At 50 cycles per second, power = 750 × 50 = 37,500 W = 37.5 kW. Check: heat rejected per second is 87.5 kW, so the cooling system must remove more than twice the useful power. That ratio, Q_c/W = (1 − η)/η, sizes radiators and condensers.

**Check 2 — grading against Carnot.** Steam at 800 K, condenser at 305 K. η_Carnot = 1 − 305/800 = 0.62. A plant at η = 0.40 achieves 0.40/0.62 = 65% of the ceiling. Engineers call this ratio **second-law efficiency** in one of its common forms. It separates "physics forbids it" from "our machine wastes it".

**Check 3 — fuel for a given power.** A 100 MW plant at η = 0.40 needs heat input 100/0.40 = 250 MW and rejects 150 MW. Raise η to 0.50 and heat input falls to 200 MW, rejection to 100 MW. A ten-point efficiency gain cuts fuel by 20% and cooling load by a third. This is why power companies pay heavily for single efficiency points.

**Check 4 — impossible claim.** An inventor claims η = 0.70 between 700 K and 300 K. Carnot allows 1 − 300/700 = 0.57. The claim is impossible regardless of mechanism. No test needed; ask instead where the hidden energy input or measurement error is.

## Calculation exercises

1. An engine absorbs 4000 J per cycle, rejects 2800 J, and runs at 25 cycles/s. Find W per cycle, η, power, and rejected-heat rate.
2. Find η_Carnot between 900 K and 300 K; between 450 K and 300 K; between 320 K and 300 K. Comment on the last.
3. A plant delivers 500 MW at η = 0.38. Find heat input rate and rejected rate. Repeat at η = 0.45 and state the fuel saving percentage.
4. An engine between 750 K and 300 K absorbs 2000 J per cycle and does 900 J of work. Find its η, the Carnot ceiling, and its second-law efficiency as defined above.
5. A car engine at η = 0.28 delivers 60 kW to the wheels. Find fuel heat rate and waste-heat rate. Petrol carries about 34 MJ per litre; find litres per hour.
6. What hot-reservoir temperature gives a Carnot ceiling of 0.65 with T_c = 300 K? What if T_c rises to 315 K on a hot day and the ceiling must stay 0.65?
7. Heat is supplied at mean temperature 1000 K and rejected at mean 400 K. Find the ceiling. A salesman instead uses peak 2400 K and sink 300 K; what ceiling does he quote, and why is it misleading?
8. An engine rejects 2.2 times as much heat as the work it does. Find η. If it absorbs 1600 J per cycle, find W and Q_c.

## Essay prompts

1. Explain to a shopkeeper why a perfect engine that turns all fuel heat into motion is impossible, without using the word entropy. Use the idea of a cold place to dump heat.
2. Why has power engineering chased higher T_h rather than lower T_c? Discuss environment, materials, and cost.
3. "Our engine is 90% efficient" appears in an advertisement for a small generator. List the questions you would ask before believing it, and the calculation you would do first.

## Solutions

1. W = 1200 J. η = 1200/4000 = 0.30. Power = 1200 × 25 = 30 kW. Rejected rate = 2800 × 25 = 70 kW.
2. 1 − 300/900 = 0.667. 1 − 300/450 = 0.333. 1 − 300/320 = 0.0625. Heat barely above ambient yields at most about 6% as work.
3. At 0.38: input = 500/0.38 = 1316 MW, rejected = 816 MW. At 0.45: input = 1111 MW, rejected = 611 MW. Fuel saving = (1316 − 1111)/1316 = 15.6%.
4. η = 900/2000 = 0.45. Carnot = 1 − 300/750 = 0.60. Second-law efficiency = 0.45/0.60 = 0.75.
5. Fuel heat rate = 60/0.28 = 214 kW. Waste = 154 kW. Per hour fuel energy = 214 × 3600 = 771 MJ, so litres per hour = 771/34 = 22.7 L/h. That is heavy consumption, consistent with sustained 60 kW at the wheels.
6. 0.65 = 1 − 300/T_h gives T_h = 300/0.35 = 857 K. With T_c = 315 K, T_h = 315/0.35 = 900 K. Hot weather raises the required hot temperature or lowers the ceiling.
7. True ceiling = 1 − 400/1000 = 0.60. Salesman: 1 − 300/2400 = 0.875. Misleading because most heat is added well below peak temperature and rejected well above ambient; mean temperatures govern the reversible limit for the actual cycle.
8. Q_c = 2.2W and Q_h = W + Q_c = 3.2W, so η = 1/3.2 = 0.3125. With Q_h = 1600 J, W = 500 J and Q_c = 1100 J.

## Summary

A heat engine obeys W = Q_h − Q_c and η = 1 − Q_c/Q_h, with a Carnot ceiling η = 1 − T_c/T_h in kelvin. Mean temperatures, not peaks, grade real cycles. You can now audit any engine claim, size its cooling load, and convert between efficiency, power, and fuel rate. Forward: Topics 2 and 3 apply this to petrol and diesel cycles (node thermo-heat-engines), where geometry sets the efficiency.
