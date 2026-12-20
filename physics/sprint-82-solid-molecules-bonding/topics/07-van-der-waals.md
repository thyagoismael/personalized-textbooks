# Topic 7 — Van der Waals Forces

Argon has a full outer shell, no dipole, no chemistry to speak of — yet it liquefies at 87 K. Gecko feet grip smooth glass. Oil and water refuse to mix, while long hydrocarbon chains cling together in membranes and waxes. All of these are the work of **van der Waals forces**: the weak, universal attractions between neutral atoms and molecules that remain when covalent, ionic, and hydrogen bonding are absent. Individually feeble, of order 0.01 eV per contact, they are collectively decisive because they act between everything, always, and add up over surfaces and long molecules. Understanding them means understanding fluctuating dipoles — quantum mechanics making even a perfectly spherical atom sticky.

## Three contributions, one distance law

Van der Waals attraction has three components, all falling as −C/r⁶ between two molecules at separation r. **Keesom forces** act between permanent dipoles: dipoles tend to align head-to-tail, and thermal averaging over orientations gives an attraction proportional to μ₁²μ₂²/(k_B T r⁶) — weaker at higher temperature, because heat randomizes alignment. **Debye (induction) forces** act when a permanent dipole polarizes a neighbour, inducing a dipole that attracts back; they scale as μ²α/r⁶, with α the polarizability. **London dispersion forces** act between everything, polar or not: instantaneous fluctuations of one electron cloud create a momentary dipole, which induces a correlated dipole in the neighbour, and the correlated pair attracts. Fritz London derived the scaling in 1930: C ∝ α₁α₂ I₁I₂/(I₁+I₂), where I are ionization energies. Dispersion is usually the largest term, and the only one for noble gases and hydrocarbons.

The −1/r⁶ law is steep: doubling the separation cuts the attraction by a factor of 64. Van der Waals forces are therefore contact forces, significant only when surfaces or molecules are within a few hundred picometres, but at contact they are unavoidable. Against the attraction stands steep repulsion when electron clouds overlap, often modelled as +A/r¹². The sum is the **Lennard-Jones potential**,

$$ U(r) = 4ε[(σ/r)¹² − (σ/r)⁶] $$

with well depth ε and σ the separation where U crosses zero; the minimum sits at r_min = 2^(1/6)σ ≈ 1.12σ with U = −ε. For argon, ε/k_B = 120 K (ε ≈ 10.3 meV, about 1.0 kJ/mol) and σ = 340 pm, so r_min ≈ 382 pm. For helium, ε/k_B is only about 10 K, which is why helium liquefies at 4.2 K and argon at 87 K: boiling points of the noble gases track polarizability — He 4.2 K, Ne 27 K, Ar 87 K, Kr 120 K, Xe 165 K, while polarizability volumes grow from 0.21 Å³ for He to 4.0 Å³ for Xe. Bigger, softer electron clouds fluctuate more and stick harder.

## Adding up: surfaces, chains, and phases

Because dispersion acts between all pairs of atoms, extended objects attract with much slower distance laws: two flat surfaces attract with energy per unit area falling as 1/d², and a sphere near a surface as 1/d. This summation is why geckos work: millions of spatula-tipped hairs bring enormous area within nanometres of the wall, and individually negligible attractions sum to enough force to hold the animal. It is also why fine powders clump, why soot sticks, and why van der Waals adhesion is a serious force in micro- and nanotechnology, where surface-to-volume ratios are huge.

Molecular shape matters through contact area. n-Butane boils at 273 K and its branched isomer isobutane at 261 K: the straight chain presents more contact surface. Lengthening an alkane chain raises the boiling point steadily — methane 112 K, ethane 185 K, propane 231 K, n-octane 398 K — each added CH₂ group contributing its dispersion contacts. Fats with straight saturated chains pack and melt high (butter, tallow); cis double bonds kink the chains, spoil the packing, and give liquid oils. The hydrophobic effect in water is partly the flip side: nonpolar surfaces cannot hydrogen-bond, so water squeezes them together, maximizing its own network — the organizing principle of protein folding and cell membranes, where dispersion between hydrocarbon tails then holds the assembly together.

Temperature separates the terms experimentally: Keesom attraction fades as orientation randomizes, while dispersion persists, so measuring attraction versus temperature can decompose the total. Solvent choice exploits the same balance, since a polarizable solvent competes for dispersion contacts and can dissolve waxes that water rejects entirely. Van der Waals forces also correct the ideal gas law. The van der Waals equation, (P + a/V²)(V − b) = RT, encodes attraction in the constant a (molecules pull each other back from the wall, reducing pressure) and finite molecular size in b. It predicts liquefaction and a critical point qualitatively from these two ingredients — the first real theory of the liquid state, Nobel Prize 1910. At the other extreme, precision physics must subtract dispersion: Casimir forces between macroscopic plates are the retarded, collective cousin of London forces, measurable and relevant in nanodevices.

> **Misconception:** Van der Waals forces are a minor correction, negligible next to "real" bonds, and nonpolar substances essentially do not attract. Per contact they are weak — about 1 kJ/mol against 400 kJ/mol for a covalent bond — but they act between all atoms at all times, and macroscopic cohesion of liquids, polymers, and molecular crystals is mostly their sum. A second error pictures dispersion as dipoles that exist first and attract second. The dipoles are correlated fluctuations: neither atom has a dipole on average, and the attraction comes from the correlation itself, a genuinely quantum effect with no classical analogue — two classical spherical charge clouds would not attract at all.

## Worked examples

