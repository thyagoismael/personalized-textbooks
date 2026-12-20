# Topic 3 — Bosons and Fermions: The Spin–Statistics Connection

A laser pointer, the kind sold for a few reais, produces a beam where enormous numbers of photons occupy exactly the same state: same direction, same wavelength, same phase. An electron beam can never do that. No device, at any price, puts two electrons into the same complete quantum state. The difference is not technology. Photons and electrons belong to two different classes of particle, and the class is decided by one number: spin.

**Spin** is intrinsic angular momentum. It is not a small ball rotating. Its magnitude is fixed for each species and measured in units of h/(2π), where h = 6.626 × 10^-34 J·s. A particle with spin s has 2s + 1 possible spin projections along any axis. Electrons, protons, and neutrons have s = 1/2, so two projections, called up and down. Photons have s = 1. The Higgs boson has s = 0. Some nuclei have s = 3/2, 5/2, and so on.

The **spin–statistics theorem** states the rule connecting spin to exchange symmetry. Particles with integer spin, s = 0, 1, 2, ..., are **bosons**. Their total wavefunction is symmetric under exchange. Particles with half-integer spin, s = 1/2, 3/2, 5/2, ..., are **fermions**. Their total wavefunction is antisymmetric under exchange. There are no exceptions among known particles in three spatial dimensions.

This theorem is proved in relativistic quantum field theory, using causality and the requirement that energies are bounded below. Non-relativistic quantum mechanics cannot prove it. It takes it as a postulate, verified by experiment. The verification is overwhelming: atomic spectra, the periodic table, laser operation, superconductivity, and the stability of matter all depend on it. If electrons were bosons, atoms would collapse into a single orbital and chemistry would not exist in anything like its observed form.

## The two families

Fermions include the building blocks of matter: electrons, protons, neutrons, and the quarks inside protons and neutrons. Composite objects follow the same rule by counting constituents. A helium-4 atom contains 2 protons, 2 neutrons, and 2 electrons: six fermions, an even number, so the atom behaves as a boson with total spin 0. A helium-3 atom has 2 protons, 1 neutron, 2 electrons: five fermions, odd, so it is a fermion with spin 1/2. This single difference explains why helium-4 becomes a superfluid at 2.17 K while helium-3 needs temperatures near 0.0025 K and a completely different mechanism. Same chemistry, different statistics, different physics.

Bosons include the force carriers: photons (electromagnetism, s = 1), gluons (strong force, s = 1), W and Z bosons (weak force, s = 1), and the Higgs boson (s = 0). Composite bosons matter in engineering: Cooper pairs in superconductors, two electrons bound into a spin-0 pair, behave as bosons and condense into a single state, giving zero electrical resistance. Phonons, quantised sound vibrations in a solid, are bosons with s = 0 in effect, and their statistics govern heat capacity.

Practical test: count fermions. Even, boson. Odd, fermion. Hydrogen is a boson, deuterium a fermion, carbon-12 (18 fermions) a boson with spin 0, hence no NMR signal, unlike carbon-13.

## Occupation: unlimited versus at most one

The operational difference is occupation of a single-particle state. Bosons have **unlimited occupancy**: any number can share one complete state. Fermions have **occupancy at most one**: a complete state, including spin projection, holds zero or one fermion. This is the Pauli exclusion principle, proved from antisymmetry in Topic 4.

Unlimited occupancy plus bunching, from Topic 2, makes bosons sociable. A boson is more likely to enter a state that is already occupied. Quantitatively, if a state holds N bosons, the rate for another boson to scatter into it is enhanced by a factor (N + 1) compared with an empty state. This **stimulated emission** factor is the laser: once many photons occupy the cavity mode, each new photon preferentially joins them, in phase. A laser with 10^12 photons in one mode has an enhancement factor of 10^12. The beam's coherence is statistics made visible.

Fermions do the opposite. An occupied state is closed. Scattering into it is completely blocked, factor zero. This blocking shapes electron behaviour in metals, where most low-energy states are full and only electrons near the top of the filled sea can move. Topic 8 quantifies this with the Fermi energy.

