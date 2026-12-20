# Topic 5 — Gibbs Free Energy: The Potential for a World at Constant Pressure

Almost nothing you care about happens in a rigid sealed vessel. Chemistry happens in open beakers under the atmosphere. Biology happens at roughly constant pressure. A boiler, a fuel cell, a rusting nail, ice melting in a drink — all exchange volume with surroundings at essentially fixed pressure while a thermostat, or the sheer size of the environment, fixes temperature. The potential built for exactly those constraints is the **Gibbs free energy**, G = H − TS = U + pV − TS, where H = U + pV is enthalpy. If Topic 4 was the physicist's potential, this is the chemist's and engineer's, and it is the most used quantity in all of applied thermodynamics. Phase equilibrium, reaction direction, battery voltage, and solubility are all G questions.

The construction mirrors Topic 4 with one more Legendre transform. Start dU = T dS − p dV. Enthalpy H = U + pV swaps V for p: dH = T dS + V dp. Then G = H − TS swaps S for T:

dG = −S dT + V dp (+ μ dN when composition changes; Topic 6).

So G is naturally a function of T and p, the variables the laboratory actually sets, with S = −(∂G/∂T)_p and V = (∂G/∂p)_T. Know G(T, p) and, as with F, you know the equilibrium system completely. Note the sign difference from F: volume enters with +V dp because raising pressure at fixed T raises G for ordinary matter (V positive) — squeezing a system makes its Gibbs energy higher, which is why pressure favours denser phases, the Clapeyron sign logic in another dress.

The work meaning needs one careful distinction. At constant T, total maximum work is −ΔF (Topic 4). But at constant pressure, part of that work is mere expansion work pΔV against the atmosphere — usually unavoidable and usually not what you want to harvest. Subtracting it: maximum **non-expansion work** (electrical, shaft, chemical) at constant T and p is −ΔG. A battery's electrical work per mole of reaction, a fuel cell's output, a muscle's contraction: all capped by −ΔG. If ΔG is positive, at least ΔG of non-expansion work must be supplied, as in electrolysis or charging a battery. And the equilibrium principle: at constant T and p, spontaneous change has ΔG < 0, equilibrium minimises G. This single sentence organises phase transitions (Topic 8), chemical equilibrium, and electrochemistry.

For a change at constant T, ΔG = ΔH − TΔS, the contest met in the second-law sprint: enthalpy favours exothermic, low-energy arrangements; entropy favours disordered ones, weighted by T. Four sign combinations give four behaviours. ΔH negative, ΔS positive: spontaneous at all T. ΔH positive, ΔS negative: spontaneous at no T (work input required). Both negative: spontaneous below crossover T = ΔH/ΔS (freezing, many condensations, gas-consuming reactions). Both positive: spontaneous above crossover (melting, boiling, decompositions that release gas). Melting ice is the cleanest example: ΔH = +6.01 kJ/mol, ΔS = +22.0 J/(mol·K), crossover 6010/22.0 = 273 K. Above it G falls on melting; below it G falls on freezing; at it, ΔG = 0 and phases coexist. Every first-order transition temperature is such a crossover, and Topic 3's boundary slope describes how the crossover moves when pressure shifts both ΔH and ΔS slightly.

Temperature and pressure dependence of G itself follow from the differential. At constant p, (∂G/∂T)_p = −S: G falls with T, faster for higher-entropy phases. Plot G against T for solid, liquid, vapour and the stable phase at each T is whichever curve is lowest; crossings are transition temperatures, and vapour's curve, with the largest S, falls steepest and eventually wins at high T. That one picture explains the entire sequence solid → liquid → gas on heating. At constant T, (∂G/∂p)_T = V: G rises with pressure, fastest for the largest-volume phase (gas), so pressure eventually makes condensed phases win. The phase diagram of Topic 1 is the shadow cast by these competing G surfaces; Topic 8 makes that precise.

Numbers anchor the scale. Formation Gibbs energies: ΔG_f° for liquid water is −237 kJ/mol, for CO₂ gas −394 kJ/mol. Burning methane: ΔG° ≈ −818 kJ/mol, so at most 818 kJ of electrical work per mole of methane in a perfect fuel cell, versus ΔH = −890 kJ/mol of heat on plain burning. The ratio 818/890 = 92% is the fuel cell's thermodynamic ceiling, far above a heat engine's Carnot-limited conversion of the same fuel — because a fuel cell is not a heat engine and Carnot does not apply to it directly. That comparison is the practical cash value of knowing which potential governs which device.

