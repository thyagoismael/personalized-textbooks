# Topic 7 — Nonlinear Optics: When Light Changes the Medium

Send a weak beam through glass and it emerges unchanged in colour, delayed by the refractive index. Send a sufficiently intense laser pulse through the same glass and new colours appear: green light from infrared, a spectrum spanning the rainbow, a beam that focuses itself. The medium's response stops being proportional to the field. This is nonlinear optics, and it exists as a practical field only because lasers deliver intensities sunlight never reaches at a focus.

## Polarisation beyond the linear term

Light drives charges in a material, producing **polarisation** P, dipole moment per unit volume. For weak fields P is proportional to electric field E, and the constant of proportionality gives the refractive index. For strong fields the response is a series:

$$ P = ε₀ (χ⁽¹⁾ E + χ⁽²⁾ E² + χ⁽³⁾ E³ + ...) $$

χ⁽¹⁾ is the linear susceptibility. χ⁽²⁾ and χ⁽³⁾ are the second- and third-order nonlinear susceptibilities, tiny numbers that matter only when E is huge. Laser fields at a focus reach 10⁸ to 10¹⁰ V/m, comparable to fields binding electrons in atoms, about 5 × 10¹¹ V/m. At that point the electron cloud's restoring force is no longer harmonic, and the material radiates at new frequencies.

Symmetry decides which terms exist. In a material with inversion symmetry, such as glass or a centrosymmetric crystal, χ⁽²⁾ must vanish: reversing E must reverse P, which an E² term cannot do. Glass therefore has no second-order effects in bulk, but χ⁽³⁾ effects remain. Crystals without inversion symmetry, such as KDP, BBO, and lithium niobate, have χ⁽²⁾ and are the workhorses of frequency conversion.

## Second-order effects: doubling and mixing

**Second-harmonic generation** converts two photons of frequency f into one photon of frequency 2f. Infrared 1064 nm from Nd:YAG becomes green 532 nm, the standard green laser pointer and laboratory source. Energy is conserved: two photons in, one out, total energy unchanged, photon count halved. Similarly, **sum-frequency** and **difference-frequency generation** mix two input colours to produce a third, and an **optical parametric oscillator** splits one pump photon into two lower-energy photons, signal and idler, tunable over wide ranges. These devices fill wavelength gaps where no laser medium exists.

Conversion is efficient only with **phase matching**: the generated wave must stay in step with the driving polarisation along the crystal. Waves of different frequency travel at different speeds because index depends on wavelength, so the mismatch Δk = k₂ − 2k₁ makes the generated amplitude oscillate instead of growing. The **coherence length** L_c = π/|Δk| is the distance over which generation adds constructively before reversing. In many crystals L_c is only micrometres, useless. Birefringent phase matching exploits crystal anisotropy: choose propagation direction and polarisations so the index at 2f for one polarisation equals the index at f for another. Then Δk = 0 and green output grows along the whole crystal. Temperature and angle tuning in real devices are phase-matching adjustments. Periodic poling in lithium niobate flips the sign of χ⁽²⁾ every coherence length, a manufactured solution called quasi-phase matching.

## Third-order effects: Kerr, Raman, and self-action

The **optical Kerr effect** makes index depend on intensity:

$$ n = n₀ + n₂ I $$

For silica n₂ ≈ 2.6 × 10⁻²⁰ m²/W. At intensity 10¹³ W/m², Δn = 2.6 × 10⁻⁷, small but measurable over long fibre lengths through phase. Consequences include **self-phase modulation**, where a pulse's own intensity profile chirps its frequency and broadens its spectrum; **self-focusing**, where the beam centre, seeing higher index, acts as a lens and collapses the beam; and **cross-phase modulation**, where one channel in a fibre shifts another's phase. Self-focusing in bulk glass sets a critical power, about λ²/(2π n₀ n₂), near 10 MW at 1550 nm in silica: above it, a beam collapses until damage or other effects stop it. This is a hard limit in high-power laser design and a nuisance in fibre communications, where it distorts dense wavelength channels.

