# Topic 2 — Quantised Energy Levels: The Ladder

Heat a gas of hydrogen chloride and shine infrared light through it. The gas absorbs strongly near one frequency, about 8.6 × 10¹³ Hz, and weakly elsewhere. It does not absorb a little at every frequency, as a classical vibrating bond would if it could take any energy. It takes energy in one specific lump. That lump is the subject of this topic: the quantum harmonic oscillator accepts energy only in steps of h f, where h = 6.626 × 10⁻³⁴ J·s is Planck's constant and f is the classical oscillation frequency from Topic 1.

## The Schrödinger equation for the parabola

From PHYS-061, a particle of mass m in potential U(x) obeys the time-independent Schrödinger equation:

$$ −((h/(2π))²/(2m)) d²ψ/dx² + U(x) ψ = E ψ $$

Here ψ(x) is the **wavefunction**, E is the total energy, and h/(2π) = 1.055 × 10⁻³⁴ J·s is the constant that appears whenever angular frequency or angular momentum is involved. For the oscillator, U(x) = (1/2) m ω² x², so:

$$ −((h/(2π))²/(2m)) d²ψ/dx² + (1/2) m ω² x² ψ = E ψ $$

A physically acceptable ψ must be **normalisable**: the total probability ∫_{−∞}^{∞} |ψ|² dx must equal 1, so ψ must decay to zero far from the origin. It must also be continuous with continuous slope. Those requirements look mild. They are not. For most values of E, every solution of the equation grows without bound at large |x| and cannot be normalised. Only for special values of E does a decaying solution exist. Those special values are the allowed energies. This is the same mechanism as the potential wells of PHYS-062, boundary conditions selecting energies, except here the walls are not hard; the rising parabola itself confines the particle.

Solving the equation, by series methods or by the ladder operators of Topic 4, gives the **quantised energy levels**:

$$ E_n = (n + 1/2) (h/(2π)) ω = (n + 1/2) h f,   n = 0, 1, 2, … $$

The integer n is the **quantum number**. It counts excitations above the lowest state. The spacing between neighbouring levels is constant:

$$ ΔE = E_{n+1} − E_n = h f = (h/(2π)) ω $$

Unit check: h f has units (J·s)(1/s) = J. Correct. Limiting check: as h → 0, spacing vanishes and the ladder becomes the classical continuum. Classical physics is the small-h limit, not a separate theory.

## Contrast with the infinite well

In PHYS-062 the infinite square well gave E_n proportional to n², with spacing growing as n grows. The oscillator gives spacing constant. The difference is the shape of confinement. Hard walls force shorter wavelengths as energy rises, and energy goes as 1/λ². The parabola widens as energy rises: a higher state reaches farther out, to larger turning points, exactly compensating so that each added quantum costs the same energy. Equal spacing is why a molecule absorbs at one vibrational frequency rather than a spread, and why a laser cavity mode, also an oscillator, exchanges energy with atoms in identical photons.

Note also where counting starts. The well started at n = 1. The oscillator starts at n = 0, and E₀ = (1/2) h f, not zero. That half-step is **zero-point energy**, the subject of Topic 3. For now, register the arithmetic: levels sit at (1/2) h f, (3/2) h f, (5/2) h f, and so on. No state has energy h f or 2 h f exactly. Transitions between levels, however, change energy by whole multiples of h f.

## Transitions and photons

When the oscillator drops from level n to level n − 1, it emits a **photon**, a quantum of electromagnetic energy, with energy h f_photon = ΔE = h f. So f_photon = f: the emitted light has exactly the classical oscillation frequency. When it absorbs a photon of frequency f, it climbs one rung. This is why the HCl absorption line sits at the classical bond frequency computed in Topic 1. Classical frequency, quantum steps.

Topic 6 shows that, for the ideal oscillator, only single-step transitions, Δn = ±1, are allowed when light couples through the position x. Real molecules show weak overtones at 2f, 3f because real bonds are anharmonic. The strength of the fundamental line and weakness of overtones is direct evidence for the parabola-plus-corrections picture.

## How big is one step?

Everything depends on f. For the bench spring of Topic 1, f ≈ 3.2 Hz, so h f ≈ 2.1 × 10⁻³³ J. Its oscillation energy was 0.25 J, corresponding to n ≈ 0.25/(2.1 × 10⁻³³) ≈ 1.2 × 10³². The ladder rungs are so fine relative to the energy that the motion is classical for all practical purposes. Nobody will ever count quanta of a workshop spring, and nothing in engineering at that scale needs them.

