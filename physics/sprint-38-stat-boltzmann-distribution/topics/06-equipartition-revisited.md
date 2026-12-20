# Topic 6 — Equipartition Revisited

In the kinetic-theory sprint you met a rule: each quadratic term in the energy contributes (1/2) k_B T to the average energy. A monatomic gas has three translational terms, so <E> = (3/2) k_B T per atom. That rule, **equipartition**, now gets its proper status: it is a theorem about the Boltzmann distribution in the classical limit, with conditions that fail in instructive ways.

A **degree of freedom** here means an independent way the system can hold energy: translation along x, rotation about an axis, vibration of a bond. A term is **quadratic** if the energy depends on the square of a coordinate or momentum: (1/2) m v_x², (1/2) I ω², (1/2) κ x² for a spring of stiffness κ. For any such term, with the Boltzmann weight exp(−E/(k_B T)) and a continuous classical variable, the average works out to:

$$<(1/2) a q^2> = (1/2) k_B T$$

whatever a is. Mass, stiffness, moment of inertia — none of them matter for the average energy. They matter for frequencies and speeds, not for the thermal energy share. That indifference is the theorem's power and its strangeness.

## Why it works, in one paragraph

The probability density for q is proportional to exp(−a q²/(2 k_B T)), a Gaussian. Its variance is k_B T/a. Multiply by (1/2) a and the a cancels: (1/2) k_B T. The Boltzmann factor plus a quadratic energy forces a Gaussian distribution whose width adjusts so every quadratic term holds the same average. Topic 7 uses the velocity version of this Gaussian explicitly.

## Counting terms: gases and solids

**Monatomic ideal gas:** 3 translational quadratic terms. <E> = (3/2) k_B T per atom, C_V = (3/2) R per mole. Matches argon well.

**Diatomic gas at room temperature** (N₂, O₂): 3 translation + 2 rotation = 5 terms. C_V = (5/2) R per mole, C_p = C_V + R = (7/2) R, ratio γ = C_p/C_V = 1.40. Measured values agree. The vibration of the bond would add 2 more terms (kinetic and potential), giving C_V = (7/2) R — but it does not, at room temperature. Why not is the next section.

**Solid, classical limit:** each atom vibrates in 3 directions, each with kinetic and potential quadratic terms: 6 terms, <E> = 3 k_B T per atom, C_V = 3 R per mole of atoms ≈ 24.9 J/(mol·K). This is the **Dulong–Petit law**. Lead, copper, aluminium near room temperature obey it roughly. Diamond does not: its C_V at 300 K is only about 6 J/(mol·K). The exception carries the lesson.

## Where equipartition fails: freeze-out

Equipartition assumed a continuous classical variable. Real vibrational and rotational energies are quantised into levels with spacing ε. Topic 4 showed what happens: when k_B T is far below ε, the mode is frozen in its ground state and contributes almost nothing to C_V; when k_B T is far above ε, many levels are populated, the discreteness is invisible, and the classical (1/2) k_B T per term returns. Equipartition is the high-temperature limit, where "high" means k_B T large compared with the level spacing.

Numbers explain the diatomic puzzle. Rotational spacing for N₂ corresponds to a characteristic temperature of a few kelvin, so rotation is fully active at 300 K. Vibrational spacing corresponds to roughly 3400 K, so vibration is frozen at 300 K and only wakes up in hot gases, raising C_V toward (7/2) R at thousands of kelvin. Diamond's stiff carbon bonds give a Debye temperature near 2200 K, so at 300 K most vibrational modes are partly frozen and C_V falls well below 3 R. Soft, heavy solids like lead (Debye temperature about 105 K) are fully classical at room temperature. One rule — compare k_B T with spacing — organises all of it.

Historically this failure was a crisis: classical physics predicted C_V values that experiments refused to show, and the resolution required quantum mechanics. When a clean theorem fails cleanly, nature is pointing at new structure. Remember the pattern; it recurs.

## Worked example

Estimate C_V and γ for a linear triatomic gas such as CO₂ at room temperature, counting 3 translation + 2 rotation, vibration frozen. Then state what changes at very high temperature.

Solution: 5 quadratic terms, C_V = (5/2) R = 20.8 J/(mol·K), C_p = (7/2) R, γ = 1.40. At high T, CO₂ has 4 vibrational modes (3N − 5 for a linear molecule with N = 3), each adding R to C_V when fully active: C_V approaches (5/2 + 4) R = (13/2) R, γ approaches 15/13 ≈ 1.15.

Check: real CO₂ at 300 K has C_V ≈ 28.5 J/(mol·K), above 20.8, because its low-frequency bending modes are already partly active. The estimate is a floor, not exact — knowing the direction of the error is part of the answer.

> **Misconception:** "Each degree of freedom always gets (1/2) k_B T." Only quadratic terms, only in the classical limit k_B T large compared with level spacing. A two-level system at high T saturates at ε/2 total, not (1/2) k_B T growing forever; a frozen vibration gets nearly nothing. Equipartition is a limit theorem, not a law of nature.

