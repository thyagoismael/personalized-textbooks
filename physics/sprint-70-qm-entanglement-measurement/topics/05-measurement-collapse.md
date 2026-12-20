# Topic 5 — Measurement, Collapse, and the Measurement Problem

A single photon approaches a polarizing beam splitter. Quantum mechanics assigns amplitudes to transmission and reflection but does not say in advance which will occur. A detector clicks in one arm only, never half in each. Over many trials, click frequencies match the squared amplitudes. That gap — smooth amplitudes before the click, one definite record after it — is this topic. The statistics are superbly predicted; what physically happens between preparation and record remains disputed.

## Two rules that do not obviously fit together

A **quantum state**, written |ψ⟩, encodes the amplitudes for the possible results of measurements. For a two-outcome system, a qubit, a general state in a chosen basis is

$$ |ψ⟩ = α|0⟩ + β|1⟩, with |α|² + |β|² = 1 $$

Here α and β are complex **amplitudes**. The states |0⟩ and |1⟩ might be spin up and down along z, horizontal and vertical polarization, or an atom in its ground and excited states. A **superposition** is such a sum with more than one nonzero amplitude. It is not merely ignorance about which state the system secretly occupies, because the relative phase between α and β affects later interference.

An **observable** is a measurable quantity, such as energy, position, or a spin component. Its possible results are its **eigenvalues**, and the states that give a definite result are its **eigenstates**. Measuring spin along z on |+z⟩ always gives +h/(4π), since spin-1/2 eigenvalues are ±(1/2)(h/(2π)). Measuring the same state along x gives either result, because |+z⟩ is a superposition of |+x⟩ and |−x⟩.

Between measurements, an isolated state evolves by the Schrödinger equation. This evolution is **unitary**: linear, deterministic, reversible in principle, and norm-preserving. Linearity is crucial. If |0⟩ evolves to |0′⟩ and |1⟩ evolves to |1′⟩, then α|0⟩ + β|1⟩ evolves to α|0′⟩ + β|1′⟩. No term is selected, deleted, or randomly amplified. Superpositions persist and can grow to include many particles.

Measurement, in the textbook **collapse postulate**, works differently. First, the **Born rule** gives the probability of each result:

$$ P(0) = |α|² and P(1) = |β|² $$

Second, after result 0 is obtained, the state is replaced, or **collapses**, to |0⟩; after result 1, it becomes |1⟩. An immediate repetition then gives the same result with probability 1. Collapse is nonlinear in effect, stochastic, and apparently irreversible: the discarded amplitude and its phase information no longer influence the system. Unitary evolution says amplitudes evolve together. Collapse says one outcome becomes actual and the others cease to matter. The **measurement problem** is the tension between these two rules and the absence, in the basic theory, of a precise physical criterion for when the second replaces the first.

This is sharper than merely disliking probabilities. If the state is complete and always evolves unitarily, measurement should produce an entangled superposition of records, not one record. If collapse is physical, what triggers it, how fast, and in what basis? If it is only an update of knowledge, what underlying reality is the knowledge about?

## The von Neumann chain

John von Neumann modeled measurement itself quantum mechanically. Let a microscopic system begin in α|0⟩ + β|1⟩ and an apparatus begin in a ready state |ready⟩. An ideal interaction correlates them:

$$ (α|0⟩ + β|1⟩)|ready⟩ → α|0⟩|reads 0⟩ + β|1⟩|reads 1⟩ $$

This is **entanglement** between system and apparatus. Neither part alone has a definite reading; the joint state contains both correlated branches. Nothing in the linear interaction chose one branch.

Now include the observer's eye, optic nerve, and brain as further physical systems. Unitary evolution extends the correlation:

$$ α|0⟩|reads 0⟩|sees 0⟩ + β|1⟩|reads 1⟩|sees 1⟩ $$

