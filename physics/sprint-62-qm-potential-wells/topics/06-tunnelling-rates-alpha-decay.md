# Topic 6 — Tunnelling Rates: Alpha Decay, Field Emission, and Fusion

Uranium-238 has a half-life of 4.5 billion years. Polonium-212, emitting a slightly more energetic alpha particle, has a half-life of 0.3 microseconds. The alpha energies differ by less than a factor of two; the lifetimes differ by a factor of 10²⁴. No classical theory explains that spread. Tunnelling explains it in one line: decay rate contains e^(−2κa) with a large exponent, so modest energy changes move the exponent enough to change lifetimes by dozens of orders of magnitude. This topic converts barrier probability into rates, and meets barriers that are not rectangular.

## From probability to rate

A particle trapped in a well behind a barrier assaults the barrier repeatedly. If it bounces with frequency f (attempt frequency) and each attempt transmits with probability T, the decay rate, probability per second of escape, is:

$$ λ = f × T, lifetime τ = 1/λ, half-life = 0.693 τ $$

For an alpha particle inside a nucleus, speed about 10⁷ m/s across a diameter near 10⁻¹⁴ m gives f ≈ 10²¹ s⁻¹. Enormous attempt rate, minuscule T, product spanning all observed half-lives. For an electron in an atom-scale well, f ≈ v/(2L) with v ≈ 10⁶ m/s, L ≈ 1 nm gives f ≈ 5 × 10¹⁴ s⁻¹, matching Topic 5's attempt estimate. Rate problems always factor this way: how often tried, times how likely per try. Confusing the two factors is the commonest error in back-of-envelope tunnelling.

## Non-rectangular barriers and the WKB exponent

Real barriers slope: Coulomb repulsion outside a nucleus falls as 1/r, electric fields tilt vacuum barriers into triangles. The **WKB approximation** (Wentzel-Kramers-Brillouin) handles slowly varying barriers by slicing them into thin rectangular pieces and multiplying transmission factors, turning the exponent into an integral:

$$ T ~ exp(−2 × integral of κ(x) dx across the barrier), κ(x) = √(2m(V(x) − E))/(h/(2π)) $$

The integral runs between **turning points**, where V(x) = E. Rectangular barrier is the special case κ constant. Everything in this topic is evaluating or estimating that integral for a shape. The exponent is called the **Gamow factor** in nuclear and fusion contexts. Because T is exponential in the integral, accuracy in the exponent matters; prefactors barely do.

## Alpha decay and the Geiger-Nuttall law

An alpha particle (helium nucleus, charge 2e, mass 4 proton masses) inside a heavy nucleus faces Coulomb repulsion from the daughter nucleus: V(r) proportional to Z/r outside the nuclear surface, tens of MeV high at the surface, falling with distance. Alpha energy is typically 4–9 MeV, below the barrier top, so escape is pure tunnelling through a barrier tens of femtometres wide. Evaluating the WKB integral gives log₁₀(half-life) roughly linear in Z/√E: the **Geiger-Nuttall law**, discovered empirically in 1911, explained by Gamow in 1928, one of quantum mechanics' first triumphs.

Crude numbers show the mechanism. Alpha mass 6.64 × 10⁻²⁷ kg, barrier deficit averaging say 20 MeV over width 30 fm: κ = √(2m × 20 MeV)/(h/(2π)) ≈ 1.96 fm⁻¹, exponent 2κa ≈ 118, T ≈ e^(−118) ≈ 10⁻⁵¹. Times f = 10²¹ s⁻¹ gives λ ≈ 10⁻³⁰ s⁻¹, lifetime 10³⁰ s. Real uranium lifetime is 10¹⁷ s; the crude rectangular estimate overshoots because the real barrier narrows and lowers as the alpha gains energy and the Coulomb tail thins. Raise alpha energy from 4.2 MeV (uranium) to 8.8 MeV (polonium-212) and the integral shrinks enough to cut lifetime by 24 orders. The lesson is sensitivity, not the crude digits: when the exponent is near 100, a 20% change in it is e²⁰, a factor of 5 × 10⁸.

## Field emission: tilting the barrier

