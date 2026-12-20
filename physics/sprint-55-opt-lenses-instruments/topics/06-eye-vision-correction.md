# Topic 6 — The Eye and Vision Correction

Open your eyes underwater in a pool and the world blurs, though your eyes are unchanged. Put on a mask and it sharpens again. The eye is a camera whose main lens is the front surface of the eyeball itself, working against air. This topic quantifies that camera, its focusing range, its common defects, and the spectacle lenses that correct them, using the same equations as every other instrument in the sprint.

## Anatomy as optics

Light enters through the **cornea**, the transparent front bulge of the eyeball, then the **pupil**, the adjustable opening in the coloured iris, then the **crystalline lens**, a flexible biconvex lens behind the pupil, then the clear gel of the eyeball interior, and lands on the **retina**, the light-sensitive layer at the back. The eyeball is about 24 mm in diameter. The image on the retina is real and inverted; the visual system interprets it upright, as it must, having learned the mapping from touch and movement.

Optical powers: the cornea contributes about +43 D, because its front surface, radius about 7.8 mm, separates air (n = 1.00) from corneal tissue (n ≈ 1.38), a large index step on a strongly curved surface. The crystalline lens contributes about +20 D in its relaxed state, less than its shape suggests because it is immersed in fluid of similar index, the immersion effect of Topic 1. Total eye power is about +60 D, giving an effective focal length in air of about 17 mm, with the retina about 24 mm behind the cornea, the difference because the image space is filled with fluid of n ≈ 1.34, not air. For problem solving, use powers and the thin-lens ideas, not naive distances inside the eye.

Underwater, the cornea faces water, n = 1.33, instead of air. Its power collapses from about +43 D to a few dioptres, exactly the immersion calculation of Topic 1. The crystalline lens cannot compensate by 40 D. Hence blur. A mask restores an air layer in front of the cornea, restoring its power. Fish, whose corneas work against water permanently, rely almost entirely on a nearly spherical crystalline lens of high power. Same physics, different allocation.

## Accommodation, near point, far point

**Accommodation** is the eye changing its lens power: ciliary muscles let the crystalline lens become more curved, increasing power for near objects. The **far point** is the farthest distance focused with accommodation relaxed; for a normal, **emmetropic** eye it is infinity. The **near point** is the closest distance focused with maximum accommodation, about 10 cm in a child, conventionally 25 cm for a young adult, receding through life. The **amplitude of accommodation** is the power range available: focusing from infinity to 25 cm requires about +4.0 D extra, since 1/0.25 = 4.0. A child with near point 10 cm has about 10 D of amplitude. By age 45 or so amplitude falls below what reading at 25 cm needs, the near point passes arm's length, and reading glasses appear. That condition, **presbyopia**, is stiffening of the lens, not a disease, and it arrives for everyone.

The pupil is the aperture stop: about 2 mm in bright sun, up to 7 or 8 mm in darkness, an area ratio of 16, four stops, plus retinal adaptation over a far larger range. Small pupils also increase depth of field and reduce aberrations, which is why squinting sharpens vision slightly.

The fovea, the central retina, supports about 1 arcminute resolution, 2.9 × 10⁻⁴ rad: about 2.9 mm detail at 10 m, 0.07 mm at reading distance. The 6/6 acuity standard is built on this. Diffraction at a 2 mm pupil gives Airy radius about 3.4 × 10⁻⁴ rad, the same order, so the eye is near its diffraction limit in bright light.

## Defects and their correction

**Myopia**, short sight: the eye is too powerful or too long, distant objects focus in front of the retina, far point at a finite distance. Correction: a diverging lens that images distant objects at the far point, where the eye can focus them. If the far point is 50 cm, the lens must take s = infinity to s′ = −50 cm, so P = 1/(−0.50) = −2.0 D. In general, correction power in dioptres is minus the reciprocal of far point in metres.

**Hyperopia**, long sight: the eye is too weak or too short, near objects would focus behind the retina, near point farther than normal, though accommodation may mask it when young. Correction: a converging lens that images a reading-distance object at the eye's actual near point. If near point is 1.0 m and you want to read at 25 cm, the lens takes s = 25 cm to s′ = −100 cm: 1/f = 1/0.25 − 1/1.0 = 3.0 D. Reading glasses of +1 to +3 D are this calculation sold off a rack.

**Astigmatism**: corneal curvature differs in different meridians, say stronger vertically than horizontally, so lines in one orientation focus differently from lines in another. Correction needs a **cylindrical lens**, curved in one meridian only, combined with spherical power in the prescription. A prescription like −2.00 sphere, −0.75 cylinder, axis 180, is three numbers because the defect has magnitude and direction. **Cataract**, clouding of the crystalline lens, is not a focus defect; surgery replaces the lens with an artificial intraocular lens of calculated power, the lensmaker equation applied inside the eye.

Spectacles sit about 12 mm in front of the cornea, contacts on it. For strong prescriptions required power differs between positions, vertex distance correction; under about 4 D it is negligible. Separated lenses do not simply add (Topic 4).

