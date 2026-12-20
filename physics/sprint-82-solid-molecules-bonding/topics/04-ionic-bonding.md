# Topic 4 — Ionic Bonding and Lattice Energy

Table salt dissolves in water, melts at 801 °C, is brittle, and conducts electricity only when molten or dissolved. Every one of those facts follows from one structure: a regular lattice of Na⁺ and Cl⁻ ions, each sodium surrounded by six chlorides and vice versa, held together not by shared pairs but by Coulomb attraction in all directions. Ionic bonding is electron transfer followed by electrostatics, and its quantitative core is the **lattice energy** — the energy released when gaseous ions assemble into the crystal, or equivalently the cost of tearing the crystal into gaseous ions. Computing it from first principles, and checking the computation against thermochemistry, is one of the great early triumphs of applying physics to chemistry.

## Transfer, then attraction

Sodium's ionization energy is 496 kJ/mol (5.14 eV); chlorine's electron affinity releases 349 kJ/mol (3.61 eV). Transferring an electron from a distant Na atom to a distant Cl atom therefore costs a net 147 kJ/mol — transfer alone is unfavourable. What pays is bringing the ions together: at the NaCl nearest-neighbour distance of 282 pm, the Coulomb attraction of a single pair is e²/(4πε₀r) = 1.44 eV·nm/0.282 nm ≈ 5.11 eV ≈ 493 kJ/mol, and in the crystal each ion attracts six neighbours of opposite sign, with further neighbours contributing smaller terms of alternating sign. Summing the whole lattice gives the **Madelung constant** α, a pure number depending only on crystal geometry: α = 1.748 for the NaCl structure. The electrostatic energy per mole of ion pairs is

$$ U_electrostatic = −α N_A z₊|z₋| e²/(4πε₀ r₀) $$

with r₀ the nearest-neighbour distance and z₊, z₋ the ion charges. For NaCl this gives −1.748 × 493 ≈ −861 kJ/mol. Against this stands short-range repulsion when the closed electron shells overlap, modelled as a power law and summarized by the Born exponent n (about 8 for NaCl, averaging Na⁺ and Cl⁻ values). The **Born–Landé equation** combines both:

$$ U = −[α N_A z₊|z₋| e²/(4πε₀ r₀)] (1 − 1/n) $$

For NaCl: −861 × (1 − 1/8) ≈ −754 kJ/mol, within about 4 percent of the experimental lattice energy of −787 kJ/mol (sign conventions vary; here U is the energy of formation of the crystal from gaseous ions, so negative). A model with no adjustable chemistry — just charges, a distance, and a geometry sum — lands within a few percent. That is the ionic model earning its keep.

## Born–Haber cycles: bookkeeping that must close

The **Born–Haber cycle** connects lattice energy to measurable quantities through Hess's law: enthalpy is a state function, so any path from elements to compound gives the same total. For NaCl, formation from the elements releases 411 kJ/mol (ΔH_f = −411 kJ/mol). The alternative path: sublime sodium (+108 kJ/mol), ionize it (+496), dissociate half a Cl₂ molecule (+121, half of 242), attach the electron to chlorine (−349), and assemble the lattice (U). Summing: 108 + 496 + 121 − 349 + U = −411, giving U = −787 kJ/mol. Historically this is how lattice energies were obtained, and the agreement with the Born–Landé estimate validated the ionic picture. The cycle also explains why NaCl₂ does not exist: removing a second electron from Na⁺ costs 4562 kJ/mol, and no plausible lattice energy repays that. Stoichiometry is an energy balance, not a valence slogan.

Charge and size dominate lattice energies. Doubling both charges quadruples the Coulomb term: MgO, with Mg²⁺ and O²⁻ at r₀ = 212 pm in the same structure, has a lattice energy near −3795 kJ/mol, almost five times NaCl's, and melts at 2852 °C — which is why magnesia lines furnaces. Smaller ions also bind harder: LiF, with small ions and r₀ = 201 pm, has a lattice energy around −1047 kJ/mol against NaCl's −787. High lattice energy means high melting point, low solubility unless solvation can compete, and great hardness combined with brittleness: shift one plane of ions by one spacing and like charges face each other, so the crystal cleaves rather than deforms. Metals, with nondirectional bonding, bend; salts shatter.