This sequence is the **von Neumann chain**. The cut between quantum system and classical observer can be moved along the chain without changing predicted probabilities, provided collapse is inserted somewhere. But moving the cut does not explain it. If every link is physical and unitary, where does a single experienced outcome come from? If consciousness causes collapse, that is an extra hypothesis, not a consequence of the equations, and it struggles with measurements recorded by machines long before anyone looks.

Interpretations differ. Copenhagen-style views treat collapse as a rule connecting quantum descriptions to definite records. Many-worlds keeps unitary evolution always, with each branch containing an observer who sees one result; probability then needs explanation. Objective-collapse theories modify the dynamics so macroscopic superpositions really collapse spontaneously, making testable predictions. Bohmian mechanics adds definite particle positions guided by the wave. Several reproduce ordinary laboratory predictions exactly.

## The preferred-basis problem

Collapse must collapse to something. Why do detectors record position-like, charge-like, or pointer-like states rather than superpositions of readings? This is the **preferred-basis problem**. A state can be expanded in infinitely many bases. The entangled state (|0⟩|reads 0⟩ + |1⟩|reads 1⟩)/√2 can also be rewritten using plus and minus combinations of both system and apparatus states. Mathematically, no basis is privileged by the state vector alone. Physically, however, pointers point one way, ink marks one digit, and detector avalanches occupy one location. A satisfactory account must explain why those variables form stable records while their superpositions do not appear as macroscopic alternatives. Decoherence, in the next topic, explains much of this selection through environmental interaction, but by itself it does not select one outcome.

The apparatus interaction partly sets the basis: a Stern–Gerlach magnet along z separates spin-z eigenstates, rotated to x it separates spin-x eigenstates. Yet final amplification — ionization, current pulse, a mark — involves position and charge distributions of many particles. Why are macroscopic superpositions of those distributions never observed as coherent alternatives?

## Schrödinger's cat and Wigner's friend

Erwin Schrödinger's **cat** thought experiment scales the chain up. A radioactive atom may decay within an hour. If it decays, a counter triggers a hammer, breaks a poison flask, and kills a cat in a sealed box. If it does not decay, the cat lives. Unitary evolution, applied without collapse, suggests an entangled state schematically written

$$ ( |undecayed⟩|alive⟩ + |decayed⟩|dead⟩ ) / √2 $$

Schrödinger intended a reductio ad absurdum of treating the wavefunction as a complete literal description at every scale, not a claim that real cats are observably both alive and dead. Opening the box reveals one condition. Did collapse occur at decay, counter, hammer, cat, or opening? Basic quantum mechanics gives probabilities without specifying.

**Wigner's friend** sharpens the observer issue. A friend inside a laboratory measures a qubit and sees 0; for the friend, the outcome is definite. Wigner outside, modeling the whole laboratory unitarily before interacting with it, assigns an entangled superposition of friend-sees-0 and friend-sees-1. When he asks, he hears one answer consistent with the friend's record. Do both descriptions capture the same reality at the same time? Extended versions test assumptions about observer-independent facts, locality, and free choice. They do not show that consciousness collapses states; they show that universal unitarity, single outcomes, and observer-independent facts are hard to combine.

> **Misconception:** Collapse is just a fast physical wave shrinking through space, triggered whenever a conscious person looks. In standard practice, collapse is a postulate for updating the state after a result; its physical status is interpretation-dependent. Records can form without a person present, and no signal travels faster than light because the distant statistics do not change in a controllable way.

## What measurement does not do

Measurement does not reveal pre-existing values for all observables at once. A spin in |+z⟩ has a definite z component but no definite x component; measuring x prepares an x eigenstate and destroys the z definiteness. Nor is an amplitude a fraction of a particle: one electron gives one click, and amplitudes govern where clicks accumulate over many trials. Practically: prepare a state, compute squared amplitudes in the measured eigenbasis, and update by the result. Foundationally, explaining how that rule emerges from, or replaces, unitary physics remains open.

## Worked examples