As with F, only ΔG for a specified change under specified conditions means anything; standard values ΔG° refer to stated standard states (usually 1 bar, specified T, pure substances or 1 mol/L). Away from standard conditions G shifts with composition — the chemical potential machinery of Topic 6 — which is how concentration and partial pressure move equilibria.

> **Misconception:** "ΔG negative means the reaction releases heat." No: ΔG = ΔH − TΔS. Melting ice has ΔG negative above 0 °C while absorbing heat (ΔH positive). Endothermic spontaneous processes are entropy-driven. Heat release is ΔH's story; direction is ΔG's. Confusing them misjudges every dissolution and melting process.

> **Misconception:** "At equilibrium ΔG is zero, so nothing is happening and G is zero." At equilibrium the change in G for further net conversion is zero because G is at its minimum under the constraints — its value there is generally not zero, and microscopically forward and reverse processes continue at equal rates. Ice and water at 0 °C exchange molecules constantly; the macroscopic amounts hold still. Equilibrium is balance, not absence.

## Worked checks

**Check 1 — melting crossover, molar form.** ΔH_fus = 6010 J/mol, ΔS_fus = 22.0 J/(mol·K). At 280 K: ΔG = 6010 − 280 × 22.0 = 6010 − 6160 = −150 J/mol, melting spontaneous. At 265 K: ΔG = 6010 − 5830 = +180 J/mol, freezing spontaneous. Small numbers near crossover: near a transition, ΔG is a small difference of large terms, which is why transition temperatures are sharp yet the driving force near them is gentle — and why supercooling by a few degrees is easy (Topic 2).

**Check 2 — G curves and boiling.** Vaporisation at 1 atm: ΔH = 40.7 kJ/mol, ΔS = 109 J/(mol·K). Crossover T = 40,700/109 = 373 K. At 350 K, ΔG = 40,700 − 350 × 109 = +2550 J/mol: condensation favoured at 1 atm, matching Topic 3 (vapour pressure below 1 atm at 350 K, so vapour at 1 atm condenses). Two routes — Clapeyron and ΔG — one conclusion. Cross-checks like this are how you catch sign errors.

**Check 3 — battery ceiling.** A cell reaction with ΔG = −200 kJ/mol transferring 2 mol of electrons per mole of reaction: maximum electrical work 200 kJ/mol, and voltage E = −ΔG/(nF) with F = 96,485 C/mol gives E = 200,000/(2 × 96,485) = 1.04 V. Real cells deliver less under load; the open-circuit voltage approaches this ceiling. Magnitude: ordinary cells are 1–4 V, so ΔG values of 100–800 kJ/mol for multi-electron reactions are the right scale.

**Check 4 — pressure effect on G.** Compress liquid water isothermally from 1 to 100 atm. ΔG ≈ V Δp (V nearly constant) = 18 × 10⁻⁶ m³/mol × 99 × 101,325 Pa ≈ 181 J/mol. Tiny beside RT = 2494 J/mol. For 1 mol of ideal gas over the same pressure ratio, ΔG = RT ln 100 = 11,490 J/mol. Condensed phases barely notice pressure in G; gases notice enormously. That asymmetry drives gas solubility, vapour pressure, and pressure's grip on equilibria involving gases.

## Calculation exercises

1. A reaction at constant T, p has ΔH = −120 kJ/mol and ΔS = −200 J/(mol·K). Find ΔG at 300 K and 700 K, the crossover temperature, and the spontaneous range.
2. A process has ΔH = +50 kJ/mol, ΔS = +160 J/(mol·K). Find ΔG at 250 K and 400 K and the crossover. Which sign combination is this, and name a phase transition of this type.
3. Using ΔH_vap = 40.7 kJ/mol and ΔS_vap = 109 J/(mol·K) (at 373 K, 1 atm), estimate ΔG of vaporisation at 320 K at 1 atm, treating ΔH and ΔS as constant. Is boiling spontaneous? Is evaporation into dry air at 320 K possible? Distinguish the two.
4. A fuel-cell reaction has ΔG = −237 kJ/mol and ΔH = −286 kJ/mol (hydrogen + oxygen to liquid water). Find the maximum electrical work per mole, the heat rejected in reversible operation, and the ceiling efficiency as electrical work over enthalpy. Compare with a Carnot engine between 600 K and 300 K.
5. From dG = −S dT + V dp, explain in one sentence each why heating favours the gas phase and why compression favours condensed phases. Use the signs of the derivatives.
6. Estimate ΔG for compressing 1 mol of liquid ethanol (molar volume 58 cm³/mol) from 1 atm to 50 atm isothermally, and for 1 mol of ideal gas over the same pressures at 300 K. Comment on the ratio.
7. Ice melting at 273 K has ΔG = 0. Using ΔH and ΔS values from the text, find ΔG of melting at 273 K if pressure rises enough to shift ΔG by VΔp terms — instead, simpler: state which phase pressure favours for water and connect it to (∂G/∂p)_T = V for each phase. Which phase's G rises faster with p?
8. A reaction has ΔG° = +30 kJ/mol at 300 K. A student says it can never occur. Give two distinct ways it can still proceed (coupling; non-standard composition previewed) and the minimum work input per mole if driven directly at constant T, p.

