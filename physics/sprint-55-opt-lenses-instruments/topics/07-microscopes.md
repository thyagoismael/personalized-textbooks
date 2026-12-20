# Topic 7 — Microscopes: Two-Stage Magnification and Resolution

A single magnifier stops near 10×. A school microscope reaches 400× and shows cells. The trick is staging: a short-focus **objective** lens forms a real, enlarged intermediate image, and an **eyepiece**, acting as a magnifier, enlarges that image angularly for the eye. Total magnification is the product of the stages (Topic 4). The limit is not magnification but resolution, set by diffraction and the cone of light the objective collects.

## Layout and magnification

In a **compound microscope**, the specimen sits just outside the focal point of the objective, focal length f objective of a few millimetres. The objective forms a real, inverted, enlarged image inside the tube. The eyepiece, focal length f eyepiece of a few centimetres, is positioned so that intermediate image lies at or inside its focal point, and the eye sees a virtual, further enlarged image. The final image is inverted relative to the specimen: move the slide right and the image moves left, a fact every beginner learns by losing the specimen.

Standard design fixes the **tube length**, L, historically 160 mm, the distance from objective to intermediate image plane in the standard. Objective lateral magnification is approximately:

$$ m objective ≈ −L / f objective $$

With L = 160 mm and f objective = 8.0 mm, m objective = −20. Objectives are engraved 4×, 10×, 40×, 100×, corresponding to f objective about 40, 16, 4, and 1.6 mm in this standard. Modern infinity-corrected microscopes use a tube lens instead, but the engraved numbers and the product rule survive.

Eyepiece angular magnification is the magnifier formula, M eyepiece = N / f eyepiece, relaxed convention, N = 250 mm. A common 10× eyepiece has f eyepiece = 25 mm. Total angular magnification:

$$ M total = m objective × M eyepiece $$

sign aside, magnitudes multiply: 20 × 10 = 200×. A 40× objective with 10× eyepiece gives 400×; a 100× oil objective gives 1000×. Check what 400× means: a 10 micrometre cell subtends, through the instrument, the angle a 4 mm object would at the near point. That is the angular definition of Topic 3 doing its job.

## Numerical aperture and resolution

Magnification without resolution is empty (Topic 3). Microscope resolution is governed by the **numerical aperture**, NA, of the objective:

$$ NA = n × sin θ $$

where θ is the half-angle of the cone of light the objective accepts from a specimen point, and n is the refractive index of the medium between specimen and objective, air (1.00) or immersion oil (about 1.52). NA is engraved on the objective beside magnification: 10×/0.25, 40×/0.65, 100×/1.40 oil. The smallest resolvable separation, Rayleigh criterion, is about:

$$ d ≈ 0.61 × λ / NA $$

For green light λ = 550 nm and NA = 0.65: d = 0.61 × 550/0.65 = 516 nm, about 0.52 micrometres. Bacteria, 1 to 2 micrometres, are visible as shapes; viruses, tens of nanometres, are not, whatever the magnification. With oil immersion NA = 1.40, d = 0.24 micrometres, near the visible-light floor. Shorter wavelength helps proportionally, which is why ultraviolet microscopy existed and why electron microscopes, with far shorter effective wavelength, go to atomic scales.

Oil works by index matching: oil n ≈ 1.52, similar to glass, fills the gap between coverslip and objective, so rays leaving the specimen at steep angles are not lost to total internal reflection at the coverslip-air boundary (PHYS-054). Larger accepted cone, larger sin θ, larger NA, finer resolution. The cost is working distance: a 100× oil objective focuses about 0.1 to 0.2 mm from the specimen. Crashing the objective into the slide is the standard beginner accident; focus upward from contact, never downward into it.

Useful magnification follows from matching resolution to the eye. The eye resolves about 0.07 mm at the near point (Topic 6). To make detail of size d visible, need M about 0.07 mm / d, with some margin. For d = 0.5 micrometres, M ≈ 140, and up to about 500 to 1000 times NA is the usual useful range rule: for NA 0.65, useful M up to roughly 650. Beyond that, empty magnification. A toy microscope advertising 1200× with a plastic objective of NA 0.1, resolution about 3.4 micrometres, is selling blur at scale.

## Illumination and contrast

Transparent specimens barely absorb light; contrast, not magnification, is often the real problem. **Brightfield** shines light through the specimen, with stains adding absorption. **Phase contrast** converts phase shifts into brightness differences, showing living cells unstained. **Darkfield** blocks direct light so only scattered light enters. A condenser lens concentrates illumination into the objective's cone. None of this changes magnification formulas; all of it decides whether there is anything worth magnifying.

Depth of field in a microscope is tiny, micrometres at high NA, because the acceptance cone is steep. That is why focus is a fine knob, why specimens must be thin sections or smears, and why focus stacking, combining images at successive depths, exists in photography of small objects. Field of view shrinks with magnification: at 400× total, the visible specimen field is roughly 0.45 mm across with a standard eyepiece. Finding anything starts at low power, centres it, then steps up. Procedure is applied optics.

