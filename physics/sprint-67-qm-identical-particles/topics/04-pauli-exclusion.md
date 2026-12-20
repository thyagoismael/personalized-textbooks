# Topic 4 — The Pauli Exclusion Principle and Filling States

A copper wire on a workbench feels solid. Push on it and it pushes back. That solidity is not mainly electrical repulsion. It is the Pauli exclusion principle: electrons cannot all fall into the lowest state, so compressing matter forces electrons into higher-energy states, and that costs energy. The same principle holds up white dwarf stars against gravity and dictates the entire periodic table. It is arguably the most consequential single rule in condensed matter.

## From antisymmetry to exclusion

The **Pauli exclusion principle** states: no two identical fermions can occupy the same complete quantum state. The proof is one line from Topic 2. Put both fermions in state a. The antisymmetric combination is (1/√2)[ψₐ(x₁)ψₐ(x₂) − ψₐ(x₂)ψₐ(x₁)] = 0. The wavefunction vanishes identically. A state with zero wavefunction everywhere does not exist. Exclusion is not an extra force or a traffic rule. It is antisymmetry evaluated at a = b.

"Complete state" includes spin. Two electrons can share a spatial orbital if their spins differ, because then their complete states differ: one is (orbital, up), the other is (orbital, down). A third electron cannot join, because both spin options are taken. This is why each orbital holds at most two electrons. Every chemistry rule about filled shells is this sentence repeated.

For N fermions, the antisymmetric state built from N single-particle states is a **Slater determinant**: a determinant whose rows label particles and columns label states, or the reverse. Swapping two particles swaps two rows, flipping the sign, as required. If two states are identical, two columns are identical and the determinant is zero. Exclusion for any N, in one algebraic fact. You do not need to compute large determinants by hand. You need to know what they enforce: antisymmetry, exclusion, and exchange energy terms that appear automatically when interactions are included.

## Filling a box: the Fermi sea

Put N electrons in a one-dimensional box of length L with hard walls. Single-particle energies are E_n = n^2 h^2/(8 m L^2) for n = 1, 2, 3, ..., each holding two electrons, spin up and down. Bosons would all sit in n = 1. Electrons fill upward: n = 1, 2, 3, ... until all N are placed. The highest filled level at zero temperature defines the **Fermi energy** E_F, and the filled set is the **Fermi sea**.

Take L = 1.0 cm and N = 10 electrons, a toy system. The unit h^2/(8 m L^2) = (6.626 × 10^-34)^2/(8 × 9.11 × 10^-31 × 10^-4) = 4.39 × 10^-67/7.29 × 10^-34 ≈ 6.0 × 10^-34 J, utterly negligible. Macroscopic boxes have dense levels. The interesting case is a three-dimensional metal, where density is high. In three dimensions, counting states in momentum space gives:

$$ E_F = [h/(2π)]^2 (3π^2 n_e)^(2/3)/(2m) $$

Here n_e is electron density. For copper, n_e = 8.5 × 10^28 m^-3. Compute (3π^2 n_e)^(2/3): 3π^2 ≈ 29.6, times n_e gives 2.52 × 10^30, raised to 2/3 gives (2.52)^(2/3) × 10^20 ≈ 1.85 × 10^20 m^-2. Then E_F = (1.055 × 10^-34)^2 × 1.85 × 10^20/(2 × 9.11 × 10^-31) = 1.11 × 10^-68 × 1.85 × 10^20/1.82 × 10^-30 ≈ 1.13 × 10^-18 J = 7.0 eV. This matches the measured Fermi energy of copper. The corresponding **Fermi temperature** T_F = E_F/k_B ≈ 7.0 eV/(8.62 × 10^-5 eV/K) ≈ 81,000 K. Room temperature barely ripples the surface of the sea.

