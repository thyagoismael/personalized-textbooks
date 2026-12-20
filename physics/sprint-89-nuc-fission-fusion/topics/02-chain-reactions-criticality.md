# Topic 2 — Chain Reactions and Criticality

Each fission of ^{235}U emits on average about 2.43 neutrons. If, on average, exactly one of those neutrons goes on to cause another fission, the process sustains itself at constant power. If more than one does, power grows; if fewer, it dies away. All of reactor physics — and the difference between a power plant and an explosion — is contained in how precisely that average is controlled, and on what timescale it is allowed to change. This topic defines the multiplication factor, accounts for where neutrons are lost, and explains why a small fraction of delayed neutrons makes mechanical control of a reactor possible at all.

## The multiplication factor

The effective multiplication factor k_{eff} is the ratio of the neutron population in one generation to that in the previous generation. Three regimes follow:

$$ k_{eff} < 1: subcritical, power falls; ; k_{eff} = 1: critical, power steady; ; k_{eff} > 1: supercritical, power rises $$

The sensitivity is extreme because generations compound. With k_{eff} = 1.01, after 100 generations the population grows by 1.01^{100} ≈ 2.70; with k_{eff} = 0.99 it falls to 0.99^{100} ≈ 0.37. Reactors therefore operate with k_{eff} held at 1.000 to within tiny fractions, and deviations are measured in small units. Reactivity ρ is defined by ρ = (k_{eff} − 1)/k_{eff}, often quoted in pcm, where 1 pcm = 10^{-5}. A reactivity of 100 pcm means k_{eff} ≈ 1.001. Control rods, soluble boron, and temperature feedback exist to adjust reactivity by hundreds or thousands of pcm, no more.

For an infinite medium with no leakage, the multiplication factor factorises into the four-factor formula:

$$ k_{∞} = η ε p f $$

Here η (eta) is the number of fission neutrons produced per neutron absorbed in the fuel; for thermal neutrons in ^{235}U, η ≈ 2.07, less than ν = 2.43 because some absorptions are captures without fission. ε (epsilon), the fast-fission factor, slightly exceeds 1 because fast neutrons fission some ^{238}U before slowing down; a typical value is 1.03. p, the resonance escape probability, is the fraction of neutrons that survive slowing down through the ^{238}U resonance energies without capture; typical values are 0.7–0.9. f, the thermal utilisation factor, is the fraction of thermal neutrons absorbed in fuel rather than in moderator, coolant, or structure; typical values are 0.9–0.97 in an enriched power reactor. A representative product, 2.07 × 1.03 × 0.80 × 0.95 ≈ 1.62, is the fresh-fuel infinite-medium value before leakage and burnup are accounted; real cores are designed with excess reactivity that is held down by control absorbers and consumed as fuel depletes. For a finite core, k_{eff} = k_{∞} × P_{NL}, where P_{NL} is the non-leakage probability. Small cores leak proportionally more, which is why a minimum critical size exists for a given geometry.

## Moderation: slowing neutrons down

Fission neutrons are born fast, with average energy about 2 MeV. At that energy the ^{235}U fission cross section is only about 1 barn. At thermal energy, 0.025 eV, it is 585 barns. A thermal reactor therefore slows neutrons down in a moderator — water, heavy water, or graphite — by elastic collisions, trading neutron energy for a vastly higher fission probability. The average logarithmic energy loss per collision, ξ (xi), depends on the moderator nucleus mass: ξ = 1.0 for hydrogen, 0.725 for deuterium, and 0.158 for carbon. To slow from 2 MeV to 0.025 eV requires a logarithmic drop of ln(2 × 10^{6}/0.025) ≈ 18.2, hence about 18 collisions in hydrogen, 25 in deuterium, or 115 in carbon.

Moderator choice is a trade between slowing power and neutron absorption. Ordinary water slows superbly but hydrogen captures enough neutrons that natural uranium cannot sustain a chain reaction in it; enrichment to 3–5 percent ^{235}U is required. Heavy water (D_{2}O) absorbs far fewer neutrons, so natural-uranium reactors are possible, at the cost of expensive heavy water. Graphite absorbs little and also permits natural uranium, but needs a large core because carbon slows weakly. Fast reactors skip moderation entirely and keep neutrons near MeV energies, where fission cross sections are small but η for ^{239}Pu is higher and breeding becomes efficient; they require highly enriched or plutonium fuel and compact, intensely cooled cores.

