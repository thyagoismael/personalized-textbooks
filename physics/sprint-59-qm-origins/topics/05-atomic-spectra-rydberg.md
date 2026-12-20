# Topic 5 — Atomic Spectra and the Rydberg Formula

Pass sunlight through a prism and you get a continuous rainbow. Pass light from a hot hydrogen discharge tube through a prism and you get a few sharp coloured lines on darkness. Sodium vapour gives two close yellow lines, the colour of old street lamps. Each element has its own line pattern, a fingerprint. Spectroscopy identified elements in the Sun before they were found on Earth, and it forced atomic theory to explain why only specific frequencies appear.

## Emission and absorption spectra

An **emission spectrum** is the set of wavelengths a hot, dilute gas radiates. An **absorption spectrum** is the set of wavelengths a cooler gas removes from a continuous background. Kirchhoff's laws, 1859, summarise: a hot dense source gives a continuous spectrum; a hot dilute gas gives bright lines; a cool gas in front of a continuous source gives dark lines at the same wavelengths it would emit. The Sun's spectrum has dark Fraunhofer lines because cooler gases in its outer layers absorb at their characteristic wavelengths. Helium was detected in those lines in 1868, decades before isolation on Earth. Demonstrated result: line positions identify elements across astronomical distances. That is the foundation of astrophysics and of chemical analysis by flame and plasma emission.

Why lines at all? A classical atom, electron orbiting a nucleus, should radiate continuously as it spirals in, sweeping through all frequencies while collapsing in about 10^-11 s. Real atoms are stable and radiate only at discrete frequencies. Two classical failures at once: stability and discreteness. Any successful atomic model must fix both.

Rutherford's scattering experiments, 1909 to 1911, showed the atom's positive charge and most mass concentrated in a tiny nucleus, radius near 10^-15 m against atomic radius near 10^-10 m. The atom is mostly empty space. That model, correct about the nucleus, made the stability problem sharper: a classical orbiting electron accelerates, accelerated charges radiate, so the orbit decays. Something non-classical holds atoms up and selects their frequencies.

## Hydrogen lines and Balmer's formula

Hydrogen is the simplest atom and its visible lines were measured precisely. Balmer, 1885, a schoolteacher, found that visible hydrogen wavelengths fit

$$ 1/λ = R_H (1/2^2 − 1/n^2),   n = 3, 4, 5, ... $$

with R_H = 1.097 × 10^7 m^-1, the **Rydberg constant** for hydrogen. Check n = 3: 1/λ = 1.097 × 10^7 × (0.250 − 0.111) = 1.097 × 10^7 × 0.139 = 1.524 × 10^6 m^-1, so λ = 656 nm, the red H-alpha line. n = 4: (0.250 − 0.0625) = 0.1875, 1/λ = 2.057 × 10^6, λ = 486 nm, blue-green. n = 5: 434 nm, violet. As n grows, lines crowd toward a limit at 1/λ = R_H/4, λ = 365 nm. That convergence and limit are visible in real spectra.

Rydberg generalised: 1/λ = R_H (1/n1^2 − 1/n2^2), with integers n2 greater than n1. Series are named by n1. n1 = 1: **Lyman series**, ultraviolet. n1 = 2: **Balmer series**, visible. n1 = 3: **Paschen series**, infrared. Lyman-alpha, n2 = 2 to n1 = 1: 1/λ = 1.097 × 10^7 × (1 − 0.25) = 8.23 × 10^6 m^-1, λ = 122 nm. Paschen-alpha, 4 to 3: (1/9 − 1/16) = 0.0486, λ = 1875 nm. One constant and two integers generate the whole hydrogen spectrum. Numerology that precise is a clue to structure, not coincidence.

The formula's form suggests differences. If each integer n labels a state with energy E_n proportional to −1/n^2, then a photon emitted in a jump from n2 to n1 carries E = E_n2 − E_n1, and 1/λ = E/(h c) gives exactly the Rydberg form. Ritz's combination principle noted that spectral frequencies are differences of **terms**. The atom has discrete energy levels. Light carries away the difference. Topic 6 builds the model that produces E_n = −13.6 eV/n^2, from which R_H follows. For now, treat levels as an inference from data: strong, quantitative, and testable.

## Energy levels from spectra

Convert line wavelengths to photon energies with 1240/λ(nm). H-alpha: 1240/656 = 1.89 eV. H-beta: 1240/486 = 2.55 eV. Balmer limit: 1240/365 = 3.40 eV. That limit is the energy needed to remove the electron from the n = 2 level entirely, **ionisation** from that level. Lyman limit: n1 = 1, λ = 91.2 nm, energy 13.6 eV, the ionisation energy from the ground state. Measured hydrogen ionisation energy is 13.6 eV. The spectrum hands you the level structure: ground level at −13.6 eV relative to a free electron at rest, n = 2 at −3.40 eV, n = 3 at −1.51 eV, since 13.6/9 = 1.51. Check H-alpha: −1.51 − (−3.40) = 1.89 eV. Correct.

Absorption is the same bookkeeping upward. A hydrogen atom in n = 1 absorbs only photons matching a level difference: 10.2 eV to reach n = 2, Lyman-alpha, or 12.1 eV to n = 3, or at least 13.6 eV to ionise. A 5 eV photon cannot be absorbed by ground-state hydrogen at all, in the single-photon regime. It passes through. This selectivity is why gases are transparent at most wavelengths and opaque at their lines, and why stellar atmospheres imprint dark lines.

Multi-electron atoms have richer spectra because electron-electron interactions split levels. Sodium's yellow doublet, 589.0 and 589.6 nm, is a split level pair, a hint of electron spin and fine structure beyond this sprint. The pattern, discrete levels and difference frequencies, survives. Precision spectroscopy remains a frontier: hydrogen line frequencies are measured to parts in 10^15, testing quantum electrodynamics. The school prism and the atomic clock are the same physics at different precision.

