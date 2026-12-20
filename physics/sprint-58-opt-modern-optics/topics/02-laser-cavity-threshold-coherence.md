# Topic 2 — The Laser Cavity: Threshold, Modes, and Coherence

Shine a weak beam through a pumped ruby rod once and it comes out a few times stronger. Put mirrors at both ends of the rod and something qualitatively different happens: above a definite pump level the device starts emitting on its own, in a narrow beam, at sharply defined frequencies. The mirrors turn an amplifier into an oscillator. This topic is about that feedback loop: what threshold means, which frequencies survive, and why the output is coherent.

## Feedback and threshold

An **optical cavity** or **resonator** is a pair of mirrors facing each other with the gain medium between them. One mirror is highly reflecting. The other, the **output coupler**, reflects most light but transmits a few percent as the useful beam. A photon travelling along the axis bounces back and forth, passing through the gain medium many times. Each pass copies it if inversion exists. Photons travelling at an angle walk out of the cavity quickly and are not amplified much. The cavity therefore selects direction as well as frequency.

**Threshold** is the pump level at which round-trip gain exactly balances round-trip loss. Below threshold, any light in the cavity decays; the device emits only weak spontaneous fluorescence, like an LED. Above threshold, light builds up until gain saturation reduces the gain to exactly the loss level. The output then grows roughly linearly with extra pump power. The threshold condition for a cavity of length L, mirror reflectances R₁ and R₂, internal loss coefficient α, and gain coefficient g is:

$$ exp(2 g L) × R₁ R₂ × exp(−2 α L) = 1 $$

Equivalently, the threshold gain is:

$$ g_th = α + (1 / (2 L)) × ln(1 / (R₁ R₂)) $$

Check the limits. Perfect mirrors and no internal loss give g_th = 0: any inversion oscillates. A very short cavity or a leaky output coupler raises the required gain. That is why short semiconductor lasers need enormous gain per metre, while long gas lasers oscillate with tiny gain.

## Longitudinal modes

A cavity supports standing waves only at frequencies where an integer number of half-wavelengths fits in the length: L = m λ/2, with m a large integer. These allowed frequencies are the **longitudinal modes**:

$$ f_m = m c / (2 L) $$

Adjacent modes are separated by the **free spectral range**:

$$ Δf = c / (2 L) $$

For L = 0.30 m, Δf = 3.00 × 10⁸/0.60 = 5.0 × 10⁸ Hz = 500 MHz. The gain medium amplifies only within its **gain bandwidth**, the frequency range over which inversion produces net gain. Only modes inside that bandwidth can oscillate. A helium-neon laser has gain bandwidth about 1.5 GHz, so roughly three longitudinal modes oscillate in a 30 cm cavity. A semiconductor laser has a gain bandwidth of terahertz and would oscillate in many modes unless extra structure, such as a grating, selects one. Single-mode operation matters for interferometry, holography, and long-distance fibre links, where multiple modes blur phase or spread pulses.

Transverse modes describe the intensity pattern across the beam. The fundamental **TEM₀₀ mode** is a smooth Gaussian spot, brightest at the centre. Higher transverse modes have nodes and lobes and usually diverge faster. Good laser design suppresses them with apertures and cavity geometry, because a clean Gaussian beam focuses to the smallest spot and couples best into a single-mode fibre.

## Coherence

**Temporal coherence** measures how long the wave keeps a predictable phase. It is quantified by **coherence length** L_c ≈ c/Δf, where Δf is the spectral linewidth. A stabilised laser with linewidth 1 MHz has L_c ≈ 300 m. A good single-frequency laser with linewidth 1 kHz has L_c ≈ 300 km in principle, limited in practice by vibration and drift. An LED with spectral width 30 nm at 850 nm has L_c ≈ λ²/Δλ = (850 nm)²/30 nm ≈ 24 µm. That is why holography and interferometry demand lasers: path differences of centimetres still interfere, while LED light loses phase memory over micrometres.

**Spatial coherence** measures phase correlation across the beam width. Laser light from a TEM₀₀ mode is spatially coherent across the whole beam, so it focuses to a diffraction-limited spot and produces strong speckle and interference fringes. Sunlight and LED light are spatially incoherent across any macroscopic aperture. Focusing cannot beat this: brightness, power per area per solid angle, is conserved by lenses, and lasers win because their brightness is millions of times higher, not because lenses treat them specially.

A Gaussian beam of waist radius w₀, the radius where intensity falls to 1/e² of peak, diverges with half-angle:

$$ θ ≈ λ / (π w₀) $$

A 633 nm beam with w₀ = 0.50 mm diverges at 0.40 mrad. After 10 m the radius grows by about 4.0 mm. A pointer beam crossing a hall stays a spot; a flashlight beam becomes a wash. Divergence and waist trade against each other: focus tighter at the waist and the beam spreads faster beyond it. This is diffraction, not bad manufacture.

## Pulsed operation

Some lasers emit pulses. In **Q-switching**, cavity loss is kept high while inversion builds up, then suddenly lowered, releasing the stored energy in a nanosecond pulse of huge peak power. In **mode-locking**, many longitudinal modes are forced into fixed phase relation, producing picosecond or femtosecond pulses. A 100 fs pulse with 1 mJ energy has peak power 10¹⁰ W. Average power may be modest; peak power does the physics in nonlinear optics, Topic 7, and in machining and surgery.

> **Misconception:** "Laser light is perfectly monochromatic and perfectly parallel." Wrong on both counts. Every laser has finite linewidth set by spontaneous emission noise and cavity stability, and every finite beam diverges by diffraction. Engineering is about how small those quantities are, not whether they exist.

## Cavity stability and alignment

