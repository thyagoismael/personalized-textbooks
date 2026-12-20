# Topic 7 — Molecular Vibration: Where the Parabola Ends

An infrared spectrometer in a fuel laboratory measures ethanol content in Brazilian gasoline blends by absorption near 9.5 μm, a carbon-oxygen stretch. The instrument works because molecular bonds vibrate at characteristic frequencies, quantised as this sprint describes, but not exactly harmonic. This topic applies the oscillator to real molecules: many vibrational modes per molecule, anharmonic corrections that shift levels, isotope shifts, and what spectra actually measure.

## From one bond to many modes

A diatomic molecule has one vibrational mode, the bond stretch, reduced mass μ, frequency f = (1/(2π))√(k/μ). A molecule with N atoms has 3N coordinates. Subtract 3 translations and 3 rotations (2 for linear molecules) and the remainder are **vibrational normal modes**: collective motions where all atoms oscillate at one frequency with fixed relative amplitudes. Water, N = 3, nonlinear: 3 modes, symmetric stretch 3,657 cm⁻¹, bend 1,595 cm⁻¹, asymmetric stretch 3,756 cm⁻¹, in **wavenumber** units, frequency divided by c, expressed per centimetre. Spectroscopists use wavenumber because it is proportional to energy and gives convenient numbers: 1,000 cm⁻¹ corresponds to f = 3.0 × 10¹³ Hz and h f ≈ 0.124 eV.

Each normal mode is, to first approximation, an independent harmonic oscillator with its own frequency and ladder. Total vibrational energy is the sum over modes of (n_i + 1/2) h f_i. Carbon dioxide, linear, N = 3: 4 modes counting degeneracy, symmetric stretch 1,388 cm⁻¹, bend 667 cm⁻¹ doubly degenerate (two perpendicular bending planes), asymmetric stretch 2,349 cm⁻¹. The bend and asymmetric stretch change the dipole moment, so they absorb infrared strongly. That absorption, at wavelengths near 15 μm and 4.3 μm where Earth radiates heat, is the molecular basis of CO₂ as a greenhouse gas. The symmetric stretch does not change dipole moment; it is infrared-inactive but Raman-active, Topic 6's operator distinction in action.

Mode frequencies encode structure. Heavy atoms and weak bonds give low f; hydrogen stretches give the highest, near 3,600 cm⁻¹. Fingerprint region below 1,500 cm⁻¹ contains bends and skeletal modes unique to each molecule. Identifying a substance by infrared spectrum is reading its oscillator frequencies.

## Anharmonicity: the Morse potential

Real bonds break. The parabola rises forever; a real potential flattens to the **dissociation energy** D_e at large stretch and rises steeply at compression. The **Morse potential** captures this shape:

$$ U(x) = D_e (1 − exp(−a x))² $$

Near x = 0 it expands to a parabola with k = 2 D_e a². Its exact quantum levels are:

$$ E_n = h f (n + 1/2) − (h f)²/(4 D_e) (n + 1/2)² $$

Spacing decreases linearly with n: ΔE from n to n + 1 is h f − ((h f)²/(2 D_e))(n + 1). Levels crowd together and end at dissociation; a real bond holds finitely many vibrational states, unlike the parabola's infinite ladder. Spectroscopists write levels in wavenumbers with constants ω̃_e and ω̃_e x_e: G(n) = ω̃_e (n + 1/2) − ω̃_e x_e (n + 1/2)². For HCl, ω̃_e = 2,991 cm⁻¹ and ω̃_e x_e = 52.8 cm⁻¹. Fundamental transition n = 0 → 1: 2,991 − 2 × 52.8 = 2,885 cm⁻¹, the observed line used throughout this sprint. First overtone n = 0 → 2: 2 × 2,991 − 6 × 52.8 = 5,665 cm⁻¹, noticeably less than twice the fundamental, 5,771 cm⁻¹. That shortfall measures anharmonicity directly from a spectrum.

