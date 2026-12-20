# Topic 6 — Diffraction Limits of Telescopes

A 200 mm telescope in a backyard near the equator, on a steady night, splits double stars near 1 arcsecond and shows lunar craters a few kilometres across. The same telescope on a turbulent night, heat rising from concrete, shows boiling blobs several arcseconds wide. The mirror did not change. The atmosphere inserted a worse aperture in front of it. Telescope resolution is therefore two problems: diffraction at the mirror, which you can calculate exactly, and seeing through air, which you must measure, site-select, and increasingly correct.

## Diffraction limit versus aperture

For a telescope mirror or lens of diameter D, Rayleigh angle θ_R = 1.22 λ ÷ D. At λ = 550 nm, convenient form: θ_R in arcseconds ≈ 138 ÷ D_mm. Check: D = 100 mm gives 1.38 arcseconds. D = 200 mm gives 0.69. D = 1000 mm gives 0.138. Hubble D = 2400 mm gives 0.058 arcseconds. A future 39 m mirror gives 0.0035 arcseconds in visible light, if atmosphere and engineering allowed diffraction-limited delivery, which is the hard part.

Wavelength matters equally. Infrared λ = 2.2 μm is four times visible, so θ_R is four times larger for same D. Radio λ = 21 cm, hydrogen line, with D = 100 m dish: θ_R = 1.22 × 0.21 ÷ 100 = 2.56 × 10^-3 rad ≈ 528 arcseconds ≈ 8.8 arcminutes. A huge dish, coarse angle. That is why radio astronomers link dishes across continents: interferometry synthesises a huge effective D. Very long baseline interferometry reaches microarcsecond resolution, imaging black hole shadows, by correlating signals from telescopes thousands of kilometres apart. Effective aperture is baseline, not dish size, for resolution; collecting area still sets sensitivity.

Light grasp is separate. Collecting area scales as D^2. Double D, four times photons, objects about 1.5 magnitudes fainter reachable in same time, and resolution twice finer. Aperture buys both. Cost, mass, and dome size scale brutally faster, which is why segmented mirrors and thin active mirrors exist.

## Seeing: the atmosphere as bad optics

Air cells of slightly different temperature and density bend light by varying amounts. Star image dances and blurs to a **seeing disc**, typically 0.5 to 2 arcseconds at good sites, worse in cities and near ground. **Seeing** is quoted as full width at half maximum of a long-exposure star image. If seeing is 1.5 arcseconds, a 200 mm telescope, diffraction 0.69 arcseconds, and a 2 m telescope, diffraction 0.069 arcseconds, deliver similar long-exposure sharpness. Bigger mirror collects more light, resolves no finer, until correction arrives.

The coherence scale **Fried parameter**, r₀, is the aperture size over which atmosphere is roughly coherent, often 10 cm to 20 cm in visible light at good sites. Seeing angle is about λ ÷ r₀. For r₀ = 0.15 m, λ = 550 nm: 3.7 × 10^-6 rad ≈ 0.76 arcseconds. Telescope larger than r₀ sees many independent patches; image breaks into speckles. Short exposures freeze speckles; **speckle imaging** and **lucky imaging**, selecting sharpest frames, recover near-diffraction detail for bright objects. Planetary imagers with modest telescopes use lucky imaging routinely: thousands of video frames, stack best few percent.

Site selection is engineering: high altitude, dry air, laminar flow over ocean or desert, away from heat sources. Mauna Kea, Atacama, La Palma earn their telescopes. A rooftop in a hot city is the opposite. Local seeing from tube currents and warm mirror can dominate; cooling mirror to ambient and ventilating tube are cheap resolution.

## Adaptive optics

**Adaptive optics**, AO, measures atmospheric distortion with a wavefront sensor, often using a bright star or laser guide star creating an artificial beacon in sodium layer near 90 km altitude, then deforms a flexible mirror hundreds to thousands of times per second to cancel distortion. Result: near-diffraction-limited images from ground, especially in infrared where r₀ is larger and correction easier. Visible-light AO is harder: smaller r₀, faster timescales, more actuators.

