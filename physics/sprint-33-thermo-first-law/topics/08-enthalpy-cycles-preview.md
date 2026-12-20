# Topic 8 — Enthalpy (Introduction) and Cycles Preview

Most heating in real life happens at constant pressure: a pot on a stove, air in a building, gas in a boiler, all open to the atmosphere. For that common case there is a quantity whose change is exactly the heat absorbed. It is called **enthalpy**, and this topic introduces it, then assembles the sprint's four processes into a cycle — the shape every engine and refrigerator takes — as a preview of the second-law sprint.

Convention, last repetition: Q into the system positive, W done by the system positive, ΔU = Q − W.

## Enthalpy: H = U + pV

**Enthalpy** is defined as H = U + pV. Since U, p, and V are state functions, H is a state function. Its usefulness: at constant pressure, with only boundary work,

$$ΔH = ΔU + pΔV = (Q_p - W) + W = Q_p$$

Heat absorbed at constant pressure equals the enthalpy increase. That is why chemistry tables list enthalpy changes for reactions run open to the air, and why steam tables tabulate H: boiler heat input is ΔH, read straight off the table. For an ideal gas, H depends only on T (U does, and pV = nRT does), so ΔH = nCpΔT for any process, and Cp = (1/n)(∂H/∂T)_p as defined in Topic 7. Conditions matter: ΔH = Q only at constant pressure with no electrical or shaft work. In a rigid tank, Q = ΔU, not ΔH. Using ΔH for a sealed vessel is a category error of the same family as heat-in-a-bottle.

Enthalpy also handles phase change cleanly. Melting ice at 0 °C and 1 atm absorbs latent heat L_f ≈ 334 kJ/kg with almost no volume change; that heat is ΔH of melting. Boiling water at 100 °C absorbs L_v ≈ 2260 kJ/kg; volume grows enormously, so part of ΔH pays for expansion work against the atmosphere and the rest raises U. Steam tables exist because real water and steam are not ideal gases and their H must be measured, then tabulated against p and T. The definition H = U + pV survives; the ideal-gas shortcuts do not.

A preview of depth: throttling — gas forced through a valve or porous plug, as in refrigeration expansion valves — is a constant-enthalpy process, ΔH = 0, and real gases cool or warm during it depending on conditions. That effect liquefies air industrially. It belongs to later sprints; note the pattern that each constraint (constant V, p, T, Q, H) defines a process type with its own conserved or simple quantity.

## Cycles: the four processes assembled

A **cycle** returns the system to its starting state: ΔU = 0, ΔH = 0, Q_net = W_net (Topic 3). Clockwise on the p–V diagram, W_net positive: an **engine**, absorbing heat Q_in from a hot source, rejecting Q_out to a cold sink, delivering W_net = Q_in − Q_out. **Efficiency** η = W_net/Q_in. Counterclockwise, W_net negative: a **refrigerator** or **heat pump**, extracting Q_cold from a cold space, consuming work input, rejecting Q_hot = Q_cold + W_in. Its figure of merit is a coefficient of performance, COP = Q_cold/W_in for refrigeration, Q_hot/W_in for heating; COP can exceed 1 without violating anything, because it moves heat rather than converting it.

Worked cycle, fully audited. One mole of diatomic gas (Cv = 20.79, Cp = 29.10 J/(mol·K)) around a rectangle: A (1.0×10⁵ Pa, 0.025 m³), B (2.0×10⁵ Pa, 0.025 m³), C (2.0×10⁵ Pa, 0.050 m³), D (1.0×10⁵ Pa, 0.050 m³), clockwise. Temperatures from T = pV/(nR): A ≈ 301 K, B ≈ 602 K, C ≈ 1203 K, D ≈ 602 K.

