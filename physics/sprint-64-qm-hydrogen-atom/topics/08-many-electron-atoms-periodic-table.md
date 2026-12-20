# Topic 8 — Many-Electron Atoms and the Periodic Table, an Introduction

Hydrogen has one electron and an exact solution. Helium has two electrons that repel each other, and no exact closed-form solution exists. Yet the periodic table works, chemistry is predictable, and engineers choose copper over iron for wiring for reasons rooted in electron configuration. The bridge is approximation with discipline: keep hydrogen-like orbitals as the language, add screening, Pauli exclusion, and filling rules, and know where the model bends. This topic builds that bridge. It is an introduction, not the whole of atomic physics.

## Screening and effective nuclear charge

In a many-electron atom each electron feels attraction to the nucleus, charge Z e, and repulsion from other electrons. Inner electrons sit between nucleus and outer electrons part of the time, reducing the net attraction outer electrons feel. This is **screening**, or shielding. An outer electron experiences an **effective nuclear charge** Z_eff e, with Z_eff smaller than Z, sometimes near 1 for valence electrons in alkali metals. Sodium, Z = 11, has configuration 1s^2 2s^2 2p^6 3s^1. The single 3s valence electron sees a core of 10 electrons screening the +11 nucleus, Z_eff roughly 1 to 2 depending on radius, and binds by only 5.14 eV, first ionization energy. Remove it and Na+ has a closed-shell neon-like core, stable, unreactive in the way salts require. Chemistry is mostly valence electrons negotiating screening and shell closure.

Screening depends on orbital shape through penetration, Topic 5. s orbitals penetrate inner shells, sample high Z near the nucleus, bind tighter. p orbitals penetrate less, d and f still less. So within one shell of a many-electron atom, energy order becomes s below p below d below f, breaking hydrogen's l degeneracy exactly as Topic 3 predicted. The potential an electron feels is no longer pure 1/r, because screening varies with r: deep inside, little screening, strong attraction; far outside, full screening by inner electrons. Different l sample different radii, so they feel different average potentials. One mechanism, penetration plus r-dependent screening, explains the ordering.

## Pauli, Aufbau, and Hund

Three rules organize filling. **Pauli exclusion**, Topic 3: each orbital (n, l, m) holds at most two electrons, opposite spins. Subshell capacities: s 2, p 6, d 10, f 14. **Aufbau principle**: fill lowest-energy subshells first, in the order set by screening. The practical order, the Madelung or n + l rule, is

1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, 5d, 6p, 7s, 5f, 6d, 7p

Note 4s fills before 3d, because 4s penetrates and binds tighter than 3d in potassium and calcium, despite higher n. Then transition metals fill 3d while keeping 4s occupied, and ionization removes 4s first. Filling order is not removal order. That asymmetry confuses students and explains transition-metal ion configurations. Iron, Z = 26: [Ar] 4s^2 3d^6. Fe2+ is [Ar] 3d^6, 4s emptied first. Memorize the example, not just the slogan.

**Hund's rule**: within a degenerate subshell, electrons occupy separate orbitals with parallel spins before pairing. Nitrogen 2p^3 places one electron in each of p_x, p_y, p_z, spins parallel. Pairing costs repulsion energy, parallel spins keep electrons apart through Pauli-related exchange effects, lowering energy. Hund's rule predicts magnetism: unpaired electrons give paramagnetism, attraction into magnetic fields. Oxygen molecule, with two unpaired electrons in antibonding orbitals, is paramagnetic, attracted to a magnet, a fact liquid oxygen demonstrates by clinging between magnet poles. Configuration counting predicts a bulk magnetic property. That is the model earning its keep.

Exceptions exist and instruct. Chromium is [Ar] 4s^1 3d^5, not 4s^2 3d^4. Copper is [Ar] 4s^1 3d^10, not 4s^2 3d^9. Half-filled and filled d subshells gain exchange and symmetry stability that outweighs the small 4s-3d gap. The Aufbau order is a good rule with known failures where energies nearly tie. Engineering rules share that character. Know the rule, know its failure mode, check the table for the specific case.

## Reading the periodic table

