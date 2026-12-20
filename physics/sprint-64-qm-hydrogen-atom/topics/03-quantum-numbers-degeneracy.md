# Topic 3 — Quantum Numbers n, l, m, and Spin

Chemists write electron configurations like 1s^2 2s^2 2p^6 for neon and treat the pattern as obvious. It is not obvious. Every symbol in that string comes from the counting in this topic: which quantum numbers exist, which combinations are allowed, and how many electrons each combination can hold. Get the counting right and the periodic table stops being a poster to memorize. It becomes a consequence.

## The three orbital quantum numbers

A stationary state of hydrogen is labelled by three integers. The **principal quantum number** n = 1, 2, 3, ... sets the energy, E_n = −13.6 eV/n^2, and roughly the size of the state. Larger n means weaker binding and larger average radius, scaling as n^2. The **orbital angular momentum quantum number** l = 0, 1, 2, ..., n − 1 sets the magnitude of orbital angular momentum and the shape of the angular pattern. The **magnetic quantum number** m = −l, −l + 1, ..., +l sets the z-component of angular momentum and the orientation pattern relative to a chosen axis. The name magnetic is historical: in a magnetic field, states of different m shift by different amounts, splitting spectral lines. That is the Zeeman effect, and it is how m was discovered.

Letters replace l values in chemistry notation: l = 0 is s, l = 1 is p, l = 2 is d, l = 3 is f, then g, h alphabetically. A **subshell** is the set of states with given n and l, written like 3d. A **shell** is all states with given n. The ground state is 1s: n = 1, l = 0, m = 0, the only possibility at n = 1. At n = 2 there are 2s (l = 0) and 2p (l = 1, three m values). At n = 3: 3s, 3p, 3d. Note the pattern. New letter types appear as n grows, because l can reach n − 1. There is no 1p, no 2d, no 3f state in any atom. If a configuration contains one, it is wrong on sight.

Count the states in shell n. Sum over l of (2l + 1) for l = 0 to n − 1. That sum is n^2. Check: n = 1 gives 1, n = 2 gives 1 + 3 = 4, n = 3 gives 1 + 3 + 5 = 9, n = 4 gives 16. These are **orbital states**, spatial patterns. Each can hold two electrons once spin enters, so shell capacities are 2, 8, 18, 32. Those numbers should look familiar. They are the lengths of periods in the periodic table, though the order of filling shuffles them, Topic 8.

## Degeneracy

**Degeneracy** means distinct states share the same energy. In hydrogen, all n^2 orbital states of shell n have energy E_n, whatever their l and m. The 2s and three 2p states are degenerate. This is not generic. It is a special property of the pure Coulomb potential, sometimes called accidental degeneracy, though it reflects a deeper symmetry of the 1/r force. Change the potential slightly and the degeneracy in l breaks. That is exactly what happens in multi-electron atoms, where each electron feels the nucleus screened by the others, the potential is no longer pure 1/r, and s states drop below p states of the same shell. Degeneracy in m, by contrast, survives in any spherically symmetric potential, because no direction is preferred. Apply a magnetic field, pick a direction, and m degeneracy breaks too. Symmetry present, degeneracy present. Symmetry broken, degeneracy lifted.

Even in hydrogen, degeneracy is not perfect in nature. Relativity and spin-orbit coupling split levels by about 10^-4 eV, the fine structure. The Lamb shift, a quantum electrodynamics effect, splits 2s from 2p by about 4 × 10^-6 eV,. Know the hierarchy: gross structure 13.6 eV, fine structure near 10^-4 eV, Lamb shift near 10^-6 eV, hyperfine near 10^-6 eV as well, the 21 cm line being 5.9 × 10^-6 eV. Engineering chemistry lives at the gross level.

## Spin: the fourth quantum number

The electron carries intrinsic angular momentum called **spin**. It is not rotation of a small ball. A classical spinning sphere of electron size would need surface speed far above light speed to give the observed angular momentum. Spin is a built-in property, like charge. Its quantum number is fixed for electrons: s = 1/2. The z-component takes two values, m_s = +1/2 or −1/2, called spin up and spin down relative to a chosen axis. There is no m_s = 0. A Stern-Gerlach magnet splits a beam of silver atoms into two spots, not three, not a smear. Two values, exactly.

A complete electron state is therefore labelled by four quantum numbers: n, l, m, m_s. The **Pauli exclusion principle** states that no two electrons in an atom can share all four. Equivalently, each orbital state (n, l, m) holds at most two electrons, one of each spin. This single rule, plus energy ordering, builds the entire periodic table. It also explains why matter takes up space. Squeeze atoms together and electrons cannot all fall into the lowest state. They stack into higher states, costing energy, producing the pressure that keeps a table solid and a white dwarf star from collapsing. Solidity is Pauli plus electrostatics, not tiny billiard balls touching.

## Nodes as a counting check

Each state also has a node count. **Radial nodes**, spheres where R = 0 at finite r, number n − l − 1. **Angular nodes**, planes or cones where Y = 0, number l. Total nodes: n − 1. The 1s state has none. The 2s state has one radial node, a spherical surface where probability density vanishes, dividing inner and outer regions. The 2p state has one angular node, a plane through the nucleus. The 3d states have two angular nodes and no radial nodes. Nodes are not decoration. More nodes mean more curvature in ψ, more kinetic energy, and in multi-electron atoms they correlate with energy ordering. Counting nodes is a fast sanity check on any orbital picture someone shows you. A claimed 3s orbital with no radial nodes is mislabelled. A claimed 2p orbital with a spherical node is mislabelled.

