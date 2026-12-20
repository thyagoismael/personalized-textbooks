# Topic 4 — Ionisation Energies and Atomic Trends

The first ionisation energy of an element is the energy needed to remove its outermost electron from a gaseous atom: X(g) → X⁺(g) + e⁻. It is one of the most informative numbers in atomic physics, because it directly measures how tightly the valence electron is bound, and its pattern across the periodic table is a fingerprint of shell structure. Plotted against Z, ionisation energy rises across each period, crashes at each alkali metal, and shows small but telling dips that reveal subshell filling and spin pairing.

## The pattern and its explanation

Across period 2 the first ionisation energies (eV) are: lithium 5.39, beryllium 9.32, boron 8.30, carbon 11.26, nitrogen 14.53, oxygen 13.62, fluorine 17.42, neon 21.56. The overall rise reflects growing effective nuclear charge in the same shell. Two dips interrupt it. Boron is easier to ionise than beryllium because boron's outer electron is in 2p, which penetrates less and is screened by the filled 2s² pair, whereas beryllium's electron comes from the penetrating 2s subshell. Oxygen is easier than nitrogen because nitrogen's 2p³ is half-filled with three parallel spins — exchange-stabilised, with no pairing — while oxygen's 2p⁴ contains one paired orbital; the paired electron is repelled by its partner and cheaper to remove, and removing it leaves the stable half-filled O⁺ (2p³). The same two dips recur in period 3: magnesium 7.65 eV, aluminium 5.99 eV; phosphorus 10.49 eV, sulfur 10.36 eV. Small numbers, clear mechanisms.

Down a group, ionisation energy falls as the valence shell moves out: lithium 5.39, sodium 5.14, potassium 4.34, rubidium 4.18, caesium 3.89 eV. The fall slows because inner d and f electrons screen imperfectly, letting Z(eff) creep up. The noble gases peak each period — helium 24.59 eV is the highest of any element — because the electron must be torn from a filled, compact shell.

## Successive ionisation energies

Removing a second electron from the resulting ion always costs more: the ion is positive, smaller, and its remaining electrons feel a larger Z(eff). The sequence for sodium is dramatic: first 5.14 eV, second 47.29 eV, third 71.64 eV. The ninefold jump between first and second marks the breach of the neon core — after losing its 3s electron, sodium's next electron comes from n = 2. For magnesium: 7.65, 15.04, then 80.14 eV; the jump comes after two electrons, matching its two valence electrons. Successive ionisation energies thus count valence electrons experimentally, and they explain oxidation states: sodium forms Na⁺ and stops, magnesium forms Mg²⁺, aluminium (5.99, 18.83, 28.45, then 119.99 eV) forms Al³⁺. Chemistry rarely pays the core-breaching price; lattice and solvation energies, a few eV per ion, cannot cover a 40 eV jump.

In energy units chemists use, 1 eV per atom equals 96.485 kJ per mole. Sodium's first ionisation energy is 5.14 × 96.485 ≈ 496 kJ/mol; the second is about 4563 kJ/mol. No ordinary chemical process supplies that per atom, which is why Na²⁺ compounds do not exist.

## Slater's rules: estimating effective nuclear charge

John Slater's 1930 rules estimate Z(eff) = Z − σ, where the screening constant σ is built from contributions of other electrons. Group the configuration as (1s)(2s,2p)(3s,3p)(3d)(4s,4p)(4d)(4f) and so on. For an electron in an s or p subshell: each other electron in the same group contributes 0.35 (0.30 for 1s), each electron in shell n − 1 contributes 0.85, and each electron in lower shells contributes 1.00. For a d or f electron: same-group electrons contribute 0.35 and all electrons in lower groups contribute 1.00.

