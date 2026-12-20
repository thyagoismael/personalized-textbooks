# Topic 2 — The Thin-Lens Equation and Image Formation

Put a lit arrow 30 cm from a magnifier of f = 10 cm. A card 15 cm beyond catches a sharp, inverted arrow half the size. Move the arrow to 6 cm and no card works; your eye through the lens sees an upright enlarged arrow apparently behind it. One equation predicts both, including the sign change separating them.

## Distances and sign convention

The **object distance**, s, is measured from the lens centre to the object. It is positive when the object is on the incoming side, which is the normal case of a real object sending diverging light to the lens. The **image distance**, s′, is measured from the lens centre to the image. It is positive when the image is on the outgoing side, where light actually goes, and negative when the image is on the same side as the object. A positive s′ means a **real image**, catchable on a screen. A negative s′ means a **virtual image**, seen by looking through the lens but not catchable, because the outgoing rays diverge as if from a point on the object side and never actually pass through it.

This is the same real-is-positive convention used for mirrors in PHYS-054, adapted to transmission: real object, s positive; real image, s′ positive; converging lens, f positive; diverging lens, f negative. Keep distances in one unit within a calculation, metres for dioptres, centimetres for bench work. Mixing units is the most common arithmetic failure in optics exercises, ahead of sign errors.

## Deriving the equation

Three **principal rays** from the top of the object fix the image top. First, a ray parallel to the axis refracts through the far focal point of a converging lens. Second, a ray through the lens centre passes straight, undeviated, in the thin-lens model. Third, a ray through the near focal point emerges parallel to the axis. Any two determine the image; the third is a check. For a diverging lens the same rules hold with focal points swapped in effect: a parallel ray emerges diverging as if from the near focal point.

Similar triangles from the centre ray and the parallel ray give, after algebra, the **thin-lens equation**:

$$ 1/f = 1/s + 1/s′ $$

and the **lateral magnification**, m, defined as image height divided by object height, is:

$$ m = −s′/s $$

The minus sign encodes inversion: a real image (s′ positive) from a real object (s positive) has m negative, upside down. A virtual image has m positive, upright. The magnitude |m| is the size ratio. These two equations are the whole of first-order lens imaging. Everything in Topics 5 to 8 is bookkeeping built on them.

Check limiting cases. Object at infinity, s infinite, 1/s = 0, so s′ = f: distant objects image in the focal plane, as the measurement method of Topic 1 assumed. Object at s = 2f: 1/s′ = 1/f − 1/(2f) = 1/(2f), s′ = 2f, m = −1: same size, inverted, symmetric. Object approaching the focal point from outside, s just above f: 1/s′ is small and positive, s′ huge, m huge and negative: a projector throwing a large image far away. Object inside f: 1/s exceeds 1/f, so 1/s′ is negative, virtual upright enlarged image: the magnifier regime. The equation fails gracefully nowhere; every regime is one formula with signs doing the work.

## The regimes, stated once

For a converging lens: object beyond 2f gives a real, inverted, reduced image between f and 2f. This is the camera regime. Object at 2f gives real, inverted, same size at 2f, the copying regime. Object between f and 2f gives real, inverted, enlarged beyond 2f, the projector regime. Object at f gives image at infinity, emerging rays parallel, the searchlight and relaxed-eye regime. Object inside f gives virtual, upright, enlarged, on the object side, the magnifier regime.

For a diverging lens with a real object, every case is the same: virtual, upright, reduced image between the lens and its focal point on the object side. No screen image ever. That is why a diverging lens alone cannot project, and why it is used in combination: to correct eyes, widen fields, and shorten instruments.

A **virtual object** occurs when a lens intercepts rays already converging toward a point beyond it; then s is negative. This happens in multi-lens systems (Topic 4), and the same equation handles it: no new formula, just a negative input.

## Sharpness, and what the equation does not say

The equation gives where the image is, not how bright or how sharp. Brightness depends on lens diameter and distances (Topic 4). Sharpness in the ideal model is perfect at the image plane and blurred elsewhere; real lenses add aberrations. Also, the derivation assumed **paraxial rays**, rays close to the axis making small angles with it, so that sines and tangents are nearly equal to angles in radians. Wide lenses used at large angles depart from the model, which is why fisheye lenses distort and why precision optics is a profession.

A screen displaced from s′ catches a blur disc instead of a point; whether that counts as sharp depends on disc size versus eye or sensor resolution (Topic 5). For bench work, focus by bracketing: move the card until blur is equal on both sides, then take the midpoint.

> **Misconception:** "The image forms where the rays cross, so covering half the lens cuts the image in half." Wrong. Every point of the object sends rays through every part of the lens, and each part contributes to the whole image. Cover half the lens and the image stays complete, only dimmer and slightly less sharp. Test it with the arrow and card: cover the top half of the magnifier with cardboard and the full arrow remains, at about half brightness. This is also why a camera still works, dimmer, with dirt on the front element.

## Worked examples

