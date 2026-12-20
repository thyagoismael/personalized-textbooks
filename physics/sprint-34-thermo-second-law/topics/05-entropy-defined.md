# Topic 5 — Entropy Defined: dS = dQ_rev/T

Drop a hot horseshoe into a bucket of cold water. The shoe cools, the water warms slightly, and they meet at a common temperature. Energy is conserved to the joule. Yet nobody expects the reverse: the water cooling further while the shoe heats itself back to glowing. The first law cannot distinguish the two directions. The quantity that does is **entropy**, introduced by Clausius in 1865. This topic defines it precisely, shows why the definition is legitimate, and separates the physics from the vague "disorder" slogan that usually substitutes for it.

Consider any reversible cycle. Break it into many tiny Carnot-like steps, or argue generally from Topic 3: for each small reversible exchange of heat dQ_rev at temperature T (positive into the system), the quantity dQ_rev/T, summed around the whole cycle, equals zero. In symbols, the cyclic sum of dQ_rev/T is zero for every reversible cycle. That is a strong statement. It implies that dQ_rev/T is the differential of a **state function** — a quantity depending only on the state of the system, not on the path taken — exactly as a height difference is path-independent because the sum of height changes around any closed loop is zero. Clausius named that state function entropy, S, defined by

$$dS = dQ_{rev}/T, \qquad \Delta S = \text{sum of } dQ_{rev}/T \text{ along any reversible path}$$

Units: joules per kelvin, J/K. The subscript "rev" is not decoration. The definition requires computing along a reversible path between the two states. If the actual process was irreversible — free expansion, friction, heat across a gap — you may not insert its actual heats into the formula. Instead you invent a reversible path between the same start and end states, compute the sum along that path, and the result is ΔS for the real process too, because S depends only on endpoints. This trick is the workhorse of Topic 6. It feels like cheating the first time; it is exactly as legitimate as computing a height change by a gentle ramp when the actual trip was a fall off a cliff.

Why divide by T? Because the same joule of heat matters more, entropically, at low temperature than at high. Adding 1000 J reversibly at 300 K raises entropy by 3.33 J/K; adding it at 600 K raises entropy by only 1.67 J/K. Heat flowing from hot to cold therefore creates net entropy: the cold side gains more than the hot side loses. That asymmetry is the second law in quantitative form, and Topic 7 states it fully. Intuition: entropy measures, roughly, how spread out energy is among microscopic arrangements; a joule added to an already-hot body, whose molecules already move violently, spreads energy proportionally less than a joule added to a cold, quiet body. The statistical definition S = k ln Ω, where Ω counts microscopic arrangements compatible with the macroscopic state, makes this precise in a later sprint; for now the thermodynamic definition above is complete and sufficient for calculation.

Entropy is a property of a state, like internal energy, pressure, and volume — not a substance, not a fluid, and not "disorder" in the everyday sense of a messy room. A crystal of ice has lower entropy than the same water liquid, and liquid lower than steam, at their respective conditions; those comparisons work because molecular arrangements multiply. But a neatly stacked pile of bricks versus a scattered pile has essentially the same thermodynamic entropy: the arrangement of bricks is not thermal microstate counting at any meaningful scale, and no heat Q/T is involved. Whenever "disorder" talk tempts you, return to dS = dQ_rev/T and compute.

> **Misconception:** "Entropy always increases, so my system's entropy can never go down." The entropy of a *system* decreases routinely: water freezing, gas being compressed isothermally, a refrigerator's interior. What never decreases is the total entropy of system plus surroundings (Topic 7). Local decreases are paid for by larger increases elsewhere, usually heat dumped to the surroundings. Life, refrigerators, and crystal growth all run on this accounting, not against it.

> **Misconception:** "For an irreversible process I can still use ΔS = Q/T with the actual Q." Free expansion disproves it: actual Q = 0, yet ΔS is positive (Topic 6). Using actual heats in irreversible processes is the single most common entropy error. Always route through a reversible path between the same endpoints.

## Worked checks

**Check 1 — isothermal expansion.** One mole of ideal gas expands reversibly and isothermally at 300 K from V to 2V. Q_rev = W = nRT ln 2 = 1730 J. ΔS = Q_rev/T = 1730/300 = 5.76 J/K. Equivalently ΔS = nR ln(V₂/V₁) = 8.314 × 0.693 = 5.76 J/K. Note T cancels: isothermal entropy change of an ideal gas depends only on the volume ratio. Limiting case: no volume change, ΔS = 0. Correct.

**Check 2 — heating at constant pressure.** One kilogram of water (c = 4186 J/(kg·K)) heated reversibly from 300 K to 310 K. Here T changes during the process, so sum dQ_rev/T = mc times the integral of dT/T, giving ΔS = mc ln(T₂/T₁) = 4186 × ln(310/300) = 4186 × 0.0328 = 137 J/K. Approximation check: average T ≈ 305 K, Q = mcΔT = 41,860 J, Q/T_avg = 137 J/K. Agreement confirms the logarithm is doing only a small correction over a narrow range — but over a wide range the logarithm is essential.

**Check 3 — phase change.** Melting 1 kg of ice at 273.15 K absorbs latent heat L = 334,000 J at constant temperature. ΔS = Q_rev/T = 334,000/273.15 = 1223 J/K. Freezing the same kilogram reversibly releases that heat and ΔS = −1223 J/K for the water; the surroundings receiving the heat gain at least as much. Phase changes carry large entropy changes because latent heats are large; remember 1223 J/K per kilogram for melting ice as an anchor.

