# Topic 3 — Gamma Decay and Nuclear Excitation

Alpha and beta decay change what a nucleus is. Gamma decay changes only how much energy it holds. After an alpha or beta decay, the daughter nucleus is often left in an excited state, with its nucleons arranged at higher energy than the ground state, much as an atom can be left with an electron in a higher orbital. The nucleus then sheds the excess by emitting a photon: a gamma ray. Neither A nor Z changes. Gamma rays are the most penetrating of the three classic radiations, the easiest to detect at a distance, and the workhorse of medical imaging, industrial inspection, and nuclear spectroscopy. Understanding them completes the basic decay trio and introduces the idea of nuclear energy levels.

## Nuclear energy levels

Just as atoms have discrete electron energy levels, nuclei have discrete states labelled by energy, angular momentum (spin), and parity. The ground state is the lowest. Excited states lie typically hundreds of keV to a few MeV above it — note the scale: nuclear level spacings are about a million times atomic ones, reflecting the MeV scale of nuclear binding against the eV scale of chemistry. A transition between two levels emits a photon whose energy equals the level difference, minus a negligible recoil correction:

$$ Eγ = E(upper) − E(lower) $$

Gamma energies are therefore discrete lines, fingerprints of the nucleus. Cobalt-60 beta-decays to excited nickel-60, which emits two gamma rays in cascade, of 1.173 MeV and 1.333 MeV, on its way to the ground state. Caesium-137 beta-decays to an excited state of barium-137, which emits the famous 0.662 MeV gamma ray. Technetium-99m, the most widely used medical imaging nuclide, emits a 140 keV gamma ray. Measuring these line energies and intensities identifies nuclides in a sample without touching it, which is why gamma spectroscopy is central to environmental monitoring, safeguards, and geology.

The photon itself is electromagnetic radiation, identical in nature to visible light but far more energetic. A 0.662 MeV photon has wavelength about 1.9 picometres, roughly fifty thousand times shorter than visible light, and frequency near 1.6 × 10²⁰ Hz. It has no charge and no rest mass, travels at light speed, and interacts with matter only in discrete collisions, which is why it penetrates so far compared with charged particles that lose energy continuously.

## How fast gamma decay happens

Most excited nuclear states decay by gamma emission within picoseconds to nanoseconds. The rate depends strongly on photon energy, rising roughly as Eγ³ for the commonest transition type, and on how much angular momentum the photon must carry away. Transitions requiring the photon to carry several units of angular momentum, or involving a parity change of the wrong kind, are hindered. When hindrance is severe, the excited state lives long enough to be treated as a nuclide in its own right: an isomer, marked with an m, as in technetium-99m with half-life about 6.0 hours, or barium-137m with half-life about 2.6 minutes, the state that actually emits the 0.662 MeV photon after caesium-137 decay.

Isomers are useful precisely because they store excitation energy and release it later as penetrating radiation, without any change of element. Technetium-99m is generated from molybdenum-99 decay in hospital generators, chemically separated, attached to tracer molecules, and imaged through its 140 keV photons, which escape the body efficiently while its six-hour half-life limits patient dose. Topic 5 returns to that generator as an example of a decay chain in transient equilibrium.

## Internal conversion and other rivals

Gamma emission is not the only way down. In internal conversion, the excited nucleus transfers its energy directly to an orbital electron, ejecting it with kinetic energy equal to the transition energy minus the electron's binding energy. No photon is emitted; instead a fast electron appears, followed by characteristic X-rays as the vacancy refills. Internal conversion competes most strongly for low transition energies, high Z, and hindered transitions — exactly where gamma emission is slow. Some isomeric transitions decay almost entirely by conversion. The ratio of conversion electrons to gamma rays is called the internal conversion coefficient, and measuring it reveals the transition's angular momentum character.

At transition energies above 1.022 MeV, a third route opens: internal pair production, in which the excitation energy materializes as an electron-positron pair, the positron later annihilating into two 0.511 MeV photons. It is rare except at high energy and high Z, but it reminds us that energy, charge, and momentum bookkeeping governs every option. The nucleus takes whichever route is fastest; all are electromagnetic processes, far quicker than the weak interaction behind beta decay, which is why gamma emission usually follows alpha or beta decay essentially instantly on human timescales.

## How gamma rays interact with matter

A gamma photon does not slow down gradually. It travels until it undergoes one of three main interactions. In the photoelectric effect, dominant at low energy and high Z, the photon is absorbed entirely and ejects a bound electron. In Compton scattering, dominant at intermediate energies in light materials, the photon bounces off an electron, giving up part of its energy and continuing at lower energy in a new direction. In pair production, possible above 1.022 MeV and growing with energy and Z, the photon converts into an electron and positron near a nucleus. In every case the energy ends up largely in fast electrons, which then ionize matter locally. Gamma rays are thus indirectly ionizing: the photon delivers energy to electrons, and the electrons do the ionizing.

Because each photon either interacts or passes through untouched, a narrow gamma beam attenuates exponentially with absorber thickness:

$$ I = I₀ exp(−μx) $$

