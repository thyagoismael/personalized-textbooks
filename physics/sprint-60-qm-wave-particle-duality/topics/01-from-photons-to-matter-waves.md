# Topic 1 — From Photons to Matter Waves

Shine ultraviolet light on a clean metal plate in vacuum. Below a threshold frequency, no electrons leave, however bright the light. Above it, electrons leave at once, and brighter light ejects more of them without making each one faster. That is the photoelectric effect, and a purely classical wave cannot explain the threshold. A repair technician meets the same fact in reverse: an LED emits light of a colour set by an energy step, not by how hard you drive it. Energy arrives and leaves in packets.

This sprint starts from that demonstrated packet behaviour and asks the symmetric question. If a wave can deliver energy like a particle, can a particle, an electron with mass and charge, diffract like a wave? The answer is yes, measured directly since 1927. What that means is interpretation, and this sprint keeps the two separate: first what detectors record, then what stories people tell about it.

## Photons: energy and momentum in packets

A **photon** is one quantum of electromagnetic radiation, with energy set by frequency f and wavelength λ:

$$ E = h f = h c / λ $$

Here h = 6.626 × 10⁻³⁴ J·s is **Planck's constant**, c = 3.00 × 10⁸ m/s, and f = c/λ. The constant h is small. That single fact explains why quantum effects hide at workshop scale and dominate at atomic scale. A 500 nm photon, green light, carries E = 1240/500 ≈ 2.48 eV, using the shortcut E in electron-volts ≈ 1240/λ with λ in nanometres. One electron-volt, 1 eV = 1.602 × 10⁻¹⁹ J, is the energy one electron gains crossing 1 volt.

Photons also carry **momentum**, despite having no rest mass:

$$ p = E / c = h / λ $$

Compton scattering, X-rays bouncing off electrons with a wavelength shift matching this momentum, demonstrated it in 1923. Radiation pressure is the same fact at low energy: sunlight pushes on a solar sail because photons carry momentum and hand it over on reflection. Small, but real, and measured.

Note the pattern. For light, the wave quantities f and λ are tied to the particle quantities E and p through h. Frequency is energy in units of h. Wavelength is h divided by momentum. Louis de Broglie, in 1924, proposed that this is not a special property of light.

## De Broglie's hypothesis

**De Broglie's hypothesis** states that any particle with momentum p has an associated **matter wavelength**:

$$ λ = h / p = h / (m v) $$

for a non-relativistic particle of mass m and speed v. It was a hypothesis when proposed, an extrapolation by symmetry, with no direct evidence. Three years later Davisson and Germer diffracted electrons from a nickel crystal and measured a wavelength matching h/p (Topic 4). Thomson diffracted electrons through thin metal foil the same year. The hypothesis became a demonstrated result: electrons, neutrons, atoms, and even large molecules produce interference and diffraction patterns with fringe spacing set by h/p.

Hold the logic correctly. De Broglie did not prove matter waves by analogy; analogy only suggested where to look. Crystals supplied the test because crystal plane spacings, about 0.1 nm to 0.4 nm, match electron wavelengths at tens of volts. The experiment decided.

## Why you never see a football diffract

The formula applies to everything. It predicts observable wave behaviour only when λ is comparable to the openings or obstacles involved. A 0.145 kg ball at 40 m/s has p = 5.8 kg·m/s and λ = 1.1 × 10⁻³⁴ m. A doorway is about 10³⁴ wavelengths wide. Diffraction angles scale as λ divided by opening size, so the spreading is zero for every practical purpose. The ball is not exempt from quantum mechanics. Its wavelength is simply too small to matter, and its interactions with air, light, and surfaces destroy any delicate phase relations anyway, a process called decoherence, treated later in the course.

An electron is the opposite extreme. At v = 1.0 × 10⁶ m/s, p = 9.11 × 10⁻²⁵ kg·m/s and λ = 0.73 nm, the size of a few atoms. Slits and crystals of that scale exist. So electrons diffract where balls cannot, not because electrons are special, but because h/p lands in a buildable range.

This is the engineering reading of duality: a scale question. Compute λ, compare it with the geometry, and you know whether wave behaviour will show up in your device. Electron microscopes, neutron diffraction instruments, and atom interferometers are all designed around that comparison.

## What "wave-particle duality" does and does not claim

**Wave-particle duality** is the shorthand for this: quantum objects produce interference patterns, a wave phenomenon, built from individual localised detection events, a particle phenomenon. A single electron arrives at one spot on a screen. Many electrons accumulate into fringes (Topic 3). Neither classical picture alone fits both facts.

The demonstrated results are the patterns, the thresholds, the discrete clicks, and the quantitative match with h/p and E = hf. Interpretations, such as a physical wave guiding a particle, a collapse of possibilities at measurement, or many branching worlds, go beyond the data and disagree with each other while predicting the same laboratory numbers. This sprint teaches the predictive machinery: wavelengths, amplitudes, probabilities, uncertainty limits. Where interpretation enters, it is labelled as interpretation.

> **Misconception:** "An electron is sometimes a wave and sometimes a particle, switching depending on the experiment." Wrong as stated. The electron is a quantum object that is neither a classical wave nor a classical particle. Different experiments reveal different aspects: interference experiments show phase-dependent probability patterns, detection shows localised events. The switching story adds nothing predictive and misleads when both aspects appear in one setup, as in Topic 3.

## Worked examples

