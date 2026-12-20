# Topic 8 — Free Energy and Spontaneity: A Preview

Ice melts on a warm day and water freezes on a cold night, both spontaneously, both at the same pressure. A gas expands into a vacuum; a battery drives a motor; a chemical reaction runs one way and not the other. "Spontaneous" in thermodynamics means a process that proceeds on its own under the given conditions, without continuous work input — it says nothing about speed. Diamond converting to graphite is spontaneous and takes geological time. This topic introduces **free energy**, the bookkeeping device that turns the entropy law of Topic 7 into a practical test you can apply to a system alone, without tracking the whole surroundings each time. It is a preview: the full machinery belongs to the chemical thermodynamics sprint, but the core ideas are needed now to complete the second law's story.

The problem with ΔS_total ≥ 0 as a working criterion is that it requires accounting for the surroundings. Usually the surroundings are a reservoir at fixed temperature T (and often fixed pressure). Then the surroundings' entropy change can be expressed through the system's heat exchange, and the total criterion collapses into a condition on a single system quantity. Two versions matter.

**Helmholtz free energy**, F = U − TS. For a process at constant temperature and volume, the criterion ΔS_total ≥ 0 becomes ΔF ≤ 0: spontaneous change decreases F, equilibrium is the minimum of F, and the maximum work obtainable from the process at constant T is −ΔF. The name "free" means free to do work: of the internal energy U, the part TS is bound up with entropy and unavailable as work at temperature T; F is the available part.

**Gibbs free energy**, G = H − TS, where H = U + pV is enthalpy from the first-law sprint. For constant temperature and pressure — the conditions of most chemistry and biology, open to the atmosphere — spontaneous change satisfies ΔG ≤ 0, equilibrium minimises G, and −ΔG is the maximum non-expansion work (electrical, chemical) obtainable. A battery's voltage, a fuel cell's output, and whether a reaction proceeds are all ΔG questions. From G = H − TS, for a process at constant T: ΔG = ΔH − TΔS. This one equation organises a great deal: exothermic processes (ΔH negative) are favoured, entropy-increasing processes (ΔS positive) are favoured, and temperature weights the contest between them.

Apply it to melting ice. Melting 1 kg: ΔH = +334,000 J (heat absorbed at constant pressure), ΔS = +1223 J/K (Topic 5). At T = 300 K: ΔG = 334,000 − 300 × 1223 = 334,000 − 366,900 = −32,900 J, negative: melting is spontaneous at 300 K. At T = 260 K: ΔG = 334,000 − 260 × 1223 = +16,000 J, positive: melting is not spontaneous; freezing is (ΔG negative for the reverse). At T = 273.15 K, ΔG = 0: ice and water coexist in equilibrium, neither direction favoured. The crossover temperature is T = ΔH/ΔS = 334,000/1223 = 273 K, recovering the melting point from energy and entropy data. That is the pattern for every phase transition and many reactions: find ΔH and ΔS, and the sign of ΔH − TΔS tells you which way nature goes at each temperature.

> **Misconception:** "Spontaneous means fast, and non-spontaneous means impossible." Spontaneous means thermodynamically favoured (ΔG negative at constant T, p); kinetics decides speed. Hydrogen and oxygen at room temperature have a hugely negative ΔG for forming water yet sit unreacted until a spark supplies activation energy. Conversely, a non-spontaneous process (ΔG positive) happens readily if work is supplied: electrolysis splits water, a refrigerator freezes it. ΔG tells you the direction and the minimum work bill, not the timetable.

> **Misconception:** "ΔG negative means the system entropy increases." Melting increases system entropy, but freezing at 260 K decreases system entropy and is spontaneous, because ΔH is sufficiently negative. Spontaneity is the contest ΔH versus TΔS, not either term alone. Judging by system entropy alone is the error Topic 7 warned against; ΔG exists precisely to fold the surroundings in correctly.

## Worked checks

**Check 1 — gas expansion as free energy.** One mole of ideal gas expands isothermally at 300 K from V to 2V. ΔU = 0, ΔS = 5.76 J/K, so ΔF = ΔU − TΔS = −1730 J. Maximum work obtainable is 1730 J, matching the reversible work of Topic 1. Free expansion obtains zero work and wastes the entire 1730 J of free-energy decrease — the same destroyed work potential computed via T₀S_gen in Topic 6. Two accountings, one number; use whichever fits the problem.

**Check 2 — a reaction's temperature crossover.** A reaction has ΔH = −100 kJ/mol and ΔS = −200 J/(mol·K) (exothermic but ordering, like a gas being consumed to form a solid). At 300 K: ΔG = −100,000 − 300 × (−200) = −40,000 J/mol, spontaneous. At 600 K: ΔG = −100,000 + 120,000 = +20,000 J/mol, not spontaneous. Crossover at T = ΔH/ΔS = 500 K. Heating can reverse a reaction's favoured direction when ΔH and ΔS share a sign; industrial chemistry exploits this in both directions.

**Check 3 — minimum work to freeze.** Freezing 1 kg of water at 300 K (in a warm room): ΔG_freezing = +32,900 J from the melting calculation above, so at least 32.9 kJ of work is required in the reversible limit. A real freezer with COP 2.0 removing 334 kJ of latent heat uses 167 kJ of work, five times the minimum. The gap is irreversibility, now expressed as excess work over ΔG. (Strictly, the freezer also cools below 273 K and has other loads; the comparison is order-of-magnitude honest.)

**Check 4 — equilibrium condition.** At constant T and p, equilibrium is ΔG = 0 for any infinitesimal further change: G is minimised. Ice–water at 273.15 K, a saturated solution with undissolved salt, a battery at rest with its reaction balanced — all are G minima under their constraints. Disturb T or p and the minimum shifts; the system follows. Much of chemical thermodynamics is the art of computing where the minimum sits.

