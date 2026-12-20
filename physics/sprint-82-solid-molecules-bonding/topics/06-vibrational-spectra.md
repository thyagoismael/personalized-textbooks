# Topic 6 — Vibrational Spectra: Bonds as Springs

Every chemical bond vibrates. Stretch a C–H bond and it oscillates about 90 trillion times per second; the infrared spectrum of a molecule is the record of those oscillations, each functional group absorbing at its characteristic frequency like a fingerprint. Vibrational spectroscopy — infrared absorption and Raman scattering — is the workhorse of analytical chemistry precisely because frequencies report bond stiffness and atomic masses in a predictable way: stiff bonds and light atoms vibrate fast, weak bonds and heavy atoms slowly. The same vibrations carry zero-point energy that never freezes out, govern isotope effects in reaction rates, and, in CO₂ and water, absorb the infrared radiation that keeps Earth warm.

## The harmonic oscillator and its corrections

Near its minimum the potential curve is parabolic, so a diatomic molecule vibrates like a mass on a spring: frequency ν = (1/2π)√(k/μ), or in wavenumbers ν̃ = ν/c. Quantum levels are equally spaced,

$$ E_v = (v + 1/2) hν,  v = 0, 1, 2, … $$

with zero-point energy (1/2)hν in the ground state. Typical wavenumbers: H₂ 4401 cm⁻¹ (the harmonic constant ω_e; the observed fundamental is 4161 cm⁻¹), HCl ω_e = 2991 cm⁻¹, CO ω_e = 2170 cm⁻¹, C–H stretches near 3000 cm⁻¹, C=C near 1650 cm⁻¹, C–C near 1000 cm⁻¹. In energy terms 1000 cm⁻¹ is 0.124 eV, so vibrational quanta are about a hundred times rotational quanta and about ten times k_B T at room temperature (209 cm⁻¹): most molecules sit in v = 0, and vibrational heat capacity is largely frozen out at 300 K.

Real bonds are anharmonic: the Morse curve softens at large stretch, so levels converge as v rises toward dissociation. The standard expansion is E_v/(hc) = ω_e(v + 1/2) − ω_e x_e (v + 1/2)², with the anharmonicity constant ω_e x_e typically 0.5–2 percent of ω_e. For HCl, ω_e = 2991 cm⁻¹ and ω_e x_e = 52.8 cm⁻¹, so the fundamental (v = 0 → 1) appears at ω_e − 2ω_e x_e = 2991 − 106 = 2885 cm⁻¹, matching observation, and the first overtone (0 → 2), forbidden in the harmonic approximation but weakly allowed by anharmonicity, appears near 5668 cm⁻¹. Counting levels to dissociation gives an estimate of D₀: a Morse oscillator with these constants holds about ω_e/(2ω_e x_e) ≈ 28 bound levels for HCl.

Selection rules: in the harmonic approximation Δv = ±1. Infrared absorption additionally requires the vibration to change the dipole moment. HCl and CO absorb strongly; H₂, N₂, and O₂ do not absorb infrared in their fundamental at all. Raman scattering requires a changing polarizability instead, so homonuclear diatomics are Raman-active: H₂'s Raman line at 4161 cm⁻¹ is how its vibration is observed. The two techniques are complementary, and for centrosymmetric molecules a mode is either infrared-active or Raman-active, never both — the mutual exclusion rule, a sharp symmetry test.

## Normal modes of polyatomic molecules

A molecule of N atoms has 3N degrees of freedom; removing translation (3) and rotation (3, or 2 for linear) leaves 3N − 6 vibrational **normal modes** (3N − 5 for linear molecules), each a collective motion at a single frequency. Water (N = 3, bent) has three modes: symmetric stretch 3657 cm⁻¹, bend 1595 cm⁻¹, asymmetric stretch 3756 cm⁻¹, all infrared-active. Carbon dioxide (N = 3, linear) has four modes counting the doubly degenerate bend: symmetric stretch about 1333 cm⁻¹ (Raman only, no dipole change), bend 667 cm⁻¹ (infrared, doubly degenerate), asymmetric stretch 2349 cm⁻¹ (strongly infrared). Methane has nine modes. Stretches lie higher than bends, because bending a bond is easier than stretching it; X–H stretches top the scale because hydrogen is light.