Estimate bound states: spacing reaches zero near n + 1/2 ≈ ω̃_e/(2 ω̃_e x_e) = 2,991/105.6 ≈ 28. So HCl holds about 28 vibrational levels. Check energy: D_e from constants, ω̃_e²/(4 ω̃_e x_e) = 2,991²/(211) ≈ 42,400 cm⁻¹ ≈ 5.26 eV, somewhat above the true well depth near 4.6 eV; Morse is a model, good near the bottom, approximate at dissociation. Stating model error is part of using it.

## Isotopes, temperature, and zero-point chemistry

Frequency scales as 1/√μ. Replace H with D in HCl: μ roughly doubles, f falls by √2, fundamental moves from 2,885 to about 2,090 cm⁻¹, observed for DCl. Isotope shifts identify which atoms move in a mode and are used in reaction-mechanism studies and in astrochemistry, where deuterated molecules trace cold interstellar chemistry.

Thermal population follows Topic 2. A mode at 1,000 cm⁻¹ has h f/k_B ≈ 1,440 K. At 300 K, ⟨n⟩ ≈ exp(−4.8) ≈ 0.008. Nearly all molecules sit in n = 0, absorption starts from the ground state, and spectra are clean. Low-frequency modes in large molecules, 100 cm⁻¹, have h f/k_B ≈ 144 K and are thermally populated at room temperature, complicating spectra and contributing to heat capacity. Heat capacity itself counts modes as they unfreeze with temperature; Einstein's model, Topic 8, is this counting applied to solids.

Zero-point energy sums over modes: (1/2) Σ h f_i. For water, modes sum to 3,657 + 1,595 + 3,756 = 9,008 cm⁻¹, half is 4,504 cm⁻¹ ≈ 0.56 eV per molecule. Reaction energies computed from potential surfaces must add zero-point differences between reactants and products; ignoring them introduces errors of tenths of an eV, larger than many catalytic effects being predicted. Computational chemistry includes this correction routinely. It is Topic 3 with a sum sign.

> **Misconception:** "Anharmonicity is a small correction, so the harmonic model is basically exact for molecules." Wrong at the precision spectroscopy works. The HCl fundamental shifts 3.5% from the harmonic value, overtones shift more, level count is finite not infinite, and dissociation is entirely anharmonic physics. Harmonic is the correct starting point and the wrong finishing point.

## Worked examples

**Example 1 — wavenumber conversion.** A mode at 1,700 cm⁻¹, typical carbon-oxygen double bond stretch. f = c × 170,000 m⁻¹ = 5.1 × 10¹³ Hz. h f = 6.626 × 10⁻³⁴ × 5.1 × 10¹³ ≈ 3.38 × 10⁻²⁰ J ≈ 0.211 eV. Wavelength 5.9 μm. Temperature scale h f/k_B ≈ 2,450 K: frozen at room temperature.

**Example 2 — overtone shortfall.** Using HCl constants above, predict n = 1 → 2 hot band: ω̃_e − 4 ω̃_e x_e = 2,991 − 211 = 2,780 cm⁻¹, below the fundamental. In a hot gas, population in n = 1 produces absorption there. Its intensity relative to the fundamental measures temperature, a technique used in combustion diagnostics: ratio of hot band to fundamental gives ⟨n⟩, hence T.

**Example 3 — mode counting.** Ethanol, C₂H₆O, N = 9 atoms, nonlinear: 3 × 9 − 6 = 21 vibrational modes. Each is an oscillator; the infrared spectrum is their combined fingerprint, which is why ethanol in fuel is measurable optically without separating the mixture.

## Calculation exercises