The table's shape is the filling order drawn as a map. Period lengths 2, 8, 8, 18, 18, 32 follow from subshell capacities in filling sequence, not simply 2n^2, resolving Topic 3's mismatch. Groups share valence configuration and therefore chemistry: alkali metals ns^1, reactive, low ionization energy; halogens ns^2 np^5, one electron short of closure, eager to gain; noble gases ns^2 np^6, closed shell, inert, high ionization energy. Helium 1s^2 is the first closure, capacity 2. Neon and argon close at 8 valence electrons, the octet rule of introductory chemistry, now explained rather than asserted. Octet is not a law of nature. It is shell capacity for n = 2 and the s-p part of higher shells, and it fails for hypervalent molecules, transition metals, and electron-deficient boron compounds. Use it as a heuristic with stated domain.

Trends follow Z_eff and radius. Across a period, Z increases, same shell, screening incomplete, Z_eff rises, atoms shrink, ionization energy rises. Down a group, new shell, larger radius, valence electron farther and more screened, ionization energy falls, reactivity of alkali metals rises. Electronegativity, bond polarity, oxide acidity, and metal versus nonmetal character all track these two variables. Lithium, sodium, potassium as battery charge carriers differ by size, ionization, and reactivity in exactly group-trend ways. Silicon and germanium, group 14, four valence electrons, tetrahedral bonding, semiconductors. Phosphorus and boron as dopants, five and three valence electrons, donate or accept one electron relative to silicon.

Ionization energies quantify shell closure. Sodium first ionization 5.14 eV, second 47.3 eV, jump by factor nine when breaking the neon core. Magnesium: 7.65, 15.0, then 80.1 eV. The jump locates the closed shell experimentally. No model assumption needed. Measure successive ionization energies, find the jump, count valence electrons. Spectroscopy and mass spectrometry turn atomic structure into data.

## Limits of the hydrogen picture

Keep the limits explicit. Orbitals in many-electron atoms are approximations. Configurations are dominant descriptions, real states mix configurations. Relativistic effects matter for heavy elements: gold colour, mercury liquidity, lead-acid battery voltage all carry relativistic corrections. Spin-orbit coupling grows with Z. Electron correlation shifts energies by amounts chemists care about, electronvolts in bond energies. None of this invalidates the model for structure, trends, and first estimates. It defines where to hand over to computation or measurement. A model with known limits is an engineering tool. A model believed beyond its limits is a hazard.

> **Misconception:** "Electrons fill shells in order n = 1, then 2, then 3, each shell completing before the next starts, so period lengths should be 2, 8, 18, 32." Wrong. Screening reorders subshell energies: 4s fills before 3d, 6s before 4f. Period lengths are 2, 8, 8, 18, 18, 32. Shell capacity 2n^2 is correct counting. Filling order is energetics, and energetics includes penetration. Confusing capacity with order misplaces the entire transition-metal block.

## Worked examples

**Example 1 — configuration of calcium and its ion.** Calcium Z = 20. Fill: 1s^2 2s^2 2p^6 3s^2 3p^6 4s^2, or [Ar] 4s^2. Valence 4s^2 explains group 2 chemistry, +2 ions. Ca2+ is [Ar], closed shell. First two ionization energies, 6.11 eV and 11.87 eV, then third jumps to 50.9 eV. Jump confirms two valence electrons.

**Example 2 — unpaired electrons and magnetism.** Iron [Ar] 4s^2 3d^6. Five 3d orbitals: Hund filling gives five parallel-spin electrons, sixth pairs in one orbital. Unpaired count: four. Strong paramagnetism in atom, ferromagnetism in solid through collective alignment. Compare zinc [Ar] 4s^2 3d^10: all paired, diamagnetic, no permanent moment. Configuration predicts magnetic class.

**Example 3 — effective charge estimate.** Sodium valence binding 5.14 eV. Hydrogen-like formula E = 13.6 Z_eff^2/n^2 with n = 3 gives Z_eff^2 = 5.14 × 9/13.6 = 3.40, Z_eff = 1.84. Between 1, full screening, and 11, no screening, closer to full screening, raised by penetration. Crude, useful, and honest about its crudeness. Trend work often needs only this level.

