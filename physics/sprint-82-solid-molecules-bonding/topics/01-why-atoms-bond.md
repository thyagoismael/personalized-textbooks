# Topic 1 — Why Atoms Bond: Energy Landscapes

Two hydrogen atoms drifting in cold interstellar gas almost never become H₂ by a simple collision, because the 4.5 eV released on bonding must go somewhere; yet once formed, on a dust grain that can absorb the excess, the molecule is stubbornly stable. Two argon atoms, by contrast, barely attract at all. A sodium and a chlorine atom, far apart, ignore each other, but brought close they exchange an electron and then cling electrostatically. These three stories — covalent, van der Waals, and ionic — are one story told at different strengths: a molecule exists when the total energy of the combined system, electrons plus nuclei, lies below that of the separated parts, with a minimum at some definite geometry.

## The Born–Oppenheimer picture

Nuclei are thousands of times heavier than electrons — a proton is 1836 electron masses — so electrons adjust almost instantly to any nuclear arrangement. The **Born–Oppenheimer approximation** exploits this: fix the nuclei at some geometry, solve for the electronic energy, add the nucleus–nucleus repulsion, and repeat for every geometry. The result is a **potential energy surface**: a landscape over bond lengths and angles on which the nuclei then move, vibrating and rotating. Spectroscopy later probes its curvature and shape.

For a diatomic molecule the landscape is a single curve E(r), the energy versus internuclear separation r. At large r it flattens to the energy of the separated atoms. As the atoms approach, if bonding occurs, E(r) dips below that asymptote, reaches a minimum at the **equilibrium bond length** r_e, then rises steeply at small r where the nuclei repel each other and the electron clouds are squeezed. Two numbers summarize the well: its depth and its position. The depth measured from the minimum is D_e; the depth measured from the lowest vibrational level, which sits a zero-point energy (1/2)ħω above the minimum, is D₀, the energy actually needed to break the bond from the ground state. For H₂, r_e = 74 pm, D_e = 4.75 eV, and D₀ = 4.48 eV; the difference, 0.27 eV, is the zero-point energy of a very light, stiff oscillator.

Near the minimum any smooth curve looks parabolic, E ≈ E_min + (1/2)k(r − r_e)², where the **force constant** k is the curvature. This single number sets the vibrational frequency, ω = √(k/μ), with μ the reduced mass. Farther out the curve softens and flattens toward dissociation — the **Morse potential**,

$$ E(r) = D_e [1 − e^(−a(r − r_e))]² − D_e $$

captures this asymmetry well: a steep inner wall, a gentle outer slope, and a finite depth. Expanding near r_e gives k = 2D_e a², linking depth, width, and stiffness.

## What lowers the energy?

Bonding is not a force added to physics; it is electrostatics plus quantum mechanics. The total energy contains electron kinetic energy, electron–nucleus attraction, electron–electron repulsion, and nucleus–nucleus repulsion. A bond forms when the rearrangement of the electron density between two nuclei lowers the sum. Three mechanisms dominate.

In a **covalent bond**, electrons are shared: density builds up between the nuclei, attracted to both, and the energy falls (Topic 2 and 3 give two views of this). In an **ionic bond**, an electron transfers from one atom to the other and the resulting ions attract by Coulomb's law, U = −e²/(4πε₀r) for singly charged ions (Topic 4). In **van der Waals attraction**, even neutral, closed-shell atoms attract weakly through correlated fluctuations of their electron clouds, with an energy falling as −C/r⁶ (Topic 7). Hydrogen bonding (Topic 8) sits between the last two in strength. Typical scales separate cleanly: covalent and ionic bonds are worth roughly 1–10 eV per bond (100–1000 kJ/mol, since 1 eV per particle equals 96.5 kJ/mol); hydrogen bonds about 0.1–0.3 eV (10–30 kJ/mol); van der Waals contacts about 0.01 eV (1 kJ/mol). Compare thermal energy at room temperature, k_B T = 0.026 eV: covalent bonds are essentially permanent at 300 K, hydrogen bonds break and reform constantly, and van der Waals forces only condense gases when cooled or when many contacts add up.

## Electronegativity and the covalent–ionic continuum