For HCl, f ≈ 8.6 × 10¹³ Hz, so h f ≈ 5.7 × 10⁻²⁰ J ≈ 0.36 eV. Compare thermal energy at 300 K: k_B T, with Boltzmann's constant k_B = 1.381 × 10⁻²³ J/K, is 4.14 × 10⁻²¹ J ≈ 0.026 eV. One vibrational step costs about 14 times the typical thermal energy. So at room temperature almost every HCl molecule sits in n = 0, and vibration is frozen out. This is why the heat capacity of diatomic gases at room temperature counts translation and rotation but not vibration. The ladder spacing versus k_B T decides which motions are thermally active. That single comparison, h f against k_B T, runs through this whole sprint.

For a trapped ion oscillating at f = 1.0 MHz in an electromagnetic trap, h f ≈ 6.6 × 10⁻²⁸ J, equivalent to a temperature h f/k_B ≈ 4.8 × 10⁻⁵ K, about 48 microkelvin. Laser cooling reaches such temperatures, and experiments then add or remove single motional quanta on demand. The same ladder, scaled by frequency, spans workshop springs, molecules, and quantum computers.

## Thermal occupation

In thermal equilibrium at temperature T, the probability of level n is proportional to the **Boltzmann factor** exp(−E_n/(k_B T)). Because levels are equally spaced, the mean occupation number has a closed form, the **Planck distribution**:

$$ ⟨n⟩ = 1/(exp(h f/(k_B T)) − 1) $$

Check limits. When k_B T is much larger than h f, exp of a small number is about 1 + h f/(k_B T), so ⟨n⟩ ≈ k_B T/(h f), and mean energy ⟨E⟩ ≈ k_B T plus the zero-point half-step. That is classical equipartition: (1/2) k_B T in kinetic, (1/2) k_B T in potential. When k_B T is much smaller than h f, ⟨n⟩ ≈ exp(−h f/(k_B T)), exponentially small: frozen out, as with HCl at 300 K, where exp(−14) ≈ 8 × 10⁻⁷.

Planck introduced exactly this ladder in 1900 for oscillators in a hot cavity wall, reluctantly, to fit blackbody radiation. Einstein applied it to solid vibrations in 1907 and explained falling heat capacities at low temperature. The oscillator ladder is not a textbook invention. It is where quantum theory started.

> **Misconception:** "Quantised means energy comes in lumps of one fixed size, like coins." Wrong. The lump size h f depends on the oscillator's frequency. A 3 Hz spring has lumps of 10⁻³³ J; an HCl bond has lumps of 10⁻¹⁹ J. What is universal is h, the conversion factor between frequency and energy step, not the step itself.

## Worked examples

**Example 1 — HCl ladder.** f = 8.64 × 10¹³ Hz. Step h f = (6.626 × 10⁻³⁴)(8.64 × 10¹³) ≈ 5.73 × 10⁻²⁰ J. In electron-volts, divide by 1.602 × 10⁻¹⁹ J/eV: 0.357 eV. Levels: E₀ = 0.179 eV, E₁ = 0.536 eV, E₂ = 0.893 eV. Photon for n = 1 → 0: 0.357 eV, wavelength λ = c/f = (3.00 × 10⁸)/(8.64 × 10¹³) ≈ 3.47 × 10⁻⁶ m, mid-infrared. Magnitude check: visible photons are 1.7 to 3.1 eV, so 0.36 eV being infrared is right.

**Example 2 — freezing temperature.** Define T* = h f/k_B, the temperature where thermal energy matches one step. For HCl: T* = 5.73 × 10⁻²⁰/1.381 × 10⁻²³ ≈ 4,150 K. Room temperature is far below, vibration frozen. For a soft mode in a crystal at f = 1.0 × 10¹² Hz, T* ≈ 48 K. At 300 K that mode is classical, ⟨n⟩ ≈ k_B T/(h f) ≈ 6.2. Same formula, opposite regimes, decided by one ratio.

**Example 3 — counting quanta in a tuning fork.** A 440 Hz tuning fork with vibration energy 1.0 × 10⁻⁶ J. Step h f ≈ 2.9 × 10⁻³¹ J. n ≈ 10⁻⁶/(2.9 × 10⁻³¹) ≈ 3.4 × 10²⁴. Losing one quantum changes the energy by one part in 10²⁴. The fork's decay sounds continuous because it is, at any measurable precision. Quantum steps are real and irrelevant here, both at once. Knowing which regime you are in is the engineering skill.

## Calculation exercises

