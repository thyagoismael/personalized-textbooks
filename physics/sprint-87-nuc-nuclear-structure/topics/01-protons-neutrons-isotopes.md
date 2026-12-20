# Topic 1 — Protons, Neutrons, and Isotopes

Almost all the mass of an atom sits in a nucleus about ten thousand times smaller than the atom itself. A hydrogen atom has a diameter of order 10⁻¹⁰ m; its nucleus, a single proton, has a radius of about 0.84 × 10⁻¹⁵ m. The electrons determine chemistry — how atoms bond, conduct, and absorb light — but the nucleus determines which element the atom is, how heavy it is, and whether it is stable or will transform into something else. This sprint is about that dense core: what it contains, what holds it together, why some combinations of its constituents last forever while others fall apart in microseconds, and how physicists organize the thousands of known nuclei into one map.

## The two nucleons

Every nucleus is built from two kinds of particle, collectively called **nucleons**: protons and neutrons.

The **proton** carries electric charge +e, where e = 1.602 × 10⁻¹⁹ C. Its mass is 1.6726 × 10⁻²⁷ kg, corresponding to a rest energy of 938.27 MeV. The **neutron** carries no net charge. Its mass is 1.6749 × 10⁻²⁷ kg, rest energy 939.57 MeV — slightly heavier than the proton, by 1.29 MeV/c², about 2.5 electron masses. Both particles have spin 1/2, so both are fermions and obey the Pauli exclusion principle. That last fact will matter enormously: nucleons cannot all pile into the lowest energy state, and much of nuclear structure follows from filling available states one by one, much as electrons fill atomic shells.

Neither nucleon is elementary. Each is a bound state of three quarks held by gluons: the proton is uud (two up quarks, one down), the neutron is udd. The quark rest masses account for only about 1 percent of the nucleon mass; the rest is energy of the strong interaction itself, converted to mass by E = mc². For most of nuclear physics, however, we treat protons and neutrons as the building blocks and ask how they arrange themselves, reserving the quark picture for the deepest questions about the force between them (Topic 4).

A free neutron is unstable: it decays into a proton, an electron, and an antineutrino with a mean lifetime of about 880 s, roughly 15 minutes. A free proton, by contrast, has never been observed to decay; experiments set its lifetime above 10³⁴ years. Inside a nucleus these stabilities can reverse: neutrons in stable nuclei last indefinitely, while a proton in a proton-rich nucleus may convert into a neutron. Stability is a property of the whole nucleus, not of its parts in isolation — a theme that recurs throughout the sprint.

## Counting: Z, N, and A

Three integers describe a nucleus completely at the level of composition:

- **Z**, the atomic number: the number of protons. Z fixes the element. Every nucleus with Z = 6 is carbon, whatever else it contains; Z = 26 is iron; Z = 92 is uranium.
- **N**, the neutron number: the number of neutrons.
- **A = Z + N**, the mass number: the total number of nucleons. A is approximately the mass of the nucleus in atomic mass units, hence the name.

A specific nucleus with given Z and N is called a **nuclide**. The standard notation writes the element symbol with A as a left superscript and Z as a left subscript:

$$ ᴬ_Z X \qquad \text{for example} \qquad ¹²₆C, \quad ⁵⁶₂₆Fe, \quad ²³⁸₉₂U $$

Because the symbol already fixes Z, the subscript is often dropped: ¹²C, ⁵⁶Fe, ²³⁸U. In plain text one writes C-12, Fe-56, U-238. The neutron number follows by subtraction: U-238 has N = 238 − 92 = 146 neutrons.

Nuclei sharing the same Z but different N are **isotopes** of one element: carbon-12 (N = 6), carbon-13 (N = 7), and carbon-14 (N = 8) are all carbon. They have nearly identical chemistry, because chemistry depends on the electron cloud, whose structure is set by Z; the extra neutrons change the mass and the nuclear stability but barely touch the chemistry. Nuclei with the same N but different Z are **isotones**; nuclei with the same A but different Z are **isobars**. These three families are the rows, columns, and diagonals of the chart of nuclides in Topic 8.