A metal surface presents electrons a work-function step, about 4.5 eV. Apply a strong electric field F pulling electrons out, and the vacuum barrier becomes triangular: height 4.5 eV at the surface, sloping down, width at the Fermi level about 4.5 eV/(eF). At F = 3 × 10⁹ V/m, width is 1.5 nm and tunnelling current becomes large: **field emission**, described by the Fowler-Nordheim equation, current density roughly proportional to F² exp(−constant × φ^(3/2)/F), where φ is work function. Sharp tips concentrate field, so field-emission cathodes are needles or nanotube forests; electron microscopes use them as bright sources. Unintended field emission causes vacuum breakdown in high-voltage equipment: a microscopic sharp point emits, heats, vaporises, and arcs. Polishing electrodes is tunnelling control. Note the field does not give electrons energy to climb over; it thins the barrier until tunnelling suffices. Thermionic emission, heating until electrons boil over the top, is the classical competitor, used in old vacuum tubes.

## Fusion and the Gamow window

Two protons repel with Coulomb barrier reaching hundreds of keV at nuclear distances. Solar core thermal energy kT ≈ 1.3 keV. Classical fusion rate would be zero for practical purposes. Tunnelling through the Coulomb barrier, combined with the Maxwell tail of faster protons, gives a narrow **Gamow window** around 6 keV where the product of thermal population and tunnelling probability peaks. The resulting proton-proton fusion rate is still extremely slow per proton, average proton waits about 10¹⁰ years to fuse, which is why the Sun burns steadily instead of exploding. Stellar lifetimes are tunnelling rates. Laboratory fusion fights the same exponent with higher temperature and density; magnetic confinement buys time for rare tunnelling events.

Chemical reactions show the same physics at eV scale: hydrogen transfer reactions at low temperature proceed by tunnelling when thermal activation freezes out, rates flattening instead of following Arrhenius exponentials. Enzyme catalysis may exploit proton tunnelling; the evidence is debated, the mechanism is standard.

> **Misconception:** "If tunnelling probability is 10⁻⁵¹, the event effectively never happens, so alpha decay should not occur." Probability per attempt is not probability per second. Multiply by 10²¹ attempts per second and by 10²⁵ nuclei in a mole-scale sample, and rare per-particle events become routine counting rates. Always ask: per what, and how many triers?

## Worked examples

**Example 1 — lifetime from T.** Trapped electron, f = 5 × 10¹⁴ s⁻¹, barrier giving T = 10⁻¹⁰. λ = 5 × 10⁴ s⁻¹, lifetime τ = 2 × 10⁻⁵ s. The state is metastable, long-lived against atomic timescales (femtoseconds), short against human ones. Spectroscopy sees such states as narrow lines; width and lifetime obey ΔE × τ ~ h/(2π).

**Example 2 — field-emission width.** φ = 4.5 eV, F = 1 × 10⁹ V/m. Triangular width = φ/(eF) in length units: 4.5 V / 10⁹ V/m = 4.5 nm. Average κ over triangle roughly 2/3 of surface value κ = 5.12√4.5 = 10.9 nm⁻¹, so exponent ≈ 2 × 7.3 × 4.5 ≈ 66, T ≈ 10⁻²⁹: negligible. At F = 5 × 10⁹ V/m, width 0.9 nm, exponent ≈ 13, T ≈ 2 × 10⁻⁶: strong emission. Factor 5 in field, 23 orders in T. Fowler-Nordheim plots, log(I/F²) versus 1/F, are straight lines whose slope measures φ.

**Example 3 — isotope effect.** Proton versus deuteron (twice mass) tunnelling through same barrier, proton exponent 2κa = 20, T = 2 × 10⁻⁹. Deuteron κ larger by √2, exponent 28.3, T = 5 × 10⁻¹³. Rate ratio about 4000 from mass alone. Measured kinetic isotope effects of this size are tunnelling's fingerprint in chemistry.

## Calculation exercises

