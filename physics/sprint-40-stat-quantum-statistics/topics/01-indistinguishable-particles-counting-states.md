# Topic 1 — Indistinguishable Particles and Counting States

Put three identical coins in a tray divided into ten compartments, at most one coin per compartment. How many arrangements are there? Now remove the one-per-compartment rule. Now paint the coins red, green, and blue and ask again. You get three different numbers, and the whole of quantum statistics is, in a sense, the discovery that nature uses two of these counting rules — never the painted-coin one — depending on the kind of particle. Getting the counting right is not bookkeeping pedantry. Count wrong and you predict the wrong heat capacity of a metal, the wrong spectrum of a hot filament, and an entropy that is not extensive. Count right and those facts fall out.

A **particle** here means a quantum object of a given species: an electron, a photon, a helium-4 atom. Particles of the same species are **identical**: same mass, charge, spin. The stronger claim of quantum mechanics, established experimentally and built into the formalism, is that they are **indistinguishable**: swapping the labels of two identical particles does not produce a new physical state. There is no hidden serial number. If two electrons exchange places, nothing observable changes, and the correct counting counts the swapped arrangement once, not twice.

A **single-particle state** (or orbital, or mode) is a complete allowed condition for one particle: for a particle in a box, a set of quantum numbers plus spin; for light in a cavity, a frequency, direction, and polarisation. An **occupation number** n_i is how many particles are in state i. A many-particle state of indistinguishable particles is specified completely by the list of occupation numbers {n_1, n_2, ...}. That is the key shift: you do not say *which* electron is in state 3, because "which" has no meaning. You say how many are there.

## Fermions, bosons, and the two counting rules

Particles divide into two families by spin. **Fermions** have half-integer spin (1/2, 3/2, ...): electrons, protons, neutrons, helium-3 atoms. **Bosons** have integer spin (0, 1, 2, ...): photons, phonons (quantised lattice vibrations, treated in later sprints), helium-4 atoms, the Higgs boson. This spin-statistics connection is an established result of relativistic quantum field theory and is confirmed by experiment; in this sprint we take it as a given rule, not something to derive.

The families differ in allowed occupation numbers. For fermions, the **Pauli exclusion principle** says each single-particle state holds at most one particle: n_i is 0 or 1. Two electrons can share a spatial orbital only if their spins differ, because then the complete states, spin included, are different states. For bosons there is no limit: n_i = 0, 1, 2, 3, ... without bound. A laser mode can contain an enormous number of photons in exactly the same state. No such thing is possible for electrons.

Now count. Take g single-particle states and N particles. If particles were distinguishable (painted coins) with no occupancy limit, each particle chooses among g states independently: g^N arrangements. This is the classical Maxwell-Boltzmann counting, with a correction discussed below. For fermions, choose which N of the g states are occupied: the binomial coefficient C(g, N) = g! / (N!(g−N)!). For bosons, the count is C(g+N−1, N): the "stars and bars" result, which you can derive by arranging N identical particles and g−1 dividers in a row and choosing positions.

Concrete numbers make the difference impossible to ignore. With g = 10 states and N = 3 particles: distinguishable counting gives 10³ = 1000. Fermions give C(10, 3) = 120. Bosons give C(12, 3) = 220. Same states, same particle number, three different answers, because the rules about what counts as a different arrangement differ. Entropy is S = k_B ln W, where W is the number of microstates (PHYS-037) and k_B = 1.381 × 10⁻²³ J/K. Different W means different entropy, different free energy, different measurable behaviour. Counting is physics.

## Why classical counting needed a patch

Classical statistical mechanics, built for distinguishable particles, produced the **Gibbs paradox**: mixing two samples of the *same* gas at the same temperature and pressure was predicted to increase entropy, as if mixing two different gases. Experimentally, removing a partition between identical gases changes nothing macroscopic. The patch was to divide the classical count by N!, treating permutations of identical particles as not new states. That patch works in the dilute classical limit (Topic 8 shows exactly when), but it was an ad hoc fix. Quantum counting explains it: the particles really are indistinguishable, and the N! is an approximation to the correct fermionic or bosonic count when states are sparsely occupied. Distinguish established fact from interpretation here: the measured entropies and spectra are facts; "particles have no identity" is the formalism's way of encoding counting rules that match those facts. No experiment has found a serial number on an electron, and the theory says none exists to find.

