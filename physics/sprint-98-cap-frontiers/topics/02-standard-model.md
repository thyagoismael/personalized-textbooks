# Topic 2 — Interactions, Feynman Diagrams, and the Standard Model

Free fields do not interact, scatter, or decay. The physics lies in the interaction terms that couple fields together. Quantum electrodynamics (QED), the quantum theory of electrons and photons, was the first complete example, and its pattern — symmetry dictates the interaction — became the template for the Standard Model of particle physics. This topic explains how interactions are calculated, what the Standard Model contains, and where its known incompleteness lies. The Standard Model is established science in the strongest sense: its predictions have survived decades of deliberate attempts to break them. Its gaps are equally definite, and naming them precisely is the entry point to frontier research.

## Gauge symmetry as the organizing principle

Interactions in the Standard Model arise from gauge symmetries: requirements that the theory be unchanged under certain transformations applied independently at every spacetime point. Demanding local phase invariance for the electron field forces the introduction of the photon field and fixes how it couples to electric charge. This is not decorative mathematics. The symmetry determines the interaction's form, guarantees charge conservation, and requires the photon to be massless. Generalizing the idea gives the strong interaction, based on a threefold colour symmetry among quarks, mediated by eight gluons, and the weak interaction, mediated by the massive W and Z bosons.

The strength of an interaction is set by a coupling constant. For electromagnetism the dimensionless measure is the fine-structure constant:

$$ α = e²/(4πε₀ħc) ≈ 1/137.036 $$

Because α is small, electromagnetic processes can be computed as a series in powers of α: each additional photon exchanged in a diagram costs roughly a factor of α in probability. The strong coupling αₛ is about 0.118 at the Z boson mass scale and grows at lower energies, which is why quarks are never observed isolated — confinement — and why low-energy strong physics, such as the proton's internal structure, requires non-perturbative methods including large-scale lattice computation.

## Feynman diagrams and amplitudes

A Feynman diagram is a term in a perturbative expansion of a transition amplitude. External lines represent incoming and outgoing particles; internal lines represent propagators, mathematical factors describing how a field disturbance travels between interaction points; vertices represent the coupling. The probability of a process is the squared magnitude of the sum of amplitudes over all diagrams contributing to it. Interference between diagrams is therefore automatic and essential.

A propagator for a particle of mass m carries a denominator of the form p² − m²c² (in suitable units), where p is the four-momentum flowing through the line. Exchange of a massive particle produces a force of finite range, the Yukawa range ħ/(mc): the potential falls as exp(−r/range)/r. The photon, massless, gives the infinite-range Coulomb potential. The W boson, at 80.4 GeV/c², gives the weak interaction a range near 2.5 × 10⁻¹⁸ m, which is why weak processes appear pointlike and slow: beta decay takes minutes to years rather than the 10⁻²³ s typical of strong decays.

Dimensional estimates follow from the diagram rules. A scattering cross-section at centre-of-mass energy E, mediated by a coupling α, scales roughly as α²(ħc/E)², up to numerical factors. Cross-sections fall with energy for pointlike interactions, a prediction confirmed in detail. The discovery strategy of collider physics follows: higher energy probes shorter distances, since resolving structure of size Δx needs momentum transfer of order ħ/Δx.

## The Standard Model inventory

The matter fields come in three generations of quarks and leptons. Quarks: up and down, charm and strange, top and bottom, with electric charges +2/3 and −1/3 in units of the elementary charge. Leptons: electron, muon, tau, each with an associated neutrino. Force carriers: photon, eight gluons, W⁺, W⁻, and Z. The Higgs field, a scalar field with a nonzero vacuum value, gives mass to the W, Z, and the charged fermions through their couplings to it; the Higgs boson, its excitation, was discovered in 2012 with mass about 125 GeV/c².

Two mass facts deserve emphasis. First, most of the proton's mass (938 MeV/c²) is not the sum of its quark masses, which total only about 9 MeV/c² for two up quarks and one down quark; the rest is strong-interaction field energy. Mass, in ordinary matter, is mostly stored field energy. Second, fermion masses span an enormous range, from electron 0.511 MeV/c² to top quark about 173 GeV/c², with no explanation inside the model. The pattern of masses and mixings is measured, not derived.

Neutrinos were massless in the original model; oscillation experiments established that they have small nonzero masses and mix between flavours. The sum of the three neutrino masses is below roughly 0.12 eV/c² from cosmological data, at least a million times lighter than the electron. Why they are so light, and whether neutrinos are their own antiparticles, remains open.

## Precision tests

QED predicts the electron's magnetic moment with an accuracy matched by experiment to about one part in a trillion, the most precise agreement between theory and measurement in science. The W and Z masses, the Higgs production rates, and hundreds of decay branching ratios agree with Standard Model calculations within uncertainties. This is why frontier claims require frontier evidence: any new physics must hide in the small gaps left by these tests, either at higher energies, weaker couplings, or in sectors — gravity, dark matter, dark energy — that the model does not address at all.