**Stimulated Raman scattering** transfers energy from a pump wave to a Stokes wave lower in frequency by a molecular vibration frequency. In silica the shift is about 13.2 THz, so a 1550 nm pump, frequency 193 THz, generates Stokes light near 180 THz, wavelength about 1665 nm. Raman amplifiers use this to amplify telecom signals at wavelengths set by the pump. Stimulated Brillouin scattering involves sound waves, has a narrow bandwidth and small shift, and limits launch power in long fibres by reflecting light backward. Both are stimulated processes in the sense of Topic 1: an existing Stokes wave copies itself at the pump's expense.

Applications run from the mundane to the extreme: green pointers, tunable sources for spectroscopy, supercontinuum white-light lasers from photonic crystal fibre, optical switches where light controls light, and two-photon microscopy, where simultaneous absorption of two infrared photons excites fluorescence only at the focus, imaging deep in living tissue with intrinsic depth sectioning.

> **Misconception:** "Nonlinear optics violates energy conservation by creating higher-energy photons." Wrong. Two 1064 nm photons merge into one 532 nm photon; total energy is conserved, photon number is not. Every nonlinear process balances energy and momentum, the momentum condition being phase matching.

## Intensity is the gatekeeper

Nonlinear effects are negligible until intensity crosses material-dependent thresholds, which is why they were discovered only after the laser, in 1961, a year after the first laser, when Franken and co-workers observed second-harmonic generation in quartz. Sunlight focused by the best lenses reaches perhaps 10⁷ W/m²; a modest pulsed laser at a focus reaches 10¹³ W/m² or more, a million times higher. The nonlinear terms in the polarisation series scale with field powers, so this intensity gap, not any new material, opened the field.

Practical design therefore starts from intensity at the interaction: pulse energy, duration, focal area, and interaction length. Continuous-wave beams can still drive strong nonlinearities in fibres and resonators, where length or recirculation compensates for low peak power, as the Kerr phase example showed. Check any nonlinear proposal by computing intensity first. If it is below about 10⁹ W/m² in bulk material, second-order conversion will be feeble unless a resonator or waveguide confines the light for a long path.

## Worked examples

**Example 1 — doubling bookkeeping.** A 1.0 W beam at 1064 nm converts with 40% power efficiency to 532 nm. Green power = 0.40 W. Photon rates: infrared input rate = 1.0/(1.87 × 10⁻¹⁹) = 5.4 × 10¹⁸ s⁻¹. Green output rate = 0.40/(3.73 × 10⁻¹⁹) = 1.1 × 10¹⁸ s⁻¹, about one fifth of input photons consumed pairwise, consistent with 40% of power converted. Check: each green photon costs two infrared photons, so converting 40% of power consumes 40% of infrared photons and produces half that number of green photons.

**Example 2 — Kerr phase in fibre.** Intensity in a fibre core: 1.0 W in area 80 µm² = 8.0 × 10⁻¹¹ m² gives I = 1.25 × 10¹⁰ W/m². Δn = 2.6 × 10⁻²⁰ × 1.25 × 10¹⁰ = 3.3 × 10⁻¹⁰. Over L = 10 km at λ = 1.55 µm, phase shift = 2π Δn L/λ = 2π × 3.3 × 10⁻¹⁰ × 10⁴/1.55 × 10⁻⁶ = 2π × 2.1 = 13 rad. Tiny index change, huge accumulated phase: length compensates. This is why fibre nonlinearities matter at watt and even milliwatt levels.

**Example 3 — Raman Stokes wavelength.** Pump 1450 nm: f = c/λ = 3.00 × 10⁸/1.45 × 10⁻⁶ = 207 THz. Subtract 13.2 THz: Stokes f = 194 THz, λ = 3.00 × 10⁸/1.94 × 10¹⁴ = 1546 nm. Pumping near 1450 nm amplifies the 1550 nm telecom band. That arithmetic is the design of Raman amplifiers.

