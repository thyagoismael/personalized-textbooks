# Topic 5 — The Rectangular Barrier and Quantum Tunnelling

Place a second electrode 1 nm from a metal surface, with vacuum between. Electrons inside the metal face a barrier about 4 eV high and 1 nm wide; classically none escape without 4 eV of kinetic energy toward the surface. Apply a small voltage and a measurable current flows anyway, billions of electrons per second crossing a region where their kinetic energy would be negative. This is **quantum tunnelling**, and it is not exotic: it runs flash memory, limits transistor scaling, powers the scanning tunnelling microscope, and lets the Sun fuse hydrogen at temperatures classical physics says are far too low. This topic derives its size.

## Three regions

A **rectangular barrier**: V = V₀ for 0 < x < a, V = 0 outside, particle energy E < V₀ arriving from the left. Region I (x < 0): incident plus reflected waves, wave number k = √(2mE)/(h/(2π)). Region II (0 < x < a): evanescent, decaying and growing exponentials e^(−κx) and e^(+κx), with κ = √(2m(V₀−E))/(h/(2π)). Both exponentials are needed now, because the region is finite; the growing one is fed by matching at the far wall. Region III (x > a): transmitted wave only, same k as region I since potential returns to zero. Matching ψ and dψ/dx at both boundaries, four equations, gives the exact transmission coefficient:

$$ T = 1/[1 + (V₀² sinh²(κa))/(4E(V₀ − E))] $$

You do not need to memorise the exact form. You need its thick-barrier limit, which covers almost every application. When κa is large, say above 2, sinh(κa) ≈ e^(κa)/2 dominates and:

$$ T ≈ [16E(V₀ − E)/V₀²] × e^(−2κa) $$

The bracket is a prefactor of order unity, at most 4. The exponential does the real work. For estimates, engineers often drop the prefactor entirely:

$$ T ~ e^(−2κa) $$

and accept error within a factor of a few, irrelevant when T itself spans dozens of orders of magnitude. What matters: T depends exponentially on barrier width a, on √(V₀ − E) through κ, and on √m. Small changes in width or height change current by large factors. That sensitivity is simultaneously tunnelling's greatest use (microscope, Topic 7) and greatest nuisance (transistor leakage).

## Numbers that govern devices

Electron, V₀ − E = 1 eV, so κ = 5.12 nm⁻¹. Barrier a = 0.5 nm: T ~ e^(−5.12) ≈ 0.006. Six in a thousand electrons tunnel. a = 1 nm: T ~ e^(−10.24) ≈ 3.6 × 10⁻⁵. a = 2 nm: T ~ e^(−20.5) ≈ 1.3 × 10⁻⁹. Each extra nanometre at this height costs a factor of about 28,000. Raise the barrier to V₀ − E = 4 eV, κ = 10.2 nm⁻¹: a = 0.5 nm gives T ~ 3.6 × 10⁻⁵, a = 1 nm gives 1.3 × 10⁻⁹. Width and height trade through the product κa; the exponent only knows 2κa.

Invert the reasoning for design. A tunnel junction needing T ≈ 10⁻⁶ with 2 eV barrier deficit (κ = 7.2 nm⁻¹) requires 2κa = ln(10⁶) = 13.8, so a = 0.96 nm. Fabrication must control thickness to a fraction of an atomic layer, because 0.1 nm error multiplies T by e^(2 × 7.2 × 0.1) = e^1.44 ≈ 4.2. Atomic-layer deposition exists largely because tunnelling demands it.

## Above the barrier: resonances

If E > V₀, the barrier region oscillates instead of decaying, and T oscillates with energy, reaching exactly T = 1 at **resonances** where an integer number of half-wavelengths fits inside the barrier width, k₂a = nπ. The barrier becomes transparent, like a Fabry-Pérot etalon in optics. Reflection from the two faces cancels. This is not a curiosity: resonant tunnelling diodes (Topic 8) place a well between two barriers so that transmission peaks sharply when an incoming electron's energy matches a well level, producing negative differential resistance used in oscillators. Double barriers with a well between them transmit strongly at resonance even when each barrier alone transmits weakly. Coherence is the cause: amplitudes, not probabilities, add between paths.

## What tunnelling is not

The particle does not borrow energy, does not travel faster than light, and does not have a trajectory through the barrier in any operational sense. Inside the barrier |ψ|² decays; position measurement there, if you could perform it without destroying the setup, would find the particle with small probability, and would change the experiment. Energy is conserved exactly: transmitted electrons emerge with the same total energy E they entered with. The classical phrase "negative kinetic energy inside" signals only that classical concepts fail there, not that conservation laws do. Tunnelling time is a real research topic with subtle definitions; for engineering, current and probability are what matter, and both follow T.

Mass dependence explains selectivity. κ ∝ √m, so protons tunnel far less than electrons through the same barrier, and alpha particles less still, though nuclear barriers are thin enough in femtometres that alpha decay proceeds (Topic 6). Hydrogen tunnelling in chemical reactions, lighter isotope faster, produces kinetic isotope effects chemists measure. Electron tunnelling dominates electronics because electrons are the lightest charged particles available.

> **Misconception:** "Tunnelling is a rare quantum weirdness with no macroscopic consequences." The Sun's core is about 15 million K; classical proton-proton collisions there almost never overcome Coulomb repulsion, yet fusion proceeds by tunnelling and sunlight exists. Flash memory in every phone stores charge behind tunnel oxides. Rarity depends on κa: thin barriers tunnel copiously, thick ones essentially never, and the boundary is calculable.