1. Alpha emitter: f = 10²¹ s⁻¹, T = 10⁻³⁸. Find λ, lifetime, half-life in seconds and years.
2. A metastable state lives τ = 1 ns. Estimate its energy width ΔE ~ (h/(2π))/τ in eV.
3. Barrier exponent changes from 2κa = 60 to 55 due to higher particle energy. Factor change in decay rate?
4. Field emission: φ = 5 eV. Find triangular width at F = 2 × 10⁹ V/m and at 4 × 10⁹ V/m.
5. Electron trapped, f = 10¹⁵ s⁻¹. What T gives lifetime 1 year? What 2κa does that imply? Comment on flash-memory retention (Topic 8).
6. Two alpha emitters, same Z, energies 5 and 6 MeV. Using Geiger-Nuttall scaling log₁₀τ ∝ 1/√E with proportionality such that τ(5 MeV) = 10¹⁰ s and constant term neglected, estimate τ(6 MeV). State the crudity.
7. Proton tunnelling exponent 2κa = 30. Electron through same barrier shape and height deficit: scale exponent by √(m_e/m_p) and find T ratio.
8. Sample of 10²⁰ nuclei, half-life 10⁹ years. Decays per second? (λ = 0.693/half-life.)

## Essay prompts

1. Explain the Geiger-Nuttall law's extreme sensitivity: why do alpha lifetimes span 24 orders of magnitude while energies span a factor of two? Use the WKB exponent and attempt frequency.
2. Field emission versus thermionic emission as electron sources: compare mechanism, temperature, brightness, and failure modes. Which suits a portable X-ray tube, and why?
3. The Sun burns slowly because proton fusion is tunnelling-suppressed. Trace the chain from Gamow window to stellar lifetime, and state what would happen to Earth if the tunnelling probability were a million times larger, all else equal.

## Solutions

1. λ = 10²¹ × 10⁻³⁸ = 10⁻¹⁷ s⁻¹. τ = 10¹⁷ s ≈ 3.2 × 10⁹ years. Half-life = 0.693τ ≈ 2.2 × 10⁹ years. Uranium-like.
2. ΔE ≈ 1.055 × 10⁻³⁴/10⁻⁹ = 1.055 × 10⁻²⁵ J = 6.6 × 10⁻⁷ eV. Extremely sharp line.
3. Rate multiplies by e⁵ ≈ 148. Five units of exponent, two orders of magnitude.
4. Width = 5 V/F: at 2 × 10⁹ V/m, 2.5 nm; at 4 × 10⁹ V/m, 1.25 nm. Halving width roughly halves exponent, squaring T's order-of-magnitude count.
5. λ = 1/(3.16 × 10⁷ s) = 3.2 × 10⁻⁸ s⁻¹. T = λ/f = 3.2 × 10⁻²³. 2κa = ln(1/T) ≈ 51.8. Flash retention of years needs exponents around 50; Topic 8 shows oxide thickness achieving it.
6. log₁₀τ scales as 1/√E: log₁₀τ(6) = 10 × √(5/6) = 9.13, τ ≈ 1.3 × 10⁹ s. Crude: real law has additive constant and Z dependence; direction and rough magnitude only.
7. Electron exponent = 30/√1836 = 30/42.8 = 0.70. T_electron = e^(−0.70) = 0.50. T_proton = e^(−30) = 9.4 × 10⁻¹⁴. Ratio about 5 × 10¹².
8. λ = 0.693/(10⁹ × 3.16 × 10⁷ s) = 2.2 × 10⁻¹⁷ s⁻¹ per nucleus. Times 10²⁰ nuclei: 2200 decays per second. Rare per nucleus, busy per sample.

## Summary

Decay and emission rates factor as attempt frequency times tunnelling probability, λ = fT. For shaped barriers the WKB exponent integrates κ(x) between turning points. Alpha decay lifetimes, field emission currents, fusion rates, and isotope effects all follow from large exponents sensitive to energy, field, and mass. Sensitivity is the phenomenon; handle exponents with respect.

**What you can now do:** convert T to lifetimes and currents, estimate WKB exponents for triangular and Coulomb barriers, and explain Geiger-Nuttall sensitivity.

Forward link: Topic 7 turns tunnelling into an instrument that images individual atoms: the scanning tunnelling microscope.