A useful mental model, with its limits stated: fermions behave as if each state is a seat that holds one person; bosons behave as if a seat already occupied is *more* attractive, not less. The bosonic enhancement is real and quantitative — transitions into a state with n bosons are enhanced by a factor (n+1) — and it underlies lasers and Bose-Einstein condensation (Topic 7). The seat picture is an analogy, not a mechanism; there is no force pushing bosons together in an ideal gas. The enhancement comes purely from counting amplitudes in quantum mechanics. Keep the analogy for intuition and the formulas for answers.

## Occupation numbers are the whole game

Everything in this sprint follows one strategy. List the single-particle states with energies ε_i. Ask: at temperature T, with particles exchanged with a reservoir at chemical potential μ (defined properly in Topic 2), what is the average occupation ⟨n_i⟩ of a state of energy ε? For fermions the answer is the Fermi-Dirac function, capped at 1. For bosons it is the Bose-Einstein function, which can exceed 1 and diverge. For classical particles it is the Boltzmann factor. Three formulas, one idea: average occupation as a function of energy, temperature, and μ. Metals, black-body radiation, lasers, superfluid helium, and white dwarf stars are applications.

Two warnings before the formulas. First, "state" must include spin. An electron spatial orbital with two spin states is two single-particle states, capacity two electrons. Forgetting the factor of 2 is the most common arithmetic error in this subject. Second, for a gas in a large box the states form a near-continuum, and counting them becomes a **density of states** g(ε): the number of single-particle states per unit energy interval. We will use g(ε) ∝ √ε for a free particle in three dimensions (derived from box quantisation, PHYS-039 style) and g(ε) ∝ ε² for photons. The occupation function says how full each state is; the density of states says how many states there are. Multiply and integrate to get particle number and energy. That multiplication is the working method of Topics 3–7.

> **Misconception:** "Indistinguishable just means we cannot tell them apart in practice, like identical screws from a factory." No. Screws have scratches, positions, histories; swapping two screws gives a different microstate even if you cannot see the difference, and classical counting counts it. For quantum particles of the same species the swapped state is the *same* state, and experiments — spectra, heat capacities, scattering cross-sections — confirm the quantum count, not the screw count. The difference is in nature, not in our eyesight.

> **Misconception:** "Pauli exclusion is a repulsive force between electrons." It is not a force and has no associated energy term. Two electrons in the same complete state is not expensive; it is absent from the list of allowed states. The apparent repulsion in atoms and metals — degeneracy pressure, Topic 3 — emerges because exclusion forces electrons into higher-energy states, not because a new force pushes them.

## Worked checks

**Check 1 — three countings.** g = 5 states, N = 2 particles. Distinguishable: 5² = 25. Fermions: C(5, 2) = 10. Bosons: C(6, 2) = 15. Check the ordering: exclusion removes the most arrangements, bosonic bunching keeps more than fermions but fewer than labelled particles, because swapping identical bosons is not new. If your count ever gives fermions more arrangements than bosons for the same g and N, it is wrong.

**Check 2 — entropy difference.** For g = 10, N = 3 above, S = k_B ln W. Fermions: k_B ln 120 = 4.79 k_B. Bosons: k_B ln 220 = 5.39 k_B. Distinguishable: k_B ln 1000 = 6.91 k_B. Per particle these are order k_B, as entropies per particle usually are. Units: k_B in J/K times a pure number gives J/K. Magnitude check: one mole with entropy of order R = N_A k_B = 8.314 J/(mol·K) matches ordinary gas entropies of tens of J/(mol·K).

**Check 3 — spin capacity.** A shell with 4 spatial orbitals for electrons holds at most 8 electrons, because each orbital contains 2 spin states: 4 × 2 = 8 single-particle states, one electron each. This is why atomic shells fill as 2, 8, 18: capacities 2(2l+1) summed over l. If a problem gives you "states" already including spin, do not multiply by 2 again; read the definition in the problem.

**Check 4 — dilute limit preview.** g = 1000 states, N = 3 fermions: C(1000, 3) ≈ 1000³/6 = 1.66 × 10⁸, i.e. g^N/N! to good accuracy. When states vastly outnumber particles, double occupancy is rare, exclusion barely matters, and both quantum countings approach the classical count divided by N!. Topic 8 turns this into a quantitative criterion with temperature and density.

Practical consequence for engineering: the material properties you will meet in electronics — why copper conducts, why silicon can be doped, why a laser is coherent, why a thermometer's radiation follows a universal curve — are counting properties before they are chemistry. A device engineer who treats electrons as a classical gas gets the heat capacity of copper wrong by a factor of about 60 at room temperature (Topic 4). The counting rules in this topic are the cheapest correct model of that behaviour.

## Calculation exercises