The average electron energy in the sea at zero temperature is (3/5)E_F = 4.2 eV for copper. These electrons move fast: Fermi velocity v_F = √(2E_F/m) = √(2 × 1.13 × 10^-18/9.11 × 10^-31) = √(2.48 × 10^12) ≈ 1.6 × 10^6 m/s, about 0.5 percent of light speed, even at absolute zero. Zero-point motion, enforced by exclusion. A classical gas at 300 K would have mean energy (3/2)k_B T = 0.039 eV. The electron sea carries a hundred times more kinetic energy, locked in by statistics. Compress the metal and E_F rises as n_e^(2/3). That pressure, **degeneracy pressure**, resists compression with no temperature needed.

## Why matter is stable and bulky

If electrons were bosons, every electron in a solid would occupy the lowest state, atoms would shrink, and bulk matter would collapse to far higher density, releasing enormous energy. Exclusion prevents this. Each added electron must take a higher state, so atoms have size, shells have structure, and solids have volume proportional to the number of atoms. The stability and extensivity of matter — double the atoms, double the volume, double the energy — rests on antisymmetry. This is not philosophy. It is why a steel beam has a definite cross-section and why chemistry has a periodic table instead of a single collapsed lump.

Degeneracy pressure also sets astrophysical limits. A white dwarf, a stellar core of carbon and oxygen nuclei in an electron sea, is supported against gravity by electron degeneracy pressure, not by heat. Squeeze it and E_F rises. When electrons become relativistic, pressure grows more slowly with density, and above the **Chandrasekhar mass**, about 1.4 solar masses, no equilibrium exists. The star collapses to a neutron star, where neutron degeneracy pressure takes over, or to a black hole. Topic 8 and the appendix return to this with numbers.

> **Misconception:** "Pauli exclusion is a repulsive force between electrons with the same spin." Wrong. There is no exclusion force in the Hamiltonian. Antisymmetry restricts allowed states. The apparent repulsion, electrons avoiding each other and resisting compression, is the energy cost of occupying higher states. Modelling it as a force can work numerically, but it misleads: exclusion acts between neutrons in a neutron star and between any identical fermions, charged or not.

## Worked examples

**Example 1 — filling levels.** Twelve electrons sit in a 1D box with level energies E_n = n^2 E₁, E₁ = 0.10 eV, two electrons per level. Find the Fermi level and total energy at zero temperature. Six levels fill: n = 1 to 6. Fermi energy is E₆ = 36 × 0.10 = 3.6 eV. Total energy = 2E₁(1 + 4 + 9 + 16 + 25 + 36) = 2 × 0.10 × 91 = 18.2 eV. If they were bosons, all 12 would sit at 0.10 eV, total 1.2 eV. Exclusion costs 17 eV here. Check average: 18.2/12 = 1.52 eV, well below E_F = 3.6 eV, consistent with most electrons sitting in lower levels.

**Example 2 — Fermi energy scaling.** A metal is compressed so electron density doubles. By what factor do E_F and degeneracy pressure change? E_F ∝ n_e^(2/3), so factor 2^(2/3) = 1.59. Pressure for a non-relativistic Fermi gas is P = (2/5)n_e E_F, so P ∝ n_e^(5/3), factor 2^(5/3) = 3.17. Halving the volume more than triples the pressure. That stiffness is the solidity of matter in one calculation.

**Example 3 — degeneracy pressure in copper.** Estimate P = (2/5)n_e E_F with n_e = 8.5 × 10^28 m^-3 and E_F = 1.13 × 10^-18 J. P = 0.4 × 8.5 × 10^28 × 1.13 × 10^-18 = 3.8 × 10^10 Pa, about 380,000 atmospheres. This internal pressure is balanced by electrostatic attraction to the copper nuclei, so the wire does not explode. But it explains the bulk modulus scale: metals resist compression with moduli near 10^11 Pa. Statistics sets the number. Engineering tables just record it.

## Calculation exercises

