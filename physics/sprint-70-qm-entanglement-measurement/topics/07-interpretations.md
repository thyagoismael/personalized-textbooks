# Topic 7 — Interpretations of Quantum Mechanics

Two laboratories measure the same entangled pair. Both obtain correlations that violate a Bell inequality, both predict the next run with the Born rule, and both publish identical numbers. Then they disagree about what happened. One says the wavefunction collapsed when a detector clicked. Another says no collapse occurred and both outcomes happened in different branches. A third says particles followed definite trajectories all along, guided by a wave. A fourth says collapse is a real physical process, only very rare for small systems. A fifth says the wavefunction was never a physical object, only an agent's organised expectations. The data do not, by themselves, choose among these stories.

That is the measurement problem. Between measurements, an isolated state evolves smoothly and reversibly by the Schrödinger equation, preserving superpositions. At measurement, one outcome occurs, with probability given by the squared magnitude of its amplitude, and the state is updated. Where is the boundary? Is the update physical, or only a change in knowledge? Interpretations answer differently while, in most cases, preserving the predictions.

An **interpretation** is an account of what the mathematical objects represent and what happens in the world when the formalism is applied. **Ontology** means what is taken to exist fundamentally: particles, waves, branches, events, relations, or only experiences and expectations. **Epistemic** means relating to knowledge or belief. An epistemic state can change abruptly when we learn something, without any physical jump in the system. An **ontic** state is taken to be a feature of reality itself. **Decoherence** is the process by which interaction with an environment suppresses interference between components of a superposition, making them behave for practical purposes like separate classical alternatives. Decoherence is common ground in modern discussions; interpretations differ over what remains after decoherence has done its work.

## Copenhagen: measurement as primitive

“Copenhagen” names a family of views associated with Bohr, Heisenberg, and others, not one precise doctrine. Its common core is restraint. The wavefunction is a tool for predicting measurement outcomes, not a literal picture of a wave in ordinary space. Complementary descriptions, such as position and momentum, apply under mutually exclusive experimental arrangements. A measurement outcome is definite, and after it we assign a new state. The cut between quantum system and classical measuring apparatus is movable for practical purposes, but some cut is assumed.

The strength is operational clarity. The weakness is vagueness at the point of interest: if detectors are made of atoms, why are they exempt from superposition? Modern Copenhagen-style views often make definiteness relative to a context, but still leave “measurement” primitive.

## Many-worlds: no collapse, branching structure

Many-worlds, originating with Everett, removes collapse. Only unitary Schrödinger evolution is fundamental. A measurement is an ordinary physical interaction that entangles system, apparatus, observer, and environment. If an electron is in a superposition of spin up and spin down, interaction produces a superposition of “detector says up, observer sees up” and “detector says down, observer sees down.” Decoherence makes those components effectively non-interfering. Each component is a branch, relative to which outcomes are definite.

There is no collapse postulate and no special role for observers. The cost is ontology and probability: what are branches, and why should squared amplitudes govern expectation if every outcome occurs? Answers appeal to decision theory or self-locating uncertainty and remain debated. Branch counting fails: weight is squared amplitude, not number of sub-branches.

## Bohmian mechanics: particles and a guiding wave

Bohmian mechanics, developed by de Broglie and Bohm, adds definite particle positions at all times. The wavefunction evolves by the Schrödinger equation and never collapses fundamentally; it guides the particles through a velocity law. For one particle, velocity is proportional to the imaginary part of (∇ψ)/ψ, with coefficient h/(2π m), where h is Planck's constant and m is mass. Outcomes are definite because particles are somewhere. A spin measurement result depends on the particle position, the wavefunction, and the apparatus arrangement; spin is not simply a pre-existing label carried like a coloured ball.

It is deterministic given initial positions and wavefunction, and reproduces quantum statistics if positions are distributed according to |ψ|² (quantum equilibrium). Its cost is explicit nonlocality: guidance can depend instantaneously on distant configuration. Bell's theorem already forces some departure from classical assumptions, but Bohmian mechanics makes it visible. Relativistic extensions often need a preferred spacetime slicing.

## Objective collapse: GRW

Objective-collapse theories modify the dynamics. In the Ghirardi–Rimini–Weber model, GRW, each particle undergoes spontaneous localisation at random times, with a very small rate, often quoted near 10⁻¹⁶ per second per particle in the original proposal, and a localisation width near 10⁻⁷ m. For one electron, collapse is negligible in laboratory times. For a macroscopic object containing about 10²³ particles, a localisation of any constituent can localise the whole entangled object, so the effective rate becomes enormous. Superpositions of macroscopically different positions are rapidly suppressed.

Measurement is not primitive, and outcomes are single because the dynamics produces them. Decisively, GRW is a rival dynamics with parameters, not merely a reinterpretation. Experiments with massive superpositions, heating, and spontaneous radiation constrain those parameters; so far standard quantum mechanics survives.

## QBism and relational views

QBism treats the quantum state as an agent's personal probability assignment for the consequences of actions, constrained by the Born rule as a normative rule for coherent belief. A measurement outcome is an experience of the agent; collapse is updating beliefs after experience, analogous in form, though not in detail, to Bayesian updating. There is no wavefunction collapse in the external world because the wavefunction was not an external physical wave.

Relational quantum mechanics similarly denies an absolute state: facts are relative to systems that have interacted. Both views dissolve some observer paradoxes. Their challenge is explaining the shared, stable world and why Born-rule beliefs work so well.

> **Misconception:** Interpretations are all unfalsifiable philosophy, so choice is pure taste. Some are empirically equivalent in their standard forms, but they differ in clarity, explanatory cost, relativistic compatibility, and research direction. Objective collapse goes further and changes predictions, so experiments can constrain it. Even where predictions coincide, an interpretation can be criticised for vagueness, inconsistency, or unexplained probability.