AO does not repeal diffraction. It restores the mirror's diffraction limit that atmosphere stole. A 10 m telescope with AO in infrared delivers detail Hubble cannot, because D is larger. Hubble's advantage remains stable PSF, low background, ultraviolet access, and wide sharp field. Ground and space are complements, not rivals, once numbers are stated.

## Central obstruction, contrast, and design

Reflectors place secondary mirror in incoming beam. **Central obstruction** ratio, secondary diameter divided by primary, often 0.25 to 0.40, moves light from Airy disc to rings, lowering contrast at mid spatial frequencies. Planetary detail, low contrast, suffers first. Refractors, unobstructed, give clean Airy pattern and high contrast per aperture, but large lenses sag, cost, and suffer chromatic aberration unless complex. Catadioptric designs fold path compactly with obstruction trade-off accepted.

Collimation, alignment of optics, matters at same level. A misaligned 200 mm telescope can perform like a much smaller aperture. Diffraction limit assumes perfect figure, alignment, focus, thermal equilibrium. Real resolution budget: diffraction, seeing, optics quality, collimation, focus, tracking, detector sampling. Weakest link again.

Detector sampling for telescopes: pixel angular size should be about one third to one half of seeing or Airy width for critical sampling. Oversampling spreads light over pixels, raising read-noise impact. Undersampling wastes resolution. Focal length, pixel size, and seeing must be chosen together: plate scale in arcseconds per pixel = 206265 × pixel size ÷ focal length, same units.

## Resolution in practice: Moon, planets, double stars

Moon at 384400 km: 200 mm diffraction s ≈ 1.3 km, Topic 5. Seeing 1 arcsecond corresponds to s = L θ = 3.844 × 10^8 × 4.85 × 10^-6 ≈ 1.9 km. Comparable. Lucky imaging beats seeing toward diffraction. Jupiter at about 600 million km typical: 1 arcsecond is about 2900 km. Great Red Spot, about 16000 km, spans roughly 5.5 arcseconds, easy. Fine cloud detail near 1000 km needs sub-arcsecond delivery. Double stars test resolution cleanly because point sources, known separations, high contrast.

Exoplanet imaging is contrast plus resolution: planet 0.1 arcsecond from star, 10^9 to 10^10 times fainter. Coronagraph plus AO plus post-processing. Resolution formula alone never tells whole story.

> **Misconception:** "A bigger telescope always shows finer detail, so buy maximum aperture first." Wrong under seeing-limited conditions. Past D where θ_R falls below seeing, extra aperture buys light grasp, not sharpness, unless AO or lucky imaging applies. A well-collimated 150 mm telescope, cooled, at a dark steady site, out-resolves a hot misaligned 300 mm telescope on concrete. Aperture is necessary. It is not sufficient.

## Worked examples

**Example 1 — seeing versus diffraction.** D = 400 mm, λ = 550 nm. θ_R = 138 ÷ 400 = 0.345 arcseconds. Seeing 1.2 arcseconds dominates by factor about 3.5. Long-exposure resolution about 1.2 arcseconds. Lucky imaging or AO needed to approach 0.35. Check r₀ implied by seeing: θ ≈ λ ÷ r₀, θ = 1.2 ÷ 206265 = 5.8 × 10^-6 rad, r₀ = 550 × 10^-9 ÷ 5.8 × 10^-6 ≈ 0.095 m = 9.5 cm. Plausible mediocre seeing.

**Example 2 — interferometry baseline.** Two radio telescopes baseline B = 8000 km, λ = 1.3 mm, Event Horizon Telescope regime. θ ≈ λ ÷ B = 1.3 × 10^-3 ÷ 8.0 × 10^6 = 1.6 × 10^-10 rad ≈ 33 microarcseconds. That scale imaged M87 black hole shadow, about 42 microarcseconds across. Order-of-magnitude agreement is the check.

**Example 3 — plate scale.** Telescope f = 2000 mm, pixel 3.76 μm. Plate scale = 206265 × 3.76 × 10^-3 mm ÷ 2000 mm = 0.388 arcseconds per pixel. Seeing 1.2 arcseconds spans about 3.1 pixels. Good sampling. Airy disc diameter angle 2 θ_R for D = 200 mm is 1.38 arcseconds, about 3.6 pixels. Also sampled.

## Calculation exercises