1. Eight electrons fill a 1D box, E_n = n^2 × 0.05 eV, two per level. Find the highest filled n, E_F, and total energy.
2. Repeat Exercise 1 for 8 bosons in the same box. Compare total energies and state the exclusion cost.
3. Sodium has n_e = 2.65 × 10^28 m^-3. Using E_F ∝ n_e^(2/3) and copper's 7.0 eV at 8.5 × 10^28 m^-3, estimate sodium's E_F.
4. Compute T_F for sodium from your Exercise 3 result. Is room temperature small compared with T_F?
5. Compute v_F for sodium using E_F from Exercise 3. Give the answer in m/s and as a fraction of c = 3.00 × 10^8 m/s.
6. A Fermi gas is compressed to one eighth of its volume. By what factors do n_e, E_F, and P change?
7. An orbital holds electrons with spin up and down. A third electron approaches the same orbital. Using antisymmetry language, explain in two sentences why it cannot join, and what it must do instead.
8. Estimate degeneracy pressure for sodium with P = (2/5)n_e E_F, using Exercises 3 values. Convert to atmospheres, 1 atm = 1.013 × 10^5 Pa.

## Essay prompts

1. "Matter is stable because electrons are fermions." Build the argument: what happens to atoms, solids, and energy extensivity if electrons become bosons? Use the box-filling calculation as evidence.
2. A white dwarf cools for billions of years yet does not collapse. Explain what supports it, why temperature is almost irrelevant, and what the Chandrasekhar mass means physically.
3. Exclusion is not a force. Yet degeneracy pressure is real pressure, measurable in bulk moduli. Reconcile these statements carefully, distinguishing state restriction from interaction.

## Solutions

1. Four levels fill, n = 1 to 4. E_F = 16 × 0.05 = 0.80 eV. Total = 2 × 0.05 × (1 + 4 + 9 + 16) = 0.10 × 30 = 3.0 eV.
2. All 8 bosons at 0.05 eV: total 0.40 eV. Exclusion cost = 3.0 − 0.40 = 2.6 eV, a factor 7.5 in total energy.
3. Ratio n_Na/n_Cu = 2.65/8.5 = 0.312. Raised to 2/3: 0.312^(2/3) ≈ 0.46. E_F(Na) ≈ 7.0 × 0.46 = 3.2 eV. Measured value is 3.24 eV. Good agreement.
4. T_F = 3.2/(8.62 × 10^-5) ≈ 37,000 K. Room temperature, 300 K, is under 1 percent of T_F. The sea is effectively at zero temperature.
5. E_F = 3.2 eV = 5.13 × 10^-19 J. v_F = √(2 × 5.13 × 10^-19/9.11 × 10^-31) = √(1.13 × 10^12) ≈ 1.06 × 10^6 m/s, about 0.0035c.
6. n_e rises by 8. E_F factor 8^(2/3) = 4. P factor 8^(5/3) = 32.
7. Both complete states for that orbital, (orbital, up) and (orbital, down), are occupied. A third electron would duplicate a complete state, making the Slater determinant zero. It must occupy a different, higher orbital.
8. P = 0.4 × 2.65 × 10^28 × 5.13 × 10^-19 = 5.4 × 10^9 Pa ≈ 54,000 atm. Smaller than copper, consistent with sodium being a soft metal.

## Summary

Antisymmetry forces the Pauli exclusion principle: no two identical fermions share a complete quantum state, spin included. The Slater determinant enforces this for any number of fermions. Electrons therefore fill states upward into a Fermi sea with Fermi energy set by density, 7.0 eV in copper, Fermi temperature near 81,000 K, and degeneracy pressure near 10^10 Pa balanced by nuclear attraction. Exclusion gives atoms size, solids volume, white dwarfs support, and matter its stability. It is a state restriction, not a force.

**What you can now do:** prove exclusion from antisymmetry, fill box levels and compute total energies, estimate Fermi energy, temperature, velocity, and degeneracy pressure for a metal from its electron density.

Forward link: Topic 5 applies antisymmetry to two electrons with spin, producing singlet and triplet states and an exchange energy splitting that no classical force explains.
