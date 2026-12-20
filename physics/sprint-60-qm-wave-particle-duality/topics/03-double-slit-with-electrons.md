# Topic 3 — The Double Slit with Electrons

Fire electrons at a barrier with two narrow slits, one electron at a time, so slowly that only one electron is in the apparatus at any moment. Each electron lands as one dot on the detector screen. After ten electrons the dots look random. After ten thousand, they form bright and dark fringes, the interference pattern of a wave passing through both slits. This experiment, done with electrons by Jönsson in 1961 and in single-electron form by Tonomura and co-workers in 1989, is the cleanest statement of the quantum puzzle. No crowd of electrons cooperates. The pattern is a property of each electron's probability distribution.

## The geometry you already know

For two slits separated by d, screen distance L much larger than d, bright fringes sit where the path difference from the two slits is a whole number of wavelengths. Fringe spacing on the screen:

$$ Δy = λ L / d $$

This is the same formula as light double-slit interference, with λ now the de Broglie wavelength. Electrons at 100 V have λ = 0.123 nm. With d = 1.0 µm and L = 1.0 m, Δy = 0.123 × 10⁻⁹ × 1.0/1.0 × 10⁻⁶ = 1.23 × 10⁻⁴ m = 0.12 mm, easily resolved by a detector. Real electron double-slit experiments use electrostatic biprisms or nanofabricated slits, because machining two clean 100 nm slits is hard, but the formula is unchanged. Geometry does not care what carries the wavelength.

Dark fringes are the sharp fact. At a dark fringe, electrons essentially never arrive, although each slit alone would send electrons there. Opening a second path removes arrivals at some places. No classical particle model, where each electron goes through one slit or the other and probabilities simply add, can produce that. Probabilities do not add. Amplitudes add, then square (Topic 6). That single change, from adding probabilities to adding amplitudes with phase, is the mathematical heart of quantum mechanics.

## One at a time: what is demonstrated

The demonstrated facts are these. Detections are discrete and localised: one electron, one dot, full charge and mass delivered at one place. The accumulated distribution shows fringes with spacing λL/d using λ = h/p. Blocking one slit destroys the fringes and gives the single-slit distribution. Reducing the rate so electrons are alone in the apparatus changes nothing. These are measurements, reproducible, and any interpretation must reproduce them.

What is not demonstrated is a story about what the electron "did" between source and screen. Saying it went through both slits, or one slit, or split in half, adds claims no detector recorded. The charge never splits: detectors register whole electrons. Interpretations differ on the in-between story and agree on the fringe statistics. For engineering and for examinations, the statistics are the content.

## Which-path information destroys fringes

Place a detector that records which slit each electron passed, without blocking either slit, for example by scattering light off the electron near the slits. The fringes vanish. The pattern becomes the sum of two single-slit patterns, exactly the classical probability sum. The gentler the which-path measurement, the more fringe visibility remains; the trade-off is quantitative and continuous, not an all-or-nothing switch.

The reason is not crude mechanical disturbance, although early popular accounts said the measuring light kicks the electron. Experiments with which-path marking that impart negligible momentum kick still destroy fringes, and erasing the which-path record can restore them in sorted subsets of the data, the quantum eraser experiments. The operative fact: interference requires that the two paths be indistinguishable in principle. If any record, anywhere, distinguishes them, amplitudes no longer add for the unsorted pattern. This is demonstrated behaviour. Why nature works this way is where interpretations part company.

This matters beyond philosophy. Quantum computers, atom interferometers, and precision sensors all live or die by protecting indistinguishability, called coherence, from environmental records: stray collisions, thermal photons, vibration. Decoherence engineering is which-path engineering.

## Visibility and partial coherence

Real patterns have imperfect contrast. **Fringe visibility** V = (I_max − I_min)/(I_max + I_min) measures it: V = 1 for perfect fringes with truly dark minima, V = 0 for no fringes. Finite source size, wavelength spread, vibration, and partial which-path information all reduce V. In a workshop analogy, visibility is a signal-quality number, like contrast on an oscilloscope trace. Reporting V, with the conditions, is honest experimental practice; claiming "interference observed" without contrast numbers is not.

Path difference also matters. If the two paths differ by more than the **coherence length**, roughly λ²/Δλ for wavelength spread Δλ, fringes wash out because different wavelengths put their maxima in different places. Electron sources with small energy spread give long coherence lengths; that is why field-emission guns are prized in holography.

> **Misconception:** "The electron interferes with other electrons in the beam, so one-at-a-time should give no fringes." Wrong, and tested. At rates where electrons are alone in the apparatus, fringes still accumulate dot by dot. Each electron's detection probability is governed by both paths. Whatever the correct interpretation, electron-electron interaction is not the mechanism.

## Worked examples

**Example 1 — fringe spacing.** Electrons at 54 V, λ = 0.167 nm, slits d = 0.50 µm apart, screen L = 0.80 m. Δy = λL/d = 0.167 × 10⁻⁹ × 0.80/0.50 × 10⁻⁶ = 2.7 × 10⁻⁴ m = 0.27 mm. Ten fringes span 2.7 mm. A detector with 50 µm pixels resolves this easily.