Real bonds are rarely purely covalent or purely ionic. **Electronegativity** measures an atom's pull on shared electrons; on the Pauling scale hydrogen is 2.20, carbon 2.55, nitrogen 3.04, oxygen 3.44, fluorine 3.98, chlorine 3.16, and sodium 0.93. When two bonded atoms differ, the shared density shifts toward the more electronegative partner, giving a **polar covalent bond** with partial charges δ+ and δ− and an electric dipole moment. Pauling's empirical estimate of ionic character, 1 − exp(−Δχ²/4) where Δχ is the electronegativity difference, gives about 4 percent for C–H (Δχ = 0.35), about 21 percent for H–Cl (Δχ = 0.96), and about 71 percent for Na–Cl (Δχ = 2.23) — a continuum, not a boundary, and only an estimate.

The dipole moment is measurable and checks the picture. A full electron charge separated by the HCl bond length of 127 pm would give a dipole of e × 127 pm = 6.10 D, where 1 D (debye) = 3.336 × 10⁻³⁰ C·m. The measured HCl dipole is 1.08 D, about 18 percent of the fully ionic value, consistent with a polar covalent bond rather than H⁺Cl⁻. Gas-phase NaCl, by contrast, has a dipole of about 9.0 D against a fully ionic value of 11.3 D at its 236 pm bond length — roughly 80 percent ionic, and in the solid it is best treated as fully ionic.

## Geometry: where the minima sit

For polyatomic molecules the landscape has angles as well as lengths, and its minima explain molecular shapes: methane is tetrahedral with H–C–H angles of 109.5°, water is bent at 104.5°, ammonia is pyramidal at 107°, carbon dioxide is linear. They follow from electron-pair repulsion and bonding overlap, and determine dipole moments, spectra, and reactivity. A molecule like CO₂ has two strongly polar bonds yet no net dipole, because the linear geometry makes the bond dipoles cancel; bent H₂O has a dipole of 1.85 D, with consequences that dominate Topic 8.

> **Misconception:** Atoms bond because they "want" full outer shells, and the octet rule is the cause. The octet is a bookkeeping pattern that often correlates with low energy, not a force. H₂ bonds with two electrons, not eight; He₂ does not bond despite each atom having a full shell; SF₆ and many transition-metal compounds exceed or ignore octets; and O₂, which satisfies the octet in a simple Lewis drawing, is paramagnetic in a way that drawing cannot explain (Topic 3). The cause is always the same: the total energy, kinetic plus electrostatic, is lower for the bonded arrangement. Use the octet as a first guess, then ask what the energy landscape actually does.

## Worked examples

**Example 1 — Converting bond energies.** The H–H bond dissociation energy is 436 kJ/mol. Per bond, divide by Avogadro's number and convert with 1 eV = 96.5 kJ/mol: 436/96.5 ≈ 4.52 eV, matching D₀ = 4.48 eV for H₂ within rounding of the tabulated value. The N≡N triple bond, 945 kJ/mol, is 945/96.5 ≈ 9.79 eV — among the strongest bonds known, which is why atmospheric N₂ is so inert. A hydrogen bond of 20 kJ/mol is 20/96.5 ≈ 0.21 eV, about eight times k_B T at 300 K (2.49 kJ/mol): strong enough to matter, weak enough to rearrange thermally.

**Example 2 — Coulomb energy of an ion pair.** Two singly charged ions at separation r have U = −(1.44 eV·nm)/r, using e²/(4πε₀) = 1.44 eV·nm. For gas-phase NaCl at r = 0.236 nm, U = −1.44/0.236 ≈ −6.10 eV. Creating the ions from neutral atoms costs the sodium ionization energy (5.14 eV) minus the chlorine electron affinity (3.61 eV), a net 1.53 eV. The ion pair therefore lies 6.10 − 1.53 = 4.57 eV below the separated neutral atoms at that separation, before short-range repulsion trims the gain; the measured NaCl bond dissociation energy is about 4.26 eV. Ionic bonding pays because Coulomb attraction at molecular distances is worth several eV.