> **Misconception:** "Glasses make your eyes lazy and worsen your vision; wearing a weaker prescription trains the eye." The evidence does not support this. Myopia progression is driven mainly by eyeball growth, genetics, and near-work and outdoor-light patterns, not by wearing the correct lens. An under-corrected lens gives blur, headaches, and squinting, not therapy. What would count as evidence is a controlled trial showing slower progression with under-correction; trials show the opposite or nothing. Correct the focus; argue about causes with data.

## Worked examples

**Example 1 — myopia correction.** Far point 40 cm. Required lens: distant object imaged at −40 cm, P = −1/0.40 = −2.5 D, f = −40 cm. Check: with this lens, an object at 25 cm images at 1/s′ = −2.5 − 4.0 = −6.5 D in vergence terms, s′ = −15 cm, inside the far point and, if the near point allows, focusable with accommodation. Reading through distance glasses works for mild myopes, and many take glasses off to read, using their defect as a magnifier.

**Example 2 — accommodation demand.** Read at 20 cm instead of 25 cm. Extra power needed over infinity focus: 1/0.20 = 5.0 D instead of 4.0 D. A 45-year-old with 3.5 D amplitude cannot do either comfortably; +1.50 D readers bring the demand at 25 cm down to 2.5 D, within range with margin. Check the arithmetic of comfort: leave about half the amplitude in reserve for sustained reading, a practical rule opticians use.

**Example 3 — resolution at distance.** A road sign letter must subtend about 5 arcminutes overall to be read reliably, roughly five times the 1 arcminute detail limit. At 50 m, letter height = 50 × 5 × 2.9 × 10⁻⁴ = 0.073 m, about 7 cm. Real highway signs use letters several times larger, for speed, rain, and imperfect eyes. Check scaling: double the distance, double the letter. Angular size runs signage design.

## Calculation exercises

1. An eye has far point 25 cm. Find the correcting lens power and focal length.
2. A hyperope has near point 80 cm and wants to read at 25 cm. Find the lens power needed, assuming the lens images the page at the near point.
3. A child's near point is 8.0 cm. Estimate amplitude of accommodation in dioptres.
4. Pupil diameter changes from 2.0 mm to 7.0 mm. By what factor does light collection increase? How many stops is that?
5. Estimate the cornea's power from a single surface: R = 7.8 mm, n from 1.00 to 1.38. Use P = (n₂ − n₁)/R with R in metres. Compare with the quoted +43 D and explain any difference.
6. Repeat Exercise 5 with water, n = 1.33, in front of the cornea. How much power is lost?
7. A myope wears −4.0 D. What is the far point? If the same person, aged, needs +2.0 D added for reading, what is the reading portion power in bifocals?
8. Two stars 2.0 arcminutes apart: can a normal eye separate them? What separation in metres is that at the Moon's distance, 384,000 km, as a scale check?

## Essay prompts

1. Explain to a shopkeeper why he needs reading glasses at 50 though his distance vision is fine, and why stronger readers are not simply better. Use accommodation amplitude and working distance.
2. What would break if the cornea contributed no power and the crystalline lens did everything, as in fish? Consider accommodation range and underwater versus air vision.
3. A prescription is written in dioptres with cylinder and axis. Why is that a better specification than focal lengths, and what information would focal lengths lose?

## Solutions

1. P = −1/0.25 = −4.0 D. f = −25 cm.
2. 1/f = 1/0.25 − 1/0.80 = 4.0 − 1.25 = 2.75 D. About +2.75 D.
3. Amplitude ≈ 1/0.08 = 12.5 D, from infinity focus to 8 cm. Large, as expected for a child.
4. Area ratio (7.0/2.0)² = 12.25. Stops: log base 2 of 12.25 ≈ 3.6 stops.
5. P = (1.38 − 1.00)/0.0078 = 0.38/0.0078 = 48.7 D. Slightly above the quoted +43 D because the cornea's back surface, against fluid of n ≈ 1.34, contributes negative power, bringing the total down. Single-surface estimate, right order.
6. P = (1.38 − 1.33)/0.0078 = 0.05/0.0078 = 6.4 D. Loss about 42 D from the air value. The crystalline lens, range about 10 D at most, cannot replace it. Hence underwater blur, and hence masks.
7. Far point = 1/4.0 = 0.25 m. Reading portion: −4.0 + 2.0 = −2.0 D. Bifocal segments add the reading addition to the distance power.
8. 2 arcminutes exceeds the roughly 1 arcminute limit, so yes, separable in good conditions. At the Moon: angle 2 × 2.9 × 10⁻⁴ rad × 3.84 × 10⁸ m = 2.2 × 10⁵ m, about 220 km. The eye resolves lunar features only at continental scale; telescopes exist for the rest.

## Summary

The eye is a roughly +60 D camera, cornea about +43 D against air, crystalline lens about +20 D and variable. Accommodation changes lens power; near and far points bound the range, and presbyopia is its age-related shrinkage. Myopia is corrected by diverging lenses imaging infinity at the far point, hyperopia and presbyopia by converging lenses imaging the page at the near point, astigmatism by cylindrical power. Pupil size trades light against depth of field, and resolution near 1 arcminute sits close to the diffraction limit.

**What you can now do:** compute spectacle corrections from far and near points, estimate accommodation demand, and explain underwater blur and reading glasses from power budgets.

Forward link: Topic 7 builds the microscope, two magnifying stages in series, for objects too small for the eye even at its near point.