> **Misconception:** "Spin up means the electron rotates counterclockwise and spin down clockwise, like a top." Wrong. There is no rotating surface, and measurement along any axis gives exactly two results, ±(1/2)(h/(2π)), never a continuum of tilts. A classical top can point at 30° to the vertical. Electron spin z-component cannot take the corresponding intermediate value. The words up and down label two measurement outcomes, not a picture of rotation.

## Worked examples

**Example 1 — counting shell n = 4.** l runs 0, 1, 2, 3: 4s, 4p, 4d, 4f. Orbital states: 1 + 3 + 5 + 7 = 16 = n^2. Electron capacity with spin: 32. In hydrogen all 16 orbital states have energy E_4 = −13.6/16 = −0.85 eV.

**Example 2 — is this state allowed?** Proposed: n = 3, l = 3, m = 0. l must satisfy l ≤ n − 1 = 2. l = 3 is forbidden. No 3f state exists. Proposed instead: n = 3, l = 2, m = −2, m_s = +1/2. All rules satisfied: |m| ≤ l, m_s = ±1/2. Allowed. It is one of the ten 3d electron slots, five m values times two spins.

**Example 3 — Zeeman scale.** A magnetic field of 0.50 T splits m levels by roughly μ_B B per unit change in m. μ_B = 5.79 × 10^-5 eV/T. Splitting: 2.9 × 10^-5 eV. Compare photon energy for the 656 nm red line, 1.89 eV. Fractional shift: 1.5 × 10^-5. In wavelength, about 0.01 nm. Small, but a good spectrometer resolves it, and solar astronomers measure sunspot magnetic fields exactly this way.

## Calculation exercises

1. List all (l, m) combinations for n = 3, name each subshell, and give the total orbital count and electron capacity.
2. Which of these are forbidden, and why: (a) n = 2, l = 1, m = 2; (b) n = 4, l = 3, m = −3; (c) n = 1, l = 0, m = 0, m_s = 0; (d) n = 5, l = 4, m = 4.
3. Compute shell electron capacities 2n^2 for n = 1 to 5. Compare with period lengths 2, 8, 8, 18, 18, 32 and note the mismatch to be explained in Topic 8.
4. How many electrons can occupy the 3d subshell? The 4f subshell? Show counting from 2(2l + 1).
5. Give radial, angular, and total node counts for 1s, 2s, 2p, 3s, 3p, 3d, 4f.
6. Hydrogen n = 5 states: energy, orbital degeneracy, and total electron capacity if the shell were filled in a many-electron atom.
7. Spin splitting in a 3.0 T MRI field for an electron: compute 2 μ_B B in electronvolts using μ_B = 5.79 × 10^-5 eV/T. Compare with kT at 310 K, 0.0267 eV, and state the implication for polarization.
8. A subshell holds 14 electrons when full. Find l, its letter, and the smallest n at which it appears.

## Essay prompts

1. Explain degeneracy to an engineer using symmetry: which degeneracies hydrogen has, which survive screening in helium, which survive a magnetic field, and why.
2. Pauli exclusion is often stated as a rule. Argue from it to a macroscopic fact: why a steel bar resists compression, or why white dwarf stars have a maximum mass. Keep the chain of reasoning explicit.
3. The Lamb shift splits states that the Schrödinger equation says are degenerate. What does a measured 4 × 10^-6 eV splitting tell you about the completeness of the theory in this sprint, and when should an engineer care?

## Solutions

1. 3s: l = 0, m = 0. 3p: l = 1, m = −1, 0, 1. 3d: l = 2, m = −2, −1, 0, 1, 2. Orbitals: 1 + 3 + 5 = 9. Capacity: 18 electrons.
2. (a) Forbidden: |m| = 2 > l = 1. (b) Allowed. (c) Forbidden: m_s is ±1/2, never 0. (d) Allowed.
3. Capacities: 2, 8, 18, 32, 50. Period lengths repeat 8 and 18 before reaching 32, because filling order interleaves shells. Capacity is not filling order.
4. 3d: l = 2, capacity 2 × 5 = 10. 4f: l = 3, capacity 2 × 7 = 14.
5. Radial nodes n − l − 1, angular l, total n − 1. 1s: 0, 0, 0. 2s: 1, 0, 1. 2p: 0, 1, 1. 3s: 2, 0, 2. 3p: 1, 1, 2. 3d: 0, 2, 2. 4f: 0, 3, 3.
6. E_5 = −13.6/25 = −0.544 eV. Orbital degeneracy 25. Capacity 50 electrons.
7. 2 μ_B B = 2 × 5.79 × 10^-5 × 3.0 = 3.47 × 10^-4 eV. That is about 1.3% of kT. Thermal agitation nearly equalizes populations; only a small excess aligns, which is why MRI signals are weak and need many protons and sensitive receivers.
8. 2(2l + 1) = 14 gives 2l + 1 = 7, l = 3, an f subshell. Smallest n = l + 1 = 4, so 4f.

## Summary

States are labelled by n = 1, 2, ..., l = 0 to n − 1, m = −l to +l, and spin m_s = ±1/2. Letters s, p, d, f denote l = 0, 1, 2, 3. Shell n holds n^2 orbitals and 2n^2 electrons. Hydrogen energies depend only on n, an accidental degeneracy broken by screening, fields, relativity, and QED at successively smaller scales. Pauli exclusion, no two electrons sharing all four quantum numbers, turns this counting into the structure of matter. Total nodes equal n − 1, split into n − l − 1 radial and l angular.

**What you can now do:** list and count allowed states for any shell or subshell, reject impossible configurations on sight, compute capacities and node counts, and explain degeneracy through symmetry.

Forward link: Topic 4 puts numbers on the energy levels, the Bohr radius, and the spectral series you can measure with a grating.
