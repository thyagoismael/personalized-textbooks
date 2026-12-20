# Topic 5 — Rotational Spectra: Molecules as Rotors

Radio astronomers identify molecules in interstellar clouds by their rotational fingerprints: carbon monoxide emits at 115.27 GHz, and that single line, and its harmonics, map the cold gas from which stars form. A rotating molecule is a quantum rotor with discrete energy levels, and the spacing of those levels measures the moment of inertia — hence the bond length — with extraordinary precision. Rotational spectroscopy is how molecular geometry was first measured accurately, and it remains the sharpest tool for structure: bond lengths to better than a picometre, from frequencies measured to kilohertz. The energies involved are tiny, of order millielectronvolts, squarely in the microwave region, which is why the same physics underlies microwave ovens, masers, and the cosmic microwave background's molecular absorption lines.

## The rigid rotor

Model a diatomic molecule as two point masses at fixed separation r_e, rotating about their centre of mass. The moment of inertia is I = μr_e², where μ = m₁m₂/(m₁+m₂) is the reduced mass. Quantum mechanics quantizes angular momentum: the rotational energy levels are

$$ E_J = B J(J+1),  J = 0, 1, 2, … $$

where the **rotational constant** B = ħ²/(2I) is usually quoted as a wavenumber, B̃ = B/(hc), in cm⁻¹. For CO, with μ = (12 × 16/28) u = 6.86 u and r_e = 113 pm, I = 6.86 × 1.661 × 10⁻²⁷ kg × (113 × 10⁻¹² m)² ≈ 1.45 × 10⁻⁴⁶ kg·m², giving B̃ ≈ 1.93 cm⁻¹. For HCl, lighter and shorter, B̃ = 10.59 cm⁻¹; for H₂, very light, B̃ = 60.85 cm⁻¹. Light molecules rotate with widely spaced levels; heavy ones form a near-continuum.

Electric dipole radiation connects adjacent levels: the selection rule is ΔJ = ±1, and only molecules with a permanent dipole moment absorb or emit pure rotational spectra. The transition J → J+1 has wavenumber 2B̃(J+1), so lines appear at 2B̃, 4B̃, 6B̃, … — an evenly spaced comb with spacing 2B̃. For CO the first line, J = 0 → 1, lies at 3.86 cm⁻¹, which is 3.86 × 29.98 GHz ≈ 116 GHz (the precise value, 115.27 GHz, uses B̃ for the ground vibrational state). HCl's comb spacing is 21.2 cm⁻¹, about 635 GHz, in the far infrared. H₂ and N₂, homonuclear with no dipole, have no pure rotational spectrum in absorption — a fact of cosmic importance, since H₂ is the most abundant molecule in the universe yet nearly invisible, traced instead through CO emission. Their rotational levels still exist and appear in Raman scattering, where the selection rule is ΔJ = ±2.

## Populations, temperature, and centrifugal distortion

At temperature T the population of level J follows the Boltzmann factor with degeneracy (2J+1): N_J ∝ (2J+1) exp(−BJ(J+1)/k_B T). The **rotational temperature** θ_rot = B/k_B sets the scale: about 2.8 K for CO, 15 K for HCl, 88 K for H₂. At room temperature, k_B T/(hc) = 209 cm⁻¹, so CO populates levels up to J of order √(209/(2 × 1.93)) ≈ 7, with the most populated level near J ≈ 7; the intensity envelope of the comb therefore measures temperature, which is how astronomers thermometer interstellar clouds at 10–50 K from a few CO lines. At 10 K only the lowest few J levels of CO are populated, and the 115 GHz line dominates the emission of cold molecular gas.

Real molecules are not rigid. Rotation stretches the bond centrifugally, increasing I and shrinking the effective B at high J. The levels become E_J = BJ(J+1) − DJ²(J+1)², with the centrifugal distortion constant D typically 10⁻⁶ to 10⁻⁴ of B. The correction is small but measurable, and it yields the vibrational force constant: a floppier bond distorts more. Rotation and vibration also couple, so B depends slightly on the vibrational state, B_v = B_e − α_e(v + 1/2). Precision spectroscopy disentangles all of this; the rigid rotor is the skeleton, and the corrections are flesh that carries still more structural information.