1. θ_R at 550 nm for D = 60 mm, 130 mm, 300 mm, 8 m. Use 138 ÷ D_mm where suitable.
2. Seeing 2.0 arcseconds. What D has θ_R equal to seeing at 550 nm? Comment on larger apertures without AO.
3. r₀ = 20 cm, λ = 550 nm. Estimate seeing angle in arcseconds.
4. Infrared λ = 2.2 μm, D = 10 m. θ_R in arcseconds. Compare visible θ_R for same D.
5. Moon detail: seeing 0.8 arcseconds. Linear scale at Moon distance 384400 km?
6. Plate scale: f = 1000 mm, pixel 4.0 μm. Arcseconds per pixel? Pixels across seeing disc 1.5 arcseconds?
7. Collecting area ratio and magnitude gain, D = 400 mm versus D = 200 mm. Magnitude gain = 2.5 log10 of area ratio; log10 4 ≈ 0.602.
8. Baseline needed for θ = 10 microarcseconds at λ = 550 nm, using θ ≈ λ ÷ B. Convert angle to radians first.

## Essay prompts

1. Explain to a buyer why aperture, seeing, collimation, and cooling form one resolution budget. Give a purchase recommendation for planetary imaging from a city rooftop versus dark rural site.
2. Adaptive optics restores diffraction limit; it does not exceed it. Explain measurement and correction loop, why infrared is easier, and what laser guide stars solve.
3. Interferometry achieves resolution of a huge aperture without huge collecting area. Explain what is gained, what is not, and why imaging with sparse baselines is computationally hard.

## Solutions

1. 60 mm: 2.30 arcseconds. 130 mm: 1.06 arcseconds. 300 mm: 0.46 arcseconds. 8 m = 8000 mm: 0.017 arcseconds.
2. D_mm = 138 ÷ 2.0 = 69 mm. Larger apertures collect more light but long-exposure sharpness stays near seeing without correction or frame selection.
3. θ ≈ 550 × 10^-9 ÷ 0.20 = 2.75 × 10^-6 rad ≈ 0.57 arcseconds. Excellent seeing.
4. θ_R = 1.22 × 2.2 × 10^-6 ÷ 10 = 2.68 × 10^-7 rad ≈ 0.055 arcseconds. Visible: four times smaller, ≈ 0.014 arcseconds.
5. θ = 0.8 ÷ 206265 = 3.88 × 10^-6 rad. s = 3.844 × 10^8 × 3.88 × 10^-6 ≈ 1490 m ≈ 1.5 km.
6. Plate scale = 206265 × 0.0040 ÷ 1000 = 0.825 arcseconds per pixel. Seeing disc spans 1.5 ÷ 0.825 ≈ 1.8 pixels. Slightly undersampled; longer f or smaller pixels would sample better.
7. Area ratio = (400 ÷ 200)^2 = 4. Magnitude gain = 2.5 × 0.602 ≈ 1.5 magnitudes.
8. 10 microarcseconds = 10 × 10^-6 ÷ 206265 rad = 4.85 × 10^-11 rad. B ≈ λ ÷ θ = 550 × 10^-9 ÷ 4.85 × 10^-11 ≈ 11300 m ≈ 11 km. Optical interferometers use baselines of hundreds of metres for milliarcseconds; microarcseconds in visible needs kilometres and extreme path control.

## Summary

Telescope diffraction limit is θ_R = 1.22 λ ÷ D, about 138 ÷ D_mm arcseconds at 550 nm. Atmospheric seeing, typically 0.5 to 2 arcseconds, often dominates ground-based long exposures; Fried parameter r₀ sets coherence scale. Lucky imaging, speckle methods, site selection, cooling, collimation, and adaptive optics recover toward diffraction limit. Central obstruction trades contrast. Interferometry synthesises huge effective aperture for resolution without matching collecting area. Sampling must match PSF and seeing.

**What you can now do:** compute telescope diffraction limits across wavelengths, compare with seeing, estimate r₀, choose plate scale, and judge aperture claims against site and correction.

Forward link: Topic 7 turns from far away and huge to near and tiny: microscope resolution, numerical aperture, immersion oil, and methods that beat the classical limit by changing the rules.