1. With g = 6 states and N = 2 particles, compute the number of arrangements for (a) distinguishable particles, (b) fermions, (c) bosons.
2. With g = 8 states and N = 4 particles, compute the three counts as in exercise 1. Which is largest, which smallest, and by what factors?
3. Compute S/k_B = ln W for each count in exercise 1. Convert the fermionic value to J/K using k_B = 1.381 × 10⁻²³ J/K.
4. An atomic shell has 9 spatial orbitals. How many electrons can it hold? How many single-particle states is that?
5. Three bosons occupy states with energies 0, ε, 2ε (one state at each energy, g = 3, N = 3). List the occupation-number triples (n_0, n_1, n_2) allowed for bosons, and mark which are allowed for fermions. Count both lists and compare with C(5, 3) and C(3, 3).
6. For g = 100 states and N = 2, compute C(100, 2), C(101, 2), and 100²/2!. How close are the quantum counts to the classical-with-N! count, in percent?
7. A laser mode contains n = 10⁶ photons. By what factor is emission into this mode enhanced compared with emission into an empty mode, using the (n+1) rule? What would the corresponding statement be for electrons?
8. Estimate the entropy per particle, in units of k_B, for N = 3 fermions in g = 10 states, and for N = 3 bosons in g = 10 states, using Check 2. Why is the bosonic value larger?

## Essay prompts

1. Explain to a shopkeeper why swapping two electrons is not a new arrangement but swapping two identical screws in a drawer arguably is, and what measurable difference the distinction makes. Avoid the word "quantum" until the last sentence.
2. "Pauli exclusion is just electrons repelling each other strongly at short range." Attack this claim: what does exclusion actually forbid, and how does degeneracy pressure arise without a force?
3. The Gibbs paradox was patched by dividing by N! before quantum mechanics existed. What does that episode tell you about the difference between a formula that works and an explanation? Give one other example from earlier sprints if you can.

## Solutions

1. (a) 6² = 36. (b) C(6, 2) = 15. (c) C(7, 2) = 21. Ordering: fermions < bosons < distinguishable, as always for N ≥ 2.
2. (a) 8⁴ = 4096. (b) C(8, 4) = 70. (c) C(11, 4) = 330. Distinguishable exceeds fermionic by a factor 4096/70 ≈ 59; bosonic exceeds fermionic by 330/70 ≈ 4.7. Exclusion bites harder as N approaches g.
3. ln 36 = 3.58, ln 15 = 2.71, ln 21 = 3.04. Fermionic S = 2.71 × 1.381 × 10⁻²³ = 3.74 × 10⁻²³ J/K. Tiny because N is tiny; scale to a mole and you recover order R.
4. 9 orbitals × 2 spin states = 18 single-particle states, capacity 18 electrons. This is the d-shell-plus counting behind the 18-electron shell capacity.
5. Boson triples with n_0+n_1+n_2 = 3: (3,0,0), (0,3,0), (0,0,3), (2,1,0), (2,0,1), (1,2,0), (0,2,1), (1,0,2), (0,1,2), (1,1,1): ten triples, matching C(3+3−1, 3) = C(5, 3) = 10. Fermions allow only (1,1,1): C(3, 3) = 1. Exclusion leaves exactly one arrangement.
6. C(100, 2) = 4950. C(101, 2) = 5050. 100²/2 = 5000. The quantum counts differ from 5000 by −1% and +1%. Dilute means the three countings converge; the criterion is N much smaller than g.
7. Enhancement factor n+1 ≈ 10⁶. For electrons there is no analogue: a state with one electron accepts no second electron at all, factor zero, not large. Bosons bunch, fermions exclude; lasers exploit the first, metals are governed by the second.
8. Fermions: 4.79/3 = 1.60 k_B per particle. Bosons: 5.39/3 = 1.80 k_B per particle. Bosons have more accessible arrangements (multiple occupancy allowed), hence larger W and larger entropy at the same g and N.

## Summary

Identical quantum particles are indistinguishable: a many-particle state is a list of occupation numbers, not an assignment of labelled particles to states. Fermions (half-integer spin) allow occupation 0 or 1 per complete state; bosons (integer spin) allow any occupation. Counting gives C(g, N) for fermions, C(g+N−1, N) for bosons, g^N for labelled particles, and entropy S = k_B ln W makes the counting measurable. You can now compute the three counts, include spin correctly, and state why classical counting needed the N! patch. Forward: Topic 2 turns counting into the Fermi-Dirac average occupation at temperature T, the single most used formula in solid-state physics.
