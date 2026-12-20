# Topic 2 — Statements of the Second Law: Kelvin and Clausius

A ship sits in warm ocean water, surrounded by an enormous store of internal energy. Why can it not cool the sea slightly, convert that heat entirely into propeller work, and sail forever with no fuel? The first law permits it: energy out as work equals energy in as heat. No ship has ever done it, and no engine of any kind has. The second law is the statement that this is not an engineering failure but a law of nature. It comes in several equivalent forms. Two classical ones, due to Kelvin and Clausius, are enough for this sprint; Topic 5 gives the entropy form, which is the most powerful.

First, vocabulary. A **heat engine** is a device operating in a cycle — its working substance returns to its start state each cycle — that absorbs heat Q_h from a hot reservoir, does net work W, and rejects heat Q_c to a cold reservoir. Because the substance returns to its start, ΔU = 0 over a cycle, so the first law gives W = Q_h − Q_c, using magnitudes here. **Efficiency** is what you get divided by what you pay for: η = W/Q_h = 1 − Q_c/Q_h. A **refrigerator** is the same machine run in reverse: work W is put in, heat Q_c is extracted from a cold space, and heat Q_h = Q_c + W is dumped to the warm surroundings. Its figure of merit is the **coefficient of performance**, COP = Q_c/W for a refrigerator, or Q_h/W for a heat pump whose purpose is heating. Note COP can exceed 1; efficiency of an engine cannot, by the first law alone.

## The Kelvin statement

**Kelvin statement:** No cyclic process is possible whose sole result is the absorption of heat from a single reservoir and its complete conversion into work.

Every word matters. *Cyclic*: a one-shot isothermal expansion of a gas does convert absorbed heat completely into work — Topic 1, Check 2, run in reverse — but the gas ends expanded, so the state changed; to repeat, you must compress it back, and that costs. *Sole result*: the engine must not leave any other change, such as a depleted fuel or a raised weight that later falls. *Single reservoir*: with two reservoirs at different temperatures, partial conversion is exactly what every power station does. The Kelvin statement says Q_c cannot be zero for a cyclic engine: some heat must be rejected to a colder reservoir. Efficiency is therefore strictly less than 1, and Topic 3 finds how much less.

## The Clausius statement

**Clausius statement:** No cyclic process is possible whose sole result is the transfer of heat from a colder body to a hotter body.

A refrigerator moves heat from cold to hot, but not as the sole result: it consumes work, and dumps Q_c + W to the hot side, more than it extracted. The Clausius statement forbids the free version — a box that, with no power cord, keeps its interior cold by pushing heat uphill. Again "sole result" and "cyclic" carry the weight.

The two statements look different but are equivalent: violating either one lets you build a device violating the other. The proof is a coupling argument worth doing once, slowly, because the same trick proves Carnot's theorem in Topic 3. Suppose a Kelvin violator exists: an engine taking Q_h from a hot reservoir and converting all of it to work W = Q_h. Use that work to drive an ordinary refrigerator that extracts Q_c from a cold reservoir and dumps Q_c + W to the hot reservoir. Net effect of the combined cyclic device: the hot reservoir gains (Q_c + W) − Q_h = Q_c, the cold reservoir loses Q_c, and no net work is consumed. Heat has moved from cold to hot as the sole result: a Clausius violator. The reverse coupling — a Clausius violator feeding an ordinary engine so the cold reservoir cancels out — is left as an essay exercise. Either statement, therefore, can serve as the second law; nature forbids both machines or neither, and experiment says both.

> **Misconception:** "The second law says efficiency can never be 100%, so a 100%-efficient electric motor is impossible." The Kelvin statement governs *cyclic heat engines* converting heat to work. An electric motor converts electrical work to mechanical work; it is not a heat engine, and efficiencies above 95% are routine. Likewise a resistance heater converts work to heat at essentially 100% — the law forbids the reverse complete conversion, not this direction. Direction is the whole point.

> **Misconception:** "COP above 1 means the refrigerator creates energy." A COP of 3 means 1 J of work moves 3 J of heat from cold to hot; total heat dumped is 4 J. Energy is conserved. The refrigerator is a heat *mover*, not a heat *maker*, which is why a heat pump heats a house more cheaply than a resistance heater using the same electricity.

## Worked checks

**Check 1 — a power station.** A plant absorbs 1000 MW of heat from burning fuel and delivers 400 MW of electricity. Efficiency η = 0.40, rejected heat 600 MW to cooling water or air. That rejected heat is not (only) bad engineering; the Kelvin statement requires a substantial Q_c, and Topic 3 computes the minimum. Check magnitudes: real coal and nuclear plants run at η ≈ 0.33–0.45, modern gas combined-cycle plants near 0.60. None approaches 1, and the gap is law, not laziness.

**Check 2 — a refrigerator.** A fridge extracts 300 J per cycle from its interior using 100 J of electrical work. COP = 3.0, heat dumped to the kitchen = 400 J per cycle. If the door is left open, the fridge extracts heat from the kitchen air at its cold coils and dumps 400 J back into the same kitchen: net heating of the room at 100 J per cycle. An open refrigerator is a (bad, expensive) room heater. This is the Clausius statement with a power cord.