1. An oscillator has f = 5.0 × 10¹³ Hz. Find h f in joules and eV, and E₀, E₁, E₃.
2. A molecular vibration absorbs at wavelength 6.0 μm. Find f, h f in eV, and T* = h f/k_B.
3. An oscillator has level spacing 0.10 eV. Find f and the wavelength of the n = 2 → 1 photon.
4. At what temperature is ⟨n⟩ = 1 for f = 1.0 × 10¹³ Hz? Use the Planck distribution.
5. A nanomechanical beam oscillates at 100 MHz with energy 1.0 × 10⁻¹⁵ J. Estimate n.
6. Compare level spacing of an oscillator, f fixed, with an infinite well whose E₁ equals (1/2) h f. Give E₂ and E₃ for both, in units of h f.
7. HCl at T = 1,000 K: estimate ⟨n⟩. At 4,150 K? Comment on the classical limit.
8. A laser cavity mode has f = 5.0 × 10¹⁴ Hz. Find the photon energy in eV. How many photons carry 1.0 mJ?

## Essay prompts

1. Planck's ladder began as a fitting device for blackbody radiation. Explain what physical claim E_n = (n + 1/2) h f makes that classical physics denies, and what observation would falsify it for a molecule.
2. Two systems have the same energy, 1 eV: an HCl vibration and a workshop spring. Compare their quantum numbers and explain why one shows quantum behaviour and the other does not. Use h f against E and against k_B T.
3. Equal spacing is special to the parabola. Explain, from turning points widening with energy, why spacing stays constant here but grows in a square well. What would spacing do in a potential steeper than a parabola?

## Solutions

1. h f = 6.626 × 10⁻³⁴ × 5.0 × 10¹³ ≈ 3.31 × 10⁻²⁰ J ≈ 0.207 eV. E₀ = 0.103 eV, E₁ = 0.310 eV, E₃ = 0.724 eV.
2. f = c/λ = 3.00 × 10⁸/6.0 × 10⁻⁶ = 5.0 × 10¹³ Hz. h f ≈ 0.207 eV as above. T* = h f/k_B ≈ 3.31 × 10⁻²⁰/1.381 × 10⁻²³ ≈ 2,400 K.
3. f = ΔE/h = (0.10 × 1.602 × 10⁻¹⁹)/6.626 × 10⁻³⁴ ≈ 2.42 × 10¹³ Hz. Photon energy 0.10 eV, λ = c/f ≈ 12.4 μm, infrared. Same for any single step.
4. ⟨n⟩ = 1 requires exp(h f/(k_B T)) = 2, so T = h f/(k_B ln 2). h f/k_B = 480 K, divide by 0.693: T ≈ 690 K.
5. h f = 6.626 × 10⁻²⁶ J. n ≈ 10⁻¹⁵/6.626 × 10⁻²⁶ ≈ 1.5 × 10¹⁰. Large, but countable in principle by precision measurement; such beams are cooled toward n near 0 in research.
6. Oscillator: E₂ = (5/2) h f, E₃ = (7/2) h f. Well with E₁ = (1/2) h f: E_n = n² E₁, so E₂ = 2 h f, E₃ = 4.5 h f. Well spacing grows; oscillator spacing is h f throughout.
7. h f/(k_B T) at 1,000 K: 4,150/1,000 = 4.15, ⟨n⟩ = 1/(exp(4.15) − 1) ≈ 1/62.4 ≈ 0.016. At 4,150 K: ratio 1, ⟨n⟩ = 1/(e − 1) ≈ 0.58. Classical ⟨n⟩ ≈ T/T* would give 1.0; still noticeably quantum. Classical limit needs T well above T*.
8. h f = 6.626 × 10⁻³⁴ × 5.0 × 10¹⁴ ≈ 3.31 × 10⁻¹⁹ J ≈ 2.07 eV, visible. Photons in 1.0 mJ: 10⁻³/3.31 × 10⁻¹⁹ ≈ 3.0 × 10¹⁵.

## Summary

The parabolic potential in the Schrödinger equation admits normalisable solutions only at E_n = (n + 1/2) h f, n = 0, 1, 2, …. Spacing is constant, h f, unlike the growing spacing of a square well. Single-step transitions emit or absorb photons at the classical frequency f. Whether quantum steps matter is decided by h f against total energy and against k_B T: frozen out when h f is much greater than k_B T, classical when much smaller, with mean occupation given by the Planck distribution.

**What you can now do:** compute level energies and photon energies from f, convert between joules, eV, wavelength, and temperature scale T*, and judge thermal occupation of a vibrational mode.

Forward link: Topic 3 confronts the half-step. E₀ = (1/2) h f means the oscillator never sits still, and the uncertainty principle explains why it cannot.