## Calculation exercises

1. Write configurations for carbon Z = 6, oxygen Z = 8, silicon Z = 14, and chlorine Z = 17. Give valence counts.
2. Write configurations for potassium Z = 19 and scandium Z = 21. Explain why 4s appears before 3d.
3. Count unpaired electrons in nitrogen, oxygen atom, manganese Z = 25, and copper using its exceptional configuration.
4. Successive ionization energies of aluminium are 5.99, 18.8, 28.4, 119.99 eV. Locate the shell-closure jump and state valence count.
5. Estimate Z_eff for potassium valence electron: ionization energy 4.34 eV, n = 4, hydrogen-like formula. Compare with sodium result in Example 3.
6. Period 4 contains elements from potassium to krypton. Count them from subshell capacities filled in that period, 4s, 3d, 4p.
7. A dopant must donate one electron in silicon, group 14. Which group do you choose, and name two elements. Which group accepts, name two.
8. Chromium exception: write expected Aufbau configuration and actual. State the stabilizing feature in each subshell.

## Essay prompts

1. The periodic table was built from chemical behaviour before quantum mechanics. Explain how screening, Pauli, and filling order now explain its shape, period lengths, and group similarity, citing two specific features.
2. Aufbau is a rule with exceptions. Discuss what kind of knowledge that is, using chromium and copper, and how an engineer should treat similar rules in materials selection.
3. Orbitals in many-electron atoms are approximations, yet configuration language predicts magnetism, doping, and reactivity. Argue where the model is trustworthy, where it is not, and what you would measure or compute to check a doubtful case.

## Solutions

1. Carbon: 1s^2 2s^2 2p^2, valence 4. Oxygen: 1s^2 2s^2 2p^4, valence 6. Silicon: [Ne] 3s^2 3p^2, valence 4. Chlorine: [Ne] 3s^2 3p^5, valence 7.
2. Potassium: [Ar] 4s^1. Scandium: [Ar] 4s^2 3d^1. 4s penetrates the argon core and binds tighter than 3d at that Z, so it fills first despite higher n. Energy order, not n order, governs filling.
3. Nitrogen 2p^3: three unpaired. Oxygen 2p^4: two unpaired, one pair plus two singles. Manganese [Ar] 4s^2 3d^5: five unpaired. Copper [Ar] 4s^1 3d^10: one unpaired, the 4s electron.
4. Jump between third, 28.4 eV, and fourth, 119.99 eV. Three valence electrons, matching group 13. Fourth removal breaks neon core.
5. Z_eff^2 = 4.34 × 16/13.6 = 5.11, Z_eff = 2.26. Similar magnitude to sodium 1.84, valence electron mostly screened in both. Larger n, weaker binding despite slightly larger Z_eff.
6. Capacities: 4s 2 + 3d 10 + 4p 6 = 18 elements. Matches period 4 length.
7. Donor: group 15, phosphorus or arsenic, five valence electrons, n-type. Acceptor: group 13, boron or aluminium, three valence electrons, p-type.
8. Expected: [Ar] 4s^2 3d^4. Actual: [Ar] 4s^1 3d^5. Half-filled 3d subshell, one electron per orbital, parallel spins, exchange stabilization outweighs small 4s-3d energy difference.

## Summary

Many-electron atoms keep hydrogen orbital language, modified by screening. Penetration orders subshells s below p below d below f within a shell, and r-dependent screening produces the Aufbau filling order, 4s before 3d included. Pauli sets capacities 2, 6, 10, 14 for s, p, d, f. Hund's rule maximizes parallel-spin unpaired electrons, predicting magnetism. Period lengths, group chemistry, ionization jumps, trends in radius and ionization energy, doping, and reactivity follow from configuration and effective nuclear charge. Exceptions and relativistic, correlation effects mark the model's limits.

**What you can now do:** write electron configurations, count valence and unpaired electrons, explain filling order and its exceptions, read periodic trends through screening, and state where the hydrogen-based model stops being exact.

Forward link: later sprints on molecules, solids, and statistical mechanics build on these orbitals: bonding, bands, and conductivity start here.