## Same predictions, different commitments

For an ideal spin measurement on |ψ⟩ = α|up⟩ + β|down⟩, with |α|² + |β|² = 1, all standard views assign probability |α|² to up. Copenhagen calls it collapse upon measurement. Many-worlds assigns branch weight |α|² to the up branch. Bohmian mechanics says the initial particle position and apparatus determine which detector region the particle enters, with fraction |α|² of equilibrium positions leading up. QBism says a rational agent assigns credence |α|². GRW approximates the same result when collapse during amplification selects one outcome with Born-rule probability, with tiny deviations in some regimes.

Testability has layers. Direct tests separate GRW from standard theory. Indirect pressure comes from cosmology, relativistic field theory, and large-superposition experiments. A fair comparison asks: What exists? What is probability? Is nonlocality explicit or hidden? What would count against the view?

## Worked examples

### Example 1 — Born weights are not branch counts

A state is 0.6|up⟩ + 0.8|down⟩. Probabilities are 0.6² = 0.36 and 0.8² = 0.64. In many-worlds language, the down branch has weight 0.64 even if decoherence later splits it into a million environmental sub-branches and the up branch into ten. Counting sub-branches would give a meaningless ratio near 100000 to 1. In Bohmian language, 36 percent of equilibrium initial positions lead to the up detector for that apparatus. The number 0.36 is common; its meaning differs.

### Example 2 — GRW amplification

Take a spontaneous localisation rate λ = 1.0 × 10⁻¹⁶ s⁻¹ per particle. For N = 10⁶ particles in an entangled nanoparticle superposition, the effective rate is approximately Nλ = 10⁻¹⁰ s⁻¹, giving a mean waiting time of 10¹⁰ s, about 317 years. For N = 10²³, Nλ = 10⁷ s⁻¹, so the mean time is 10⁻⁷ s. This amplification is the point of GRW: microscopic superpositions persist, macroscopic ones do not. Modern experiments constrain combinations of λ and localisation width rather than this single illustrative value.

### Example 3 — Bayesian-looking update in QBism

An agent assigns probability 0.36 to up before measurement. The detector clicks up. Afterward, for an immediate repeat measurement of the same observable on the same system, the agent assigns probability near 1.00 to up again, assuming ideal non-demolition conditions. The change from 0.36 to 1.00 is not, in QBism, a physical wave shrinking in space. It is a belief revision conditional on experience. Copenhagen language also updates the state, but often leaves open whether the update is physical, epistemic, or merely calculational.

## Exercises

1. A state is (√3/2)|0⟩ + (1/2)|1⟩. Calculate both outcome probabilities and state how many-worlds and Bohmian mechanics describe the larger probability.
2. A GRW-like model has λ = 2.0 × 10⁻¹⁷ s⁻¹ per particle. For N = 5.0 × 10¹⁸ particles, calculate the effective rate and mean collapse time.
3. A particle of mass 9.11 × 10⁻³¹ kg has (∇ψ)/ψ with imaginary part 3.0 × 10⁹ m⁻¹ in one dimension. Using v = (h/(2π m)) × Im[(∇ψ)/ψ], with h = 6.626 × 10⁻³⁴ J·s, calculate the Bohmian velocity.
4. In 1000 ideal trials, outcome A has Born probability 0.25. Calculate the expected count and standard deviation, using √(Np(1 − p)).
5. A superposition has amplitudes 0.28, 0.96 for two outcomes, approximately normalised. Calculate probabilities and the ratio of branch weights.
6. An objective-collapse experiment can detect deviations if effective collapse time is under 0.010 s. With λ = 1.0 × 10⁻¹⁶ s⁻¹, calculate the minimum N needed for Nλ to exceed 100 s⁻¹.

### Solutions

1. Probabilities are 3/4 = 0.75 for |0⟩ and 1/4 = 0.25 for |1⟩. Many-worlds: the |0⟩ branch weight is 0.75. Bohmian mechanics: 75 percent of equilibrium initial configurations lead to the |0⟩ outcome for that measurement arrangement.
2. Effective rate = Nλ = (5.0 × 10¹⁸)(2.0 × 10⁻¹⁷) = 100 s⁻¹. Mean time = 1/100 = 0.010 s.
3. h/(2π m) = 6.626 × 10⁻³⁴ / (2π × 9.11 × 10⁻³¹) = 1.16 × 10⁻⁴ m²/s. Multiply by 3.0 × 10⁹ m⁻¹ gives v ≈ 3.5 × 10⁵ m/s.
4. Expected count = 1000 × 0.25 = 250. Standard deviation = √(1000 × 0.25 × 0.75) = √187.5 ≈ 13.7 trials.
5. Probabilities are 0.28² = 0.0784 and 0.96² = 0.9216, summing to 1.0000. Ratio of larger to smaller weight = 0.9216 / 0.0784 ≈ 11.8.
6. Need N × 10⁻¹⁶ > 100, so N > 10¹⁸ particles. At N = 10¹⁸, the rate is 100 s⁻¹ and the mean time is 0.010 s; larger N gives shorter times.

## Essay prompts

1. Compare Copenhagen and many-worlds on the status of measurement. Which pays the higher price: a primitive measurement concept, or branching ontology plus a difficult account of probability? Defend a verdict using one concrete experiment.
2. GRW changes the dynamics, while Bohmian mechanics and QBism mainly reinterpret standard predictions. Does greater testability make GRW scientifically superior even if its parameters are increasingly constrained? Discuss what “interpretation” should mean when predictions diverge.
