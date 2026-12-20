# Topic 5 — Magnetic Moment, Zeeman Splitting, and Precession

A hospital MRI scanner uses a magnet near 1.5 T or 3 T, roughly 30,000 to 60,000 times Earth's field. It does not photograph anatomy directly. It tips hydrogen nuclear spins, listens to them precessing, and reconstructs an image from frequency and phase. This topic covers the shared physics: energy splitting in a field, precession, and resonance.

## Energy in a magnetic field

A magnetic moment μ in field B has energy:

$$ U = −μ·B $$

Lowest energy has μ aligned with B. For electron spin, μ = −g_s(e/(2m_e))S with g_s ≈ 2, so with B along z:

$$ U = +2μ_B B (S_z/(h/(2π))) $$

Spin up, S_z = +h/(4π): U = +μ_B B. Spin down: U = −μ_B B. Note the inversion: electron spin down is lower energy in a field, because its magnetic moment points up. For a proton, charge positive, moment aligns with spin, so spin up is lower energy. Sign discipline matters when comparing electron resonance with nuclear resonance.

**Zeeman splitting** is this field-induced separation of levels that were degenerate at zero field. For spin-1/2, splitting is:

$$ ΔE = g μ_B B ≈ 2μ_B B for electrons $$

At B = 1.0 T, ΔE = 1.85 × 10⁻²³ J = 1.16 × 10⁻⁴ eV. Compare thermal energy kT at 300 K: k = 1.381 × 10⁻²³ J/K, so kT = 4.14 × 10⁻²¹ J, over 200 times larger. At room temperature in 1 T, electron spin populations differ only slightly: ratio exp(ΔE/kT) ≈ exp(0.0045) ≈ 1.0045. About 0.45% excess in the lower state. Magnetic resonance works with small population differences and sensitive detection, or with cooling and stronger fields.

For orbital states, Topic 1 gave U = m_l μ_B B, splitting μ_B B between adjacent m_l. Spin splitting is twice as large per step because g_s ≈ 2. In atoms with both, patterns combine; Topic 8 handles that.

## Larmor precession

Put spin initially along x, field along z. The state is superposition of up and down, which have different energies. Their relative phase advances at rate ΔE/(h/(2π)) in angular frequency. The Bloch vector rotates around z. This is **Larmor precession**, frequency:

$$ f_L = ΔE/h = g μ_B B/h $$

For electrons, f_L ≈ 28 GHz per tesla. At B = 0.35 T, 9.8 GHz, matching Topic 4. At Earth's field, about 5 × 10⁻⁵ T, electron precession is near 1.4 MHz. Check: 28 × 10⁹ × 5 × 10⁻⁵ = 1.4 × 10⁶ Hz.

Classically, torque μ×B makes a magnetic moment precess like a gyroscope. Quantum expectation values obey the same motion. The Bloch vector precesses; individual measurement outcomes remain discrete. Both statements hold, at different levels of description.

Direction: electron moment precesses opposite to proton moment in same field, due to charge sign. In MRI, hydrogen nuclei, protons, precess at:

$$ f = 42.58 MHz per tesla for protons $$

At 1.5 T: 63.9 MHz, radio frequency. At 3 T: 127.7 MHz. At 7 T research scanners: 298 MHz. The proton moment is μ_p = 1.41 × 10⁻²⁶ J/T, about 658 times smaller than μ_B, which is why nuclear frequencies are MHz while electron frequencies are GHz at same field. **Nuclear magnetic resonance**, NMR, is proton or other nuclei resonance; MRI is NMR with spatial encoding gradients.

## Resonance: tipping the spin

Apply an oscillating field perpendicular to B, at frequency f_L. It drives transitions between up and down efficiently: **magnetic resonance**. Off resonance, effect averages away. On resonance, spin rotates steadily; pulse duration controls tip angle. A **π/2 pulse** tips z-aligned magnetisation into the transverse plane. A **π pulse** inverts it. In qubit language, these are gates; in MRI, pulse sequences.