These frequencies are fingerprints: a carbonyl C=O stretch near 1715 cm⁻¹, an O–H stretch near 3400 cm⁻¹ (broadened and shifted by hydrogen bonding), a C≡N stretch near 2250 cm⁻¹ announce their functional groups regardless of the rest of the molecule. Isotopic substitution shifts frequencies by the reduced-mass ratio, ν ∝ 1/√μ, which both confirms assignments and produces kinetic isotope effects: C–D bonds, with lower zero-point energy, break more slowly than C–H bonds, often by a factor of several at room temperature.

Vibration and rotation combine into **vibration–rotation bands**: each vibrational transition carries rotational P (ΔJ = −1) and R (ΔJ = +1) branches, a comb of lines around the band centre. The HCl fundamental near 2885 cm⁻¹ shows this structure beautifully, with line spacing near 21 cm⁻¹ set by B̃, and an intensity envelope peaking at the J most populated at the gas temperature — thermometer and structure probe in one spectrum.

## Zero-point energy and its consequences

The (1/2)hν that remains at v = 0 is not bookkeeping. It makes D₀ smaller than D_e (Topic 1), it expands bond lengths slightly beyond r_e, and it differs between isotopologues: D₂ has lower zero-point energy than H₂ and is therefore more strongly bound, by about 0.08 eV. In liquid helium, zero-point motion is so large that helium refuses to solidify at atmospheric pressure even at absolute zero. In chemistry, zero-point differences between reactants and transition states drive kinetic isotope effects and equilibrium isotope fractionation, the basis of much geochemistry. A bond is never still; the ground state is a compromise between potential energy, favouring the minimum, and kinetic energy, favouring spread — the uncertainty principle in molecular dress.

> **Misconception:** Infrared absorption heats molecules by shaking bonds at resonance like a driven swing, and any vibrating bond absorbs. Absorption is a quantum transition between levels, requiring both the right photon energy and a changing dipole moment; N₂ vibrates vigorously yet is transparent in the infrared, which is fortunate for Earth's climate balance, since the atmosphere is mostly N₂ and O₂. A second error is that vibrational levels are equally spaced all the way to dissociation. Anharmonicity crowds them together; a harmonic model predicts infinitely many bound levels and no dissociation at all, which is why the Morse correction is essential, not decorative.

## Worked examples

**Example 1 — Force constant of CO.** With ω_e = 2170 cm⁻¹, ν = c × 217000 m⁻¹ = 6.51 × 10¹³ Hz, and ω = 2πν = 4.09 × 10¹⁴ rad/s. The reduced mass is μ = 6.86 u = 1.139 × 10⁻²⁶ kg. Then k = μω² = 1.139 × 10⁻²⁶ × (4.09 × 10¹⁴)² ≈ 1.139 × 10⁻²⁶ × 1.67 × 10³⁰ ≈ 1900 N/m. For comparison, HCl gives about 512 N/m and H₂ about 571 N/m: the triple-bonded CO is more than three times as stiff as a typical single bond, a spring constant comparable to a macroscopic stiff spring, at molecular scale.

**Example 2 — Isotope shift in HCl/DCl.** μ(HCl) = 35/36 u ≈ 0.972 u; μ(DCl) = 2×35/37 ≈ 1.892 u. Frequencies scale as 1/√μ, so ν̃(DCl) = 2991 × √(0.972/1.892) = 2991 × 0.717 ≈ 2144 cm⁻¹. The observed DCl fundamental is near 2091 cm⁻¹ (anharmonicity also shrinks with mass). Substituting deuterium drops an X–H stretch by roughly a factor of √2, moving it into a clear spectral window — a standard trick for identifying hydrogen modes.

**Example 3 — Thermal population of a vibrational level.** For CO, the vibrational quantum is hc × 2170 cm⁻¹, equivalent to a temperature of 2170 × 1.439 ≈ 3123 K. At 300 K the fraction in v = 1 is about exp(−3123/300) = exp(−10.4) ≈ 3 × 10⁻⁵. Essentially every CO molecule is in its vibrational ground state at room temperature; hot bands (transitions starting from v = 1) are negligible until temperatures of order 1000 K. For the CO₂ bend at 667 cm⁻¹ (equivalent to 960 K), the v = 1 fraction at 300 K is exp(−3.2) ≈ 0.04 — small but climatically relevant, since this mode absorbs Earth's thermal infrared near 15 μm.

