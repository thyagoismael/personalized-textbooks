# Topic 1 — Internal Energy and State Functions

A sealed steel bottle of air sits in the sun. Nothing enters, nothing leaves, the bottle does not move, yet by noon the pressure gauge reads higher. Something inside increased. That something is the **internal energy** of the air: the total microscopic energy of its molecules. This sprint is bookkeeping for that quantity. The first law, Topic 3, is one equation saying the books always balance. Everything else is learning to compute each entry honestly, with signs you do not fumble.

**Sign convention for the whole sprint, stated once and used everywhere:** Q is heat transferred *into* the system, positive when heat flows in. W is work done *by* the system on its surroundings, positive when the gas expands and pushes. The first law will read ΔU = Q − W. Some chemistry books define work done *on* the system and write ΔU = Q + W_on. Both are correct; they differ by W_on = −W. Mixing the two mid-calculation is the single most common error in this subject. Here, W always means work done by the gas.

## What internal energy is

A **system** is the matter you choose to track: the air in the bottle, the gas in a cylinder. Everything else is the **surroundings**. The boundary between them is where heat and work cross. A **state** of the system is a complete description at one instant: for a fixed amount of gas, giving any two of pressure p, volume V, and temperature T fixes the third through the equation of state, pV = nRT for an ideal gas, with n the amount in moles and R = 8.314 J/(mol·K).

**Internal energy U** is the sum of all microscopic energies inside the boundary: molecular kinetic energy (translation, rotation, vibration) plus potential energy of intermolecular forces and chemical bonds. It does not include the kinetic energy of the bottle flying through the air or its gravitational potential energy; those belong to mechanics, not thermodynamics. U is measured in joules. Only changes ΔU = U₂ − U₁ ever matter, because the absolute zero of U (which bonds count? which reference state?) is a convention. Nobody can tell you the internal energy of a litre of air; anybody can measure how much it changed when heated.

For an **ideal gas** — molecules treated as points with no forces between collisions, the model of the kinetic theory sprint — there is no intermolecular potential energy, so U depends on temperature alone. Kinetic theory gave the average translational kinetic energy per molecule as (3/2)kT, so for a monatomic gas (helium, argon: single atoms, translation only),

$$U = (3/2) nRT \qquad \text{(monatomic ideal gas)}$$

A diatomic molecule (N₂, O₂, air) also rotates about two axes, adding two more quadratic energy terms. At room temperature vibration is essentially frozen out, so

$$U = (5/2) nRT \qquad \text{(diatomic ideal gas, room temperature)}$$

In general ΔU = n Cv ΔT for an ideal gas with constant **molar heat capacity at constant volume** Cv, defined properly in Topic 7: Cv = (3/2)R ≈ 12.47 J/(mol·K) monatomic, Cv = (5/2)R ≈ 20.79 J/(mol·K) diatomic. Note what this says: heat a diatomic gas from 300 K to 350 K by any method whatsoever and ΔU is the same, because U is fixed by the endpoints.

## State functions versus path quantities

A **state function** is a quantity determined by the current state alone: p, V, T, U, and later enthalpy H and entropy S. Its change between two states is independent of the route taken. Heat Q and work W are not state functions. They are **path quantities**: they describe transfers during a process, and different routes between the same two states generally give different Q and different W. There is no such thing as the heat contained in a gas, any more than there is a height contained in a staircase route. Asking "how much heat does this bottle hold?" is a category error. It holds internal energy. Heat is energy in transit across a boundary because of a temperature difference; once inside, it is just U.

This distinction is the engine of the whole subject. Because ΔU depends only on endpoints, you may compute it along whichever imaginary route is easiest, even if the real process was violent and complicated. Q and W must be computed along the actual route. The first law ties them: the path-dependent quantities must conspire so that Q − W is path-independent.

> **Misconception:** "Temperature measures how much heat an object contains." No. Temperature measures average molecular kinetic energy (for a gas, precisely). A swimming pool at 25 °C contains vastly more internal energy than a thimble of water at 90 °C, and if the two were connected, heat would flow from thimble to pool, from high T to low T, regardless of total U. Heat flow direction is set by temperature, not by energy content.

## Worked checks

**Check 1.** One mole of air (diatomic) in a rigid bottle warms from 300 K to 330 K. ΔU = n Cv ΔT = 1 × 20.79 × 30 ≈ 624 J. Check the magnitude: heating 1 mol (29 g) of air by 30 K taking ~0.6 kJ is plausible; a 1 kW heater would need about 0.6 s if every joule went into the air and none into the bottle. In reality the steel bottle absorbs most of it, which is why real bottles warm slowly.

