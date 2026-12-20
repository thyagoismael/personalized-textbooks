# Topic 8 — Observations II: The Event Horizon Telescope and the Black Hole Shadow

In April 2019 the Event Horizon Telescope released an image of a glowing orange ring around a dark centre: the shadow of M87∗, the 6.5-billion-solar-mass black hole in the galaxy M87, 55 million light-years away. In 2022 the same collaboration imaged Sagittarius A∗, our own galaxy's black hole. These pictures are not photographs in the ordinary sense — they are reconstructions from radio data gathered by telescopes across the Earth acting as one instrument the size of the planet. They show, for the first time, the photon-sphere-scale structure predicted in Topic 3: a dark shadow of radius about 2.6r_s, ringed by hot accreting gas whose light has been bent around the hole. This topic explains how the imaging works, what the two shadows measure, and what remains open.

## Interferometry on a planetary scale

Angular resolution scales as wavelength divided by telescope size:

$$ θ ∼ λ/D $$

To resolve the roughly 40-microarcsecond shadow of M87∗ at a wavelength of 1.3 mm (230 GHz radio) requires a baseline D ∼ λ/θ ≈ 1.3 × 10⁻³ m/2 × 10⁻¹⁰ ≈ 6500 km — comparable to Earth's diameter. No single dish can be built that large, so the aperture must be synthesised from separated telescopes whose signals are combined with precise timing. The Event Horizon Telescope therefore links radio dishes on several continents, from Hawaii and Arizona to Chile, Spain, and the South Pole, recording the incoming waves with atomic-clock timestamps and correlating them later. This is very-long-baseline interferometry: each pair of telescopes measures one Fourier component of the sky brightness, and imaging algorithms reconstruct a picture consistent with all components. The data volume is so large that hard drives are physically shipped to correlation centres.

Two targets are accessible. M87∗ is enormous and relatively distant; Sagittarius A∗ is a thousand times less massive but a thousand times closer, so their shadows have similar angular size, about 42 and 52 microarcseconds in ring diameter respectively. They differ in behaviour: M87∗ evolves slowly, over days, so a single night's data gives a stable image, while Sagittarius A∗ flickers on minutes — its ISCO orbital period is about 33 minutes — so the source changes during the observation, complicating reconstruction. That both images show a ring of the predicted size, with a dark interior, is already a strong result.

## Reading the shadow

The dark region is the shadow of Topic 3: light rays with impact parameter below b_c ≈ 2.60r_s are captured, so the hole appears as a dark disk larger than the horizon. The bright ring is emission from hot gas near the hole, lensed around it; some photons loop halfway or fully around the photon sphere before escaping, contributing a thin, sharp photon ring inside the broader glow. The ring is brighter on one side because gas orbiting toward us is Doppler-boosted and gas receding is dimmed — relativistic beaming at orbital speeds of order c/2 near the ISCO. From the ring's diameter and the independently measured distance, the mass follows directly, since shadow size is proportional to M: M87∗ at 6.5 × 10⁹ M_sun and Sagittarius A∗ at about 4 × 10⁶ M_sun, consistent with stellar-orbit measurements. The shadow's near-circular shape constrains spin and viewing angle; a rapidly spinning hole viewed edge-on would show a distinctly flattened, asymmetric shadow, which is not seen, in part because M87's jet points fairly close to our line of sight.

Just as important is what the images rule out. A material surface at the horizon scale would glow; the observed darkness, with the central brightness depressed by a large factor relative to the ring, is consistent with a horizon that absorbs light and inconsistent with many exotic compact-object alternatives. The measured ring diameters agree with general relativity's prediction to within the uncertainties, testing the Kerr geometry at the photon sphere — the strongest-field region ever imaged.

## The wider observational landscape

The shadow images complement other evidence assembled over decades. Stars orbiting Sagittarius A∗, notably S2 with its 16-year period and closest approach of about 120 AU, trace Keplerian ellipses around a dark mass of 4.3 × 10⁶ M_sun, with relativistic precession of the orbit now measured; the mass must be confined within S2's pericentre, giving a density no stable star cluster can match. X-ray binaries such as Cygnus X-1 show compact objects above the neutron-star mass limit with no surface signatures. Gravitational-wave mergers (Topic 7) observe horizons forming and ringing down. Quasar spectra show gas orbiting at thousands of kilometres per second within light-days of a central engine whose luminosity demands accretion efficiency far beyond fusion. No single line of evidence is the whole story; together they converge on the same object described in Topics 1–4, with mass and spin as its only parameters.

## Open questions

Much remains unresolved. How supermassive black holes grew to billions of solar masses within the first billion years of cosmic history is unknown; the seeds may have been massive stars, direct-collapse gas clouds, or primordial holes. The information paradox (Topic 5) awaits a quantum theory of gravity that makes testable predictions. Intermediate-mass black holes, between stellar and supermassive, are only beginning to be found, in mergers and in dense star clusters. Next-generation instruments — more EHT dishes and higher frequencies for sharper images and movies of Sagittarius A∗, space interferometers for gravitational waves, and X-ray observatories mapping disk inner edges — will measure spin, test Kerr geometry more precisely, and watch accretion and jet launching in real time. The black hole has moved from a solution of equations that even Einstein doubted could form, to an observed object with a measured shadow; the frontier now is precision.

> **Misconception:** The EHT image is a direct photograph of the event horizon's surface, taken by a very large camera. It is a reconstruction from interferometric radio data, and what it shows is not a surface but a shadow — the absence of light from captured rays — surrounded by lensed emission from gas. The horizon itself, at r_s, is smaller than the shadow and emits nothing. A related error is that the ring's orange colour is real; the colour is a false-colour rendering of radio brightness at 230 GHz, far outside the visible spectrum.