**Example 1 — Lennard-Jones numbers for argon.** With ε/k_B = 120 K, ε = 120 × 1.381 × 10⁻²³ = 1.66 × 10⁻²¹ J per pair, or 1.66 × 10⁻²¹ × 6.022 × 10²³ ≈ 1.0 kJ/mol. At r = σ = 340 pm, U = 0 by construction; at r_min = 382 pm, U = −ε. At r = 500 pm, (σ/r)⁶ = (0.68)⁶ ≈ 0.099 and (σ/r)¹² ≈ 0.0097, so U = 4ε(0.0097 − 0.099) ≈ −0.36ε: still a third of the full well depth at 500 pm. At 700 pm, (σ/r)⁶ = (0.486)⁶ ≈ 0.013, and U ≈ −0.05ε. The attraction is short-ranged but not a hard cutoff.

**Example 2 — Dipole–dipole scale for water.** Two water dipoles (μ = 1.85 D = 6.17 × 10⁻³⁰ C·m) aligned head-to-tail at the hydrogen-bond distance r = 280 pm have energy U = −2μ²/(4πε₀r³). Computing: μ² = 3.81 × 10⁻⁵⁹, r³ = 2.20 × 10⁻²⁹ m³, and 1/(4πε₀) = 8.99 × 10⁹, so U = −2 × 8.99 × 10⁹ × 3.81 × 10⁻⁵⁹/2.20 × 10⁻²⁹ ≈ −3.12 × 10⁻²⁰ J ≈ −0.19 eV ≈ −19 kJ/mol. That is the scale of a hydrogen bond — a useful warning that electrostatics of permanent dipoles already reaches hydrogen-bond strength at contact, before any specifically quantum contribution (Topic 8).

**Example 3 — Why methane is a gas and octane a liquid.** Boiling requires thermal energy to overcome cohesion. Methane, with one carbon's worth of dispersion contacts, boils at 112 K, where k_B T = 9.6 meV. n-Octane's eight carbons give roughly eight times the contact area, and it boils at 398 K. The enthalpy of vaporization tells the same story per mole: methane about 8.2 kJ/mol, n-octane about 41.5 kJ/mol. No single contact is strong; the chain multiplies them. This additivity is why waxes (chains of 20+ carbons) are solids and why polymer melts are viscous: sliding chains must break dispersion contacts along their whole length.

## Exercises

1. Two molecules attract with U = −C/r⁶ and U = −8 meV at r = 400 pm. What is U at 600 pm and at 800 pm?
2. Rank by boiling point and explain: He, Ne, Ar, Kr, Xe; then CH₄, C₂H₆, C₃H₈, C₄H₁₀.
3. For a Lennard-Jones pair with σ = 300 pm and ε = 5 meV, find r_min, U at r_min, and the separation where the force is most attractive (the inflection point, r = (26/7)^(1/6)σ).
4. Keesom attraction weakens with temperature while London dispersion does not (to first order). Explain both facts physically.
5. A gecko spatula contact might contribute of order 10⁻⁹ N of adhesion. Estimate how many such contacts are needed to support a 70 g gecko against gravity, and comment on the biological solution.
6. Chloroform (CHCl₃, polar) boils at 334 K; carbon tetrachloride (CCl₄, nonpolar) boils at 350 K. Why does the nonpolar molecule boil higher?

### Solutions

1. U scales as 1/r⁶. At 600 pm: −8 × (400/600)⁶ = −8 × (2/3)⁶ = −8 × 0.0878 ≈ −0.70 meV. At 800 pm: −8/64 = −0.125 meV. A factor of two in distance nearly erases the attraction.
2. Noble gases in order He (4.2 K) < Ne (27 K) < Ar (87 K) < Kr (120 K) < Xe (165 K): polarizability grows with electron-cloud size, strengthening dispersion. Alkanes CH₄ (112 K) < C₂H₆ (185 K) < C₃H₈ (231 K) < C₄H₁₀ (273 K): more carbons, more contact area, more total dispersion per molecule.
3. r_min = 2^(1/6) × 300 ≈ 337 pm, U = −5 meV there. Inflection at (26/7)^(1/6)σ = (3.71)^(1/6) × 300 ≈ 1.244 × 300 ≈ 373 pm. Beyond that the attractive force weakens with distance even though the energy is still negative.
4. Keesom forces rely on dipoles spending more time aligned than anti-aligned; raising T randomizes orientations toward equal populations, so the averaged attraction falls as 1/T. Dispersion comes from quantum fluctuations whose correlation is set by electronic energies (ionization energies, of order 10 eV), utterly insensitive to thermal energies of 0.026 eV.
5. Weight = 0.070 kg × 9.8 ≈ 0.69 N. At 10⁻⁹ N per contact, about 7 × 10⁸ contacts are needed. A gecko foot carries of order a billion spatulae, each a few hundred nanometres across — biology's answer is massive parallelism of weak contacts, plus geometry that peels easily for release.
6. CCl₄ is larger and more polarizable (four chlorines versus three, bigger electron cloud), so its dispersion attraction exceeds chloroform's, outweighing chloroform's dipole contribution. Polarity is only one term; size and polarizability often win, which is why iodine, nonpolar but huge, is a solid at room temperature.

## Essay prompts

1. "Nonpolar molecules do not attract each other." Refute this with the London mechanism, the noble-gas boiling points, and one macroscopic technology or biological system that depends on dispersion forces summing over area.
2. Compare Keesom, Debye, and London forces: origin, scaling with dipole moment, polarizability, temperature, and distance. For HCl, Ar, and CH₄ pairs, argue which term dominates and how you could test the assignment.