A to B, isochoric heating: W = 0, ΔU = 20.79 × 301 ≈ 6258 J, Q = +6258 J.
B to C, isobaric expansion: W = 2.0×10⁵ × 0.025 = 5000 J, ΔU = 20.79 × 601 ≈ 12,495 J, Q = +17,495 J (check nCpΔT = 29.10 × 601 ≈ 17,489 J, rounding).
C to D, isochoric cooling: W = 0, ΔU ≈ −12,495 J, Q = −12,495 J.
D to A, isobaric compression: W = −1.0×10⁵ × 0.025 = −2500 J, ΔU ≈ −6258 J, Q ≈ −8758 J.

Totals: W_net = 5000 − 2500 = 2500 J, matching enclosed area (1.0×10⁵ Pa × 0.025 m³). Q_net = 6258 + 17,495 − 12,495 − 8758 = 2500 J. Books balance. Heat in Q_in = 6258 + 17,495 = 23,753 J; efficiency η = 2500/23,753 ≈ 10.5 percent. Low, because much heat is absorbed at low temperature and rejected at high temperature in this crude rectangle. Real cycles shape their paths — adiabats and isotherms, Topics 5 and 6 — to absorb heat hot and reject it cold. The Carnot cycle does this optimally; its efficiency depends only on the two reservoir temperatures. That is the next sprint's centrepiece.

> **Misconception:** "A heat pump with COP 3 creates three joules of heat from one joule of electricity, violating energy conservation." It moves heat: 1 J of work plus 2 J extracted from outdoor air delivers 3 J indoors. Q_hot = Q_cold + W_in balances exactly. COP above 1 is not efficiency above 100 percent; the denominator counts only work input, not the heat harvested. Confusing COP with efficiency makes heat pumps sound like fraud and resistive heaters sound competitive. They are not: a resistive heater has COP exactly 1.

## Worked checks

**Check 1.** Heating 2 mol of air at constant pressure from 300 K to 400 K: ΔH = Q_p = 2 × 29.10 × 100 = 5820 J. ΔU = 2 × 20.79 × 100 = 4158 J. Difference 1662 J is expansion work; check nRΔT = 2 × 8.314 × 100 = 1663 J. Consistent.

**Check 2.** Boiling 1 kg of water at 1 atm: ΔH = 2260 kJ. Steam volume about 1.67 m³ versus liquid 0.001 m³, so expansion work pΔV ≈ 1.013×10⁵ × 1.67 ≈ 169 kJ, about 7.5 percent of ΔH. ΔU ≈ 2260 − 169 = 2091 kJ. Most latent heat breaks molecular bonds (raises U); a minority pushes back the atmosphere. Numbers like these are why steam is such an effective energy carrier per kilogram.

**Check 3.** A refrigerator extracts 2000 J per cycle from its interior using 600 J of work. Q_hot rejected to kitchen = 2600 J, COP = 2000/600 ≈ 3.33. Run as a heat pump delivering that 2600 J indoors, COP_heating = 2600/600 ≈ 4.33, exactly one more than COP_cooling, always. If a brochure quotes heating COP without outdoor temperature, ask; COP falls as the temperature lift grows, a second-law limit.

## Exercises — calculation

1. Three moles of nitrogen heated at constant pressure from 300 K to 380 K. Find ΔH, ΔU, W, Q.
2. The same 3 mol heated in a rigid tank from 300 K to 380 K. Find Q, ΔU, ΔH. Why is ΔH the same as Exercise 1 while Q differs?
3. Melting 0.50 kg of ice at 0 °C (L_f = 334 kJ/kg): find heat absorbed. Then heating the meltwater to 20 °C (c = 4186 J/(kg·K)): find that heat. Which dominates?
4. An engine cycle absorbs 8000 J, rejects 5600 J. Find W_net and efficiency. If it runs at 30 cycles per second, find power.
5. A heat pump delivers 9000 J indoors per cycle consuming 2500 J of work. Find heat extracted from outdoors, COP_heating, COP_cooling if run in reverse with same numbers.
6. For the worked rectangular cycle, recompute efficiency if the rectangle is traversed counterclockwise as a refrigerator: find W_in, Q_cold (heat absorbed from the cold side, the positive-Q segments in reverse), and COP. State which segments absorb heat in reverse.
7. One mole of ideal gas, Cp = 29.10 J/(mol·K), goes from 300 K to 500 K by an unspecified process. Find ΔH and ΔU. Can you find Q? What extra information would you need?
8. Steam tables (given): saturated steam at 100 °C, 1 atm has specific enthalpy 2676 kJ/kg; liquid water at 100 °C has 419 kJ/kg. Find latent heat from these, and compare with 2260 kJ/kg. Then find heat to convert 2 kg of water at 20 °C (h ≈ 84 kJ/kg) to steam at 100 °C at constant pressure.