Estimate: rotating field amplitude B₁ = 1.0 mT for electrons. Tip rate in frequency terms: gμ_B B₁/h = 28 GHz/T × 0.001 T = 28 MHz. Time for π pulse, half a cycle of driven rotation, is about 1/(2 × 28 MHz) ≈ 18 ns. For protons with B₁ = 1.0 mT: 42.58 kHz, π pulse near 12 microseconds. Numbers explain hardware: electron resonance needs fast microwave electronics; NMR uses radio pulses microseconds to milliseconds long.

Resonance line width sets precision. If spins keep phase coherence for time T₂, line width is order 1/(πT₂). Long coherence, narrow line, precise frequency. Atomic clocks exploit related transitions; caesium clocks define the second using hyperfine splitting at 9.19 GHz, spin physics turned into time standard.

## Thermal populations and signal

In thermal equilibrium, lower state population exceeds upper by factor exp(ΔE/kT). For protons at 1.5 T, 300 K: ΔE = h f = 6.626 × 10⁻³⁴ × 63.9 × 10⁶ = 4.23 × 10⁻²⁶ J. ΔE/kT = 4.23 × 10⁻²⁶ / 4.14 × 10⁻²¹ ≈ 1.0 × 10⁻⁵. Excess is about 10 parts per million. A mole of water has about 1.2 × 10²⁴ hydrogen nuclei; excess aligned is near 10¹⁹ spins. Small fraction, huge absolute number: MRI signal exists because Avogadro-scale numbers compensate tiny polarisation.

Cooling or stronger field increases polarisation. Hyperpolarisation methods push far beyond thermal values for specialised imaging. For electron spins in solids at low temperature, polarisation can approach unity, relevant to masers and quantum devices.

Engineering trade: field strength raises frequency, polarisation, and signal, but also cost, magnet size, safety constraints, and radio-frequency heating. A 3 T scanner is not simply twice a 1.5 T scanner in price or siting. Physics sets scaling; budgets decide.

## Relaxation: T1 and T2

Precession does not continue forever. **Longitudinal relaxation**, time T1, returns population difference toward thermal equilibrium as spins exchange energy with surroundings, lattice. **Transverse relaxation**, time T2, destroys phase coherence among precessing spins, so net transverse magnetisation decays even if populations remain. In MRI, T1 and T2 of tissues differ: fat T1 near 250 ms at 1.5 T, muscle near 900 ms, water near 3000 ms; T2 values tens to hundreds of milliseconds. Pulse sequence timing, repetition time and echo time, weights image contrast by these constants, distinguishing tissues with similar proton density. In qubits, T1 is energy relaxation, bit flips toward ground state; T2 is dephasing, phase errors without energy loss. Both limit gate count: operations must finish well within coherence times. Numbers vary enormously: proton T2 in water seconds, electron spin coherence in solids microseconds to milliseconds, superconducting qubit T1 hundreds of microseconds in current devices. Same definitions, different materials physics. When comparing platforms, ask T1, T2, gate time, and operating temperature together; any one number alone misleads.

> **Misconception:** "MRI magnet aligns all hydrogen spins like iron filings, then reads them." Alignment excess is about 10 parts per million at 1.5 T. The rest cancel. Signal comes from coherent precession of the small excess after a resonant pulse, detected as induced voltage in a coil. Without resonance pulses and phase coherence, there is no image.

## Worked examples

**Example 1 — electron splitting and temperature.** At what temperature is kT equal to electron Zeeman splitting at B = 1.0 T? ΔE = 1.85 × 10⁻²³ J. T = ΔE/k = 1.85 × 10⁻²³ / 1.381 × 10⁻²³ = 1.34 K. Below roughly 1 K, thermal energy no longer swamps 1 T electron splitting; polarisation becomes large. This is why spin-qubit experiments often run in dilution refrigerators near 0.01 K, though other noise sources also force cooling.

**Example 2 — proton MRI numbers.** Scanner B = 3.0 T. Frequency: 42.58 × 3.0 = 127.7 MHz. Wavelength in vacuum: c/f = 3.00 × 10⁸ / 1.277 × 10⁸ = 2.35 m. In tissue, shorter, order tens of centimetres, comparable to body size, so radio-frequency field uniformity is a real design problem at high field. Photon energy: hf = 8.46 × 10⁻²⁶ J = 5.3 × 10⁻⁷ eV, utterly non-ionising. MRI risk is magnet forces, heating, and implants, not radiation damage.