> **Misconception:** "Spectral lines are the colours of the element, like paint." Lines are transition energies, not pigments. The same hydrogen emits red H-alpha in a discharge, absorbs it in a stellar atmosphere, and is transparent to 5 eV photons from the ground state. What you see depends on which levels are populated, which depends on temperature and excitation. Colour of a lamp is engineering plus level structure, not an essence.

## Worked examples

**Example 1 — Paschen limit.** n1 = 3, n2 infinite: 1/λ = R_H/9 = 1.219 × 10^6 m^-1, λ = 820 nm. Photon energy 1240/820 = 1.51 eV, matching E_3 magnitude. Infrared, just beyond visible red.

**Example 2 — which series?** A hydrogen line at 102.6 nm. Energy: 1240/102.6 = 12.09 eV. Try Lyman: 13.6 × (1 − 1/n2^2) = 12.09 gives 1 − 1/n2^2 = 0.889, 1/n2^2 = 0.111, n2 = 3. It is Lyman-beta, 3 to 1. Balmer energies max at 3.40 eV, so ultraviolet lines cannot be Balmer. Energy scale identifies the series before arithmetic.

**Example 3 — absorption selectivity.** Ground-state hydrogen is illuminated with 500 nm light, 2.48 eV, then with 121.6 nm light, 10.2 eV. The 500 nm photons match no level difference from n = 1 and are not absorbed. The 121.6 nm photons are absorbed, lifting atoms to n = 2, which then re-emit, often in another direction, scattering Lyman-alpha. Astronomers see this scattering throughout interstellar gas. Same atom, opposite behaviour, decided by one energy match.

## Calculation exercises

1. Compute wavelengths of Balmer lines n = 6 and n = 7. Where do they lie relative to the series limit?
2. Compute Lyman-beta and Lyman-gamma wavelengths, n2 = 3 and 4 to n1 = 1.
3. Find photon energy for Paschen-alpha, 4 to 3, and its wavelength. Confirm both routes agree.
4. An electron falls from n = 5 to n = 2 in hydrogen. Find photon energy and wavelength, and name the series.
5. What minimum photon energy ionises hydrogen from n = 3? What wavelength is that?
6. Sodium doublet lines are 589.0 and 589.6 nm. Compute both energies and their difference in eV. Comment on the scale.
7. A star shows H-alpha absorption shifted to 660 nm. Estimate radial velocity using Δλ/λ = v/c for slow speeds, and state direction.
8. Ground-state hydrogen absorbs a 13.0 eV photon? A 14.0 eV photon? For the second, find the freed electron's kinetic energy.

## Essay prompts

1. Kirchhoff's laws and Fraunhofer lines let us analyse stars we cannot touch. Explain the chain of reasoning and one way it could mislead.
2. Balmer's formula was numerology before it was theory. What features of the formula suggested energy levels rather than, say, vibrating strings with harmonics?
3. Classical atoms should collapse and radiate continuously. State both failures quantitatively and what any replacement model must deliver.

## Solutions

1. n = 6: (1/4 − 1/36) = 0.2222, 1/λ = 2.438 × 10^6, λ = 410 nm. n = 7: (0.250 − 0.0204) = 0.2296, λ = 397 nm. Both approach the 365 nm limit from above, crowding together.
2. Lyman-beta: computed above, 102.6 nm. Lyman-gamma, 4 to 1: (1 − 1/16) = 0.9375, 1/λ = 1.028 × 10^7, λ = 97.3 nm.
3. E = 13.6 × (1/9 − 1/16) = 13.6 × 0.0486 = 0.661 eV. λ = 1240/0.661 = 1876 nm. Rydberg route: 1/λ = 1.097 × 10^7 × 0.0486 = 5.33 × 10^5 m^-1, λ = 1876 nm. Agreement required, since both encode the same levels.
4. E = 13.6 × (1/4 − 1/25) = 13.6 × 0.21 = 2.856 eV. λ = 1240/2.856 = 434 nm. Balmer series, H-gamma.
5. From n = 3, binding is 13.6/9 = 1.51 eV. λ = 1240/1.51 = 821 nm, the Paschen limit.
6. 1240/589.0 = 2.1053 eV. 1240/589.6 = 2.1031 eV. Difference 0.0022 eV, about a thousandth of the transition energy. Fine splitting, small correction, real structure.
7. Δλ = 660 − 656.3 = 3.7 nm. v/c = 3.7/656.3 = 0.00564, v ≈ 1690 km/s, receding, since wavelength increased. Large for a star; more typical of a galaxy. Check plausibility before publishing.
8. 13.0 eV matches no level difference from ground, next is 10.2, then 12.1, then continuum at 13.6, so no absorption in single-photon regime. 14.0 eV ionises, leaving electron kinetic energy 14.0 − 13.6 = 0.40 eV.

## Summary

Hot dilute gases emit discrete lines; cool gases absorb at the same wavelengths. Hydrogen lines obey 1/λ = R_H (1/n1^2 − 1/n2^2), implying discrete energy levels E_n = −13.6 eV/n^2 and photons carrying level differences. Series limits give ionisation energies. Classical orbiting electrons explain neither stability nor lines. Spectroscopy identifies composition at a distance and measures level structure precisely.

**What you can now do:** compute hydrogen wavelengths and energies for any transition, identify series by energy scale, and explain emission, absorption, and ionisation as level bookkeeping.

Forward link: Topic 6 builds Bohr's model, which derives those levels from quantised angular momentum and predicts R_H from fundamental constants.
