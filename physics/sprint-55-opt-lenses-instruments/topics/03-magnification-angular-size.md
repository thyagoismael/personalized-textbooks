# Topic 3 — Magnification: Lateral, Angular, and the Magnifier

A printed letter 2 mm tall held at arm's length is hard to read. Bring it to 25 cm and it is easier, though the letter did not change size. Put a magnifier in front of it and it is easier still. Your eye does not measure millimetres on the page; it measures angles. This topic separates the two meanings of magnification, because confusing them is the standard way microscope and telescope specifications mislead.

## Angular size

The **angular size** of an object is the angle it subtends at the eye. For an object of height h at distance d, with h much smaller than d, the angle in radians is approximately:

$$ θ ≈ h/d $$

This small-angle approximation is accurate to better than 1 percent for angles under about 14 degrees. Units check: h/d is dimensionless, as radians must be. A 2 mm letter at 250 mm subtends 0.0080 rad, about 0.46 degrees, or 28 arcminutes. The full Moon, diameter 3,474 km at 384,000 km, subtends 0.0090 rad, about 0.52 degrees: a Moon is a 2 mm letter at reading distance, which is why it looks small in photographs taken without a long lens, whatever your memory of it over the horizon says.

Bringing an object closer increases angular size in inverse proportion to distance, until focusing fails. The closest distance at which a young adult eye can focus comfortably is the **near point**, conventionally taken as N = 25 cm for specifications, though your own may differ and it recedes with age (Topic 6). Unaided, the largest angular size you can get from print is h/N. Every magnifying instrument is a device for beating that limit: presenting the eye with rays as if from a larger or closer object, while keeping them focusable.

## Lateral versus angular magnification

**Lateral magnification**, m = −s′/s from Topic 2, compares image height with object height. It is the right measure when the image lands on a screen or sensor, because millimetres there are what you record. **Angular magnification**, written M, compares the angular size seen through an instrument with the angular size seen unaided at a reference distance, usually the near point for microscopes and magnifiers, or the object itself at infinity for telescopes. It is the right measure when the final image is virtual and the eye is the detector.

The distinction matters because a virtual image can have modest lateral magnification yet large angular magnification if it is also close, or the reverse. A magnifier forming a virtual image 25 cm away with m = +2.5 (Topic 2, Example 2, with s′ = −15 cm, not 25) is not directly comparable until you ask what angle that image subtends at the eye placed near the lens. Specifications for visual instruments quote M. Specifications for cameras quote focal length and sensor size, from which lateral magnification at a given distance follows. Reading one as the other produces nonsense comparisons.

## The simple magnifier

A **simple magnifier** is a single converging lens used with the object inside its focal length, forming a virtual, upright, enlarged image. Two standard cases define its angular magnification.

Case one, relaxed eye: object at the focal point, s = f, image at infinity, outgoing rays parallel. The eye focuses them with no accommodation effort. The angular size is θ′ ≈ h/f. Unaided at the near point it would be θ ≈ h/N. So:

$$ M = N/f $$

Case two, image at the near point: object slightly inside f, virtual image at s′ = −N, eye close to the lens. Then lateral magnification is m = N/s, and the thin-lens equation gives 1/s = 1/f + 1/N, so:

$$ M = N/f + 1 $$

The extra +1 is real but costs accommodation effort and a fixed image distance. Manufacturers usually quote the relaxed value or something near it; a lens marked 5× typically has f ≈ 5 cm, since N/f = 25/5 = 5. Check the limit: a weak lens f = 25 cm gives M = 1 relaxed, no gain, correct, since it merely puts the object effectively at the near point. A strong lens f = 2.5 cm gives M = 10, but the lens must be small and close to the eye, the field of view shrinks, and aberrations grow. That trade, power against field and quality, is why a single lens stops near 10× and microscopes take over with two stages (Topic 7).

Working distance shrinks with power: a 10× magnifier works 2.5 cm from the page, shading it and leaving no room for tools. Magnification is never free; you pay in field, distance, brightness, or distortion.

## Measuring angular magnification

Measure M with two eyes: ruler through the magnifier with one eye, directly with the other, images superimposed. Count unaided divisions per magnified division; that ratio is M. Compare with N/f using your measured f (Topic 1); agreement within 10 to 20 percent is good.

## Resolution: magnification is not detail

Enlarging an image does not create detail that was not captured. The eye resolves about 1 arcminute, 2.9 × 10⁻⁴ rad, under good contrast (Topic 6). At the near point that is about 0.073 mm. Print features smaller than that need magnification to become visible, but only if the lens actually transmits that detail. A poor lens, or diffraction at a small aperture (Topic 4), blurs fine structure, and further magnification only enlarges the blur: **empty magnification**. Every instrument in this sprint has a useful magnification ceiling set by resolution, and exceeding it is a common sales trick. Ask of any quoted M: what resolution supports it?

> **Misconception:** "A 10× magnifier makes things ten times bigger, so a 100× one would be ten times better again." The first half is already loose: 10× means ten times the angular size compared with the near point, not ten times the physical size. The second half ignores field, working distance, aberrations, and empty magnification. Beyond roughly 10× a single lens is unusable, which is an engineering fact, not a lack of ambition.