**Example 3 — precession phase.** Electron spin along x in B = 0.10 T. After 1.0 ns, what angle has Bloch vector precessed? f_L = 28 GHz/T × 0.10 = 2.8 GHz. Cycles in 1.0 ns: 2.8. Angle: 2.8 × 360° = 1008°, equivalent to 288° after removing full turns. Fast: nanosecond timing errors are large phase errors. Control electronics must be precise accordingly.

## Calculation exercises

1. Electron spin splitting at B = 0.50 T: ΔE in J, eV, and f_L in GHz.
2. Proton frequency at B = 0.50 T, 1.5 T, and 7.0 T.
3. Ratio of lower to upper electron populations at B = 1.0 T, T = 300 K, and at T = 4 K.
4. Proton polarisation excess fraction at 3.0 T, 300 K, using ΔE/kT approximation.
5. B₁ = 0.50 mT proton pulse: estimate π pulse duration.
6. Electron spin in Earth's field 5 × 10⁻⁵ T: f_L. Proton in same field: f. Comment on geomagnetic sensing.
7. A resonance line has coherence time T₂ = 1.0 ms. Estimate line width in Hz.
8. Orbital Zeeman adjacent splitting at B = 2.0 T in J and frequency equivalent. Compare electron spin splitting at same field.

## Essay prompts

1. Why are electron resonance frequencies about 658 times proton frequencies at same field? Trace to masses and moments.
2. MRI signal is tiny polarisation times huge spin count. Explain both factors with numbers at 1.5 T.
3. Precession is classical-looking, measurement is discrete. Reconcile the two descriptions without contradiction.

## Solutions

1. ΔE = 2μ_B B = 9.27 × 10⁻²⁴ J = 5.79 × 10⁻⁵ eV. f_L = 14 GHz.
2. 21.3 MHz, 63.9 MHz, 298 MHz.
3. ΔE/kT at 300 K: 1.85 × 10⁻²³ / 4.14 × 10⁻²¹ = 0.00447, ratio exp(0.00447) = 1.0045. At 4 K, kT = 5.52 × 10⁻²³ J, ratio exponent 0.335, ratio = 1.40. Forty percent excess ratio, substantial polarisation.
4. ΔE = hf, f = 127.7 MHz, ΔE = 8.46 × 10⁻²⁶ J. ΔE/kT = 2.04 × 10⁻⁵. Excess fraction about 20 parts per million.
5. Driven frequency scale 42.58 MHz/T × 0.0005 T = 21.3 kHz. π pulse about 1/(2 × 21.3 kHz) = 23 microseconds.
6. Electron: 1.4 MHz. Proton: 42.58 MHz/T × 5 × 10⁻⁵ = 2.13 kHz. Both measurable; biological magnetoreception proposals often invoke electron spin chemistry, radical pairs, because chemistry can respond at these scales.
7. Width order 1/(π × 0.001) ≈ 318 Hz.
8. Orbital adjacent: μ_B B = 1.85 × 10⁻²³ J, frequency 28 GHz. Electron spin splitting: 2μ_B B = 3.71 × 10⁻²³ J, 56 GHz. Factor two from g_s.

## Summary

Magnetic energy U = −μ·B gives Zeeman splitting ΔE = gμ_B B for electron spin, 28 GHz/T, with spin down lower for electrons. Superpositions precess at Larmor frequency f_L = ΔE/h. Protons resonate at 42.58 MHz/T, basis of NMR and MRI, with thermal polarisation only parts per million at clinical fields. Resonant perpendicular pulses tip spins by controlled angles.

**What you can now do:** compute splittings, frequencies, populations, pulse durations, and distinguish electron from nuclear resonance scales.

Forward link: Topic 6 combines two angular momenta, where total spin can be 0 or 1 and states entangle, a step beyond single-particle description.
