# Topic 6 — Addition of Angular Momentum: Singlet and Triplet

Two electrons in helium can have spins opposed or aligned, and helium spectroscopy shows two almost separate families of lines, parahelium and orthohelium, that rarely mix. The difference is total spin. Adding angular momenta is not adding arrows tip-to-tail with any result allowed. Quantum rules give a short list of total values, and states with definite total spin are often entangled superpositions.

## The addition rule

Given angular momenta with quantum numbers j₁ and j₂, total J can take values:

$$ J = |j₁ − j₂|, |j₁ − j₂| + 1, …, j₁ + j₂ $$

in steps of one. Component M = m₁ + m₂, ranging from −J to +J. Total magnitude is √(J(J+1)) h/(2π), component J_z = M h/(2π), same pattern as before.

Examples. Orbital l = 1 with spin s = 1/2: J = 1/2 or 3/2. That is spin-orbit splitting in Topic 8. Two p electrons, l₁ = l₂ = 1: total orbital L = 0, 1, 2. Two spin-1/2 particles: total spin S = 0 or 1. That case deserves full treatment because it is computable by hand and central to chemistry and quantum information.

State counting check: j₁ = 1/2 has 2 states, j₂ = 1/2 has 2, combined 2 × 2 = 4. S = 1 gives 2S+1 = 3 states, triplet. S = 0 gives 1 state, singlet. Total 4. No states lost or invented. Always run this count.

## Two spin-1/2 particles

Label particles 1 and 2. Product states: |↑↑⟩, |↑↓⟩, |↓↑⟩, |↓↓⟩, first arrow particle 1. M values: +1, 0, 0, −1 respectively, in units where each m_s = ±1/2.

Triplet, S = 1:
- M = +1: |↑↑⟩
- M = 0: (|↑↓⟩ + |↓↑⟩)/√2
- M = −1: |↓↓⟩

Singlet, S = 0, M = 0:
- (|↑↓⟩ − |↓↑⟩)/√2

Check normalisation: each superposition has coefficients 1/√2, squares sum to 1. Check orthogonality: triplet M = 0 and singlet overlap = (1/2) − (1/2) = 0. Distinct states, as required.

The M = 0 states are **entangled**: they cannot be written as a state of particle 1 times a state of particle 2. In singlet, measuring particle 1 up guarantees particle 2 down along same axis, and this holds for any axis: singlet looks identical in x, y, or z basis, up to sign. It has total spin zero in every direction. No classical pair of opposed arrows does that; opposed arrows along z are definite along z and random along x, while singlet correlations are axis-independent.

Triplet M = 0 has same-axis outcomes always opposite as well? Measure z: |↑↓⟩ or |↓↑⟩, opposite. But measure x: triplet M = 0 becomes combination giving same x outcomes. Singlet gives opposite for every axis. That difference is testable and is at the heart of Bell inequality experiments.

## Symmetry and exchange

Swap particle labels. Triplet states are unchanged: **symmetric**. Singlet changes sign: **antisymmetric**. For electrons, identical fermions, total wavefunction including spatial part must be antisymmetric under exchange. So singlet spin pairs with symmetric spatial wavefunction, triplet spin with antisymmetric spatial. Spatial symmetry changes electron-electron repulsion energy, because antisymmetric spatial states keep electrons apart more. Hence singlet-triplet energy splitting in helium and molecules, even though direct magnetic spin-spin interaction is tiny. The large splitting is electrostatic, routed through symmetry. This is the **exchange interaction**, basis of ferromagnetism models and chemical bonding.

Hydrogen molecule H₂: ground state is singlet, spins opposed in singlet sense, spatial symmetric, electrons shared between nuclei, bond forms. Triplet state is repulsive at short range. Chemistry's electron pair bond is singlet spin plus spatial symmetry. A mechanic's version: two workers sharing one bench space only works in one arrangement; arrangement changes energy.

**Pauli exclusion principle** follows: no two electrons occupy same complete state. In an atom, spatial orbital with given n, l, m_l holds at most two electrons, one spin up, one down in product language, more precisely antisymmetrised combinations. Shell capacities 2, 8, 18, 32 from Topics 1 and 3 are this principle plus counting.

## Adding l and s, preview

For one electron, j = l ± 1/2, except l = 0 gives j = 1/2 only. State counts: l = 1 has 3 orbital × 2 spin = 6 states. j = 3/2 gives 4 states, j = 1/2 gives 2, total 6. Check passes. Energies differ slightly through spin-orbit coupling, Topic 8. Spectroscopic notation writes levels as term symbols; Topic 7 develops J, M_J and selection rules.

General addition coefficients are **Clebsch-Gordan coefficients**, tabulated numbers expressing coupled states in product basis. The singlet-triplet coefficients 1/√2 are the simplest entries. Larger j values need tables or software; the logic is identical: normalisation, orthogonality, M conservation.

Engineering link: singlet-triplet qubits encode information in S = 0 versus S = 1, M = 0 states of two electron spins in semiconductor quantum dots. Exchange interaction splits them controllably with voltage. Helium spectroscopy, chemical bonds, ferromagnetism, and qubits share this addition table.

## Clebsch-Gordan coefficients beyond spin-1/2