> **Misconception:** Feynman diagrams are photographs of what particles do between preparation and detection, with virtual particles popping in and out of existence. A diagram is one term in a sum; only the total amplitude, squared, gives a probability. Individual diagrams are not separately observable, and their internal lines need not satisfy the energy–momentum relation of a real particle. A related error is that the Standard Model is "just a theory" in the sense of a guess. It is a quantitatively tested framework whose failures are specific and located: gravity absent, dark matter absent, neutrino masses unexplained, matter–antimatter asymmetry unexplained. Vague distrust and vague confidence are both misreadings; the model is exact where tested and silent or wrong in named places.

## Known incompleteness

The Standard Model contains no gravity. It contains no dark matter candidate that matches observation. It does not explain why there are three generations, why the Higgs mass is so far below the Planck scale, why the strong interaction respects charge-parity symmetry to better than one part in ten billion (the strong CP problem), or why the universe contains matter with almost no antimatter. Each gap is a research programme. None licenses discarding the model's confirmed content; any successor must reproduce it as a limiting case, the correspondence principle that has governed every successful theory change in physics.

## Worked examples

**Example 1 — Range of a force.** The pion, mass about 140 MeV/c², mediates the residual strong force between nucleons. Its Yukawa range is ħc/(mc²) = 197.3 MeV·fm / 140 MeV ≈ 1.4 fm, matching the observed range of nuclear forces. The same formula for the W boson: 197.3 MeV·fm / 80,400 MeV ≈ 0.00245 fm = 2.45 × 10⁻¹⁸ m.

**Example 2 — Cross-section scaling.** Estimate an electromagnetic scattering cross-section at E = 100 GeV using σ ≈ α²(ħc/E)². With α ≈ 1/137, α² ≈ 5.3 × 10⁻⁵. ħc/E = 0.197 GeV·fm / 100 GeV ≈ 0.00197 fm; squared, about 3.9 × 10⁻⁶ fm². The product is about 2.1 × 10⁻¹⁰ fm². Since 1 barn = 100 fm², this is about 2.1 × 10⁻¹² barn = 2.1 picobarn, the right order of magnitude for electroweak processes at colliders, where picobarn cross-sections at luminosities near 10³⁴ cm⁻²s⁻¹ give tens of events per second.

**Example 3 — Proton mass budget.** Two up quarks (about 2.2 MeV/c² each) and one down quark (about 4.7 MeV/c²) sum to roughly 9 MeV/c², about 1 percent of the proton mass of 938 MeV/c². The remaining 99 percent is kinetic and field energy of quarks and gluons confined within about 0.84 fm. Ordinary mass is therefore mostly relativistic field energy, a direct consequence of E = mc² applied inside the proton.

## Exercises

1. Compute the Yukawa range for a hypothetical mediator of mass 1.0 GeV/c² and for one of mass 10⁻⁶ eV/c² (an ultralight boson). Use ħc ≈ 197.3 MeV·fm and convert the second answer to metres.
2. A cross-section scales as 1/E². If σ = 40 picobarn at E = 50 GeV, estimate σ at 200 GeV, other factors unchanged.
3. The strong coupling αₛ ≈ 0.118 at the Z mass. Compare αₛ² with α² ≈ 5.3 × 10⁻⁵ and comment on relative rates of strong versus electromagnetic processes at that scale.
4. Beta decay of a free neutron has a mean lifetime of about 880 s. A typical strong decay lifetime is about 10⁻²³ s. Compute the ratio and identify the interaction responsible for each.
5. The Higgs boson mass is 125 GeV/c² and the top quark mass is 173 GeV/c². Can a Higgs boson at rest decay into a top–antitop pair? Justify with energy conservation.
6. Neutrino mass sum is below about 0.12 eV/c²; the electron mass is 511,000 eV/c². Compute the minimum ratio of electron mass to the heaviest possible single neutrino mass if one neutrino carried the whole sum.

### Solutions

1. Range = 197.3 MeV·fm / 1000 MeV ≈ 0.20 fm. For 10⁻⁶ eV/c² = 10⁻¹² MeV/c², range = 197.3/10⁻¹² fm ≈ 2.0 × 10¹⁴ fm = 0.20 m. Ultralight mediators give macroscopic-range forces, which is why precision fifth-force searches constrain them.
2. σ scales by (50/200)² = 1/16, giving about 2.5 picobarn.
3. αₛ² ≈ 0.0139, about 260 times α². Strong processes at comparable kinematics are typically hundreds of times more probable than electromagnetic ones, before counting colour and charge factors.
4. Ratio ≈ 880/10⁻²³ = 8.8 × 10²⁵. Neutron beta decay is a weak process (a down quark converts to an up quark via W exchange); the 10⁻²³ s scale is characteristic of strong decays, roughly the light-crossing time of a hadron.
5. No. A top–antitop pair needs at least 2 × 173 = 346 GeV of energy; the Higgs at rest supplies 125 GeV. Energy conservation forbids it, which is why Higgs decays proceed to lighter particles or virtual intermediates.
6. Ratio ≈ 511,000/0.12 ≈ 4.3 × 10⁶. Even in the most favourable arrangement, the heaviest neutrino is millions of times lighter than the electron.

## Essay prompts

1. Gauge symmetry is often called the organizing principle of the Standard Model. Explain, with the photon and one other example, how a symmetry requirement determines an interaction rather than merely describing it.
2. List three precise senses in which the Standard Model is incomplete and three in which it is confirmed. Explain why a successor theory must reproduce the confirmed parts, and what that constraint does to the space of possible new theories.