**Check 3 — spotting a violation.** An inventor claims a cyclic engine absorbing 100 J from a reservoir at 600 K, doing 100 J of work, rejecting nothing. That is a direct Kelvin violation, whatever the mechanism inside. Another claims an engine absorbing 100 J, doing 60 J, rejecting 40 J to a reservoir at 300 K. No statement is violated yet — but Topic 3 will show even this is impossible, because the Carnot limit between 600 K and 300 K is η = 0.50, so 60 J is too much. The statements forbid the extreme; Carnot quantifies the boundary.

One more form is worth stating now, to be proved via entropy in Topic 7: **the entropy of an isolated system never decreases.** All three forms are the same law. Kelvin and Clausius are best for judging machines; entropy is best for judging processes and chemistry. When a claim sounds too good — free cooling, a car running on ambient heat, a perpetual-motion machine of the second kind — translate it into one of these statements and the flaw usually becomes visible without any calculation.

## Calculation exercises

1. An engine absorbs 800 J per cycle and rejects 500 J. Find W and η.
2. An engine of efficiency 0.35 delivers 700 kW. Find the heat absorbed per second and the heat rejected per second.
3. A refrigerator with COP 2.5 extracts 500 J per cycle. Find the work input and heat dumped per cycle.
4. A heat pump with COP (heating) 4.0 consumes 1.0 kW of electricity. How much heat does it deliver to the house per second, and how much does it extract from outside air? Compare with a 1.0 kW resistance heater.
5. A Kelvin-violating engine converts 1000 J of heat from a hot reservoir entirely into work, driving a refrigerator of COP 3.0. Show numerically that the combination violates the Clausius statement: how much heat moves from cold to hot with no net work?
6. An engine absorbs 1200 J at 600 K and rejects 600 J at 300 K. Compute η. (Topic 3 will show this equals the Carnot limit.) Another engine absorbs 1200 J and rejects 500 J between the same reservoirs. Compute its η and state whether you suspect it.
7. A car engine at η = 0.25 burns fuel releasing 40 MJ per litre. How many litres per hour at a steady 30 kW output? How much heat per hour is rejected?
8. A fridge extracts heat at 150 W with COP 2.0. Find its electrical power and the rate at which it heats the kitchen. If left open in a sealed kitchen, at what net rate does the kitchen gain energy?

## Essay prompts

1. Prove the other direction of equivalence: assuming a Clausius violator, construct a Kelvin violator by coupling it to an ordinary engine. Be explicit about what cancels.
2. A salesman offers a cyclic engine that runs on seawater heat alone, rejecting nothing, and says the second law is "just a theory engineers hide behind." Write the reply: which statement is violated, and what would the world look like if he were right?
3. Explain why "sole result" and "cyclic" are essential in both statements, giving a legal process that would violate each statement if those words were deleted.

## Solutions

1. W = 800 − 500 = 300 J. η = 300/800 = 0.375.
2. Q_h per second = 700/0.35 = 2000 kW. Rejected = 2000 − 700 = 1300 kW. The cooling system must handle nearly twice the electrical output; that is why power stations sit by rivers and seas.
3. W = Q_c/COP = 500/2.5 = 200 J. Dumped Q_h = 500 + 200 = 700 J.
4. Delivered heat = 4.0 kW; extracted from outside = 4.0 − 1.0 = 3.0 kW. The resistance heater delivers only 1.0 kW. Same electricity, four times the heating, because the pump moves heat instead of making it.
5. Work produced 1000 J drives the fridge: Q_c extracted = COP × W = 3000 J from the cold reservoir; dumped to hot = 3000 + 1000 = 4000 J. The hot reservoir lost 1000 J to the engine and gained 4000 J: net gain 3000 J. Cold reservoir net loss 3000 J. Net work zero. Sole result: 3000 J moved cold to hot. Clausius violated.
6. η = 600/1200 = 0.50. Second engine: W = 700 J, η = 0.583. Suspect it: it exceeds the Carnot limit 1 − 300/600 = 0.50 (Topic 3), so it violates the second law even though it rejects some heat.
7. Fuel power needed = 30/0.25 = 120 kW = 432 MJ per hour, so 432/40 = 10.8 litres per hour. Rejected heat = 90 kW, i.e. 324 MJ per hour through exhaust and radiator. Check: 30 kW for an hour is 108 MJ of work; 108 + 324 = 432 MJ. Balanced.
8. Electrical power = 150/2.0 = 75 W. Heat dumped = 150 + 75 = 225 W. Door open in a sealed kitchen: extraction and dumping both involve kitchen air, net gain = 75 W, exactly the electrical input. The fridge becomes a 75 W heater that also makes noise.

## Summary

The Kelvin statement forbids a cyclic engine converting heat from a single reservoir entirely into work; the Clausius statement forbids heat moving from cold to hot as the sole result. They are equivalent by coupling arguments, and both are the second law. Efficiency η = W/Q_h and COP = Q_c/W (or Q_h/W for heating) measure engines and refrigerators; COP may exceed 1, engine efficiency may not reach 1. You can now audit machine claims against the law. Forward: Topic 3 builds the best possible engine, the Carnot cycle, and finds the exact efficiency ceiling.
