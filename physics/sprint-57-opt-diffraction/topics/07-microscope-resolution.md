# Topic 7 — Diffraction Limits of Microscopes

A bacterium is about 1 μm to 2 μm long. A virus is 20 nm to 300 nm. A good light microscope shows the bacterium clearly, its shape and motion, but not the virus as a resolved object, and not internal molecular detail. That boundary is not a failure of lens grinding. It is diffraction with visible wavelength near 550 nm and geometry that cannot collect light from all directions. Understanding microscope resolution means understanding numerical aperture, immersion oil, and why electron microscopes exist.

## Abbe theory in one picture

Ernst Abbe, designing microscope objectives for Zeiss in the 1870s, realised a specimen acts like a diffraction grating. Fine detail in specimen diffracts light into wide angles. Objective must capture diffracted orders, not only direct beam, to reconstruct detail. If objective captures only zero order, image is uniform: detail lost, however large magnification. Capture zero and first orders, detail at that spacing appears. Smaller spacing diffracts wider. Objective acceptance angle decides smallest spacing captured.

**Numerical aperture**, NA, quantifies acceptance:

$$ NA = n sin α $$

n is refractive index of medium between specimen and objective, α is half-angle of cone of light objective accepts. Air n ≈ 1.00, practical α up to about 72°, sin α ≈ 0.95, NA up to about 0.95. Immersion oil n ≈ 1.52 matches glass, α can approach 67° to 70° in oil designs, NA up to about 1.40 to 1.49. NA above 1 is possible only with immersion medium n above 1. That surprises students who memorised sin α ≤ 1 and forgot n.

Rayleigh-style smallest resolvable spacing, two points, is:

$$ s_min = 0.61 λ ÷ NA $$

Abbe grating form is s_min = λ ÷ (2 NA) under matched illumination, same order, factor depending on criterion and illumination. Use 0.61 form for two-point Rayleigh, state criterion. At λ = 550 nm, NA = 1.40 oil objective: s_min = 0.61 × 550 ÷ 1.40 ≈ 240 nm. NA = 0.65 dry objective: s_min ≈ 516 nm. NA = 0.25 low-power objective: s_min ≈ 1340 nm = 1.34 μm. Magnification of those objectives might be 100×, 40×, 10× respectively, but NA, not magnification, sets detail. Engraving on objective barrel lists magnification and NA; NA is the resolution number.

Blue light λ = 450 nm improves s_min by factor 450 ÷ 550 = 0.82. Ultraviolet improves more but glass absorbs, specimens damage, eyes cannot see directly. Shorter wavelength helps everywhere diffraction binds, until materials and damage object.

## Immersion oil: why it works

Without oil, light from specimen through coverslip glass, n ≈ 1.52, into air, n = 1.00, bends away from normal and steep rays suffer total internal reflection at glass-air boundary beyond critical angle about 41°. Wide-angle diffracted light, carrying fine detail, never reaches objective. Oil with n ≈ 1.52 between coverslip and objective removes that boundary optically: glass, oil, front lens act as one medium. Steep rays enter objective. NA rises above 1, resolution improves, brightness rises because more light collected.

Oil is not lubricant, not cleaning fluid, not optional garnish on a 100× objective designed for it. Using oil objective dry gives poor image; putting oil on dry objective can damage it and still not deliver design NA. Match objective, immersion medium, coverslip thickness, typically 0.17 mm, as designed. Spherical aberration from wrong coverslip thickness destroys resolution faster than diffraction calculations suggest. Real budget again: diffraction, aberrations, illumination alignment, specimen contrast, detector sampling.

Condenser matters too. Illumination NA should roughly match objective NA for best resolution and contrast balance. Closing condenser diaphragm increases contrast and depth of field, reduces resolution. Every microscopist trades these knowingly or by accident.

## Depth of field and brightness

High NA gives fine lateral resolution, shallow **depth of field**, axial range in focus, roughly λ n ÷ NA^2 order of magnitude. NA = 1.40: depth about 550 nm × 1.52 ÷ 1.96 ≈ 430 nm, under half a micrometre. Specimen thicker than that is partly out of focus. Focusing becomes precise mechanical work, thermal drift matters, living cells move. Low NA objective sees deeper slab, coarser detail. Confocal microscopy scans a point and rejects out-of-focus light with pinhole, improving axial sectioning, lateral resolution modestly.

Brightness scales strongly with NA and inversely with magnification squared. High magnification, high NA images are dim per pixel; cameras need longer exposure, specimens bleach under fluorescence. Resolution, speed, light dose, viability form a four-way trade. No free detail.

## Beyond classical limit: super-resolution and electrons

Classical limit assumes far-field imaging of simultaneously emitting points. Change assumptions, beat it legitimately. **Super-resolution fluorescence** methods, STED, PALM, STORM, won 2014 Nobel Prize in Chemistry. STED uses depletion beam to shrink effective emitting spot. PALM and STORM switch on sparse subsets of fluorescent molecules, localise each centre far more precisely than PSF width, build image from many localisations. Resolution 20 nm to 50 nm routine in research labs, specimen labelling and photon budget permitting. This does not violate diffraction; it adds prior knowledge, sparsity and switching, plus time.

**Electron microscope** uses electron wavelength: at 300 kV accelerating voltage, electron wavelength about 2 pm, picometres, vastly below visible. Diffraction limit in principle tiny; lens aberrations, specimen damage, vacuum requirements bind instead. Transmission electron microscopes resolve atomic columns, spacing near 0.1 nm. Scanning electron microscopes image surfaces with nanometre detail. Cost, vacuum, specimen preparation, no living wet specimen in ordinary TEM. Choose instrument by question: living bacteria dynamics, light microscope; virus structure, electron or super-resolution; atomic lattice, TEM or X-ray diffraction, Topic 8.