## Delayed neutrons and controllability

If all fission neutrons appeared instantly, a reactor would be nearly impossible to control: the prompt neutron generation time in a water-moderated reactor is of order 2 × 10^{-5} s, so even k_{eff} = 1.001 would multiply power by e in about 0.02 s. Fortunately, a small fraction of neutrons are delayed. Certain fission fragments, called delayed-neutron precursors, beta-decay with half-lives from fractions of a second to about a minute, and the daughter nucleus then emits a neutron. For ^{235}U the delayed fraction β ≈ 0.0065, that is, 0.65 percent of neutrons; for ^{239}Pu it is only about 0.0021.

This small fraction transforms control. As long as reactivity stays below β, the chain reaction cannot sustain itself on prompt neutrons alone and must wait for delayed neutrons, so power changes on timescales of seconds to minutes — slow enough for control rods and feedback. Reactivity is therefore also quoted in dollars, where one dollar equals β: ρ = 0.5 dollars means ρ = 0.5β. At ρ = β the reactor is prompt-critical: prompt neutrons alone sustain growth, the period collapses toward the prompt generation time, and power can rise catastrophically fast. Normal operation keeps reactivity within a small fraction of a dollar of zero. A power reactor, with low enrichment, moderation, and geometry, cannot reach weapon-like prompt supercriticality, though prompt-critical excursions in mishandled systems are a real accident category.

The stable reactor period T — the time for power to change by a factor e — illustrates the delayed-neutron gift. For small positive reactivity ρ well below β, an approximate one-group estimate is T ≈ (β − ρ)/(λρ), where λ ≈ 0.078 s^{-1} is an effective precursor decay constant. At ρ = 0.001 (100 pcm), T ≈ (0.0065 − 0.001)/(0.078 × 0.001) ≈ 71 s: a gentle, manageable rise. Without delayed neutrons the same reactivity would give T ≈ Λ/ρ = 2 × 10^{-5}/0.001 = 0.02 s.

## Feedback: the reactor as a self-regulating system

A well-designed reactor fights its own power excursions. As fuel temperature rises, Doppler broadening widens ^{238}U capture resonances, increasing neutron capture and reducing reactivity within milliseconds — the prompt, stabilising Doppler coefficient. As moderator water heats and expands, it moderates less effectively, which in a properly designed water reactor also reduces reactivity. These negative temperature coefficients mean that a power rise inserts negative reactivity automatically, and the reactor settles at a new equilibrium. A design with a positive void coefficient, where boiling increases reactivity, lacks this protection; feedback signs, not operator virtue, are the first line of safety.

> **Misconception:** A reactor at steady power is "balanced on a knife edge" and any disturbance makes it explode. In reality a power reactor at k_{eff} = 1 with negative feedback is self-stabilising: a small power rise heats fuel and moderator, inserting negative reactivity that pushes k_{eff} below 1 until temperatures settle. The knife-edge picture confuses criticality, which simply means steady power, with prompt supercriticality many dollars above critical, which normal reactor physics and geometry prevent. Critical is the normal, desired state; every operating reactor is critical essentially all the time.

## Worked examples

**Example 1 — Generations and growth.** A subcritical assembly has k_{eff} = 0.98 and an external neutron source injecting S neutrons per generation. Find the equilibrium multiplication of the source, and the population after 50 generations if the source is removed. With source, total population sums a geometric series: S(1 + k + k^{2} + ...) = S/(1 − k) = S/0.02 = 50S. This source multiplication is how subcritical assemblies are monitored during fuel loading. Without source, after 50 generations the population is 0.98^{50} ≈ 0.36 of its initial value.

**Example 2 — Four-factor estimate.** A lattice has η = 1.85 (fuel diluted by ^{238}U absorption), ε = 1.03, p = 0.75, f = 0.92, and non-leakage probability 0.96. Compute k_{eff} and reactivity. k_{∞} = 1.85 × 1.03 × 0.75 × 0.92 ≈ 1.315. k_{eff} = 1.315 × 0.96 ≈ 1.262. Reactivity ρ = 0.262/1.262 ≈ 0.208, or 20,800 pcm — far more excess than an operating core would leave uncontrolled; in practice such fresh fuel would be held down by boron and control rods, and the excess is the budget consumed by burnup, fission-product poisoning, and temperature defects over the cycle.