Polyatomic molecules rotate about three principal axes with three moments of inertia. Linear molecules (CO₂, acetylene) behave like diatomics with one B. Symmetric tops (ammonia, methane derivatives) have two distinct constants. Asymmetric tops (water) have three, and their spectra are rich forests — water's rotational lines are a major opacity source in Earth's atmosphere and a nuisance, or a signal, for every microwave instrument. Ammonia's inversion doubling, the umbrella flip of the nitrogen through the H₃ plane, splits its rotational levels and gave the first maser, at 23.7 GHz, in 1954.

## Isotope effects and structure determination

Substituting a heavier isotope changes μ, hence I, hence B, in a predictable ratio, while the electronic potential curve — and thus r_e — stays essentially fixed (Born–Oppenheimer again). Measuring B for several isotopologues therefore locates each atom: this is how microwave spectroscopy determines complete molecular geometries, atom by atom. The ¹³CO line, for instance, shifts down from 115.27 GHz by the reduced-mass ratio, and astronomers use ¹³CO and C¹⁸O, rarer and optically thinner, to see into cloud cores that ¹²CO saturates. In the laboratory, the same shifts confirm assignments and measure isotopic abundances.

> **Misconception:** Rotational levels are like a spinning top that can rotate at any speed, with quantization a small correction. The opposite holds for light molecules: H₂ has θ_rot = 88 K, so at room temperature only a handful of levels are populated and quantization dominates its heat capacity — the rotational contribution freezes out below about 100 K, a classic confirmation of quantum theory. A second error is that every molecule has a microwave spectrum. Without a permanent dipole there is no pure rotational absorption, however vigorously the molecule rotates; H₂, N₂, O₂ (magnetic dipole transitions aside), CO₂, and methane are microwave-silent in this sense, and must be studied by Raman scattering or through vibration–rotation bands.

## Worked examples

**Example 1 — Bond length from a rotational line.** The J = 0 → 1 line of CO is at 115.27 GHz, so 2B = h × 115.27 GHz and B̃ = 115.27/(2 × 29.98) ≈ 1.922 cm⁻¹. From B = ħ²/(2I), I = ħ²/(2hcB̃) with B̃ converted to m⁻¹ (192.2 m⁻¹): I = (1.055 × 10⁻³⁴)²/(2 × 6.626 × 10⁻³⁴ × 3.00 × 10⁸ × 192.2) ≈ 1.46 × 10⁻⁴⁶ kg·m². With μ = 6.86 u = 1.139 × 10⁻²⁶ kg, r = √(I/μ) = √(1.28 × 10⁻²⁰) ≈ 1.13 × 10⁻¹⁰ m = 113 pm. A radio frequency has measured a bond length.

**Example 2 — Most populated level at 300 K.** For CO, B̃ = 1.93 cm⁻¹ and k_B T/(hc) = 209 cm⁻¹. Maximizing (2J+1) exp(−B̃J(J+1)/209) gives approximately J_max ≈ √(209/(2 × 1.93)) − 1/2 ≈ 7.4 − 0.5 ≈ 6.9, so J = 7 is most populated. Its energy is B̃ × 7 × 8 = 108 cm⁻¹, about half of k_B T in wavenumber units — degeneracy pushes the peak above the naive equipartition guess. The J = 7 → 8 line near 2 × 1.93 × 8 = 30.9 cm⁻¹ (about 926 GHz) is among the strongest in a room-temperature CO spectrum.

**Example 3 — Isotope shift.** Replacing ¹²C by ¹³C in CO changes μ from 12×16/28 = 6.857 u to 13×16/29 = 7.172 u. B scales as 1/μ, so the J = 0 → 1 frequency scales by 6.857/7.172 = 0.956, moving 115.27 GHz to about 110.2 GHz. The measured ¹³CO line is at 110.20 GHz. The bond length is unchanged; only the mass distribution moved, exactly as Born–Oppenheimer predicts.