**Example 1 — Probabilities and repeat measurement.** A qubit is |ψ⟩ = (3/5)|0⟩ + (4/5)|1⟩. The Born probabilities are P(0) = 9/25 = 0.36 and P(1) = 16/25 = 0.64. In 1,000 ideal trials, expect about 360 zeros and 640 ones, with typical fluctuation near √[1000(0.36)(0.64)] ≈ 15.2 counts. If a particular trial gives 1, the collapsed state is |1⟩. An immediate second measurement in the same basis gives 1 with probability |1|² = 1. The original 0.36 possibility is gone for that system, although a fresh preparation restores it.

**Example 2 — Expectation value of spin.** Let |ψ⟩ = cos(30°)|+z⟩ + sin(30°)|−z⟩. Then P(+z) = cos²(30°) = 0.75 and P(−z) = sin²(30°) = 0.25. The eigenvalues are +h/(4π) and −h/(4π). The expectation value is (0.75 − 0.25)h/(4π) = 0.50 h/(4π) = h/(8π). Numerically, h/(2π) ≈ 1.055 × 10⁻³⁴ J·s, so the expectation is about 2.64 × 10⁻³⁵ J·s. No single measurement gives this average value; each gives one of the two eigenvalues.

**Example 3 — Branch weights in a chain.** Suppose a cat-like system has decay probability 0.20 in the interval, so amplitudes are √0.80 ≈ 0.894 for undecayed/alive and √0.20 ≈ 0.447 for decayed/dead, taking both phases real. The joint state is 0.894|undecayed⟩|alive⟩ + 0.447|decayed⟩|dead⟩. The branch probabilities are 0.80 and 0.20. In 500 repetitions, expect about 400 alive and 100 dead. Unitary evolution preserves both branch weights; collapse, if invoked at opening, selects one branch per run with those probabilities. The numbers do not tell us where, or whether, physical collapse occurred.

## Exercises

1. A state is |ψ⟩ = (1/√3)|0⟩ + √(2/3)|1⟩. Find P(0), P(1), and the state after obtaining 0.
2. A photon has amplitudes 0.6 for horizontal and 0.8i for vertical polarization. Find both probabilities and explain the role of i.
3. A spin state gives P(+z) = 0.90. Find the expectation value of the z spin component in units of h/(2π).
4. A qubit begins in |+z⟩ and is measured along x, then immediately along z. For the sequence +x then +z, find the total probability.
5. An apparatus interaction maps |0⟩|ready⟩ to |0⟩|reads 0⟩ and |1⟩|ready⟩ to |1⟩|reads 1⟩. Starting from (|0⟩ − |1⟩)/√2 with the apparatus ready, write the final state and the reading probabilities.
6. In 2,500 trials, a result with Born probability 0.04 is expected how many times? Estimate the standard deviation of the count.

### Solutions

1. P(0) = 1/3 ≈ 0.333 and P(1) = 2/3 ≈ 0.667. After result 0, the state is |0⟩.
2. P(H) = |0.6|² = 0.36 and P(V) = |0.8i|² = 0.64. The factor i is a relative phase; it does not affect these probabilities but affects interference in another basis.
3. The expectation is (1/2)(h/(2π))(0.90 − 0.10) = 0.40 h/(2π).
4. P(+x from +z) = 1/2. After +x, P(+z) = 1/2. The sequence probability is (1/2)(1/2) = 1/4 = 0.25.
5. Linearity gives (|0⟩|reads 0⟩ − |1⟩|reads 1⟩)/√2. Each reading has probability 1/2; the minus sign is a relative phase between branches.
6. Expected count = 2500 × 0.04 = 100. Standard deviation ≈ √[2500(0.04)(0.96)] = √96 ≈ 9.8 counts.

## Essay prompts

1. Explain the measurement problem without claiming that quantum mechanics makes wrong predictions. Distinguish unitary evolution, Born probabilities, and collapse, and state what an interpretation must explain beyond laboratory statistics.
2. Compare two responses to the von Neumann chain: one that retains fundamental collapse and one that retains universal unitary evolution. What does each gain, what does each cost, and what evidence could distinguish them?