**Example 3 — Dollars and period.** A reactor with β = 0.0065 has reactivity ρ = 0.0020 inserted. Express this in dollars and estimate the period. Dollars: 0.0020/0.0065 ≈ 0.31 dollars, safely below prompt critical. Period: T ≈ (0.0065 − 0.0020)/(0.078 × 0.0020) ≈ 29 s. Power doubles in T ln 2 ≈ 20 s — brisk but easily controlled. Contrast ρ = 0.010, above β: the prompt period is roughly Λ/(ρ − β) = 2 × 10^{-5}/0.0035 ≈ 0.006 s, a thousand-fold power rise in about 0.04 s. The dollar scale marks a genuine cliff in behaviour.

## Exercises

1. Compute 1.002^{500} and 0.998^{500}. What do these say about the precision with which k_{eff} must be controlled over many generations?
2. A core has k_{∞} = 1.20. What non-leakage probability makes it exactly critical? If the core is made smaller so leakage doubles the loss probability, what is k_{eff}?
3. How many collisions on average slow a neutron from 2 MeV to 0.025 eV in heavy water (ξ = 0.725)? Why does a graphite-moderated core need to be physically large?
4. Convert ρ = 250 pcm to dollars for ^{235}U fuel (β = 0.0065) and for plutonium-rich fuel (β = 0.0021). Why does plutonium fuel demand more careful control?
5. Using T ≈ (β − ρ)/(λρ) with β = 0.0065 and λ = 0.078 s^{-1}, find the period for ρ = 50 pcm and for ρ = 500 pcm.
6. Explain, using η, why a thermal reactor fuelled with pure ^{238}U cannot be critical at any size, and what changes when fast neutrons and ^{239}Pu are involved.

### Solutions

1. 1.002^{500} ≈ e^{500 × 0.002} ≈ e^{1} ≈ 2.72; more precisely about 2.71. 0.998^{500} ≈ e^{-1} ≈ 0.37. Deviations of 0.2 percent in k_{eff}, compounded over hundreds of generations, change power by factors of order e, so control must hold reactivity within tens of pcm during steady operation.
2. Criticality needs P_{NL} = 1/1.20 ≈ 0.833. Leakage loss is then 0.167; doubling it gives P_{NL} = 0.667 and k_{eff} = 1.20 × 0.667 ≈ 0.80, deeply subcritical. Small cores cannot be critical unless k_{∞} is large.
3. Collisions ≈ 18.2/0.725 ≈ 25. Carbon has ξ = 0.158, needing about 115 collisions and a long slowing-down distance, so neutrons wander far before thermalising; the core must be large to keep leakage acceptable.
4. 250 pcm = 0.0025. For uranium fuel: 0.0025/0.0065 ≈ 0.38 dollars. For plutonium fuel: 0.0025/0.0021 ≈ 1.19 dollars — above prompt critical. The same pcm insertion is far more dangerous with small β, so rod worths and insertion rates must be limited accordingly.
5. ρ = 50 pcm = 0.0005: T ≈ 0.0060/(0.078 × 0.0005) ≈ 154 s. ρ = 500 pcm = 0.005: T ≈ 0.0015/(0.078 × 0.005) ≈ 3.8 s. Approaching one dollar, the period shortens dramatically.
6. Thermal neutrons essentially never fission ^{238}U, so η ≈ 0 and k_{∞} = 0 regardless of size; leakage only worsens matters. Fast neutrons above about 1 MeV do fission ^{238}U, and ^{239}Pu has high η at fast energies (above 2), so a fast spectrum with plutonium can be critical and even breed more fissile material than it consumes.

## Essay prompts

1. Delayed neutrons are less than one percent of all fission neutrons, yet they make reactor control possible. Explain the mechanism quantitatively, including the dollar scale and reactor period, and discuss what would change if β were zero.
2. Compare ordinary water, heavy water, and graphite as moderators. For each, discuss slowing power, neutron absorption, enrichment requirement, and core size, and explain why different reactor families made different choices.