Applied to sodium's 3s electron: same group, none; n − 1 = 2 shell has 8 electrons contributing 8 × 0.85 = 6.80; the 1s shell contributes 2 × 1.00 = 2.00. So σ = 8.80 and Z(eff) = 11 − 8.80 = 2.20. A hydrogen-like estimate of binding, 13.6 × (Z(eff))²/n² = 13.6 × 4.84/9 ≈ 7.32 eV, overshoots the measured 5.14 eV but gets the scale right; Slater's rules are a first approximation, best used for trends. For chlorine's 3p electron: same group 6 × 0.35 = 2.10, shell 2 contributes 6.80, shell 1 contributes 2.00, σ = 10.90, Z(eff) = 17 − 10.90 = 6.10. The contrast — valence Z(eff) of 2.2 in sodium against 6.1 in chlorine, same shell — is the quantitative core of why one is a reactive metal and the other a reactive nonmetal.

## Electron affinity and electronegativity

The **electron affinity** is the energy released when a gaseous atom gains an electron: X(g) + e⁻ → X⁻(g). Halogens release the most: chlorine 3.61 eV, fluorine 3.40 eV, bromine 3.36 eV. Fluorine's value is below chlorine's despite fluorine's greater electronegativity, because fluorine's compact 2p shell crowds the incoming electron with strong repulsion. Noble gases and alkaline earth metals have near-zero or negative affinity: the extra electron would enter a new shell or a higher subshell. Oxygen's first affinity is 1.46 eV, but adding a second electron to O⁻ costs about 7.7 eV; O²⁻ exists only because crystal lattices pay for it.

**Electronegativity** is a related but distinct, empirical scale — Pauling's — measuring an atom's pull on shared electrons in a bond. Fluorine is 3.98, oxygen 3.44, chlorine 3.16, nitrogen 3.04, carbon 2.55, hydrogen 2.20, sodium 0.93, caesium 0.79. It correlates with ionisation energy and electron affinity (Mulliken defined electronegativity as their average) but is not a directly measurable atomic property. Large electronegativity difference between bonded atoms means polar or ionic bonding; small difference means covalent sharing.

> **Misconception:** Ionisation energy trends are smooth, so any dip signals bad data, and electron affinity simply mirrors ionisation energy. The dips at boron/aluminium and oxygen/sulfur are real, reproducible, and diagnostic of subshell structure and pairing. And affinity does not mirror ionisation: fluorine grips its own electrons hardest yet releases less energy on gaining one than chlorine does, because crowding in a small shell penalises the extra electron.

## Worked examples

**Example 1 — Slater Z(eff) across period 2.** For lithium's 2s electron: same group none other, 1s shell 2 × 0.85 = 1.70, so Z(eff) = 3 − 1.70 = 1.30. For neon's 2p electron: same group 7 × 0.35 = 2.45, plus 1.70, σ = 4.15, Z(eff) = 10 − 4.15 = 5.85. The valence Z(eff) more than quadruples across the period while n stays 2, which is why ionisation energy climbs from 5.39 to 21.56 eV and radius shrinks. Hydrogen-like estimates: lithium 13.6 × 1.69/4 ≈ 5.74 eV (measured 5.39, good); neon 13.6 × 34.2/4 ≈ 116 eV (measured 21.56, poor) — Slater's Z(eff) describes the field at typical orbital radius, and the simple energy formula degrades for tightly bound many-electron shells. Use the rules for comparisons, not absolute energies.

**Example 2 — Counting valence electrons from successive energies.** An element has successive ionisation energies 7.65, 15.04, 80.14, 109.27 eV. The large jump — more than fivefold — occurs between the second and third values, so two electrons are valence electrons and the third comes from a core shell. The element is in group 2; indeed these are magnesium's values. Its common ion is Mg²⁺, and the cost of making it from gaseous atoms is 7.65 + 15.04 = 22.69 eV, repaid in compounds by lattice or hydration energy.

**Example 3 — Why NaCl forms: a rough energy ledger.** Consider forming Na⁺(g) + Cl⁻(g) from neutral gaseous atoms. Ionising sodium costs 5.14 eV; chlorine's electron affinity returns 3.61 eV. Net cost: 1.53 eV per pair. Bringing the ions together into a crystal releases the lattice energy, about 787 kJ/mol = 8.16 eV per formula unit. Net: roughly −6.6 eV per formula unit relative to separated gaseous atoms — strongly favourable. (A full Born–Haber cycle starts from the elements in their standard states and adds atomisation and bond-breaking terms; the conclusion stands.) The ledger shows why ionic compounds form despite ionisation costing more than affinity returns: electrostatic attraction in the lattice pays the difference many times over.