## Exercises — essay

1. Why do chemists tabulate enthalpy changes while physicists in this sprint emphasise ΔU? Answer from the conditions each typically works under, not from taste.
2. The rectangular cycle managed 10.5 percent efficiency. Explain, using where heat is absorbed and rejected on the diagram, why its efficiency is poor, and what path shapes would improve it.
3. A salesman says his electric heater is "100 percent efficient" and a heat pump is "300 percent efficient, which is impossible, so the figures are rigged." Untangle both claims with the first law.

## Solutions to calculation exercises

1. ΔH = Q_p = 3 × 29.10 × 80 = 6984 J. ΔU = 3 × 20.79 × 80 ≈ 4990 J. W = ΔH − ΔU ≈ 1994 J; check nRΔT = 3 × 8.314 × 80 ≈ 1995 J.
2. W = 0, Q = ΔU ≈ 4990 J. ΔH = nCpΔT ≈ 6984 J, same as before because H is a state function and temperature endpoints are identical. Q differs because Q is path-dependent: at constant pressure extra heat paid for expansion work; in the tank no work was done, and ΔH ≠ Q because pressure was not constant.
3. Melting: 0.50 × 334,000 = 167,000 J. Warming: 0.50 × 4186 × 20 = 41,860 J. Melting dominates by a factor of four. Phase change is expensive; that is why ice cools drinks so effectively.
4. W_net = 2400 J, η = 2400/8000 = 30 percent. Power = 2400 × 30 = 72 kW.
5. Q_cold = 9000 − 2500 = 6500 J. COP_heating = 9000/2500 = 3.6. COP_cooling = 6500/2500 = 2.6, one less.
6. Counterclockwise: W_net = −2500 J, so W_in = 2500 J. Reversed segments absorb heat where the forward cycle rejected it: C to D reversed (D to C) absorbs 12,495 J, D to A reversed (A to D) absorbs 8758 J; Q_cold total in this crude accounting = 21,253 J, COP = 21,253/2500 ≈ 8.5. That COP looks splendid and is meaningless as a refrigerator rating, because heat is absorbed across a wide temperature range, much of it hot. Real COP is defined against a cold reservoir temperature; the second law will supply the honest limit. The exercise is a warning: COP arithmetic without temperatures misleads.
7. ΔH = 29.10 × 200 = 5820 J. ΔU = 20.79 × 200 = 4158 J. Q cannot be found without the path: Q = ΔU + W, and W depends on the route. Knowing the process type (constant p, adiabatic, isothermal) or W itself would fix it.
8. Latent heat = 2676 − 419 = 2257 kJ/kg, matching 2260 within rounding. Heat for 2 kg from 20 °C water to steam: ΔH = 2 × (2676 − 84) = 5184 kJ at constant pressure.

## Summary

Enthalpy H = U + pV is a state function; at constant pressure with only boundary work, ΔH = Q_p. For ideal gas ΔH = nCpΔT. Latent heats are enthalpy changes of phase transition. Cycles: ΔU = 0, Q_net = W_net = enclosed p–V area; engine efficiency η = W_net/Q_in; refrigerator and heat-pump COPs count heat moved per work input and can exceed 1 legally.

**What you can now do:** compute ΔH and recognise when it equals Q; audit a full cycle segment by segment; compute efficiency and COP and explain why COP is not efficiency.

**Forward:** thermo-second-law: entropy, Carnot efficiency, and why the rejected heat in every cycle is compulsory, not a design flaw.