**Check 2.** Two routes from state A to state B for some gas. Route 1: Q = +600 J, W = +250 J, so ΔU = 600 − 250 = +350 J. Route 2: the gas does only W = +100 J of work. Then Q must be ΔU + W = 350 + 100 = +450 J. The endpoints fix ΔU; the route decides how the 350 J was split between heat in and work out. If your two routes ever give different ΔU, you have made an arithmetic or sign error. That is a free consistency check, use it.

**Check 3.** For a monatomic gas, U = (3/2)pV, since pV = nRT. A cylinder at p = 2.0×10⁵ Pa, V = 0.010 m³ has U = 1.5 × 2000 = 3000 J. Units: Pa·m³ = (N/m²)·m³ = N·m = J. Whenever pV appears, read it as an energy. This one habit prevents many unit errors.

Real gases deviate: U depends weakly on V as well as T, because separating molecules against their attraction costs potential energy. Near room temperature and atmospheric pressure the ideal model is accurate to about a percent for air, and this sprint uses it throughout, saying so each time it matters. Liquids and solids have U depending on T and weakly on V; their Cv values return in Topic 7.

## Exercises — calculation

1. Two moles of helium (monatomic) at 300 K. Find U using U = (3/2)nRT, and also using U = (3/2)pV if V = 0.050 m³ (first find p).
2. One mole of nitrogen warms from 300 K to 350 K. Find ΔU.
3. A gas goes from A to B. Route 1: Q = +800 J, W = +300 J. Route 2: W = −100 J (compression). Find ΔU and Q on route 2.
4. A monatomic gas at p = 3.0×10⁵ Pa occupies V = 0.020 m³. Find U. If it expands to twice the volume at the same temperature, what is ΔU?
5. Half a mole of argon has U = 1870 J. Find its temperature.
6. Three moles of oxygen cool by 80 K. Find ΔU, with sign.
7. Two moles of ideal gas at 300 K occupy 0.050 m³. Find p in Pa and in atmospheres (1 atm = 1.013×10⁵ Pa).
8. Container X holds 1 mol of helium at 600 K; container Y holds 2 mol at 300 K. Compare U_X and U_Y. Which would heat the other if connected by a conducting wall, and why?

## Exercises — essay

1. Explain to a shopkeeper why "this gas contains 500 joules of heat" is wrong, and what correct sentence replaces it. Use the bottle in the sun.
2. Why can ΔU be computed along an imaginary easy route while Q and W cannot? What would break in physics if ΔU depended on the route — could you build a machine from that?
3. A real gas expanding into a vacuum cools slightly; an ideal gas does not. Explain both facts from what U contains in each model.

## Solutions to calculation exercises

1. U = 1.5 × 2 × 8.314 × 300 ≈ 7480 J. p = nRT/V = 2 × 8.314 × 300 / 0.050 ≈ 9.98×10⁴ Pa. U = 1.5 × 9.98×10⁴ × 0.050 ≈ 7480 J. Agreement is the check.
2. ΔU = 1 × 20.79 × 50 ≈ 1040 J.
3. ΔU = 800 − 300 = +500 J on both routes. Route 2: Q = ΔU + W = 500 + (−100) = +400 J.
4. U = 1.5 × 3.0×10⁵ × 0.020 = 9000 J. Same T, ideal gas, U depends on T only: ΔU = 0.
5. T = U/((3/2)nR) = 1870/(1.5 × 0.5 × 8.314) ≈ 300 K.
6. ΔU = 3 × 20.79 × (−80) ≈ −4990 J. Negative: internal energy decreased.
7. p = 2 × 8.314 × 300/0.050 ≈ 9.98×10⁴ Pa ≈ 0.98 atm.
8. U_X = 1.5 × 1 × R × 600 = 900R ≈ 7480 J. U_Y = 1.5 × 2 × R × 300 = 900R ≈ 7480 J. Equal U, but heat flows from X (600 K) to Y (300 K) if connected, because direction is set by temperature, not total energy.

## Summary

U is microscopic energy inside the boundary; only ΔU matters. For an ideal gas U depends on T alone: ΔU = n Cv ΔT, Cv = (3/2)R monatomic, (5/2)R diatomic. p, V, T, U are state functions; Q and W are path quantities. Sign convention, fixed for the sprint: Q positive into the system, W positive done by the system, ΔU = Q − W.

**What you can now do:** compute ΔU for ideal gases from temperature change alone; use U = (3/2)pV for monatomic gas; state the sign convention and translate the chemistry convention; explain why heat is not contained in a body.

**Forward:** Topic 2 computes W from p–V diagrams; Topic 3 states the first law in full. Both feed thermo-second-law, where state functions get a second, stranger member: entropy.