**Example 3 — Morse curve numbers for H₂.** With D_e = 4.75 eV and force constant k = 571 N/m, the Morse parameter follows from k = 2D_e a². Convert D_e to joules: 4.75 × 1.602 × 10⁻¹⁹ = 7.61 × 10⁻¹⁹ J. Then a = √(k/(2D_e)) = √(571/(1.52 × 10⁻¹⁸)) ≈ 1.94 × 10¹⁰ m⁻¹, so the well width scale 1/a ≈ 52 pm, comparable to the bond length itself. Stretching H₂ by 52 pm from equilibrium raises the energy by D_e(1 − e⁻¹)² ≈ 0.40 D_e ≈ 1.9 eV — bonds are stiff, and large-amplitude motion is expensive.

## Exercises

1. Convert to eV per bond: C–C 348 kJ/mol, C=C 614 kJ/mol, C≡C 839 kJ/mol. Comment on how bond energy grows with bond order.
2. At what separation do two singly charged ions have Coulomb energy −1.00 eV? And −k_B T at 300 K (0.0259 eV)?
3. Estimate the ionic character of H–F (Δχ = 3.98 − 2.20) and of C–O (Δχ = 3.44 − 2.55) from Pauling's formula.
4. The dipole moment of HF is 1.83 D and its bond length is 92 pm. What fraction of a full electron charge does the dipole imply?
5. A diatomic has D_e = 2.00 eV and a = 1.50 × 10¹⁰ m⁻¹. Find its force constant k, and the energy cost of stretching it 30 pm beyond r_e.
6. Rank by typical strength and compare each with k_B T at 300 K: a covalent bond of 400 kJ/mol, a hydrogen bond of 20 kJ/mol, a van der Waals contact of 1 kJ/mol. Which survive thermal agitation individually?

### Solutions

1. Dividing by 96.5: C–C ≈ 3.61 eV, C=C ≈ 6.36 eV, C≡C ≈ 8.70 eV. Energy grows with bond order but sublinearly: doubling the order less than doubles the energy, because the added π bonds (Topic 2) overlap less effectively than the σ bond.
2. r = 1.44 eV·nm/|U|. For 1.00 eV, r = 1.44 nm. For 0.0259 eV, r = 1.44/0.0259 ≈ 56 nm. Coulomb attraction between bare ions is long-ranged compared with molecular sizes; in solution, screening and solvation cut it down.
3. H–F: Δχ = 1.78, ionic character 1 − exp(−1.78²/4) = 1 − exp(−0.79) ≈ 0.55, about 55 percent. C–O: Δχ = 0.89, 1 − exp(−0.198) ≈ 0.18, about 18 percent. HF is highly polar yet still best described as a polar covalent molecule in the gas phase.
4. Full charge separation would give e × 92 pm = 4.42 D (using e × 100 pm = 4.80 D). The fraction is 1.83/4.42 ≈ 0.41, so the dipole implies partial charges of about ±0.41e — the same order as Pauling's 55 percent estimate, given the crudeness of both.
5. k = 2D_e a² = 2 × 2.00 × 1.602 × 10⁻¹⁹ × (1.50 × 10¹⁰)² = 6.41 × 10⁻¹⁹ × 2.25 × 10²⁰ ≈ 144 N/m. Stretch cost: D_e[1 − exp(−aΔr)]² with aΔr = 1.50 × 10¹⁰ × 30 × 10⁻¹² = 0.45, so ΔE = 2.00 × (1 − 0.638)² ≈ 2.00 × 0.131 ≈ 0.26 eV.
6. In units of k_B T = 2.49 kJ/mol: covalent ≈ 161 k_B T, hydrogen bond ≈ 8 k_B T, van der Waals ≈ 0.4 k_B T. The covalent bond is thermally permanent; the hydrogen bond is biased but dynamic, breaking on accessible timescales; a single van der Waals contact cannot hold against thermal motion and matters only in aggregate or at low temperature.

## Essay prompts

1. "The octet rule explains bonding." Assess this claim using H₂, He₂, O₂, and NaCl, and state what a genuine explanation must compute. Where does the octet remain useful?
2. A single potential energy curve E(r) encodes bond length, bond strength, vibrational frequency, and dissociation. Explain how each is read from the curve, and what additional information a polyatomic surface contains.