**Check 4 — adiabatic reversible.** In a reversible adiabatic process dQ_rev = 0 at every step, so ΔS = 0. Such a process is called **isentropic**. The adiabatic legs of the Carnot cycle are isentropic. But an *irreversible* adiabatic process — free expansion, or stirring a liquid with a paddle in an insulated tank — has ΔS greater than zero despite Q = 0, because the reversible path between its endpoints involves heat flow. Adiabatic does not mean isentropic unless reversible. Keep the two words separate.

A last structural point. Entropy, like internal energy, is defined only up to an additive constant in classical thermodynamics: we compute changes ΔS. The third law fixes the constant by setting S = 0 for a perfect crystal at 0 K, which matters for chemistry tables. For engines and processes in this sprint, changes are all we need.

## Calculation exercises

1. 600 J of heat is added reversibly to a large body at 300 K. Find ΔS. Repeat at 600 K and at 150 K.
2. One mole of ideal gas expands reversibly and isothermally at 400 K from 5 L to 20 L. Find Q_rev and ΔS.
3. One mole of ideal gas is compressed reversibly and isothermally at 300 K to one-third of its volume. Find ΔS and Q_rev. Where does the entropy go?
4. 0.50 kg of water is heated reversibly from 20 °C to 80 °C (c = 4186 J/(kg·K)). Find ΔS. Compare with Q/T using T = 300 K throughout, and say why that shortcut errs.
5. How much entropy change when 2.0 kg of steam condenses at 373.15 K? Latent heat of vaporisation L = 2.26 × 10⁶ J/kg.
6. A reversible adiabatic expansion takes a gas from 600 K to 300 K. Find ΔS. The same endpoints are reached by free expansion plus cooling; is ΔS the same? Explain in one sentence.
7. 1000 J flows reversibly out of a reservoir at 400 K into an engine, and 600 J flows reversibly into a reservoir at 240 K from the engine, per cycle. Find ΔS of each reservoir per cycle and the total. What does the total tell you about the engine?
8. Estimate ΔS when 1 mol of ideal gas is heated at constant volume from 300 K to 600 K, with C_v = (3/2)R per mole. Use ΔS = nC_v ln(T₂/T₁).

## Essay prompts

1. Explain why the cyclic sum of dQ_rev/T being zero makes entropy a state function, using the height analogy. Why does path-independence license computing ΔS along an invented reversible path?
2. "Entropy is disorder, so tidying my room decreases entropy and violates the second law." Dismantle this carefully: what is wrong with the definition, and what is the actual entropy accounting of tidying?
3. Why divide by T? Explain, with the hot-to-cold heat flow example, how the 1/T factor encodes irreversibility quantitatively.

## Solutions

1. ΔS = 600/300 = 2.0 J/K. At 600 K: 1.0 J/K. At 150 K: 4.0 J/K. Same heat, larger entropy change at lower temperature.
2. ΔS = nR ln(4) = 8.314 × 1.386 = 11.5 J/K. Q_rev = TΔS = 400 × 11.5 = 4610 J. Check via W = nRT ln 4 = 8.314 × 400 × 1.386 = 4610 J. Consistent.
3. ΔS = nR ln(1/3) = −9.13 J/K. Q_rev = TΔS = −2740 J: heat leaves the gas to the reservoir, whose entropy rises by 2740/300 = 9.13 J/K. Total change zero, as a reversible process requires. The gas's entropy decrease is paid to the reservoir.
4. T₁ = 293.15 K, T₂ = 353.15 K. ΔS = 0.50 × 4186 × ln(353.15/293.15) = 2093 × 0.186 = 390 J/K. Shortcut: Q = 0.50 × 4186 × 60 = 125,580 J; Q/300 = 419 J/K, about 7% high, because much of the heat was actually added above 300 K where each joule carries less entropy. Use the logarithm when T changes appreciably.
5. Heat released = 2.0 × 2.26 × 10⁶ = 4.52 × 10⁶ J at constant 373.15 K. ΔS of the water/steam = −4.52 × 10⁶/373.15 = −12,100 J/K. The surroundings gain at least this much.
6. ΔS = 0, isentropic. Yes, ΔS is the same for any path between the same endpoints, because S is a state function; the irreversible route creates entropy that must be exported as extra heat during the cooling step, which is where the accounting shows up.
7. Hot reservoir: ΔS = −1000/400 = −2.5 J/K. Cold reservoir: ΔS = +600/240 = +2.5 J/K. Total zero: the engine is reversible (Carnot), since Q_c/Q_h = 0.6 = 240/400. Any real engine rejecting more heat would give a positive total.
8. ΔS = 1 × (3/2)(8.314) × ln 2 = 12.47 × 0.693 = 8.64 J/K. Heating at constant volume raises entropy even though volume is fixed; temperature alone carries entropy change.

## Summary

Entropy S is a state function defined by dS = dQ_rev/T along any reversible path, in J/K. For irreversible processes, compute ΔS along an invented reversible path between the same endpoints — never from the actual irreversible heats. Isothermal ideal-gas changes give ΔS = nR ln(V₂/V₁); heating gives mc ln(T₂/T₁); phase changes give Q/T at the transition temperature; reversible adiabatic means ΔS = 0. You can now compute entropy changes for standard processes. Forward: Topic 6 applies this to irreversible processes and measures exactly how much entropy they create.