> **Misconception:** "A microscope's power is its magnification, so 1000× beats 400×." Power without NA is advertising. Resolution, 0.61 λ/NA, decides what detail exists in the image; magnification only presents it to the eye. A 400× image from an NA 0.65 objective contains more real detail than a 1000× image from an NA 0.25 objective, and is brighter and easier to use. Read both engraved numbers.

## Worked examples

**Example 1 — total magnification.** Objective 40×, eyepiece 10×. M total = 400×. A red blood cell, 7 micrometres across, appears with angular size of 7 × 400 = 2800 micrometres = 2.8 mm at the near point. Easily seen, shape clear. Check against resolution: NA of a typical 40× objective is 0.65, d = 0.52 micrometres, so the cell spans about 13 resolution elements. Detail inside is limited, outline is solid. Consistent.

**Example 2 — choosing an objective.** You must resolve features 1.0 micrometre apart in green light. Need NA at least 0.61 × 0.55/1.0 = 0.34. A 20×/0.40 objective suffices; a 10×/0.25 does not, and no eyepiece change fixes it, because eyepieces do not affect resolution. Check units: λ and d both in micrometres, NA dimensionless. Correct.

**Example 3 — field of view.** Eyepiece field number 18 mm means the intermediate image field is 18 mm across. With a 10× objective, specimen field = 18/10 = 1.8 mm. With 40×, 0.45 mm. A 1 mm insect larva fits at 10× objective and overflows at 40×. Start low, centre, step up: the numbers say why.

## Calculation exercises

1. Objective f = 4.0 mm, tube length 160 mm, eyepiece f = 25 mm. Find m objective, M eyepiece, and M total.
2. A microscope has 4×, 10×, and 40× objectives and a 10× eyepiece. List total magnifications. A specimen feature is 50 micrometres; what near-point-equivalent size does it have at each?
3. Find resolution d for NA = 0.25, 0.65, and 1.40 in green light, λ = 550 nm.
4. An objective accepts a cone half-angle θ = 60 degrees in air. Find NA and d for λ = 550 nm. Repeat with oil n = 1.52 at the same angle.
5. Using the useful range up to about 1000 × NA, find maximum useful M for NA = 0.25 and NA = 1.40. Comment on a 1600× claim with NA 0.65.
6. Field number 20 mm, objective 20×. Find specimen field diameter. How many 20 micrometre cells fit across it?
7. A 100× oil objective has NA 1.40. Estimate its f objective from the 160 mm standard, and state roughly its working distance problem in one sentence.
8. Blue light λ = 450 nm instead of green 550 nm, same NA 0.65. Find d and the percentage improvement.

## Essay prompts

1. Explain to a shopkeeper why the expensive part of a microscope is the objective, not the eyepiece, using NA, resolution, and one number.
2. What would break if visible light had wavelength 5 micrometres instead of 0.55? Trace consequences for microscope resolution and for the eye.
3. Why does oil immersion help resolution but not magnification, and why can it not be pushed to NA of 3 or 4? Use NA = n sin θ and the sine limit.

## Solutions

1. m objective = −160/4.0 = −40. M eyepiece = 250/25 = 10. M total = 400 in magnitude, inverted.
2. Totals: 40×, 100×, 400×. Feature equivalents: 50 × 40 = 2000 micrometres = 2.0 mm; 5.0 mm; 20 mm at the near point. The last may exceed the visible field, which is the practical limit.
3. d = 0.61 × 550/NA nanometres. NA 0.25: 1342 nm, about 1.3 micrometres. NA 0.65: 516 nm. NA 1.40: 240 nm.
4. Air: NA = sin 60° = 0.87. d = 0.61 × 550/0.87 = 386 nm. Oil: NA = 1.52 × 0.87 = 1.32. d = 0.61 × 550/1.32 = 254 nm. Same geometry, better resolution through index.
5. NA 0.25: useful to about 250×. NA 1.40: about 1400×. A 1600× claim at NA 0.65, useful limit about 650×, is mostly empty magnification.
6. Field = 20/20 = 1.0 mm. Cells across: 1000/20 = 50.
7. f objective ≈ 160/100 = 1.6 mm. Working distance is a fraction of a millimetre, so focusing must approach carefully from above the specimen to avoid crushing the slide.
8. d = 0.61 × 450/0.65 = 422 nm, versus 516 nm in green. Improvement (516 − 422)/516 = 18 percent. Resolution scales with wavelength.

## Summary

A compound microscope multiplies stages: objective lateral magnification about −L/f objective, eyepiece angular magnification N/f eyepiece, total the product, image inverted. Resolution is set by numerical aperture, d ≈ 0.61 λ/NA, improved by oil immersion raising n. Useful magnification tops out near 1000 × NA; beyond that is empty. Illumination and contrast decide whether resolved detail is visible at all.

**What you can now do:** compute total magnification, choose an objective by NA for a required resolution, and see through magnification-only advertising.

Forward link: Topic 8 inverts the problem, distant objects instead of near ones, in the telescope, where aperture buys light and resolution rather than closeness.