## Statistics at temperature

At thermal equilibrium, mean occupation of a state with energy E follows two distributions. For bosons, the **Bose–Einstein distribution**:

$$ n_B(E) = 1 / (exp[(E − μ)/(k_B T)] − 1) $$

For fermions, the **Fermi–Dirac distribution**:

$$ n_F(E) = 1 / (exp[(E − μ)/(k_B T)] + 1) $$

Here μ is the chemical potential, roughly the energy cost of adding one particle, k_B = 1.38 × 10^-23 J/K, and T is temperature. The only difference is the sign in the denominator, minus for bosons, plus for fermions, and it comes directly from the exchange sign. At high temperature or low density, exp[(E − μ)/(k_B T)] is large, the ±1 is negligible, and both reduce to the classical Maxwell–Boltzmann distribution. That is why gases in an equatorial town at 300 K do not care about statistics, while electrons in copper, dense and effectively cold compared with their Fermi temperature near 80,000 K, care about nothing else.

Check the fermion limit: at E = μ, n_F = 1/(1 + 1) = 1/2 at any temperature. Far below μ, the exponential is near zero and n_F approaches 1, full. Far above, n_F approaches 0, empty. The boson case diverges as E approaches μ from above, signalling condensation into the lowest state: Bose–Einstein condensation, achieved in dilute atomic gases in 1995 at temperatures near 100 nK, and present in liquid helium-4 below 2.17 K.

> **Misconception:** "Bosons are force particles and fermions are matter particles, by definition." That is a pattern, not the definition. The definition is exchange symmetry, fixed by spin. Composite bosons made of matter, helium-4 atoms and Cooper pairs, are matter behaving bosonically. Classifying by role instead of spin predicts helium-4 and helium-3 should behave identically. They do not.

## Worked examples

**Example 1 — classify composites.** Classify: (a) oxygen-16 atom, 8 protons, 8 neutrons, 8 electrons; (b) lithium-7 atom, 3 protons, 4 neutrons, 3 electrons; (c) a Cooper pair. (a) Total fermions 24, even: boson, spin 0. (b) Total 10, even: boson. Wait, count again: 3 + 4 + 3 = 10, even, so lithium-7 atoms are bosons, which is why lithium-7 gas was Bose-condensed in early experiments. (c) Two electrons: even, boson with spin 0 for the usual singlet pair. Check method: only the parity of the fermion count matters.

**Example 2 — Fermi–Dirac occupation.** A metal has μ ≈ 7.0 eV. At T = 300 K, k_B T = 0.0259 eV. Find occupation at E = 7.0 eV, 6.9 eV, and 7.1 eV. At 7.0: n = 1/2. At 6.9: (E − μ)/(k_B T) = −0.1/0.0259 = −3.86, exp(−3.86) = 0.021, n = 1/1.021 = 0.979. At 7.1: exponent +3.86, exp = 47.5, n = 1/48.5 = 0.021. So the filled sea has a sharp edge, smeared over about ±0.1 eV, roughly 4k_B T. Only electrons within that skin can respond thermally. That is why metals have small electronic heat capacity despite having enormous numbers of electrons.

**Example 3 — stimulated enhancement.** A laser cavity mode contains N = 10^9 photons. A second, empty mode competes for emission from the same excited atoms. Compare emission rates into each. Rate into occupied mode ∝ (N + 1) ≈ 10^9. Rate into empty mode ∝ 1. Ratio 10^9 to 1. Essentially every photon joins the existing mode, in phase. Reduce N to 1 and the ratio is only 2 to 1, the bunching factor of Topic 2. The laser is bunching amplified by occupation.

## Calculation exercises