## When the ionic model bends: polarization

Real ions are not hard spheres. A small, highly charged cation distorts — **polarizes** — the electron cloud of a large anion, pulling density back between the nuclei and restoring some covalent character. Fajans' rules summarize the trend: covalent character increases with small cation, large anion, and high charge. AgCl is far less soluble and more covalent than NaCl; AlCl₃ sublimes at about 180 °C and forms molecular Al₂Cl₆ dimers in the vapour, nothing like a refractory salt, because Al³⁺ is small and strongly polarizing. Conversely CsF, large cation and small anion, is among the most purely ionic compounds. The Born–Landé equation systematically underestimates lattice energies exactly where polarization and partial covalency add extra binding, so its errors are diagnostic.

In water, ions are stabilized by hydration: water dipoles orient around each ion, releasing hydration enthalpies of hundreds of kJ/mol (about −406 kJ/mol for Na⁺ and −363 kJ/mol for Cl⁻). Dissolution balances lattice cost against hydration gain plus entropy. NaCl's near balance makes it soluble; AgCl's extra covalent binding tips the balance and it precipitates; CaCO₃, with doubly charged ions and a large lattice energy that hydration cannot repay, is the stuff of limestone and shells.

> **Misconception:** An ionic bond is a bond between one sodium and one chlorine — a pair, like a covalent bond but with transferred electrons — and solid salt is made of NaCl molecules. There are no molecules in solid NaCl and no privileged pairs: each ion interacts with all its neighbours, and the Madelung sum, not a single pair energy, sets the stability. The formula NaCl states a ratio, not a molecule. Gas-phase NaCl does exist as a polar diatomic, but that is a different object from the crystal, with a different bond length (236 pm versus 282 pm) and energy. A related error is that electron transfer releases energy: for Na and Cl it costs 147 kJ/mol net, and only the lattice (or solvation) makes the overall process favourable.

## Worked examples

**Example 1 — Born–Landé for MgO.** MgO has the NaCl structure (α = 1.748), charges ±2, r₀ = 212 pm, Born exponent about 7. The electrostatic term scales from NaCl's −861 kJ/mol by the charge factor 4 and the distance ratio 282/212: −861 × 4 × 1.33 ≈ −4580 kJ/mol. Applying (1 − 1/7) = 0.857 gives U ≈ −3925 kJ/mol, against the experimental value near −3795 kJ/mol — agreement within about 3.5 percent. Doubling charges is the single most effective way to raise a lattice energy.

**Example 2 — Why KF dissolves and CaF₂ barely does.** Lattice energies: KF about −821 kJ/mol, CaF₂ about −2630 kJ/mol. Hydration enthalpies: K⁺ −322, Ca²⁺ −1650, F⁻ −506 kJ/mol. For KF, hydration of one K⁺ and one F⁻ releases 322 + 506 = 828 kJ/mol, roughly cancelling the 821 kJ/mol lattice cost; entropy of mixing then drives dissolution. For CaF₂, hydration releases 1650 + 2(506) = 2662 kJ/mol against a 2630 kJ/mol cost — also near balance on enthalpy, but the entropy penalty of ordering water around small, doubly charged Ca²⁺ and the exact numbers tip it to sparing solubility. Dissolution is a close contest between two large terms, which is why solubility rules have so many exceptions.

**Example 3 — Melting and conduction.** Solid NaCl does not conduct: ions are locked in place, and there are no mobile electrons. Molten NaCl conducts well, because the ions themselves move. The melting point, 801 °C (1074 K), corresponds to k_B T = 0.093 eV, far below the lattice energy per pair of 787/96.5 ≈ 8.2 eV. Melting does not break the lattice apart into gas; it only disorders it, keeping most nearest-neighbour attractions, which is why the enthalpy of fusion (about 28 kJ/mol) is a small fraction of the lattice energy. Liquids retain most of the cohesion of solids — a general truth that Topic 8 uses for water.