## Exercises

1. HCl has B̃ = 10.59 cm⁻¹. Give the wavenumbers and frequencies of the J = 0 → 1 and J = 3 → 4 transitions.
2. From B̃ = 10.59 cm⁻¹ for HCl, compute I and, with μ = (1 × 35/36) u, the bond length. Compare with 127 pm.
3. Estimate θ_rot for HCl and the most populated J at 300 K. How does this differ from CO, and why?
4. A diatomic's rotational lines are spaced by 0.80 cm⁻¹. What is B̃, and is the molecule likely light or heavy? Estimate the J = 0 → 1 frequency in GHz.
5. Why does the rotational heat capacity of H₂ fall toward zero at low temperature, while that of a heavy molecule like I₂ (B̃ ≈ 0.037 cm⁻¹) stays classical down to very low T?
6. CO₂ has no dipole moment but a strong infrared band near 2349 cm⁻¹ with rotational structure. Explain why rotation appears there but not as a pure rotational spectrum.

### Solutions

1. Lines at 2B̃(J+1): J = 0 → 1 at 21.18 cm⁻¹, frequency 21.18 × 29.98 ≈ 635 GHz. J = 3 → 4 at 2 × 10.59 × 4 = 84.7 cm⁻¹, about 2540 GHz (2.54 THz), in the far infrared.
2. B = hc × 1059 m⁻¹ = 6.626 × 10⁻³⁴ × 3.00 × 10⁸ × 1059 ≈ 2.11 × 10⁻²² J. I = ħ²/(2B) = (1.055 × 10⁻³⁴)²/(4.22 × 10⁻²²) ≈ 2.64 × 10⁻⁴⁷ kg·m². μ = 0.972 u = 1.61 × 10⁻²⁷ kg. r = √(I/μ) = √(1.64 × 10⁻²⁰) ≈ 1.28 × 10⁻¹⁰ m = 128 pm, matching the known 127 pm (the small difference is vibrational averaging: B₀ gives r₀, slightly larger than r_e).
3. θ_rot = B/k_B = B̃ × 1.439 K per cm⁻¹ ≈ 10.59 × 1.439 ≈ 15.2 K. J_max ≈ √(209/(2 × 10.59)) − 1/2 ≈ 3.14 − 0.5 ≈ 2.6, so J = 3. HCl's larger B (lighter, smaller I) spaces levels wider, so fewer are populated and the peak sits at lower J than CO's J = 7.
4. Spacing 2B̃ = 0.80 cm⁻¹, so B̃ = 0.40 cm⁻¹: a heavy molecule with large I. The first line is at 0.80 cm⁻¹, frequency 0.80 × 29.98 ≈ 24 GHz, in the microwave band used by radar and satellite links.
5. Rotational levels are spaced by about 2B; when k_B T falls below the spacing, the molecule is frozen in J = 0 and rotation absorbs no heat. For H₂, θ_rot = 88 K, so freeze-out occurs at accessible temperatures. For I₂, θ_rot = 0.037 × 1.439 ≈ 0.053 K, so levels form a continuum at any practical temperature and the classical heat capacity holds.
6. Pure rotational absorption requires a permanent dipole to couple to the radiation field; CO₂ has none by symmetry. In the 2349 cm⁻¹ asymmetric stretch, the vibration itself creates an oscillating dipole, so the vibrational transition is infrared-active, and simultaneous rotational changes (ΔJ = ±1) dress it with P and R branches. Rotation is visible as structure on a vibrational band even when it is invisible alone.

## Essay prompts

1. A single radio line at 115.27 GHz identifies CO across the galaxy and measures its bond length, temperature, and abundance. Trace the chain from rigid-rotor quantization to each of those inferences, noting where corrections (centrifugal distortion, optical depth, isotopologues) enter.
2. H₂, the most abundant molecule, has no pure rotational or vibrational infrared spectrum. Explain why, describe how astronomers detect it anyway, and discuss what this invisibility implies for estimates of the mass of molecular clouds.