## Worked examples

**Example 1 — reading print.** Letters 1.5 mm tall, near point 25 cm. Unaided angular size: 1.5/250 = 0.0060 rad. With a magnifier f = 6.25 cm used relaxed, M = 25/6.25 = 4.0, angular size 0.024 rad, about 1.4 degrees. Equivalent unaided distance: 1.5 mm at 62.5 mm, a distance your eye could not focus at. The lens buys focusable closeness. Check: M = N/f with both in centimetres, dimensionless, correct.

**Example 2 — lateral versus angular.** A lens f = 10 cm, object s = 8.0 cm. Then 1/s′ = 1/10 − 1/8 = −1/40, s′ = −40 cm, m = +5.0. Lateral magnification is 5, but the virtual image is 40 cm away, farther than the near point. Angular size at an eye near the lens: image height 5h at 400 mm gives θ′ = 5h/400 = h/80. Unaided at near point: h/250. Angular magnification M = 250/80 = 3.1. Check against the standard formulas: relaxed M would be 25/10 = 2.5, near-point image M = 3.5. Our case, image at 40 cm, lies between those conditions, and 3.1 lies between 2.5 and 3.5. Consistent. Lesson: quote the condition with the number.

**Example 3 — the Moon through a lens.** The Moon subtends 0.0090 rad. A camera lens of f = 200 mm forms a real image of diameter f × θ = 200 × 0.0090 = 1.8 mm on the sensor. Lateral magnification language is awkward here because the object is effectively at infinity; image size equals f times angular size. Check with a phone lens f = 4 mm: Moon image 0.036 mm, a few pixels. That is why phone Moon photos disappoint, and why astrophotographers buy focal length.

## Calculation exercises

1. A building 30 m tall is 2.0 km away. Find its angular size in radians and degrees.
2. A magnifier has f = 4.0 cm. Find M relaxed and M with image at the near point, N = 25 cm.
3. A magnifier is marked 8×, relaxed convention. Estimate f. Where must the object sit, roughly?
4. Print 1.0 mm tall is read with a lens f = 5.0 cm, relaxed. Find angular size through the lens and unaided at 25 cm.
5. A lens f = 12.5 cm is used with object s = 10 cm. Find s′, m, and angular magnification for an eye at the lens, N = 25 cm.
6. Jupiter subtends about 40 arcseconds at opposition. Convert to radians. What image diameter does a telescope objective of f = 1.2 m form?
7. Your near point is 40 cm, not 25 cm. What M does an f = 5.0 cm magnifier give you, relaxed, relative to your own unaided view? Why do specifications still use 25 cm?
8. A coin 25 mm across is viewed unaided at 25 cm, then through a magnifier M = 6. Find both angular sizes in degrees.

## Essay prompts

1. Explain to a shopkeeper why a magnifier marked 10× does not make a coin physically bigger, and what the 10 actually compares. Use the near point in your explanation.
2. What would break if instrument makers quoted lateral magnification for telescopes and microscopes instead of angular? Give one concrete misleading comparison.
3. Why does empty magnification exist? Connect eye resolution, lens blur, and the sales practice of quoting very large M for cheap microscopes.

## Solutions

1. θ ≈ 30/2000 = 0.015 rad. In degrees, 0.015 × 57.3 = 0.86 degrees.
2. Relaxed: M = 25/4.0 = 6.25. Image at near point: M = 6.25 + 1 = 7.25.
3. f = N/M = 25/8 = 3.1 cm. Object about 3.1 cm from the lens, just inside f.
4. Through lens: θ′ = h/f = 1.0/50 = 0.020 rad. Unaided: 1.0/250 = 0.0040 rad. Ratio 5.0, matching M = 25/5.
5. 1/s′ = 1/12.5 − 1/10 = −0.020 per cm, s′ = −50 cm. m = +5.0. Angular: image 5h at 500 mm, θ′ = h/100; unaided h/250; M = 2.5. Note m = 5 but M = 2.5, the point of the topic.
6. 40 arcseconds = 40/206265 rad = 1.94 × 10⁻⁴ rad. Image diameter = 1200 mm × 1.94 × 10⁻⁴ = 0.23 mm. Small; eyepieces then magnify this real image angularly (Topic 8).
7. M = 40/5.0 = 8.0 relative to your own near point. Specifications use 25 cm so numbers are comparable between buyers; your personal gain is larger because your unaided reference is worse.
8. Unaided: 25/250 = 0.10 rad = 5.7 degrees. Through magnifier: 0.60 rad = 34 degrees. Check small-angle validity: 0.60 rad is large, so treat the second figure as approximate; real magnifier fields distort at such angles.

## Summary

The eye measures angular size, θ ≈ h/d. Lateral magnification m compares heights on a screen; angular magnification M compares angles at the eye against a reference, usually the 25 cm near point. A simple magnifier gives M = N/f relaxed or N/f + 1 with the image at the near point. Power trades against field, working distance, and aberrations, and magnification beyond the resolution limit is empty.

**What you can now do:** compute angular sizes, predict and measure magnifier power, and state which magnification a specification means before trusting it.

Forward link: Topic 4 combines two lenses and adds apertures and aberrations, the toolkit from which every instrument after it is assembled.