## Exercises

1. Using Slater's rules, find Z(eff) for the valence electron of potassium ([Ar]4s¹) and for a 3p electron in phosphorus ([Ne]3s²3p³). Compare and comment.
2. Explain the dip from beryllium (9.32 eV) to boron (8.30 eV) and from nitrogen (14.53 eV) to oxygen (13.62 eV) in terms of subshells and pairing.
3. Aluminium's successive ionisation energies are 5.99, 18.83, 28.45, and 119.99 eV. How many valence electrons does this imply, what ion forms in compounds, and what is the total cost in kJ/mol of forming Al³⁺(g) from Al(g)?
4. Convert caesium's ionisation energy, 3.89 eV, to kJ/mol and to joules per atom. (1 eV = 1.602 × 10⁻¹⁹ J.)
5. Chlorine's electron affinity (3.61 eV) exceeds fluorine's (3.40 eV), yet fluorine is more electronegative. Explain how both can be true.
6. Estimate, hydrogenically with Slater Z(eff), the binding of potassium's 4s electron (Z(eff) from Exercise 1) and compare with the measured 4.34 eV. Why is the agreement better than for neon in Example 1?

### Solutions

1. Potassium 4s: same group none; shell 3 has 8 electrons × 0.85 = 6.80; lower shells 10 × 1.00 = 10.00; σ = 16.80, Z(eff) = 19 − 16.80 = 2.20, the same as sodium — a neat summary of group similarity. Phosphorus 3p: same group 4 × 0.35 = 1.40; shell 2: 8 × 0.85 = 6.80; shell 1: 2.00; σ = 10.20, Z(eff) = 15 − 10.20 = 4.80. Same shell as sodium's valence electron but Z(eff) more than double, hence phosphorus is a nonmetal.
2. Boron's outer electron occupies 2p, screened by filled 2s² and less penetrating than 2s, so it is cheaper to remove than beryllium's 2s electron despite higher Z. Nitrogen's 2p³ is half-filled, all parallel spins, exchange-stabilised with no pairing cost. Oxygen's 2p⁴ forces one pair; repulsion within the pair raises that electron's energy, and removing it restores the half-filled arrangement in O⁺.
3. The jump between the third (28.45 eV) and fourth (119.99 eV) values implies three valence electrons; Al³⁺ forms. Total cost = 5.99 + 18.83 + 28.45 = 53.27 eV per atom, which is 53.27 × 96.485 ≈ 5140 kJ/mol — large, repaid by the very high lattice and hydration energies of the small, triply charged ion.
4. Per mole: 3.89 × 96.485 ≈ 375 kJ/mol. Per atom: 3.89 × 1.602 × 10⁻¹⁹ ≈ 6.23 × 10⁻¹⁹ J.
5. Electron affinity measures adding an electron to an isolated atom; fluorine's small 2p shell crowds the extra electron, reducing the energy released. Electronegativity measures pull on a shared pair in a bond, where fluorine's high Z(eff) and small size dominate. Different processes, different orderings.
6. Binding estimate: 13.6 × (2.20)²/16 = 13.6 × 4.84/16 ≈ 4.11 eV, close to 4.34 eV. A single valence electron outside a closed core is nearly hydrogen-like with a screened charge, so the simple formula works; neon's 2p electrons strongly repel each other within the same shell, which the one-electron formula ignores.

## Essay prompts

1. Successive ionisation energies let you count valence electrons and predict ionic charges without any theory of bonding. How far does this purely atomic data take you in explaining compound formation, and where must lattice, solvation, or covalent sharing enter the account?
2. Slater's rules are crude, yet they capture group similarity (sodium and potassium both give Z(eff) = 2.20) and period trends. Assess what such semi-empirical rules are for in an era of exact computation: what do they teach that a black-box calculation does not?