## Essay prompts

1. Derive why maximum non-expansion work at constant T, p is −ΔG, starting from the Topic 4 result for total work. Why is expansion work subtracted, and when would you not want to subtract it?
2. Sketch in words the G-versus-T curves for solid, liquid, and vapour of a typical substance. Explain crossings, slopes, and why the vapour curve must eventually win at high T and lose at low T.
3. "ΔG tells you whether, kinetics tells you how fast." Defend this with two examples in opposite corners: spontaneous but immeasurably slow; non-spontaneous but routinely driven. What extra quantity would you need to predict rates?

## Solutions

1. At 300 K: ΔG = −120,000 + 60,000 = −60 kJ/mol, spontaneous. At 700 K: ΔG = −120,000 + 140,000 = +20 kJ/mol, not spontaneous. Crossover T = 120,000/200 = 600 K; spontaneous below 600 K.
2. At 250 K: ΔG = 50,000 − 40,000 = +10 kJ/mol. At 400 K: ΔG = 50,000 − 64,000 = −14 kJ/mol. Crossover 50,000/160 = 312 K. Both positive: endothermic, entropy-driven, like melting or boiling.
3. ΔG ≈ 40,700 − 320 × 109 = +5820 J/mol: boiling at 1 atm not spontaneous at 320 K. Evaporation into dry air is still possible because the vapour produced is at low partial pressure, not 1 atm; composition/pressure of the product changes ΔG (Topic 6). Boiling and evaporation are different processes thermodynamically.
4. Maximum electrical work 237 kJ/mol. Reversible heat rejected = 286 − 237 = 49 kJ/mol (the TΔS term; ΔS negative for forming liquid water from gases). Ceiling efficiency 237/286 = 83%. Carnot between 600 and 300 K is 50%. The fuel cell beats it because it converts chemical free energy directly, not heat from a hot reservoir.
5. (∂G/∂T)_p = −S, largest S for gas, so gas G falls fastest with T and wins when hot. (∂G/∂p)_T = V, largest V for gas, so gas G rises fastest with p and loses under compression.
6. Ethanol: ΔG ≈ 58 × 10⁻⁶ × 49 × 101,325 ≈ 288 J/mol. Gas: RT ln 50 = 2494 × 3.91 = 9750 J/mol. Ratio about 34. Pressure moves gas-phase G far more than liquid G.
7. Pressure favours liquid water, the denser phase. G_ice rises faster with p because V_ice > V_liquid (19.65 vs 18.0 cm³/mol), so at higher p the liquid's G curve sits lower and melting occurs at lower T — Clapeyron's negative slope again.
8. Couple it to a sufficiently negative-ΔG process so the total is negative; or change composition/pressures away from standard state so actual ΔG differs from ΔG° (Topic 6). Driven directly, minimum non-expansion work input is 30 kJ/mol.

## Summary

Gibbs free energy G = H − TS is the potential for constant T and p: dG = −S dT + V dp, maximum non-expansion work −ΔG, equilibrium at minimum G, spontaneity ΔG < 0. The form ΔG = ΔH − TΔS organises all four sign combinations and every transition crossover, while G-versus-T and G-versus-p slopes explain the phase sequence and pressure's preference for dense phases. You can now judge reactions and phase changes at bench conditions, compute work ceilings for cells and fuel cells, and read transition temperatures as G-curve crossings. Forward: Topic 6 adds composition through chemical potential (node thermo-phase-transitions); electrochemistry and chemical equilibrium build directly on ΔG.
