# Topic 8 — The Structure of Physical Theories

Physics now has a recognisable anatomy. A fundamental theory specifies fields, symmetries, and an action; conservation laws follow from the symmetries, equations from the action, and quantum amplitudes from the action divided by ħ. Yet no single theory covers everything: general relativity and the Standard Model coexist without a confirmed common frame, and most working physics uses effective theories valid in limited domains. This closing topic steps back and examines how theories are structured, layered, and unified — and what unification has historically meant when it succeeded.

## Effective theories and layers of description

An effective field theory describes physics below some energy or above some length scale, deliberately omitting heavier or shorter-distance detail whose effects are summarised by a few measured coefficients. Newtonian gravity is the low-speed, weak-field limit of general relativity. Chemistry is the low-energy limit of quantum electrodynamics plus nuclear physics. Fluid mechanics emerges from molecular dynamics when wavelengths are long compared with molecular spacing.

The layering is not a failure of ambition; it is how nature is organised. At each layer, the relevant symmetries may differ from the layer below: a crystal breaks continuous translation symmetry down to a discrete lattice symmetry, yet its long-wavelength vibrations are described by an elastic field theory with its own approximate symmetries. Universality — the same critical exponents for magnets, fluids, and alloys near phase transitions — shows that large-scale behaviour often depends only on symmetry and dimensionality, not microscopic detail. Symmetry is what survives the climb between layers.

Correspondence is the consistency condition between layers. Relativistic mechanics, for example, must reduce to Newtonian mechanics when the Lorentz factor

$$ γ = 1/√(1 − v²/c²) $$

approaches 1. More generally, the deeper theory must reproduce the shallower one in the shallower one's domain. Quantum mechanics reproduces classical trajectories for large actions; relativity reproduces Newtonian gravity for weak fields and low speeds; the Standard Model reproduces nuclear physics at low energies, with difficulty but in principle. A proposed unification that fails correspondence is dead on arrival, however beautiful.

## What unification has actually looked like

Historical unifications share a pattern: two phenomena become aspects of one structure, and the union predicts something new. Electricity and magnetism became the electromagnetic field, predicting electromagnetic waves and identifying light. Space and time became spacetime, predicting time dilation and the invariance of c. Weak and electromagnetic interactions became electroweak theory, predicting the Z boson and neutral currents before their discovery. In each case the unified theory had fewer independent inputs and more outputs than the separate theories.

By that standard, current unification is partial. The Standard Model unifies three interactions in one framework but not in one group: SU(3) × SU(2) × U(1) is a product, with three couplings, not a single symmetry. Grand unified theories embed the product in one group, predict proton decay and a relation among couplings, and remain unconfirmed; proton lifetime limits now exceed about 10³⁴ years for the main decay channels, excluding the simplest models. Gravity stands apart: quantising the metric field by the standard methods produces a non-renormalisable theory, usable as an effective theory at low energies but incomplete at the Planck scale, where energies near 10¹⁹ GeV make quantum and gravitational effects simultaneously strong.

String theory and loop quantum gravity are candidate completions, neither yet confirmed by experiment. The honest summary is that the architecture of Topic 7 — fields, gauge symmetry, action — is confirmed to extraordinary precision in its domain, while its extension to gravity and to a single group remains open. Distinguishing confirmed structure from hoped-for structure is part of scientific literacy.

## Reduction, emergence, and explanation

Does the layered picture mean everything is "really" fields and the rest is approximation? Two cautions apply. First, emergence is real: superconductivity, life, and computation obey laws at their own level that are not usefully derivable particle by particle, even though they violate nothing below. Symmetry and universality explain why level-specific laws exist and when they hold. Explanation also runs both ways: a microscopic theory failing to reproduce thermodynamics would be rejected.

The action-and-symmetry framework accommodates this pluralism because effective actions can be written at any layer. The order parameter of a superconductor, the displacement field of a crystal, and the Higgs field are all fields with actions and symmetry-breaking patterns. The unity of physics is thus partly a unity of method and grammar, not only a unity of fundamental constituents. That methodological unity is itself a discovery: nature at every scale examined speaks the same theoretical language.

## Constants, parameters, and what theory owes

A mature theory distinguishes three kinds of numbers. Defining constants (c, ħ, e in modern units) set the unit system. Measured parameters (particle masses, couplings, mixing angles) are inputs the theory relates but does not fix. Derived quantities (the hydrogen spectrum, cross-sections, the W mass given v and g) are outputs that test the theory. Progress often means moving numbers from the second category to the third: charge ratios moved when electroweak structure and anomaly cancellation constrained them; the W mass moved when the Higgs mechanism related it to v.

The remaining parameters pose sharp questions: why the cosmological constant is so small (crudest estimates miss by up to about 10¹²⁰), why the Higgs mass is light compared with the Planck scale, why three generations. These are not contradictions but signs of incompleteness — places where a deeper layer probably exists.

## The sprint in one view

The threads now join. Symmetry of the action gives conservation laws (Noether). Fields give local dynamics compatible with relativity, and their quanta are particles. The action generates equations classically and amplitudes quantum mechanically. Gauge symmetry, demanded locally, generates interactions. Spontaneous breaking reconciles symmetric laws with an asymmetric vacuum and massive carriers. Effective theories layer these structures across scales, with correspondence between layers and symmetry as the thread that survives.

