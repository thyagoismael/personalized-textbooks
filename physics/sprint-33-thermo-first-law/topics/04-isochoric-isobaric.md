# Topic 4 — Isochoric and Isobaric Processes

Heat a sealed, rigid bottle and all the heat stays inside as internal energy. Heat gas under a free piston and part of the heat escapes immediately as expansion work, lifting the piston. Same gas, same temperature rise, different heat required. These two processes — constant volume and constant pressure — are the simplest applications of the first law, and the difference between them defines the two heat capacities of Topic 7.

Convention reminder: Q into the system positive, W done by the system positive, ΔU = Q − W. Diatomic gas values used below: Cv = (5/2)R ≈ 20.79 J/(mol·K), and Cp, defined shortly, = (7/2)R ≈ 29.10 J/(mol·K). Monatomic: Cv = (3/2)R ≈ 12.47, Cp = (5/2)R ≈ 20.79 J/(mol·K).

## Isochoric: constant volume

**Isochoric** means V constant (Greek isos, equal; choros, space). On the p–V diagram it is a vertical line. No volume change means no boundary work:

$$W = 0, \qquad Q_V = ΔU = n C_v ΔT$$

Every joule of heat becomes internal energy. Pressure rises in proportion to absolute temperature, p/T = constant for fixed n and V, from pV = nRT. A pressure cooker, a sealed gas cylinder in a fire, the air in a rigid tyre warming in the sun: all approximately isochoric. The fire case shows the danger quantitatively — heat a cylinder from 300 K to 600 K and pressure doubles, whatever the starting pressure was. Relief valves exist because this arithmetic is unforgiving.

The subscript in Q_V is a warning label: heat is path-dependent, so "the heat for a 50 K rise" is meaningless until the path is named. At constant volume it is nCvΔT. At constant pressure it is more, as follows.

## Isobaric: constant pressure

**Isobaric** means p constant: a horizontal line on the p–V diagram. This is gas under a free piston, or in an open vessel against the atmosphere. Work is the rectangle:

$$W = pΔV = nRΔT$$

where the second form uses pΔV = Δ(nRT) at constant p. Internal energy still depends only on temperature for an ideal gas, ΔU = nCvΔT. The first law then gives the heat:

$$Q_p = ΔU + W = nC_vΔT + nRΔT = n(C_v + R)ΔT = nC_pΔT$$

which defines **Cp = Cv + R** for an ideal gas, the molar heat capacity at constant pressure. The extra R per mole per kelvin is exactly the expansion work: at constant pressure, each kelvin of warming buys nR joules of work output, and the heater must pay for it on top of the internal energy increase. For diatomic gas, of every 29.10 J of heat per mole per kelvin, 20.79 J stays as U and 8.314 J leaves as work: about 71 percent stays, 29 percent leaves. For monatomic gas the split is 60/40. Remember the split; it is a fast sanity check on any isobaric calculation.

Cooling reverses all signs: isobaric contraction, W negative, heat flows out, |Q_p| larger than |ΔU| because the surroundings also do work on the gas as it shrinks, and that energy must leave as heat too.

> **Misconception:** "Cp is bigger than Cv because at constant pressure the gas is somehow harder to heat, molecule by molecule." No — the molecules need exactly the same internal energy increase for the same ΔT. Cp is bigger because the heater is paying two bills: internal energy and expansion work. If the piston were clamped, the second bill vanishes and you are back to Cv. Heat capacity is a property of the process, not just the substance, which is why it carries a subscript.

## Worked checks

**Check 1.** One mole of air in a rigid bottle, 300 K to 350 K. Q_V = 1 × 20.79 × 50 ≈ 1040 J. Pressure rises by factor 350/300 ≈ 1.167; from 1.00 atm to about 1.17 atm. Check: ΔU = Q since W = 0. Consistent.

**Check 2.** The same mole under a free piston at 1.013×10⁵ Pa, same 50 K rise. ΔU is unchanged, ≈ 1040 J, because endpoints in temperature are the same. W = nRΔT = 8.314 × 50 ≈ 416 J. Q_p = 1040 + 416 ≈ 1456 J, and directly nCpΔT = 29.10 × 50 = 1455 J. Volume check: V₁ = nRT/p = 8.314 × 300/101300 ≈ 0.0246 m³; ΔV = nRΔT/p ≈ 0.00410 m³; pΔV ≈ 416 J. Three routes, one answer. This redundancy is your error detector.

**Check 3.** A gas cylinder (rigid, V = 0.040 m³) holds air at 1.5×10⁶ Pa and 300 K. It is heated to 450 K. Pressure becomes 1.5×10⁶ × 450/300 = 2.25×10⁶ Pa. Amount: n = pV/(RT) = 1.5×10⁶ × 0.040/(8.314 × 300) ≈ 24.1 mol. Heat required: Q = nCvΔT = 24.1 × 20.79 × 150 ≈ 75,000 J. A 1 kW heater needs at least 75 s, ignoring the steel. Plausible, and the pressure figure is the one that matters for safety.