> **Misconception:** "Heavier atoms hold more thermal energy at the same temperature." Per quadratic term, no: (1/2) m <v_x²> = (1/2) k_B T regardless of m. Heavier atoms move slower at the same T. Topic 7 turns this into speed distributions and atmospheric escape.

## A practical counting routine

When you meet a new molecule or solid, run this routine. First, count atoms and structure: linear or nonlinear, how many bonds. Second, list the quadratic terms: 3 translation always for a gas; 2 or 3 rotation; 2 per vibrational mode. Third, compare each mode's spacing with k_B T at the temperature of interest and mark it active, frozen, or partial. Fourth, sum (1/2) R per active term for C_V, add R for C_p in a gas, and form γ. Fifth, sanity-check against any measured value you can find, and treat a mismatch as information: it usually means a mode you called frozen is partial, or the gas is not ideal, or dissociation has begun. This five-step routine, done honestly, predicts heat capacities well enough for engineering estimates across most of chemistry. The places it fails — low temperature, stiff bonds, quantum gases — are exactly the places the next two sprints are about.

## Exercises

### Calculation

1. Compute C_V per mole for a monatomic gas and for a diatomic gas with rotation active, vibration frozen. Give γ for each.
2. A solid obeys Dulong–Petit. Estimate the heat needed to warm 1.0 kg of copper (molar mass 63.5 g/mol) by 50 K, ignoring expansion.
3. A harmonic mode has level spacing ε/k_B = 1000 K. State, with reasoning, whether it contributes close to R, close to 0, or in between to C_V per mole at 300 K and at 3000 K. (A vibrational mode has two quadratic terms classically.)
4. Water vapour, a nonlinear triatomic: count translational and rotational terms, estimate C_V and γ with vibration frozen.
5. An atom in a solid has <E> = 3 k_B T classically. Compute <E> per atom at 300 K in eV and per mole in kJ/mol.
6. A gas has measured γ = 1.66. Infer C_V in units of R and the likely molecular structure.
7. Rotational characteristic temperature of H₂ is about 88 K; vibrational about 6300 K. Predict C_V of H₂ at 50 K, 300 K, and (formally) 7000 K, in units of R.
8. Diamond C_V ≈ 6 J/(mol·K) at 300 K. Express as a fraction of the Dulong–Petit value and explain in one or two sentences.

### Essay

1. State equipartition precisely, including both conditions (quadratic, classical limit), and give one failure of each condition.
2. Explain the diatomic C_V puzzle as it appeared to nineteenth-century physicists and how level spacing resolves it. Why was this a crisis rather than a detail?
3. "Temperature measures average kinetic energy." Assess this claim using equipartition, a solid, and a two-level system.

## Solutions

1. Monatomic: C_V = (3/2) R = 12.5 J/(mol·K), C_p = (5/2) R, γ = 1.67. Diatomic: C_V = (5/2) R = 20.8 J/(mol·K), γ = 7/5 = 1.40.
2. Moles = 1000/63.5 = 15.7 mol. C ≈ 3 R per mole = 24.9 J/(mol·K). Heat = 15.7 × 24.9 × 50 ≈ 19,600 J ≈ 20 kJ. Check against copper's measured specific heat 385 J/(kg·K): 1.0 × 385 × 50 = 19,250 J. Close.
3. At 300 K, k_B T is well below ε (x = 1000/300 = 3.3): mostly frozen, contribution well below R, of order a few tenths of R at most. At 3000 K, x = 0.33: nearly classical, close to R per mole.
4. Nonlinear molecule: 3 translation + 3 rotation = 6 terms, C_V = 3 R = 24.9 J/(mol·K), C_p = 4 R, γ = 1.33.
5. <E> = 3 × 0.0259 = 0.0776 eV per atom. Per mole: 3 RT = 3 × 2.494 = 7.48 kJ/mol.
6. γ = (C_V + R)/C_V = 1.66 gives C_V ≈ (3/2) R: monatomic gas, no rotation or vibration.
7. At 50 K rotation partly frozen: C_V between (3/2) R and (5/2) R, closer to (3/2) R. At 300 K: (5/2) R. At 7000 K vibration active: (7/2) R formally, though dissociation intervenes in reality.
8. 6/24.9 ≈ 0.24, about a quarter. Diamond's stiff bonds give large vibrational spacings (Debye temperature about 2200 K), so most modes are frozen at 300 K.

## Summary

Equipartition: each quadratic energy term averages (1/2) k_B T in the classical limit k_B T large compared with level spacing. Counting terms predicts C_V and γ for gases and the Dulong–Petit 3 R for solids. Freeze-out when k_B T falls below a mode's spacing explains diatomic gases, diamond, and the fall of heat capacities at low temperature.

What you can now do: count quadratic terms, predict C_V and γ, decide which modes are active at a given T, and state equipartition's conditions and failures.

Forward: Topic 7 applies the Gaussian behind equipartition to gas speeds and the atmosphere; stat-quantum-statistics replaces classical counting where it breaks.