What remains open is equally structured: unify the product group, quantise gravity consistently, explain the parameters, and account for dark matter, dark energy, and the matter asymmetry. Each open problem is stated in the language the confirmed theory provides — which is why learning the architecture matters more than memorising the particle table. New physics, when it comes, will very likely arrive as new fields, new symmetries or new breaking patterns, and a revised action, judged by the same standards: symmetry, locality, correspondence, and prediction.

> **Misconception:** Unification means reducing everything to one equation that makes other levels of physics obsolete. Historical unification did the opposite of obsoleting: Maxwell did not abolish circuit theory, and quantum mechanics did not abolish thermodynamics. Effective theories remain the right tools in their domains, and emergence means higher-level laws have genuine explanatory power. A second error is treating unconfirmed unification programmes as established results; the confirmed architecture and the speculative extensions must be kept clearly separate. A third is assuming a theory with free parameters has failed; parameters are where the next layer's explanation will attach, and constraining relations among them is already progress.

## Worked examples

**Example 1 — Correspondence numerically.** Mercury's orbit precesses by about 43 arcseconds per century beyond Newtonian predictions from other planets — small, but measured, and matched by general relativity. In the weak-field limit the relativistic correction to Newtonian gravity is of order (v/c)²; for Earth, v ≈ 30 km/s, so (v/c)² ≈ (10⁻⁴)² = 10⁻⁸, utterly negligible for most purposes. Correspondence holds where it should, and the deviation appears exactly where precision reaches the correction's size.

**Example 2 — Counting parameters against predictions.** The electroweak sector takes inputs such as the electromagnetic coupling, the weak mixing angle, and the Higgs vacuum value v = 246 GeV. From these it predicts the W and Z masses, their couplings, and thousands of scattering rates. Measuring m_W ≈ 80 GeV and m_Z ≈ 91 GeV confirmed relations the theory required; had the ratio differed from cos θ_W, the architecture would have failed. Few inputs, many outputs, sharp failure modes: that is what a unifying theory looks like.

**Example 3 — An effective theory boundary.** The Fermi theory of weak interactions treats the process as a pointlike four-fermion coupling. It works at energies far below m_W c² ≈ 80 GeV and fails as energies approach that scale, where the W boson's propagation can no longer be approximated as instantaneous. The failure scale of the effective theory pointed directly at the mass of the missing particle — effective theories announce their own limits, and the announcement is information.

## Exercises

1. Give one example each of an effective theory and the deeper theory it limits from, stating the small parameter that controls the approximation.
2. Earth's orbital speed is about 30 km/s. Compute (v/c)² and state the order of relativistic corrections to Newtonian orbital mechanics. For a particle at 0.99c, compute the Lorentz factor γ = 1/√(1 − v²/c²).
3. List the three categories of numbers in a theory (defining constants, measured parameters, derived quantities) and place each of these: c; the electron mass; the hydrogen ground-state energy −13.6 eV; the weak mixing angle.
4. A grand unified theory predicts proton lifetime 10³⁰ years; experiments set a lower limit of 10³⁴ years. By what factor is the prediction excluded, and what are two ways the theory could be modified in response?
5. Explain, using a crystal and its elastic theory, how a symmetry can differ between layers of description while correspondence still holds.
6. State the confirmed architecture of fundamental physics in three sentences, then list three open problems stated within that architecture's language.

### Solutions

1. Example: Newtonian gravity from general relativity, controlled by (v/c)² and the dimensionless potential GM/(rc²), both much less than 1. (Many answers acceptable: fluid mechanics from molecular dynamics, controlled by mean free path over flow scale; Fermi theory from electroweak theory, controlled by E/(m_W c²).)
2. (30/300000)² = (10⁻⁴)² = 10⁻⁸. For v = 0.99c: γ = 1/√(1 − 0.9801) = 1/√0.0199 ≈ 7.1.
3. c is a defining constant. The electron mass and weak mixing angle are measured parameters. The hydrogen ground-state energy is derived (from ħ, m_e, e, and ε₀), and its agreement with spectroscopy tests the theory.
4. Excluded by a factor of 10⁴ in lifetime. Responses: raise the unification scale (longer lifetime), change the group or breaking pattern so the dominant decay channel is suppressed, or add structure that forbids the decay. Each modification must preserve the coupling relations that motivated unification.
5. The microscopic laws are invariant under continuous translations, but the crystal ground state breaks this to discrete lattice translations. Long-wavelength vibrations are described by a continuous elastic displacement field whose theory has its own approximate symmetries. Correspondence holds because the elastic theory's predictions (sound speeds, mode structure) match the lattice theory's long-wavelength limit, where lattice detail is irrelevant.
6. Confirmed: matter and forces are quantum fields; interactions follow from local gauge symmetry SU(3) × SU(2) × U(1) plus gravity as spacetime geometry; an action with those symmetries generates equations, conservation laws, and quantum amplitudes, with masses from spontaneous symmetry breaking. Open examples: single-group unification and proton decay; quantum gravity at the Planck scale; the values of masses and couplings; dark matter and dark energy; the matter–antimatter asymmetry.

## Essay prompts

1. "The unity of physics is a unity of grammar as much as of constituents." Explain this claim using fields, symmetry, and action across at least three scales, and state where the grammar might break down.
2. Assess the Standard Model as an effective theory: what marks it as effective rather than final, what would count as evidence for the next layer, and why its incompleteness does not diminish its confirmed predictions.