## Calculation exercises

1. A laser at 800 nm is frequency-doubled, then the result doubled again. Give both output wavelengths and photon energies in eV.
2. Two photons at 1550 nm merge by second-harmonic generation. Find output wavelength and energy.
3. Phase mismatch gives coherence length 8 µm. A crystal is 10 mm long without phase matching. Roughly how many coherence lengths fit, and why is net output small?
4. Silica n₂ = 2.6 × 10⁻²⁰ m²/W. Find Δn at I = 5 × 10¹² W/m² and at I = 10¹⁵ W/m².
5. Estimate critical self-focusing power in silica at 1064 nm using λ²/(2π n₀ n₂), n₀ = 1.45.
6. A pump at 1064 nm undergoes Raman shift 13.2 THz in silica. Find Stokes frequency and wavelength.
7. A pulse of peak power 100 kW and duration 100 fs: find pulse energy. If focused to 10 µm diameter, find peak intensity.
8. Sum-frequency mixing combines 1064 nm and 532 nm. Find output wavelength using 1/λ = 1/λ₁ + 1/λ₂.

## Essay prompts

1. Glass shows no second-harmonic generation in bulk but strong third-order effects. Explain from symmetry, and state how fibre supercontinuum sources exploit this.
2. Phase matching is momentum conservation in disguise. Explain, and describe two practical ways engineers achieve it.
3. Nonlinear effects are tools in amplifiers and sources but impairments in communication fibres. Give one example of each and the design response.

## Solutions

1. First doubling: 400 nm, 3.10 eV. Second: 200 nm, 6.20 eV, deep ultraviolet.
2. Output 775 nm, energy 1240/775 = 1.60 eV, twice the 0.80 eV input photon.
3. 10 mm/8 µm = 1250 coherence lengths. Generated amplitude grows then reverses each coherence length, cancelling over the crystal; net output stays at the single-coherence-length level.
4. Δn = 2.6 × 10⁻²⁰ × 5 × 10¹² = 1.3 × 10⁻⁷. At 10¹⁵: Δn = 2.6 × 10⁻⁵.
5. λ² = (1.064 × 10⁻⁶)² = 1.13 × 10⁻¹². Denominator 2π × 1.45 × 2.6 × 10⁻²⁰ = 2.37 × 10⁻¹⁹. Critical power ≈ 4.8 × 10⁶ W, about 5 MW.
6. Pump f = 3.00 × 10⁸/1.064 × 10⁻⁶ = 282 THz. Stokes = 269 THz. λ = 3.00 × 10⁸/2.69 × 10¹⁴ = 1115 nm.
7. Energy = 10⁵ × 10⁻¹³ = 10⁻⁸ J = 10 nJ. Area = π × (5 × 10⁻⁶)² = 7.9 × 10⁻¹¹ m². Intensity = 10⁵/7.9 × 10⁻¹¹ = 1.3 × 10¹⁵ W/m².
8. 1/λ = 1/1064 + 1/532 = 3/1064 per nm, so λ = 355 nm, the standard third harmonic of Nd:YAG.

## Summary

Strong fields make polarisation nonlinear: P = ε₀(χ⁽¹⁾E + χ⁽²⁾E² + χ⁽³⁾E³ + ...). Second-order effects, doubling, mixing, parametric splitting, need non-centrosymmetric crystals and phase matching, Δk = 0, else output oscillates over the coherence length. Third-order effects survive in glass: Kerr index n = n₀ + n₂I, self-phase modulation, self-focusing above a critical power, and Raman scattering shifting frequency by molecular vibrations. Energy and momentum are conserved throughout; photon number is not.

**What you can now do:** do photon bookkeeping for frequency conversion, estimate Kerr index and phase changes, Raman Stokes wavelengths, and self-focusing limits.

Forward link: Topic 8 assembles lasers, fibres, detectors, and nonlinear devices into working photonics systems: networks, sensors, lidar, medicine, and manufacturing.