Real processes are rarely exactly isochoric or isobaric, but they are the two rails other processes run between, and every cycle in Topic 8 is built from segments like these. When a problem says "rigid container," write W = 0 immediately. When it says "free piston" or "open to the atmosphere," write p constant and expect W = nRΔT. Translating words into constraints is half the skill.

A mixed example shows the translation habit. A cylinder with a piston held by a latch is heated: until the latch releases, the process is isochoric and pressure climbs; once the piston moves freely against the atmosphere, the process becomes isobaric and volume grows at fixed pressure. One apparatus, two constraints in sequence, and the correct formula changes at the latch point. Real machinery is full of such switches — valves opening, pistons reaching stops, relief valves lifting. When a problem describes a device, list the constraints in order before writing any equation. Constraint first, formula second: that ordering prevents most wrong-process errors, which are far more common than arithmetic slips.

## Exercises — calculation

1. Two moles of helium in a rigid tank warm from 280 K to 340 K. Find Q, W, ΔU.
2. Two moles of nitrogen under a free piston warm from 280 K to 340 K. Find ΔU, W, Q.
3. A rigid vessel holds gas at 2.0×10⁵ Pa and 300 K. To what temperature must it be heated for pressure to reach 3.0×10⁵ Pa?
4. One mole of diatomic gas at constant pressure cools from 400 K to 300 K. Find W, ΔU, Q with signs.
5. At constant pressure, 1 mol of monatomic gas absorbs 1040 J of heat. Find ΔT, ΔU, and W.
6. A free piston holds 0.50 mol of air at 1.013×10⁵ Pa and 300 K. It is heated until volume doubles. Find final T, W, ΔU, Q.
7. A rigid 0.020 m³ tank contains air at 8.0×10⁵ Pa, 300 K. Find n, then Q needed to reach 400 K, then final pressure.
8. The same temperature rise ΔT = 100 K for 1 mol diatomic gas requires how much more heat at constant pressure than at constant volume? Express also as a percentage.

## Exercises — essay

1. A sealed aerosol can warns against heating. Using isochoric arithmetic, explain the hazard with numbers, and why the warning is about temperature, not about the can's contents burning.
2. Explain to a shopkeeper why heating air in an open pot and in a sealed bottle to the same temperature takes different amounts of heat, and where the extra heat goes in the open case.
3. "Heat capacity" sounds like a property of a substance, like density. Argue from this topic that it is partly a property of the process. What goes wrong if a table lists "the" heat capacity of a gas with no subscript?

## Solutions to calculation exercises

1. W = 0. ΔU = Q = 2 × 12.47 × 60 ≈ 1496 J.
2. ΔU = 2 × 20.79 × 60 ≈ 2495 J. W = nRΔT = 2 × 8.314 × 60 ≈ 998 J. Q = 2495 + 998 ≈ 3493 J. Check nCpΔT = 2 × 29.10 × 60 = 3492 J.
3. T₂ = 300 × 3.0/2.0 = 450 K.
4. ΔU = 20.79 × (−100) = −2079 J. W = 8.314 × (−100) = −831 J. Q = ΔU + W = −2910 J. Heat out exceeds internal energy drop because compression work also enters and must leave.
5. ΔT = Q/(nCp) = 1040/20.79 = 50 K. ΔU = 12.47 × 50 ≈ 624 J. W = Q − ΔU ≈ 416 J. Split 60/40, as predicted.
6. Constant p, V doubles, so T doubles: 600 K. W = nRΔT = 0.5 × 8.314 × 300 ≈ 1247 J. ΔU = 0.5 × 20.79 × 300 ≈ 3119 J. Q ≈ 4366 J.
7. n = 8.0×10⁵ × 0.020/(8.314 × 300) ≈ 6.41 mol. Q = ΔU = 6.41 × 20.79 × 100 ≈ 13,330 J. p₂ = 8.0×10⁵ × 400/300 ≈ 1.07×10⁶ Pa.
8. Extra = nRΔT = 831 J. Q_V = 2079 J, Q_p = 2910 J; extra is 40 percent of Q_V. (Cp/Cv = 1.40 for diatomic gas; Topic 7 names this ratio γ.)

## Summary

Isochoric: W = 0, Q_V = ΔU = nCvΔT, p proportional to T. Isobaric: W = pΔV = nRΔT, ΔU = nCvΔT, Q_p = nCpΔT with Cp = Cv + R. The Cp − Cv difference is expansion work, not molecular stubbornness. Diatomic split at constant pressure: about 71 percent of heat stays as U, 29 percent leaves as work.

**What you can now do:** compute Q, W, ΔU for constant-volume and constant-pressure processes; translate "rigid" and "free piston" into constraints; check isobaric answers by the energy split.

**Forward:** Topic 5 holds T constant instead, where ΔU = 0 and heat converts entirely to work. Topic 7 returns to Cp, Cv, and their ratio γ.