## The atomic mass unit

Nuclear masses are far too small for kilograms to be convenient, so physicists use the **atomic mass unit** (u, also called the dalton), defined as exactly one twelfth of the mass of a neutral carbon-12 atom:

$$ 1 \text{ u} = m(¹²C)/12 = 1.66054 × 10⁻²⁷ \text{ kg} $$

By E = mc², one atomic mass unit corresponds to an energy of 931.49 MeV. This conversion, 1 u ↔ 931.49 MeV/c², is the single most useful number in nuclear calculations. In these units the proton mass is 1.007276 u, the neutron mass 1.008665 u, and the electron mass 0.000549 u (0.511 MeV/c²). Note that the proton and neutron masses are both slightly above 1 u, yet a carbon-12 atom is exactly 12 u including its six electrons. Something must subtract mass when nucleons bind together. That subtraction — the mass defect — is the subject of Topic 3, and it is where nuclear energy comes from.

A subtlety that causes endless sign errors: tabulated "atomic masses" are masses of neutral atoms, electrons included. The mass of a hydrogen-1 atom, 1.007825 u, is the proton mass plus the electron mass minus a negligible 13.6 eV of binding. When computing nuclear binding energies it is usually cleanest to use atomic masses throughout, letting the electron masses cancel, as Topic 3 will show.

## Isotopes and natural abundance

Most elements found in nature are mixtures of isotopes. Natural carbon is 98.93 percent C-12 and 1.07 percent C-13, with a trace of radioactive C-14 (about one atom in 10¹²). Natural chlorine is 75.76 percent Cl-35 and 24.24 percent Cl-37. The atomic weight printed on a periodic table is the abundance-weighted average of the isotopic masses, which is why it is rarely near an integer: chlorine's 35.45 is not the mass of any actual chlorine atom, but an average over the mixture.

Isotopes matter far beyond bookkeeping. Because isotopes of an element are chemically almost identical, separating them requires exploiting the tiny mass difference — centrifuges, diffusion, electromagnetic separation — which is why uranium enrichment (raising U-235 from its natural 0.72 percent among mostly U-238) is an industrial undertaking. Conversely, isotopic ratios in a sample record its history: the C-14/C-12 ratio dates once-living material, and oxygen isotope ratios in ice cores record past temperatures. The nucleus is a label that chemistry cannot erase.

## How many nuclides are there?

For each Z, only a limited range of N gives a nucleus that holds together at all, even briefly. Too few neutrons and proton repulsion tears the nucleus apart; too many and the excess neutrons are unbound. Within that range, most nuclides are radioactive, decaying toward a narrow band of stable ones. About 280 nuclides are stable (or have never been seen to decay), while more than 3,300 nuclides have been produced and identified in laboratories, most of them short-lived. Theory predicts that perhaps 6,000 to 7,000 bound nuclides exist in total, the rest awaiting discovery at extreme neutron or proton excess. The known elements run from Z = 1 (hydrogen) to Z = 118 (oganesson), the heaviest nuclei synthesized so far, which survive for less than a millisecond.

> **Misconception:** Isotopes are different elements, or the number after an element's name is its atomic number. Neither is true. The element is fixed by Z alone: U-235 and U-238 are both uranium, with Z = 92; the numbers 235 and 238 are mass numbers A = Z + N. A related error is assuming the atomic weight on the periodic table is the mass of "the" atom of that element. It is an average over isotopes, and no single atom need have that mass.

## Worked examples

**Example 1.** Give Z, N, and A for Pb-208, and state how many electrons a neutral atom has.
Lead has Z = 82, so A = 208 gives N = 208 − 82 = 126. A neutral atom has as many electrons as protons: 82.