## Worked examples

**Example 1 — Resolution estimate.** At λ = 1.3 mm with a baseline D = 10,000 km, θ ∼ λ/D = 1.3 × 10⁻³/1.0 × 10⁷ = 1.3 × 10⁻¹⁰ rad. Converting (1 rad = 206265 arcseconds), θ ≈ 2.7 × 10⁻⁵ arcseconds = 27 microarcseconds. This is finer than the 42-microarcsecond M87∗ ring, so the ring is resolved, though only by a factor of about 1.5 — which is why reconstruction algorithms and careful calibration matter so much.

**Example 2 — Mass from shadow size.** M87's distance is 16.8 Mpc = 5.18 × 10²³ m. A ring diameter of 42 microarcseconds is 42 × 10⁻⁶/206265 ≈ 2.04 × 10⁻¹⁰ rad, so the linear diameter is 2.04 × 10⁻¹⁰ × 5.18 × 10²³ ≈ 1.06 × 10¹⁴ m. The shadow diameter should be 2b_c = 5.20r_s = 10.4GM/c², giving M = diameter × c²/(10.4G) ≈ 1.06 × 10¹⁴ × 9.00 × 10¹⁶/(10.4 × 6.67 × 10⁻¹¹) ≈ 1.38 × 10⁴⁰ kg ≈ 6.9 × 10⁹ M_sun, close to the published 6.5 × 10⁹ M_sun given the approximations (the bright ring is slightly larger than the shadow itself).

**Example 3 — Why two targets look similar.** Shadow angular size scales as M/D. M87∗: 6.5 × 10⁹ M_sun at 16.8 Mpc. Sagittarius A∗: 4.3 × 10⁶ M_sun at 8.2 kpc. The ratios M/D are 6.5 × 10⁹/16.8 × 10⁶ ≈ 387 and 4.3 × 10⁶/8200 ≈ 524, in units of M_sun per parsec — the same order of magnitude, hence similar angular sizes, with Sagittarius A∗ somewhat larger on the sky despite being 1500 times less massive.

## Exercises

1. Estimate the baseline needed to resolve a 50-microarcsecond shadow at λ = 1.3 mm. Compare with Earth's diameter, 12,700 km.
2. A black hole of 10⁹ M_sun sits at 100 Mpc. Estimate its shadow angular diameter in microarcseconds, scaling from M87∗ (42 microarcseconds, 6.5 × 10⁹ M_sun, 16.8 Mpc).
3. The EHT observes at 230 GHz. What is the wavelength, and why is this frequency chosen over much lower or higher radio frequencies? (Consider atmospheric transparency and resolution.)
4. S2 orbits Sagittarius A∗ with period 16 years and semi-major axis about 1000 AU. Use Kepler's third law, M = 4π²a³/(GP²), to estimate the central mass in M_sun.
5. Why is the bright ring asymmetric, and what does the bright side tell us about the gas motion?
6. Explain why the shadow is larger than the event horizon, giving the numerical factor for the radius.

### Solutions

1. θ = 50 × 10⁻⁶/206265 ≈ 2.42 × 10⁻¹⁰ rad. D ∼ λ/θ = 1.3 × 10⁻³/2.42 × 10⁻¹⁰ ≈ 5.4 × 10⁶ m = 5400 km, within Earth's diameter — feasible with intercontinental baselines, which is the EHT's design.
2. Angular size ∝ M/D: 42 × (10⁹/6.5 × 10⁹) × (16.8/100) ≈ 42 × 0.154 × 0.168 ≈ 1.1 microarcseconds, far below current resolution. Only the nearest, most massive holes are imageable today.
3. λ = c/f = 3.00 × 10⁸/2.30 × 10¹¹ ≈ 1.3 mm. Lower frequencies give worse resolution (θ ∝ λ) and the source becomes opaque; much higher frequencies are absorbed by atmospheric water vapour except at the driest high-altitude sites. The 230 GHz window balances resolution and transparency.
4. a = 1000 AU = 1.50 × 10¹⁴ m; P = 16 years = 5.05 × 10⁸ s. M = 4π²(1.50 × 10¹⁴)³/(6.67 × 10⁻¹¹ × (5.05 × 10⁸)²) ≈ 4π² × 3.38 × 10⁴²/(1.70 × 10⁷) ≈ 7.8 × 10³⁶ kg ≈ 3.9 × 10⁶ M_sun, consistent with the accepted 4.3 × 10⁶ M_sun given the rounded orbit.
5. Gas on the side orbiting toward Earth is Doppler-boosted (relativistic beaming), appearing brighter; the receding side is dimmed. The bright side therefore reveals the sense of rotation of the accretion flow on the sky.
6. Light bending enlarges the capture cross-section: rays with impact parameter up to b_c ≈ 2.60r_s are captured, because trajectories curve toward the hole near the photon sphere at 1.5r_s. The shadow radius is thus about 2.6 times the horizon radius, and its area about 6.75 times πr_s².

## Essay prompts

1. The EHT shadow, stellar orbits around Sagittarius A∗, X-ray binaries, and gravitational-wave mergers each probe black holes differently. Compare what each method measures directly, what it assumes, and how their agreement strengthens the case that the Kerr description is correct.
2. "We have photographed a black hole." Assess this headline: what exactly was measured, what was reconstructed, and in what sense the image shows the photon sphere rather than the horizon.