## Worked examples

**Example 1 — STM-scale gap.** Electron, V₀ − E = 4 eV, a = 0.7 nm. κ = 10.2 nm⁻¹, 2κa = 14.3, T ~ e^(−14.3) ≈ 6 × 10⁻⁷. With attempt rates around 10¹⁵ electrons per second per atom-scale area, currents near nanoamperes result. Topic 7 builds the instrument on exactly this estimate.

**Example 2 — oxide leakage.** Silicon dioxide barrier for electrons, V₀ − E ≈ 3 eV, κ = 5.12√3 = 8.9 nm⁻¹. Oxide thickness 2 nm: T ~ e^(−35.5) ≈ 4 × 10⁻¹⁶ per attempt, but enormous numbers of electrons attempt, so gate leakage in thin-oxide transistors became a first-order power problem, forcing the industry to high-permittivity dielectrics that are physically thicker for the same capacitance. Thickness 1.2 nm: T ~ e^(−21.3) ≈ 6 × 10⁻¹⁰, about a million times leakier. Exponential punishment for scaling.

**Example 3 — prefactor check.** E = 1 eV, V₀ = 2 eV, a = 1 nm. κ = 5.12 nm⁻¹. Bare exponential: e^(−10.24) = 3.6 × 10⁻⁵. Prefactor 16 × 1 × 1/4 = 4. Better estimate T ≈ 1.4 × 10⁻⁴. Factor 4 matters for a current budget, not for feasibility. State which estimate you are using.

## Calculation exercises

1. Electron, V₀ − E = 2 eV, a = 0.8 nm. Estimate T ~ e^(−2κa).
2. Same barrier, a increases to 1.0 nm. By what factor does T fall?
3. Design: need T ≈ 10⁻⁴, V₀ − E = 1 eV. Find a.
4. Electron, V₀ − E = 0.5 eV, a = 2 nm. Estimate T and compare with V₀ − E = 2 eV, a = 1 nm. Explain the equality or difference.
5. A barrier's height deficit doubles from 1 eV to 2 eV at fixed a = 1 nm. Factor change in T?
6. Proton tunnelling: V₀ − E = 1 eV, a = 0.1 nm. Scale κ by √1836 and estimate T. Compare electron, same barrier.
7. Resonance: barrier width a = 2 nm, inside wave number k₂ such that k₂a = 3π. If V₀ = 1 eV and electron mass, find E − V₀ inside, hence total E. (k₂ = √(2m(E−V₀))/(h/(2π)); use E₁ scaling: kinetic energy for k = π/L is h²/(8mL²).)
8. Current estimate: T = 10⁻⁶, attempt rate 10¹⁵ s⁻¹, each success carries charge e = 1.602 × 10⁻¹⁹ C. Find current.

## Essay prompts

1. Explain tunnelling to an electrician who knows insulation breaks down at high voltage. Distinguish tunnelling through a thin insulator from dielectric breakdown, using barrier width and field effects.
2. Why does exponential sensitivity to width make tunnelling both a superb microscope and a manufacturing nightmare? Give numbers for both.
3. Resonant transmission T = 1 through a barrier that classically reflects partially: explain using amplitude addition and the optical etalon analogy. Why does incoherence destroy the effect?

## Solutions

1. κ = 5.12√2 = 7.24 nm⁻¹. 2κa = 11.6. T ≈ e^(−11.6) ≈ 9 × 10⁻⁶.
2. Extra 0.2 nm: factor e^(−2 × 7.24 × 0.2) = e^(−2.90) = 0.055. T falls about 18-fold.
3. 2κa = ln(10⁴) = 9.21. κ = 5.12, so a = 9.21/10.24 = 0.90 nm.
4. First: κ = 3.62, 2κa = 14.5, T ≈ 5 × 10⁻⁷. Second: κ = 7.24, 2κa = 14.5, same T. Only κa matters: halving height deficit and doubling width cancel.
5. κ rises by √2: exponent from 10.24 to 14.5. T falls by e^(−4.24) ≈ 0.014, about 70-fold.
6. κ proton = 5.12 × 42.8 = 219 nm⁻¹. 2κa = 43.8, T ≈ e^(−43.8) ≈ 10⁻¹⁹. Electron: 2κa = 1.02, T ≈ 0.36. Same barrier, utterly different transmission. Mass is destiny.
7. k₂ = 3π/(2 nm), equivalent to n = 3 in a 2 nm box: kinetic inside = 9 × 0.376 × (1/2)² = 0.846 eV. Total E = V₀ + 0.846 = 1.85 eV. At this energy T = 1 exactly (ideal rectangular barrier).
8. Successes per second = 10⁹. Current = 10⁹ × 1.602 × 10⁻¹⁹ = 1.6 × 10⁻¹⁰ A = 0.16 nA. STM currents are typically 0.1–10 nA; the estimate lands in range.

## Summary

A rectangular barrier of width a and height deficit V₀ − E transmits with T ≈ prefactor × e^(−2κa), κ = √(2m(V₀−E))/(h/(2π)), about 5.12√((V₀−E)/eV) nm⁻¹ for electrons. Transmission is exponentially sensitive to width, height, and mass. Above the barrier, resonances give T = 1. Energy is conserved; no trajectory inside is defined.

**What you can now do:** estimate tunnelling probabilities, design barrier thickness for a target T, and convert T plus attempt rate into current.

Forward link: Topic 6 turns single-barrier probability into rates and lifetimes: alpha decay, field emission, and fusion, where the exponent spans hundreds.