**Example 1 — camera regime.** f = 10 cm, object s = 30 cm. Then 1/s′ = 1/10 − 1/30 = 2/30, so s′ = 15 cm. m = −15/30 = −0.50. Real, inverted, half size, between f and 2f as the regime table says. Check units: all centimetres, consistent. Check the reciprocal arithmetic by the symmetric case: if s were 20 cm, s′ would be 20 cm; moving the object farther out must pull the image closer to f, and 15 cm is between 10 and 20. Correct direction.

**Example 2 — magnifier regime.** f = 10 cm, object s = 6.0 cm, inside f. 1/s′ = 1/10 − 1/6 = (3 − 5)/30 = −2/30, s′ = −15 cm. m = −(−15)/6 = +2.5. Virtual, upright, 2.5 times enlarged, apparently 15 cm on the object side. No screen will catch it; an eye behind the lens sees it. Check limiting behaviour: as s approaches f from below, s′ goes to large negative values and m grows; as s approaches zero, m approaches +1, object at the lens seen unchanged. Both sensible.

**Example 3 — diverging lens.** f = −20 cm, s = 30 cm. 1/s′ = −1/20 − 1/30 = −5/60, s′ = −12 cm. m = +12/30 = +0.40. Virtual, upright, reduced to 40 percent, 12 cm in front of the lens, inside the 20 cm focal distance as promised. Check: a stronger diverging lens, f = −10 cm, would give s′ = −7.5 cm, m = +0.25, smaller still. Correct trend.

## Calculation exercises

1. A converging lens f = 15 cm images an object at s = 45 cm. Find s′ and m, and describe the image.
2. The same lens, object at s = 10 cm. Find s′ and m, and describe the image and how you would observe it.
3. A diverging lens f = −15 cm, object s = 15 cm. Find s′ and m.
4. An object 3.0 cm tall stands 25 cm from a lens f = 10 cm. Find image position, height, and orientation.
5. A lens forms a real image 60 cm away, m = −3.0. Find s and f.
6. A slide projector lens has f = 8.0 cm and throws an image onto a screen 3.2 m away. How far from the lens is the slide, and what is m? A slide 24 mm wide gives what screen width?
7. A converging lens f = 20 cm has an object at s = 20 cm. Where is the image, and what do the outgoing rays look like?
8. Rays converging to a point 10 cm beyond a diverging lens f = −20 cm are intercepted by it. Treat this as a virtual object, s = −10 cm. Find s′ and m, and interpret.

## Essay prompts

1. Explain to a shopkeeper why covering half a magnifying glass does not cut the image in half, and what it does instead. Use the idea that each object point uses the whole lens.
2. What would break if virtual images could be caught on screens? Trace one consequence for how a magnifier or a corrected eye would have to work.
3. The thin-lens equation assumes paraxial rays. Where does a phone camera or a wide-angle lens violate that assumption, and what visible defect follows?

## Solutions

1. 1/s′ = 1/15 − 1/45 = 2/45, s′ = 22.5 cm. m = −22.5/45 = −0.50. Real, inverted, half size.
2. 1/s′ = 1/15 − 1/10 = −1/30, s′ = −30 cm. m = +3.0. Virtual, upright, enlarged three times; observe by looking through the lens from the far side.
3. 1/s′ = −1/15 − 1/15 = −2/15, s′ = −7.5 cm. m = +0.50. Virtual, upright, half size.
4. 1/s′ = 1/10 − 1/25 = 3/50, s′ = 16.7 cm. m = −16.7/25 = −0.67. Image height 3.0 × 0.67 = 2.0 cm, inverted, real.
5. m = −s′/s gives −3.0 = −60/s, so s = 20 cm. 1/f = 1/20 + 1/60 = 4/60, f = 15 cm. Check regime: object between f and 2f, enlarged real image beyond 2f. Consistent.
6. 1/s = 1/8.0 − 1/320 = 39/320 per cm, s = 8.2 cm. m = −320/8.2 = −39. Screen width: 24 mm × 39 = 936 mm, about 0.94 m. Check: slide just outside f, huge magnification, as expected for a projector.
7. 1/s′ = 1/20 − 1/20 = 0, s′ infinite. Outgoing rays from each object point are parallel, at an angle set by the point's height. An eye or a second lens can focus them; a screen cannot.
8. 1/s′ = 1/f − 1/s = −1/20 − 1/(−10) = +1/20, s′ = +20 cm. m = −20/(−10) = +2.0. The diverging lens weakens the convergence so the rays meet 20 cm beyond it instead of 10 cm, upright relative to the virtual object and twice its size. Same equation, negative s.

## Summary

With real-is-positive signs, 1/f = 1/s + 1/s′ and m = −s′/s describe every thin-lens image. Positive s′ is real and screen-catchable; negative s′ is virtual and upright. Converging lenses have five regimes set by s relative to f and 2f; diverging lenses always give virtual, upright, reduced images of real objects. Principal rays construct what the equation computes, and covering part of a lens dims but does not crop the image.

**What you can now do:** find image position, size, and orientation for any single lens, recognise the regime before calculating, and use the result as a check on the arithmetic.

Forward link: Topic 3 separates size on a screen from size as seen by the eye, the distinction that makes magnifiers, microscopes, and telescopes intelligible.