1. Convert 2,349 cm⁻¹ (CO₂ asymmetric stretch) to frequency, wavelength, and h f in eV.
2. A molecule has N = 6 atoms, nonlinear. How many vibrational modes? If linear?
3. Using HCl constants, compute G(0), G(1), G(2) in cm⁻¹ and the two transition wavenumbers.
4. Estimate number of bound vibrational levels for a bond with ω̃_e = 2,000 cm⁻¹, ω̃_e x_e = 20 cm⁻¹. Estimate D_e in eV from Morse formula.
5. A C-H stretch is 3,000 cm⁻¹. Estimate C-D stretch frequency using reduced masses: C = 12 u, H = 1 u, D = 2 u.
6. Mode at 500 cm⁻¹ at T = 300 K: compute h f/k_B and ⟨n⟩. At 1,000 K?
7. Sum zero-point energy for CO₂ modes 1,388, 667, 667, 2,349 cm⁻¹. Convert to eV. Use 1 eV = 8,066 cm⁻¹.
8. A hot-band to fundamental intensity ratio suggests n = 1 population is 2% of n = 0 for a 2,885 cm⁻¹ mode. Estimate gas temperature from Boltzmann factor exp(−h f/(k_B T)) = 0.02.

## Essay prompts

1. CO₂ symmetric stretch is infrared-inactive, asymmetric stretch strongly active. Explain with dipole moment and selection rules, and why this matters for greenhouse absorption and for Raman analysis of gas mixtures.
2. Morse levels crowd and terminate. Explain physically why spacing falls, how a spectrum reveals D_e, and where the Morse model misleads for HCl.
3. Zero-point sums reach tenths of an eV and change predicted reaction energies. Explain why a reaction breaking a C-H bond is slower for C-D, quantitatively, and why this is evidence about the transition state.

## Solutions

1. f = 3.00 × 10⁸ × 234,900 ≈ 7.05 × 10¹³ Hz. λ = 1/234,900 m ≈ 4.26 μm. h f ≈ 4.67 × 10⁻²⁰ J ≈ 0.292 eV.
2. Nonlinear: 3 × 6 − 6 = 12 modes. Linear: 3 × 6 − 5 = 13 modes.
3. G(0) = 2,991 × 0.5 − 52.8 × 0.25 = 1,495.5 − 13.2 = 1,482 cm⁻¹. G(1) = 4,486.5 − 118.8 = 4,368 cm⁻¹. G(2) = 7,477.5 − 330 = 7,148 cm⁻¹. Transitions: 2,886 and 2,780 cm⁻¹, matching Examples.
4. Levels end near n + 1/2 = 2,000/40 = 50, about 50 levels. D_e ≈ ω̃_e²/(4 ω̃_e x_e) = 4,000,000/80 = 50,000 cm⁻¹ ≈ 6.2 eV.
5. μ_CH = 12/13 ≈ 0.923 u. μ_CD = 24/14 ≈ 1.714 u. f ratio √(0.923/1.714) ≈ 0.734. C-D near 2,200 cm⁻¹. Observed values are close; anharmonicity shifts both.
6. h f/k_B: 500 cm⁻¹ × 1.44 K per cm⁻¹ ≈ 720 K. At 300 K, ⟨n⟩ = 1/(exp(2.4) − 1) ≈ 0.10. At 1,000 K, ratio 0.72, ⟨n⟩ = 1/(exp(0.72) − 1) ≈ 0.95. Mode activates across this range.
7. Sum = 5,071 cm⁻¹, half = 2,536 cm⁻¹, divide 8,066: 0.314 eV.
8. h f/k_B = 2,885 × 1.44 ≈ 4,154 K. exp(−4,154/T) = 0.02 gives 4,154/T = ln 50 ≈ 3.91, T ≈ 1,060 K. Combustion temperature from a spectrum, no probe inserted.

## Summary

Molecules are collections of normal-mode oscillators, 3N − 6 or 3N − 5 of them, each with its own ladder. Infrared activity depends on dipole change; Raman on polarisability. Anharmonicity, modelled by the Morse potential, crowds levels, shifts overtones, and terminates the ladder at dissociation. Isotope shifts scale as 1/√μ, thermal population by h f against k_B T, and zero-point sums shift reaction energies by tenths of an eV.

**What you can now do:** convert wavenumber, frequency, wavelength, and energy; count modes; use spectroscopic constants to predict fundamentals, overtones, and hot bands; and estimate isotope and temperature effects.

Forward link: Topic 8 removes the atoms entirely. Field modes and crystal vibrations are oscillators too, and their quanta, photons and phonons, carry the same ladder into optics and solids.