## Exercises

1. A C–C single bond vibrates near 1000 cm⁻¹ and C=C near 1650 cm⁻¹. Estimate the ratio of force constants, assuming similar reduced masses, and compare with bond energies 348 and 614 kJ/mol.
2. Compute the zero-point energy of HCl in eV and kJ/mol from ω_e = 2991 cm⁻¹. Compare with its dissociation energy D₀ = 432 kJ/mol.
3. How many normal modes do NH₃, CH₄, and C₂H₂ have? Which are linear?
4. The O–H stretch is near 3657 cm⁻¹ in water vapour but appears as a broad band near 3400 cm⁻¹ in liquid water. What does the shift and broadening indicate?
5. Estimate the number of bound vibrational levels of H₂ given ω_e = 4401 cm⁻¹ and ω_e x_e = 121 cm⁻¹. Check consistency with D_e = 4.75 eV using the Morse relation D_e ≈ ω_e²/(4ω_e x_e) in wavenumbers.
6. Why are the symmetric stretch of CO₂ Raman-active but infrared-inactive, while the asymmetric stretch shows the opposite behaviour?

### Solutions

1. k ∝ ν̃², so k(C=C)/k(C–C) ≈ (1650/1000)² ≈ 2.72. The bond-energy ratio is 614/348 ≈ 1.76. Stiffness rises faster than depth: the double bond's well is much narrower as well as deeper, consistent with its shorter length.
2. Zero-point energy = (1/2)hcω_e = 0.5 × 2991 cm⁻¹ × 0.124 meV per cm⁻¹ ≈ 185 meV = 0.185 eV, or 0.185 × 96.5 ≈ 17.9 kJ/mol. That is about 4 percent of D₀ = 432 kJ/mol — small for HCl, but for H₂ the zero-point energy is 0.27 eV against D₀ = 4.48 eV, about 6 percent, and isotope effects scale accordingly.
3. NH₃: N = 4, nonlinear, 3(4) − 6 = 6 modes. CH₄: N = 5, 15 − 6 = 9 modes. C₂H₂: N = 4, linear, 3(4) − 5 = 7 modes (two bends doubly degenerate). Only acetylene is linear.
4. Hydrogen bonding in the liquid pulls on the H atom, weakening and lengthening the O–H bond, which lowers its force constant and frequency. The breadth reflects the distribution of hydrogen-bond geometries in the liquid, each with a slightly different frequency — the band is an inhomogeneous average over environments, and its position is a standard measure of hydrogen-bond strength.
5. Levels number about ω_e/(2ω_e x_e) = 4401/242 ≈ 18, so v = 0 to about 17; H₂ indeed has 15 bound vibrational levels (the Morse estimate is rough). D_e in wavenumbers: ω_e²/(4ω_e x_e) = 4401²/(484) ≈ 40,000 cm⁻¹. Converting, 40,000 × 0.124 meV ≈ 4.96 eV, close to the true D_e = 4.75 eV. Two spectroscopic constants predict the dissociation energy to a few percent.
6. In the symmetric stretch both C=O bonds lengthen together; the molecule keeps its centre of symmetry and zero dipole throughout, so no infrared absorption, but the polarizability changes, giving Raman activity. In the asymmetric stretch one bond lengthens as the other shortens, creating an oscillating dipole — strongly infrared-active — while the polarizability change cancels to first order. Symmetry dictates the spectroscopy.

## Essay prompts

1. CO₂ and H₂O are greenhouse gases; N₂ and O₂ are not. Explain from selection rules and mode frequencies why, identifying the specific bands that absorb Earth's outgoing infrared and estimating their photon energies against the 288 K thermal spectrum.
2. Zero-point energy is sometimes called a quantum nuisance. Argue instead that it is measurable and consequential, using D₀ versus D_e, isotope effects, and liquid helium, and explain its origin in the uncertainty principle.