1. Classify as boson or fermion: electron, photon, proton, helium-3 atom, helium-4 atom, hydrogen atom, neutron, Higgs boson. Give spin where known.
2. A nitrogen-14 nucleus has 7 protons and 7 neutrons. Is the nucleus a boson or fermion? What about the neutral nitrogen-14 atom with 7 electrons?
3. Using n_F with μ = 5.0 eV and T = 300 K (k_B T = 0.0259 eV), compute occupation at E = 4.9, 5.0, and 5.1 eV.
4. Repeat Exercise 3 at T = 3000 K, k_B T = 0.259 eV, and state how the edge width changed.
5. A boson state has E − μ = k_B T. Compute n_B. Repeat for E − μ = 0.1 k_B T and comment on the growth.
6. A laser mode holds N = 10^6 photons. By what factor is emission into it enhanced over an empty mode? What if N = 0?
7. Carbon-13 has 6 protons, 7 neutrons, 6 electrons. Classify the atom and state whether its nucleus can have spin 1/2.
8. At what temperature does k_B T equal 1.0 eV? Use k_B = 8.62 × 10^-5 eV/K. Compare with the Fermi energy scale of metals, several eV.

## Essay prompts

1. The spin–statistics theorem cannot be proved in non-relativistic quantum mechanics. What experimental facts would collapse if electrons were bosons? Give at least three, with numbers where possible.
2. Helium-3 and helium-4 have nearly identical chemistry but radically different low-temperature behaviour. Explain using fermion counting, and state the relevant transition temperatures.
3. Lasers and superconductors both exploit bosonic occupation, one with photons, one with electron pairs. Compare the mechanisms: what is the occupied state in each, and what macroscopic property follows?

## Solutions

1. Electron: fermion, s = 1/2. Photon: boson, s = 1. Proton: fermion, 1/2. Helium-3 atom: fermion (5 fermions), 1/2. Helium-4 atom: boson (6), 0. Hydrogen atom: boson (2). Neutron: fermion, 1/2. Higgs: boson, 0.
2. Nucleus: 14 fermions, even, boson with integer spin (in fact s = 1). Atom: 21 fermions, odd, fermion. The electrons change the classification of the whole atom.
3. E = 5.0: n = 0.500. E = 4.9: exponent −3.86, n = 0.979. E = 5.1: exponent +3.86, n = 0.021. Same numbers as Example 2, shifted μ.
4. k_B T ten times larger. At 4.9 eV: exponent −0.386, exp = 0.68, n = 1/1.68 = 0.595. At 5.1 eV: exponent +0.386, exp = 1.47, n = 0.405. Edge smeared over about ±1 eV instead of ±0.1 eV. Width scales with T.
5. E − μ = k_B T: n_B = 1/(e − 1) = 1/1.718 = 0.582. E − μ = 0.1 k_B T: exp(0.1) = 1.105, n_B = 1/0.105 = 9.5. Occupation grows without bound as E approaches μ: condensation.
6. Enhancement factor N + 1 ≈ 10^6. For N = 0, factor 1: spontaneous emission only, no preference.
7. Total fermions 6 + 7 + 6 = 19, odd: fermion. Yes, half-integer spin is required; carbon-13 nucleus has s = 1/2, enabling NMR.
8. T = 1.0 / 8.62 × 10^-5 ≈ 11,600 K. Metal Fermi energies of 5–10 eV correspond to 58,000–116,000 K, so room temperature is effectively absolute zero for the electron sea. The sharp Fermi edge is justified.

## Summary

Spin decides statistics. Integer spin means boson, symmetric wavefunction, unlimited occupancy, bunching, and the Bose–Einstein distribution with a minus sign. Half-integer spin means fermion, antisymmetric wavefunction, occupancy at most one, blocking, and the Fermi–Dirac distribution with a plus sign. Composite particles follow fermion-count parity: helium-4 is a boson, helium-3 a fermion, Cooper pairs are bosons. At high temperature both distributions merge into the classical limit. At low temperature or high density, the sign in the denominator runs the physics, from lasers to metals to superfluids.

**What you can now do:** classify any particle or composite as boson or fermion, compute thermal occupations from both distributions, and explain laser coherence and Fermi-edge sharpness quantitatively.

Forward link: Topic 4 proves the fermion occupancy limit from antisymmetry, builds the Slater determinant for many electrons, and fills states in a box to find the Fermi energy.