**Example 2 — designing backwards.** You want Δy = 1.0 mm with L = 0.50 m and electrons at 100 V, λ = 0.123 nm. Required d = λL/Δy = 0.123 × 10⁻⁹ × 0.50/1.0 × 10⁻³ = 6.2 × 10⁻⁸ m = 62 nm. That is nanofabrication territory, which is why biprisms, which create two virtual sources from one wavefront, are used instead. The calculation tells you the fabrication problem before you spend money.

**Example 3 — visibility.** A pattern has I_max = 900 counts and I_min = 100 counts in equal bins. V = (900 − 100)/(900 + 100) = 0.80. Strong fringes, imperfect coherence or background. If background adds 100 counts everywhere, corrected values are 800 and 0, V = 1.0. Always ask whether minima are filled by physics or by background.

## Calculation exercises

1. Electrons at 100 V pass slits d = 2.0 µm apart, L = 1.5 m. Find Δy.
2. A neutron beam, λ = 0.18 nm, uses slits d = 10 µm, L = 5.0 m. Find Δy and comment on detector requirements.
3. Fringes of spacing 0.40 mm are observed with L = 1.0 m and d = 0.30 µm. Find λ and the electron accelerating voltage.
4. How many bright fringes fit within a central single-slit maximum if slit width a = 0.10 µm and d = 0.50 µm? Use the ratio d/a.
5. A pattern has I_max = 1200, I_min = 300. Find V. A which-path detector is then made perfect. What happens to V and to I at former minima?
6. An electron source has energy spread ΔE/E = 1.0 × 10⁻⁴ at λ = 0.123 nm. Estimate Δλ/λ (half of ΔE/E, since λ ∝ 1/√E) and the coherence length λ²/Δλ.
7. Light of λ = 500 nm and electrons of λ = 0.123 nm use the same slits d = 0.10 mm, L = 1.0 m. Compare fringe spacings.
8. In a one-at-a-time run, 10,000 electrons land. At a bright fringe bin the expected count is 400. Estimate the statistical fluctuation √N and the relative precision. Repeat for 100 electrons total with expected bin count 4.

## Essay prompts

1. State the demonstrated facts of the single-electron double slit in five sentences, then state two interpretations of the in-between story. What measurement, if any, could decide between them?
2. "Measurement disturbs the electron, so fringes disappear" is incomplete. Explain, using which-path marking and erasure, what the fuller account is, without claiming more than experiments show.
3. A colleague proposes an atom interferometer in a noisy workshop. List the coherence threats, connect each to which-path information or phase noise, and state what you would measure first.

## Solutions

1. λ = 0.123 nm. Δy = 0.123 × 10⁻⁹ × 1.5/2.0 × 10⁻⁶ = 9.2 × 10⁻⁵ m = 92 µm.
2. Δy = 0.18 × 10⁻⁹ × 5.0/1.0 × 10⁻⁵ = 9.0 × 10⁻⁵ m = 90 µm. Detector pixels must be well under 90 µm, or magnification optics used; neutron detectors struggle here, one reason neutron interferometry uses crystal interferometers instead of slits.
3. λ = Δy d/L = 0.40 × 10⁻³ × 0.30 × 10⁻⁶/1.0 = 1.2 × 10⁻¹⁰ m = 0.12 nm. V = (1.227/0.12)² = 105 V.
4. Central maximum width is set by a, fringe spacing by d; number of bright fringes inside is about 2d/a − 1 = 9. The envelope is the single-slit pattern; fringes live inside it.
5. V = (1200 − 300)/(1200 + 300) = 0.60. Perfect which-path marking gives V = 0; former minima fill in to the sum of single-slit intensities, and maxima drop correspondingly. Total counts are conserved; only the distribution changes.
6. Δλ/λ = 0.5 × 10⁻⁴. Δλ = 6.2 × 10⁻¹⁵ m. Coherence length = λ²/Δλ = (1.23 × 10⁻¹⁰)²/6.2 × 10⁻¹⁵ = 2.4 × 10⁻⁶ m = 2.4 µm, about 20,000 wavelengths. Path differences must stay well under this.
7. Light: Δy = 500 × 10⁻⁹ × 1.0/1.0 × 10⁻⁴ = 5.0 mm. Electrons: Δy = 0.123 × 10⁻⁹/1.0 × 10⁻⁴ = 1.23 µm. Same geometry, spacing ratio equals wavelength ratio, about 4000.
8. Fluctuation √400 = 20, relative 5 percent. For bin count 4, √4 = 2, relative 50 percent. Fringes emerge from statistics; small samples look random because they are dominated by counting noise, not because physics changes.

## Summary

Single electrons land as dots and accumulate into fringes with Δy = λL/d, λ = h/p. Dark fringes prove amplitudes add with phase; probabilities alone cannot subtract. Which-path information, however gently obtained, destroys fringes in proportion to its completeness. Visibility and coherence length quantify real patterns.

**What you can now do:** compute electron fringe spacings, design slit geometry backwards from a target pattern, use visibility and counting statistics, and state which double-slit claims are demonstrated and which are interpretation.

Forward link: Topic 4 replaces two slits with a crystal lattice, the original and still most useful matter-wave diffraction device.