Near-field optical methods scan probe within nanometres of specimen, capturing evanescent fields that far-field optics loses. Resolution set by probe size, tens of nanometres, slow and specialised.

## Sampling and useful magnification revisited

Camera pixel size at specimen plane equals sensor pixel divided by total magnification. For s_min = 240 nm, specimen-plane pixel should be about 80 nm to 120 nm for good sampling, two to three pixels per resolution element. Sensor pixel 6.5 μm with total magnification 60× gives 108 nm at specimen. Good. Magnification 20× gives 325 nm per pixel, undersampling NA 1.40 detail. Objective, tube lens, camera adapter, pixel size form one chain.

Useful visual magnification about 500 NA to 1000 NA. NA 1.40: 700× to 1400×. Eyepiece 10× with 100× objective gives 1000×, inside range. Eyepiece 25× gives 2500×, empty magnification, dimmer and no finer detail.

> **Misconception:** "100× objective resolves ten times finer than 10× objective because magnification is ten times." Wrong. Compare NA. A 10× objective NA 0.25 resolves about 1.34 μm. A 100× oil NA 1.40 resolves about 0.24 μm. Improvement factor about 5.6, set by NA ratio, not magnification ratio. A hypothetical 100× objective with NA 0.25 would magnify blur emptily. Read NA off barrel.

## Worked examples

**Example 1 — can you resolve two bacteria?** Centres 400 nm apart, λ = 550 nm. Dry objective NA 0.65: s_min = 516 nm, not resolved by Rayleigh. Oil NA 1.40: s_min = 240 nm, resolved. Blue illumination 450 nm with NA 0.65: s_min = 0.61 × 450 ÷ 0.65 = 422 nm, still marginal. Change NA, not eyepiece.

**Example 2 — NA from geometry.** Oil n = 1.52, α = 67°. NA = 1.52 × sin 67° = 1.52 × 0.921 = 1.40. Check sin α below 1, NA above 1 through n. Correct.

**Example 3 — virus visibility.** Virus diameter 100 nm, oil objective s_min 240 nm. Virus may be detected as a diffraction blob if contrast or fluorescence labelling strong, but size and shape are not resolved; image width reflects PSF, about 240 nm scale, not true 100 nm. Detection is not resolution. Confusing them overclaims measurements in biology and materials alike.

## Calculation exercises

1. s_min at λ = 550 nm for NA = 0.10, 0.40, 0.95, 1.30.
2. NA needed to resolve s = 300 nm at λ = 500 nm by 0.61 form. Is dry objective possible?
3. Oil n = 1.52, α = 60°. Find NA and s_min at 550 nm.
4. Air objective α = 50°, n = 1.00. NA and s_min at 550 nm?
5. Useful magnification range for NA = 0.65 and NA = 1.40.
6. Sensor pixel 5.0 μm, total magnification 40×. Specimen-plane pixel size? Compare with s_min for NA 0.65.
7. Depth of field estimate λ n ÷ NA^2 for NA 0.65 in air, λ 550 nm, and NA 1.40 in oil n 1.52.
8. Electron wavelength 2 pm, NA effectively 0.01 due to lens limits. Estimate s_min by 0.61 λ ÷ NA and comment.

## Essay prompts

1. Explain Abbe theory to a biology student: why capturing diffracted orders matters, why closing condenser diaphragm can erase fine detail while improving contrast.
2. A vendor advertises 2500× microscope for school use. Evaluate claim using NA, useful magnification, and specimen examples. What specifications would you demand instead?
3. Super-resolution beats classical limit without violating physics. Explain added assumptions in STORM or STED, costs in time, labelling, and photon budget, and a question where classical microscope remains better.

## Solutions

1. s_min = 0.61 × 550 ÷ NA nm = 336 ÷ NA nm. NA 0.10: 3360 nm. NA 0.40: 840 nm. NA 0.95: 353 nm. NA 1.30: 258 nm.
2. NA = 0.61 × 500 ÷ 300 = 1.02. Above dry limit near 0.95, so immersion needed.
3. NA = 1.52 × sin 60° = 1.52 × 0.866 = 1.32. s_min = 336 ÷ 1.32 ≈ 255 nm.
4. NA = sin 50° = 0.766. s_min = 336 ÷ 0.766 ≈ 438 nm.
5. NA 0.65: 325× to 650×. NA 1.40: 700× to 1400×.
6. Specimen pixel = 5.0 μm ÷ 40 = 0.125 μm = 125 nm. s_min NA 0.65 is 516 nm, about four pixels per resolution element. Slight oversampling, acceptable.
7. NA 0.65 air: 550 × 1.00 ÷ 0.4225 ≈ 1300 nm = 1.3 μm. NA 1.40 oil: 550 × 1.52 ÷ 1.96 ≈ 427 nm.
8. s_min = 0.61 × 2 pm ÷ 0.01 = 122 pm = 0.122 nm. Atomic scale, matching TEM capability order; aberrations and damage set real limit.

## Summary

Microscope resolution is s_min = 0.61 λ ÷ NA, NA = n sin α. Dry objectives reach NA near 0.95; immersion oil, n about 1.52, reaches NA about 1.40 and s_min near 240 nm in visible light. Oil works by removing glass-air total internal reflection for steep diffracted rays. High NA costs depth of field and brightness. Useful magnification is about 500 NA to 1000 NA. Super-resolution and electron microscopy beat classical far-field limit by changing assumptions or wavelength. Detection is not resolution.

**What you can now do:** read objective NA, compute resolvable spacing, choose immersion and illumination, check sampling and useful magnification, and decide when light microscopy cannot answer the question.

Forward link: Topic 8 shrinks wavelength to X-ray scale, where crystals themselves become the grating and atomic spacing becomes measurable.