**Example 2.** Compute the atomic weight of chlorine from Cl-35 (mass 34.96885 u, abundance 75.76 percent) and Cl-37 (mass 36.96590 u, abundance 24.24 percent).
Weighted average: 0.7576 × 34.96885 + 0.2424 × 36.96590 = 26.492 + 8.961 = 35.453 u, matching the tabulated 35.45.

**Example 3.** A sample contains 1.00 g of pure C-12. How many atoms is that, and what is the mass of one atom in kilograms?
One mole of C-12 is exactly 12 g and contains 6.022 × 10²³ atoms, so 1.00 g contains 6.022 × 10²³/12 = 5.018 × 10²² atoms. One atom has mass 12 u = 12 × 1.66054 × 10⁻²⁷ kg = 1.993 × 10⁻²⁶ kg. Check: 5.018 × 10²² × 1.993 × 10⁻²⁶ kg = 1.000 × 10⁻³ kg, as required.

## Exercises

1. For each nuclide give Z, N, and A: O-16, Ca-40, Sn-120, Au-197. (Tin has Z = 50; gold has Z = 79.)
2. Which of these pairs are isotopes, isotones, or isobars? (a) C-14 and N-14; (b) Ca-40 and K-39; (c) Fe-56 and Fe-58; (d) O-18 and F-19.
3. Natural magnesium is Mg-24 (78.99 percent, 23.98504 u), Mg-25 (10.00 percent, 24.98584 u), and Mg-26 (11.01 percent, 25.98259 u). Compute its atomic weight.
4. Convert the neutron–proton mass difference, 1.29 MeV/c², into atomic mass units and into kilograms.
5. A neutral atom has mass 55.93494 u and 26 electrons. Estimate the mass of its nucleus in u, neglecting electron binding energies. Which nuclide is it?
6. How many neutrons are in 1.00 kg of pure U-238? (Use A ≈ 238 u per atom.)

### Solutions

1. O-16: Z = 8, N = 8, A = 16. Ca-40: Z = 20, N = 20, A = 40. Sn-120: Z = 50, N = 70, A = 120. Au-197: Z = 79, N = 118, A = 197.
2. (a) Same A = 14: isobars. (b) Ca-40 has N = 20; K-39 has Z = 19, N = 20: isotones. (c) Same Z = 26: isotopes. (d) O-18 has N = 10; F-19 has Z = 9, N = 10: isotones.
3. 0.7899 × 23.98504 + 0.1000 × 24.98584 + 0.1101 × 25.98259 = 18.946 + 2.499 + 2.861 = 24.305 u, the tabulated 24.31.
4. In u: 1.29/931.49 = 0.001385 u. In kilograms: 0.001385 × 1.66054 × 10⁻²⁷ = 2.30 × 10⁻³⁰ kg. (Directly: 1.6749 × 10⁻²⁷ − 1.6726 × 10⁻²⁷ = 2.3 × 10⁻³⁰ kg.)
5. Subtract 26 electron masses: 55.93494 − 26 × 0.000549 = 55.93494 − 0.01427 = 55.92067 u. With Z = 26 and A ≈ 56, it is Fe-56.
6. Number of atoms: 1.00 kg / (238 × 1.66054 × 10⁻²⁷ kg) = 2.53 × 10²⁴ atoms. Each has 146 neutrons, so total neutrons = 146 × 2.53 × 10²⁴ = 3.69 × 10²⁶.

## Essay prompts

1. Chemistry is governed by Z, yet isotopes of one element can differ dramatically in stability and usefulness. Explain why the electron cloud is almost blind to N, and give two applications that exploit isotopic differences despite this chemical blindness.
2. The proton is stable and the free neutron is not, yet stable nuclei contain many neutrons and proton-rich nuclei are unstable. Discuss what this teaches about stability being a collective property, foreshadowing the binding-energy analysis of Topic 3.