**Example 1 — photon energy and momentum.** Green light, λ = 500 nm. Energy: E = 1240/500 = 2.48 eV = 2.48 × 1.602 × 10⁻¹⁹ = 3.97 × 10⁻¹⁹ J. Momentum: p = h/λ = 6.626 × 10⁻³⁴ / 5.00 × 10⁻⁷ = 1.33 × 10⁻²⁷ kg·m/s. Check with p = E/c: 3.97 × 10⁻¹⁹ / 3.00 × 10⁸ = 1.32 × 10⁻²⁷ kg·m/s. Agreement confirms the arithmetic.

**Example 2 — electron with the same wavelength.** An electron with λ = 500 nm has the same momentum, p = 1.33 × 10⁻²⁷ kg·m/s, but speed v = p/m = 1.33 × 10⁻²⁷ / 9.11 × 10⁻³¹ = 1460 m/s, and kinetic energy p²/(2m) = 9.6 × 10⁻²⁵ J ≈ 6.0 × 10⁻⁶ eV. Same wavelength, utterly different energy. Wavelength fixes momentum, not energy, for a massive particle. That is why slow electrons and visible photons diffract through the same geometry but interact very differently with matter.

**Example 3 — scale check.** A person of 70 kg walking at 1.4 m/s: p = 98 kg·m/s, λ = 6.626 × 10⁻³⁴ / 98 = 6.8 × 10⁻³⁶ m. Compare with the Planck length, 1.6 × 10⁻³⁵ m: the walking person's wavelength is smaller still. No aperture can be built at that scale; the number is a consistency check of the formula, not a measurable fringe spacing.

## Calculation exercises

1. A red LED emits at 650 nm. Find the photon energy in eV and joules, and the photon momentum.
2. An X-ray photon has energy 10 keV. Find its wavelength and momentum.
3. An electron moves at 2.0 × 10⁶ m/s. Find its momentum, de Broglie wavelength, and kinetic energy in eV.
4. A neutron, mass 1.675 × 10⁻²⁷ kg, moves at 2200 m/s, typical of a thermal neutron. Find its wavelength and compare with crystal spacings near 0.2 nm.
5. What speed must an electron have for λ = 0.10 nm? What accelerating voltage from rest gives that speed?
6. A helium atom, mass 6.64 × 10⁻²⁷ kg, moves at 1000 m/s. Find its wavelength.
7. A dust grain of mass 1.0 × 10⁻⁹ kg drifts at 1.0 mm/s. Find λ and state whether diffraction through a 1 µm slit could ever be observed.
8. A photon and an electron both have λ = 0.10 nm. Compare their momenta and energies.

## Essay prompts

1. De Broglie's proposal was an extrapolation by symmetry. Explain what evidence turned it from hypothesis into demonstrated result, and why the analogy alone proved nothing.
2. "Everything is a wave" is a common slogan. Using numbers from this topic, state precisely what is true in it and what practical conclusion does not follow for macroscopic objects.
3. Separate, in two lists, the demonstrated facts of the photoelectric effect from any interpretation of what a photon "is". Why does the distinction matter for engineering use?

## Solutions

1. E = 1240/650 = 1.91 eV = 3.06 × 10⁻¹⁹ J. p = h/λ = 6.626 × 10⁻³⁴ / 6.50 × 10⁻⁷ = 1.02 × 10⁻²⁷ kg·m/s.
2. λ = 1240 eV·nm / 10000 eV = 0.124 nm. p = h/λ = 6.626 × 10⁻³⁴ / 1.24 × 10⁻¹⁰ = 5.34 × 10⁻²⁴ kg·m/s.
3. p = 9.11 × 10⁻³¹ × 2.0 × 10⁶ = 1.82 × 10⁻²⁴ kg·m/s. λ = 6.626 × 10⁻³⁴ / 1.82 × 10⁻²⁴ = 0.36 nm. Kinetic energy = (1/2) m v² = 1.82 × 10⁻¹⁸ J = 11.4 eV.
4. p = 1.675 × 10⁻²⁷ × 2200 = 3.69 × 10⁻²⁴ kg·m/s. λ = 0.18 nm, directly comparable to crystal spacings, which is why thermal neutrons are a standard diffraction probe.
5. p = h/λ = 6.626 × 10⁻²⁴ kg·m/s, v = p/m = 7.3 × 10⁶ m/s. Energy = p²/(2m) = 2.41 × 10⁻¹⁷ J = 150 eV, so about 150 V of acceleration.
6. p = 6.64 × 10⁻²⁴ kg·m/s, λ = 0.10 nm. Atoms at thermal speeds have atomic-scale wavelengths.
7. p = 1.0 × 10⁻¹² kg·m/s, λ = 6.6 × 10⁻²² m. Diffraction angle through a 1 µm slit is about λ/a = 6.6 × 10⁻¹⁶ rad. Unobservable, and decoherence would erase phase long before.
8. Momenta are equal: p = h/λ = 6.63 × 10⁻²⁴ kg·m/s. Photon energy: 1240/0.10 = 12400 eV. Electron energy: p²/(2m) = 150 eV (from exercise 5). Same λ and p, energies differ by a factor of about 80.

## Summary

Photons carry E = hf and p = h/λ. De Broglie proposed λ = h/p for matter; electron diffraction confirmed it quantitatively. Wave behaviour is observable when λ matches the geometry, true for electrons, neutrons, and atoms, hopeless for macroscopic objects. Duality names the joint facts of interference patterns and localised detections; interpretations beyond the predictions are labelled as such.

**What you can now do:** compute photon energy and momentum, compute de Broglie wavelengths, and judge from λ versus geometry whether wave behaviour can appear in a device.

Forward link: Topic 2 turns λ = h/p into a working tool, especially the accelerating-voltage formula used in every electron instrument.