where μ is the linear attenuation coefficient for that photon energy and material. The half-value layer, the thickness that halves the intensity, is ln 2 / μ. For caesium-137 photons the half-value layer is about 0.65 cm in lead, about 8 cm in water, and several centimetres in concrete. For cobalt-60 photons it is about 1.2 cm in lead. Ten half-value layers reduce intensity by a factor of about a thousand, but no finite thickness reduces it to exactly zero — shielding gamma rays is a matter of enough attenuation, never complete absorption. Broad beams attenuate less than this simple law suggests because scattered photons still arrive; engineers fold that into a buildup factor, but the exponential is the right starting picture.

Distance is the other shield: a point source spreads photons over area 4πr², so doubling distance quarters dose rate. Time, distance, and shielding are protection's three levers, quantified in Topic 8.

## Gamma rays versus X-rays

Gamma rays and X-rays are the same radiation, distinguished by origin: nuclear transitions versus electron processes. A 140 keV photon from technetium-99m and one from an X-ray tube are identical and interact identically. The distinction tells you whether a radioactive source is present or a machine that can be switched off.

> **Misconception:** Gamma decay changes the element, or the nucleus emits gamma rays because it has too many protons. Gamma emission changes neither A nor Z; it only removes excitation energy, usually left over from a preceding alpha or beta decay. A second error is that lead shielding "blocks" gamma rays completely if thick enough. Attenuation is exponential: each half-value layer halves the intensity, so shielding reduces dose by a chosen factor but never to zero, and scattered photons make real shielding less effective than the narrow-beam formula suggests.

## Worked examples

**Example 1 — Photon properties.** The caesium-137 gamma ray has energy 0.662 MeV = 662,000 eV. Its wavelength is λ = hc/E ≈ 1240 eV·nm / 662,000 eV ≈ 0.00187 nm = 1.87 pm. Its frequency is c/λ ≈ 3.00 × 10⁸ / 1.87 × 10⁻¹² ≈ 1.6 × 10²⁰ Hz. Compare visible light at 500 nm: the gamma wavelength is about 270,000 times smaller.

**Example 2 — Shielding.** A caesium-137 source gives a dose rate of 8.0 mSv per hour at a workstation. Lead shielding with half-value layer 0.65 cm is added. To reach 0.50 mSv per hour requires a factor of 16 reduction, which is four half-value layers, or 4 × 0.65 = 2.6 cm of lead, ignoring buildup. Alternatively, moving the workstation to four times the distance achieves the same factor by the inverse-square law, if space allows.

**Example 3 — Cascade energies.** Cobalt-60 decay populates a nickel-60 level at 2.506 MeV, which cascades through a level at 1.333 MeV to the ground state. The photons are 2.506 − 1.333 = 1.173 MeV and 1.333 − 0 = 1.333 MeV, matching the observed lines. Detecting both in coincidence confirms they come from the same decay, a technique used to suppress background in spectroscopy.

## Exercises

1. A nucleus has levels at 0, 0.847 MeV, and 2.11 MeV (iron-56, roughly). List the possible gamma energies for transitions between pairs of levels. Which photon would you expect to be most intense in a cascade from the top level, and why is the direct top-to-ground transition usually weaker?
2. Technetium-99m emits 140 keV photons. Compute the wavelength in picometres and compare with the 0.662 MeV caesium photon.
3. Cobalt-60 photons have half-value layer about 1.2 cm in lead. How much lead reduces intensity by a factor of 1000? Express the answer using half-value layers.
4. A point gamma source gives 2.4 mSv per hour at 0.50 m. Estimate the dose rate at 2.0 m and at 5.0 m, neglecting air attenuation.
5. An isomeric transition of 100 keV in a high-Z nucleus decays 90 percent by internal conversion and 10 percent by gamma emission. What is the internal conversion coefficient? What radiation would a detector outside a sealed source mainly see, and why?
6. Explain why gamma spectroscopy can identify nuclides in a sealed container while alpha spectroscopy generally cannot.

### Solutions

1. Possible energies: 0.847, 2.11 − 0.847 = 1.263, and 2.11 MeV. The cascade photons 1.263 and 0.847 MeV dominate because the direct transition must carry more angular momentum change and is hindered; nuclei usually step down through intermediate levels when allowed.
2. λ ≈ 1240 / 140,000 nm ≈ 0.00886 nm ≈ 8.9 pm, about 4.7 times the caesium wavelength, inversely proportional to energy.
3. A factor of 1000 needs log₂(1000) ≈ 10 half-value layers, so about 12 cm of lead, before buildup corrections.
4. Inverse square: at 2.0 m, distance ×4, dose rate 2.4/16 = 0.15 mSv per hour. At 5.0 m, distance ×10, dose rate 2.4/100 = 0.024 mSv per hour.
5. Coefficient = conversion rate / gamma rate = 90/10 = 9. The conversion electrons are stopped by the container; mainly the 10 percent gamma rays and subsequent X-rays escape, so external dose and detectability are much lower than the activity suggests.
6. Gamma rays penetrate container walls and air with only partial attenuation, carrying discrete line energies. Alpha particles stop within micrometres of solid or centimetres of air, so they never reach an external detector; alpha spectroscopy needs thin, uncovered sources in vacuum.

## Essay prompts

1. Nuclear levels mirror atomic levels but at a million times the energy scale. Develop the analogy and its limits: level spacings, transition rates, selection rules, internal conversion versus the Auger effect, and what each kind of spectroscopy reveals.
2. "Shielding, distance, and time" are the three levers of gamma protection. Quantify each with the exponential attenuation law and inverse-square law, and discuss their practical trade-offs for a fixed industrial gamma source.