What this preview deliberately omits: how ΔG depends on composition and concentration (chemical potential), how equilibrium constants follow from ΔG, activity corrections, and electrochemical cells in detail. Those are the next thermodynamics sprint's core. What you should carry forward is the structure: second law as ΔS_total ≥ 0; surroundings folded in to give ΔF ≤ 0 at constant T, V and ΔG ≤ 0 at constant T, p; ΔG = ΔH − TΔS as the contest between energy and entropy; −ΔG as maximum useful work and +ΔG as minimum work input. With that, engines, refrigerators, phase changes, and reactions all sit in one accounting system.

## Calculation exercises

1. A process at constant T, p has ΔH = −50 kJ and ΔS = +100 J/K at T = 300 K. Find ΔG and state spontaneity.
2. A process has ΔH = +80 kJ, ΔS = +200 J/K. Find ΔG at 300 K and at 500 K, and the crossover temperature.
3. Using ΔH_fusion = 334,000 J/kg and ΔS_fusion = 1223 J/(kg·K), find ΔG for melting 1 kg at 280 K and at 265 K. Which direction is spontaneous at each?
4. One mole of ideal gas is compressed isothermally at 350 K from 4V to V. Find ΔS, ΔF, and the minimum work input. Compare with reversible work nRT ln 4.
5. A battery reaction has ΔG = −200 kJ/mol at constant T, p. What is the maximum electrical work per mole? If the battery delivers 150 kJ/mol, where did the rest go?
6. Vaporising 1 kg of water at 373.15 K: ΔH = 2.26 × 10⁶ J, ΔS = 6060 J/K (from Topic 5, exercise 5, per kg half of 12,100). Compute ΔG and interpret. Then estimate ΔG at 350 K assuming ΔH, ΔS roughly constant, and state whether boiling is spontaneous at 350 K at 1 atm.
7. A reaction with ΔH = +30 kJ/mol and ΔS = −50 J/(mol·K): find ΔG at 300 K. Can any temperature make it spontaneous (with ΔH, ΔS constant)? Explain.
8. Electrolysis: splitting 1 mol of liquid water into H₂ and (1/2)O₂ has ΔG = +237 kJ/mol at 298 K. Minimum electrical work per mole? Per kilogram of water (55.5 mol)? Why do real electrolysers use more?

## Essay prompts

1. Derive in words why ΔG ≤ 0 at constant T, p is the same statement as ΔS_total ≥ 0. Where does the surroundings' entropy go in the algebra?
2. "If ΔG is negative the reaction will happen; if positive it cannot." Correct both halves using kinetics and work input, with examples.
3. Explain the melting of ice above 273 K and freezing below it purely through ΔG = ΔH − TΔS. Why does temperature flip the direction?

## Solutions

1. ΔG = −50,000 − 300 × 100 = −80,000 J = −80 kJ. Spontaneous; both terms favour it.
2. At 300 K: ΔG = 80,000 − 60,000 = +20 kJ, not spontaneous. At 500 K: ΔG = 80,000 − 100,000 = −20 kJ, spontaneous. Crossover T = 80,000/200 = 400 K. Endothermic, entropy-driven processes switch on when heated.
3. At 280 K: ΔG = 334,000 − 280 × 1223 = 334,000 − 342,440 = −8440 J, melting spontaneous. At 265 K: ΔG = 334,000 − 324,095 = +9905 J, melting not spontaneous; freezing is, with ΔG = −9905 J.
4. ΔS = nR ln(1/4) = −11.5 J/K. ΔF = ΔU − TΔS = 0 − 350 × (−11.5) = +4030 J. Minimum work input 4030 J, equal to reversible work nRT ln 4 = 8.314 × 350 × 1.386 = 4030 J. Consistent, as it must be.
5. Maximum electrical work = 200 kJ/mol. Delivering 150 kJ/mol means 50 kJ/mol was dissipated as extra heat through irreversibilities: internal resistance, overpotentials, side reactions. The ΔG ceiling is not negotiable; approaching it is engineering.
6. ΔG = 2.26 × 10⁶ − 373.15 × 6060 = 2.26 × 10⁶ − 2.261 × 10⁶ ≈ 0. Liquid and vapour in equilibrium at the boiling point, as expected. At 350 K: ΔG ≈ 2.26 × 10⁶ − 350 × 6060 = 2.26 × 10⁶ − 2.121 × 10⁶ = +139,000 J, positive: boiling at 1 atm is not spontaneous at 350 K; condensation is favoured. (At lower pressure the boiling point drops; pressure dependence comes next sprint.)
7. ΔG = 30,000 − 300 × (−50) = +45,000 J/mol. No: ΔH positive and −TΔS positive at all T, so ΔG is always positive. Both energy and entropy oppose it; only work input can drive it.
8. Minimum work = 237 kJ/mol. Per kilogram: 55.5 × 237 = 13,150 kJ ≈ 13.2 MJ, about 3.7 kWh. Real electrolysers use more because of overpotential, resistive heating, and gas-handling losses — irreversibility again, measured against the ΔG floor.

## Summary

Free energy folds the surroundings into a system-only spontaneity test: ΔF ≤ 0 at constant T, V; ΔG ≤ 0 at constant T, p; ΔG = ΔH − TΔS; −ΔG is maximum useful work, +ΔG minimum work input; equilibrium minimises G. Spontaneity is direction, not speed. You can now judge phase changes and reactions, find crossover temperatures, and compute work limits. Forward: the chemical thermodynamics sprint develops ΔG with composition, equilibrium constants, and cells; statistical mechanics later grounds entropy in S = k ln Ω.
