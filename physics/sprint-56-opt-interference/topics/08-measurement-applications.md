# Topic 8 — Interference in Measurement

A machine local shop measures a shaft with a micrometer to about 10 μm. An interferometer measures displacement to nanometres, ten thousand times finer, without touching the part. That gap is why interference owns precision measurement: length, flatness, refractive index, spectrum, strain, and even depth inside the eye. This topic collects the applications, with numbers, and states the limits honestly. Sensitivity is never free. It is bought with coherence, stability, calibration, and care about what the fringe count actually means.

## Length and displacement

**Laser interferometers** for machine tools and coordinate-measuring machines count fringes as a retroreflector moves, exactly Topic 7 with direction sensing and interpolation. Resolution near 1 nm over metres of travel is routine in controlled conditions. The wavelength in air must be corrected for temperature, pressure, and humidity, because air index near 1.00027 shifts with weather. Uncorrected, air index error near 10⁻⁶ gives 1 μm error over 1 m. The fringe counting is exact; the ruler, λ in air, moves with the room. Precision metrology is mostly environmental bookkeeping.

Gauge blocks, the steel blocks that calibrate micrometers, are themselves calibrated interferometrically against wavelength standards. The chain from the definition of the metre, fixed by the speed of light, down to a workshop micrometer passes through fringe counting. When you trust a micrometer reading, you trust interferometry upstream.

**Fabry–Pérot etalons** use two partially reflecting parallel plates; many beams interfere, giving very sharp transmission peaks. They measure and filter wavelength with resolving power λ ÷ Δλ reaching 10⁶. Astronomers use them to map gas velocities in galaxies; laser engineers use them to lock frequency. Sharpness comes from many-beam phasor addition, Topic 3, and demands plate flatness and parallelism at nanometre scale.

## Spectroscopy and imaging

A **Fourier-transform spectrometer** is a Michelson with a scanning mirror. Record intensity versus path difference, the interferogram, then Fourier transform to get the spectrum. All wavelengths are measured all the time, giving signal advantage over scanning monochromators, and wavelength calibration comes from a reference laser counting fringes. Infrared chemistry, atmospheric monitoring, and astronomy run on this. The mathematics is the Fourier transform from earlier sprints; the hardware is Topic 7.

**Optical coherence tomography**, OCT, uses low-coherence interference, white or broadband light with L_c near 10 μm, to image depth inside tissue. Only reflections whose path matches the reference arm within L_c interfere. Scanning the reference, or analysing spectrum, builds a depth profile; scanning sideways builds an image. Ophthalmologists image retinal layers with micrometre resolution, non-contact. The short coherence that ruined white-light Michelson fringes at large mismatch is here the feature: it gates depth.

**Holography** records interference between object light and a reference beam on a sensor or film. The recorded fringe pattern encodes amplitude and phase; illuminating it reconstructs the wavefront, a three-dimensional image. Holographic interferometry compares wavefronts before and after loading a part, mapping deformation and vibration modes over the whole surface at once. Turbine blades and tyres are tested this way. Speckle interferometry does similar work with scattered laser light and cameras, measuring strain fields without contact gauges.

## Strain, vibration, and gravitational waves

**Fibre Bragg gratings** are periodic index variations written into optical fibre. They reflect a narrow wavelength band; stretching or heating the fibre shifts that wavelength. Bridges, dams, aircraft wings, and oil wells carry grating sensors reporting strain and temperature through kilometres of fibre, immune to electromagnetic interference. The readout is wavelength measurement, interference physics in a grating.

LIGO is a Michelson with 4 km arms, Fabry–Pérot cavities multiplying effective length, mirrors suspended to isolate vibration, vacuum tubes, and laser stabilisation. It measures differential arm length changes near 10⁻¹⁸ m, a thousandth of a proton diameter, from gravitational waves. Every nuisance in Topic 7, thermal, seismic, quantum, is budgeted and engineered down. The fringe idea is unchanged from Michelson's bench. The engineering is not.

Closer to the ground: laser vibrometers measure vibration velocity from Doppler shift of reflected light, interferometrically, without attaching mass to a motor, speaker, or structure. Alignment telescopes, autocollimators, and laser trackers for large assembly, aircraft, ships, wind turbines, all use interference or phase measurement to hold geometry over metres to arcseconds.

## Limits and honest error budgets

Interference measures optical path, not directly the quantity you want. Temperature changes length and index together. Air turbulence bends paths. Cosine error appears when motion is not parallel to the beam: measured displacement is true displacement times cos of misalignment angle; 1° misalignment costs about 0.015%, 150 μm over 1 m, huge at nanometre ambitions. Abbe error appears when measurement axis is offset from motion axis and the stage pitches. Dead path, unequal air paths, converts weather into drift.

The defence is an error budget: list each effect, estimate size, correct or bound it, and state uncertainty with the result. A fringe count without an uncertainty is a number, not a measurement. That discipline, more than any formula, separates metrology from numerology. It applies equally to your double-slit wavelength in the practical project: ruler error, d tolerance, and screen tilt belong in the budget.

> **Misconception:** "Interferometers are so precise that their readings need no correction." Opposite. Their precision exposes every environmental effect. The more sensitive the instrument, the longer the list of things that move the reading, and the more disciplined the corrections must be.

## Choosing interference, or not