Larger additions follow same pattern with less trivial coefficients. Adding j = 1 and s = 1/2, relevant to p electron: J = 3/2, M = 1/2 state is √(2/3)|m_l = 0, up⟩ + √(1/3)|m_l = 1, down⟩. J = 1/2, M = 1/2 state is √(1/3)|0, up⟩ − √(2/3)|1, down⟩, orthogonal combination. Check normalisation: 2/3 + 1/3 = 1. Check M: first term 0 + 1/2, second 1 − 1/2, both 1/2. Coefficients are square roots of rational numbers, tabulated once and reused everywhere. Their squares are probabilities: measuring m_l and m_s separately on J = 3/2, M = 1/2 state gives (0, up) with probability 2/3, (1, down) with 1/3. Neither L_z nor S_z alone is definite, only sum M_J and total J. That is entanglement between orbital and spin degrees of freedom of one electron, same mathematics as two-particle singlet. Spin-orbit eigenstates are entangled in this sense, which is why g-factors in Topic 7 are fractional combinations, not pure orbital or pure spin values.

> **Misconception:** "Singlet means one electron is up and the other down, we just do not know which." That classical mixture predicts different correlations along x than singlet gives. Singlet is a coherent superposition with minus sign; sign is physical, producing opposite outcomes along every axis. Ignorance mixture and superposition are distinguishable in experiment.

## Worked examples

**Example 1 — addition lists.** Find J values and state counts for j₁ = 2, j₂ = 1. J = 1, 2, 3. Counts: 3 + 5 + 7 = 15. Product count: (2×2+1)(2×1+1) = 5 × 3 = 15. Match. For j₁ = 3/2, j₂ = 1/2: J = 1, 2. Counts 3 + 5 = 8. Product: 4 × 2 = 8. Match.

**Example 2 — singlet measurement.** Singlet pair, particle 1 measured z-up. Particle 2 is then z-down with probability 1. If instead particle 1 measured x-up, particle 2 is x-down with probability 1. But if particle 1 measured z-up and particle 2 measured x, outcomes uncorrelated: x-up or x-down each 50%, since z-down state is equal x superposition. Correlations depend on relative axes, strongest when axes align. Bell tests quantify exactly this axis dependence and rule out local hidden variables.

**Example 3 — helium families.** Helium ground state: both electrons in 1s orbital, spatial symmetric, so spin must be singlet. Only singlet ground state exists. Excited configuration 1s2s allows singlet and triplet; triplet lower in energy because antisymmetric spatial part reduces repulsion, Hund's rule. Radiative transitions triplet to singlet ground state are strongly suppressed because electric dipole radiation does not flip total spin easily. Hence metastable orthohelium. Two spectral families explained by one sign in superposition.

## Calculation exercises

1. List J values for j₁ = 1, j₂ = 1/2, with state counts and product check.
2. List J for l₁ = 2, l₂ = 2. Count states both ways.
3. Write all four two-spin product states with M values. Identify which are already triplet states.
4. Show singlet and triplet M = 0 are orthogonal by computing overlap.
5. Singlet pair: P(particle 2 z-down given particle 1 z-up)? P(particle 2 x-up given particle 1 z-up)?
6. Triplet M = +1 state measured for particle 1 along x: probabilities? Particle 2 along x given particle 1 x-up?
7. One electron l = 2, s = 1/2: j values, counts, product check.
8. Carbon atom ground configuration has two p electrons. Using l₁ = l₂ = 1 and s₁ = s₂ = 1/2 separately, list possible L and S values. Do not yet combine into J.

## Essay prompts

1. Exchange splitting is electrostatic, not magnetic, yet depends on spin symmetry. Explain the chain from sign under exchange to energy.
2. Singlet correlations along every axis versus classical opposed arrows: design measurements distinguishing them.
3. Pauli exclusion, shell capacities, and chemical periodicity: connect counting in this topic to the periodic table.

## Solutions

1. J = 1/2, 3/2. Counts 2 + 4 = 6. Product 3 × 2 = 6.
2. L = 0, 1, 2, 3, 4. Counts 1+3+5+7+9 = 25. Product 5 × 5 = 25.
3. |↑↑⟩ M = 1, |↑↓⟩ M = 0, |↓↑⟩ M = 0, |↓↓⟩ M = −1. First and last are triplet M = ±1. Middle two combine into triplet M = 0 and singlet.
4. Overlap = (1/√2)(1/√2) for |↑↓⟩ term plus (1/√2)(−1/√2) for |↓↑⟩ term = 1/2 − 1/2 = 0.
5. Given z-up, partner z-down probability 1. Partner x-up probability 0.50.
6. |↑↑⟩: particle 1 x-up probability 0.50. Given that outcome, particle 2 still z-up state, so x-up probability 0.50. Product state, no entanglement, independent outcomes.
7. j = 3/2, 5/2. Counts 4 + 6 = 10. Product 5 × 2 = 10.
8. L = 0, 1, 2. S = 0, 1. Actual carbon ground term selects L = 1, S = 1 by Hund's rules, Topic 7 notation.

## Summary

Adding j₁ and j₂ gives J from |j₁−j₂| to j₁+j₂ in integer steps, with M = m₁+m₂ and state counts matching product counting. Two spin-1/2 particles form triplet S = 1, symmetric, and singlet S = 0, antisymmetric and entangled, with opposite outcomes along any common axis. Exchange symmetry links spin to spatial energy, explaining helium families, bonds, ferromagnetism, and Pauli shell capacities.

**What you can now do:** list coupled J values, verify counts, write singlet and triplet states, predict correlated measurements, and explain exchange splitting.

Forward link: Topic 7 builds total angular momentum J for atoms, term symbols, and selection rules governing which spectral transitions occur.