Mirrors must also keep the beam inside the cavity over many round trips. A **stable resonator** refocuses the beam onto itself; an unstable one lets it walk off the mirrors and die. Stability depends on mirror curvatures and spacing: two flat mirrors are marginally stable and extremely alignment-sensitive, while curved mirrors, concave toward the cavity, forgive small tilts. Most laboratory lasers use one flat and one concave mirror, or two concave mirrors, for this reason. The output beam waist position and size follow from the same geometry, so cavity design and beam design are one problem, not two.

Alignment sensitivity scales with the doubling noted for mirrors generally: tilting a cavity mirror by angle α steers the reflected beam by 2α, and after many round trips the displacement compounds. This is why laser cavities live in rigid, thermally stable housings, why alignment is done with the laser at low power and with beam blocks in place, and why a bumped optical table can extinguish oscillation entirely. Check the logic against threshold: misalignment adds loss, loss raises threshold gain, and once threshold exceeds available gain the laser stops, abruptly, not gradually.

## Worked examples

**Example 1 — threshold gain.** Cavity L = 0.10 m, R₁ = 1.00, R₂ = 0.90, α = 0.20 m⁻¹. Mirror term: (1/(0.20)) × ln(1/0.90) = 5.0 × 0.105 = 0.53 m⁻¹. Threshold gain g_th = 0.20 + 0.53 = 0.73 m⁻¹. Check: round-trip gain exp(2 × 0.73 × 0.10) = exp(0.146) = 1.157; losses give 0.90 × exp(−0.040) = 0.865; product = 1.00. Correct.

**Example 2 — mode count.** A cavity of length 0.15 m has Δf = c/(2L) = 1.0 GHz. Gain bandwidth 4.5 GHz fits about 4 to 5 longitudinal modes. Halving the cavity to 0.075 m doubles Δf to 2.0 GHz and cuts the count to about 2 to 3. Short cavities favour single-mode operation.

**Example 3 — coherence comparison.** Laser linewidth 10 MHz: L_c = 3.00 × 10⁸/1.0 × 10⁷ = 30 m. LED, Δλ = 40 nm at 650 nm: L_c = λ²/Δλ = (650 × 10⁻⁹)²/(40 × 10⁻⁹) = 1.06 × 10⁻⁵ m ≈ 11 µm. Ratio is about three million. Same colour, utterly different phase behaviour.

## Calculation exercises

1. A cavity is 0.45 m long. Find the longitudinal mode spacing in Hz and the wavelength spacing near 633 nm, using Δλ ≈ λ²/(2L).
2. Find g_th for L = 0.050 m, R₁ = 0.99, R₂ = 0.80, α = 1.0 m⁻¹.
3. A semiconductor cavity is 300 µm long with refractive index 3.5, so optical length is nL. Find mode spacing using c/(2 n L).
4. A laser has linewidth 100 kHz. Find coherence length. Repeat for linewidth 1 GHz.
5. A 1064 nm beam has waist w₀ = 1.0 mm. Find divergence half-angle and beam radius after 50 m, approximately.
6. How many longitudinal modes fit in a gain bandwidth of 12 GHz with cavity length 0.25 m?
7. A Q-switched pulse carries 50 mJ in 8 ns. Find peak power. If repeated 10 times per second, find average power.
8. An output coupler transmits 5% and the intracavity power travelling one way is 40 W. Estimate output power.

## Essay prompts

1. Explain threshold to an electrician using the language of feedback and oscillation, and state where the electronics analogy fails.
2. Why does a laser above threshold not grow exponentially forever? Identify the stabilising mechanism and what sets the final output.
3. A buyer asks for a perfectly parallel, perfectly single-colour beam. Explain what physics forbids, and what specification you would offer instead.

## Solutions

1. Δf = 3.00 × 10⁸/0.90 = 3.33 × 10⁸ Hz. Δλ = (633 × 10⁻⁹)²/0.90 = 4.45 × 10⁻¹³ m = 0.00045 nm.
2. g_th = 1.0 + (1/0.10) × ln(1/(0.99 × 0.80)) = 1.0 + 10 × ln(1.263) = 1.0 + 10 × 0.233 = 3.3 m⁻¹.
3. Δf = 3.00 × 10⁸/(2 × 3.5 × 300 × 10⁻⁶) = 3.00 × 10⁸/2.1 × 10⁻³ = 1.43 × 10¹¹ Hz = 143 GHz.
4. L_c = 3.00 × 10⁸/1.0 × 10⁵ = 3000 m. For 1 GHz: 0.30 m.
5. θ = 1064 × 10⁻⁹/(π × 1.0 × 10⁻³) = 3.4 × 10⁻⁴ rad. Growth over 50 m: 17 mm; radius about 17 mm.
6. Δf = 3.00 × 10⁸/0.50 = 600 MHz. Modes ≈ 12 GHz/0.60 GHz = 20.
7. Peak = 0.050/8 × 10⁻⁹ = 6.3 × 10⁶ W. Average = 0.050 × 10 = 0.50 W.
8. Output ≈ 0.05 × 40 W = 2.0 W.

## Summary

Mirrors provide feedback; threshold is where round-trip gain equals round-trip loss, g_th = α + (1/(2L)) ln(1/(R₁R₂)). The cavity allows longitudinal modes spaced c/(2L), only those inside the gain bandwidth oscillate, and the TEM₀₀ transverse mode gives a Gaussian beam with divergence λ/(π w₀). Coherence length c/Δf separates lasers from LEDs by orders of magnitude. Q-switching and mode-locking trade average power for enormous peak power.

**What you can now do:** compute threshold gain, mode spacing and mode counts, coherence lengths, beam divergence, and pulse peak powers.

Forward link: Topic 3 surveys real laser types, what each is good for, and the safety rules that their brightness imposes.