Interference is not always the right tool. If the required tolerance is 10 μm on a rough, dirty, vibrating part, a micrometer or dial indicator wins on cost and robustness. Interferometry earns its complexity when tolerance approaches a wavelength, when contact would damage or deform the part, when the whole field must be mapped at once, or when the quantity is optical path itself, index, spectrum, strain in fibre. Decision rule: state required uncertainty first, then pick the cheapest method whose error budget meets it with margin. Reaching for the most precise instrument by default wastes money and time, and can produce worse decisions through fragile setups. The mature skill is matching method to tolerance, in a small workshop or a national laboratory alike. Precision is a means. The part fitting, the bridge standing, the diagnosis correct: those are ends.

## Calibration chains

No instrument calibrates itself. A workshop micrometer is checked against gauge blocks; gauge blocks against interferometers; interferometers against stabilised laser wavelengths; laser wavelengths against atomic transitions and the defined speed of light. Each link adds uncertainty, documented, so a local reading traces back to international standards through an unbroken chain. Break the chain, an uncalibrated block, an expired certificate, a correction not applied, and the number loses meaning even if the instrument still displays digits. Interference sits near the top of the length chain because wavelength is reproducible anywhere: two laboratories with the same laser transition build the same ruler. That reproducibility, not raw sensitivity alone, is why fringe counting anchors length metrology worldwide.

## Worked examples

**Example 1 — air index error.** Length 2.0 m measured by fringe counting, air index uncertain by 2 × 10⁻⁶ from weather. Length error = 2.0 × 2 × 10⁻⁶ = 4.0 μm. Fringe resolution might be 1 nm, but accuracy is 4 μm without environmental correction. Check: relative error equals index uncertainty. Correct scaling.

**Example 2 — cosine error.** Stage moves 100 mm, beam misaligned by 0.50°. Measured = 100 × cos 0.50° mm. cos 0.50° ≈ 0.999962. Error = 100 mm × 3.8 × 10⁻⁵ = 3.8 μm. Alignment to arcminutes matters. Check small-angle: error fraction ≈ θ² ÷ 2 with θ = 0.00873 rad, giving 3.8 × 10⁻⁵. Consistent.

**Example 3 — OCT depth gate.** Broadband source λ = 850 nm, Δλ = 50 nm. L_c ≈ 850² ÷ 50 nm = 14,450 nm ≈ 14 μm. Depth resolution is of that order, fine enough to separate retinal layers tens of micrometres thick. Check trade: broader bandwidth, finer depth resolution, exactly Topic 4 inverted into a feature.

## Calculation exercises

1. Interferometer counts fringes for 0.50 m travel at λ = 633 nm in air. How many fringes, using N = 2x ÷ λ for a Michelson geometry?
2. Air index uncertainty 1 × 10⁻⁶ over 3.0 m. Find length error.
3. Cosine error for 250 mm travel, misalignment 1.0°. Find error in micrometres.
4. OCT source λ = 1300 nm, Δλ = 100 nm. Estimate L_c.
5. Fabry–Pérot resolving power 200,000 at λ = 600 nm. What wavelength difference is resolved?
6. A fibre grating shifts 1.2 pm per microstrain. Measured shift 0.60 nm. Find strain. Note 1 nm = 1000 pm.
7. LIGO arm 4.0 km changes by 1.0 × 10⁻¹⁸ m. Find strain, ΔL ÷ L.
8. Gauge block 100 mm calibrated to 20 nm uncertainty. State relative uncertainty and compare with a micrometer resolution of 10 μm on the same block.

## Essay prompts

1. Interference measures optical path, not length directly. Give three effects that separate the two and one correction for each.
2. Short coherence ruins some instruments and enables OCT. Explain both sides with L_c numbers.
3. Build an error budget for measuring λ by double slit on a bench: list sources, estimate sizes, and state which dominates.

## Solutions

1. N = 2 × 0.50 ÷ 633 × 10⁻⁹ = 1.58 × 10⁶ fringes. Counting electronics, not eyes, handle this.
2. Error = 3.0 × 1 × 10⁻⁶ = 3.0 μm.
3. θ = 0.01745 rad. Error fraction ≈ θ² ÷ 2 = 1.52 × 10⁻⁴. Error = 250 mm × 1.52 × 10⁻⁴ = 38 μm.
4. L_c ≈ 1300² ÷ 100 nm = 16,900 nm ≈ 17 μm.
5. Δλ = 600 nm ÷ 200,000 = 0.0030 nm = 3.0 pm.
6. Shift 0.60 nm = 600 pm. Strain = 600 ÷ 1.2 = 500 microstrain.
7. Strain = 1.0 × 10⁻¹⁸ ÷ 4.0 × 10³ = 2.5 × 10⁻²². Dimensionless, as strain must be.
8. Relative uncertainty 20 nm ÷ 100 mm = 2 × 10⁻⁷. Micrometer resolution relative 10 μm ÷ 100 mm = 1 × 10⁻⁴, five hundred times coarser.

## Summary

Interference measurement spans machine-tool encoders, gauge-block calibration, Fabry–Pérot wavelength filtering, Fourier-transform spectroscopy, OCT depth imaging, holography, fibre strain sensors, vibrometry, and LIGO. Common thread: optical path measured against wavelength. Common price: environmental correction, alignment discipline, and honest error budgets. Sensitivity without uncertainty is not measurement.

**What you can now do:** estimate fringe counts and environmental errors, compute cosine and index errors, size OCT coherence, and build a basic error budget for an optical measurement.

Forward link: the next node, diffraction, extends wave optics to single apertures and gratings, completing the picture begun with two slits.