## Exercises

1. Compute the Born–Landé lattice energy of LiF: α = 1.748, r₀ = 201 pm, n = 7. Compare with the experimental value near −1047 kJ/mol.
2. Use a Born–Haber cycle to find the lattice energy of KCl given: ΔH_f = −437, sublimation of K +89, ionization of K +419, half Cl₂ dissociation +121, electron affinity of Cl −349 kJ/mol.
3. Explain, with numbers, why MgCl₂ exists but MgCl does not form a stable solid, given the second ionization energy of Mg is 1451 kJ/mol and lattice energies grow steeply with cation charge.
4. Rank expected melting points and justify: NaCl, MgO, AlCl₃, CsI. (Actual: 801, 2852, about 192 under pressure/sublimes near 180, 621 °C.)
5. The Madelung constant for the CsCl structure (8-coordination) is 1.763, barely above NaCl's 1.748. Why does higher coordination not give a much larger α?
6. AgCl has a lattice energy (from Born–Haber) of about −915 kJ/mol, while Born–Landé predicts about −770 kJ/mol. What does the discrepancy indicate, and what property of Ag⁺ causes it?

### Solutions

1. Electrostatic term: −1.748 × 1.44 eV·nm/0.201 nm = −12.53 eV per pair = −12.53 × 96.5 ≈ −1209 kJ/mol. Times (1 − 1/7) = 0.857 gives about −1036 kJ/mol, within about 1 percent of −1047 kJ/mol. Small ions, large lattice energy.
2. Sum the path: 89 + 419 + 121 − 349 + U = −437, so 280 + U = −437 and U = −717 kJ/mol. (Experimental lattice energy of KCl is about −715 kJ/mol.) Larger K⁺ than Na⁺ gives a smaller lattice energy than NaCl's −787 kJ/mol, as expected.
3. Forming Mg²⁺ costs the second ionization energy, 1451 kJ/mol, on top of the first. But a 2+ cation with two Cl⁻ anions gives a lattice energy around −2526 kJ/mol for MgCl₂, versus roughly −750 kJ/mol scale for a hypothetical 1+ salt with one anion. The extra lattice stabilization, of order 1700 kJ/mol or more, plus the second chloride electron affinity, repays the second ionization. Charge balance in the crystal is bought with lattice energy.
4. MgO highest: doubly charged, small ions, lattice energy near −3795 kJ/mol. NaCl next (801 °C), then CsI (621 °C): both singly charged, but Cs⁺ and I⁻ are large, so r₀ is bigger and the lattice energy smaller. AlCl₃ lowest by far: strongly polarizing Al³⁺ makes it substantially covalent and molecular (Al₂Cl₆ dimers), so only weak intermolecular forces must be overcome to sublime.
5. More neighbours of opposite sign attract, but the next-nearest neighbours — same sign, repelling — are also closer in the 8-coordinate structure, and r₀ is larger for a given ion size because eight anions crowd around the cation. The alternating sum nearly cancels the gain; α depends weakly on structure, so charge and distance, not coordination, are the levers that matter.
6. The real crystal is about 145 kJ/mol more stable than the hard-sphere ionic model predicts, indicating extra covalent binding from polarization. Ag⁺ has a filled 4d¹⁰ shell that shields poorly, so its effective polarizing power is high and it distorts the large Cl⁻ cloud, pulling density back into the internuclear region. The same effect makes AgCl sparingly soluble.

## Essay prompts

1. The Born–Landé equation predicts lattice energies to a few percent from charges, distances, and geometry alone. Explain the physical content of each factor, where the model systematically fails, and what those failures teach about the ionic–covalent continuum.
2. "Salt is made of NaCl molecules held together by ionic bonds." Dismantle this statement and replace it with a correct account covering structure, brittleness, melting, and conduction in solid, molten, and dissolved states.
