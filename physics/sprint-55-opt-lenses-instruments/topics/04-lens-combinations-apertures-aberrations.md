# Topic 4 — Lens Combinations, Apertures, and Aberrations

Stack two cheap reading lenses and the pair is stronger than either alone. Separate them in a cardboard tube and you have the skeleton of a telescope or microscope. Real instruments are combinations, and combination rules are simple: the image from one lens is the object for the next. The complications are brightness, controlled by apertures, and blur, caused by aberrations. This topic covers all three.

## Lenses in contact: powers add

Two thin lenses pressed together act as one lens whose power is the sum:

$$ P = P₁ + P₂ $$

equivalently 1/f = 1/f₁ + 1/f₂. This follows from applying the thin-lens equation twice with zero separation. A +3.0 D lens with a −1.0 D lens gives +2.0 D, f = 50 cm. An optician correcting your eye plus your eye's own power is the same arithmetic. Check the limit: a +2 D and −2 D pair gives zero power, a flat plate optically, which is how some variable-power devices cancel out. Sign discipline matters: add signed powers, never focal lengths.

## Separated lenses: image becomes object

With separation, work left to right. Find the image formed by the first lens as if the second were absent. That image position, measured relative to the second lens, gives the object distance for the second lens. If the rays actually pass through that image point before reaching the second lens, it is a real object for the second lens, s positive. If the second lens intercepts rays still converging toward a point beyond it, that point is a **virtual object**, s negative (Topic 2). Then apply the thin-lens equation again. Total lateral magnification is the product:

$$ m total = m₁ × m₂ $$

because heights scale at each stage. Angular magnifications of stages multiply the same way, which is the whole design idea of microscopes and telescopes: modest stages, multiplied.

Separation also changes effective power. Two positive lenses far apart can act weaker, or even as a system with focal points in surprising places. Camera zoom lenses exploit this: moving elements changes separation, changing effective focal length continuously. The **effective focal length** of a system is defined by how it images distant objects, image size = f effective × angular size, whatever the internal construction. That definition lets Topic 5 treat a 15-element zoom as one number plus an aperture.

## Apertures, stops, and f-number

An **aperture stop** is the opening that limits how much light passes: a camera iris, the rim of a lens, your pupil. The **f-number**, written N or f/N, is:

$$ N = f / D $$

where D is the entrance aperture diameter. A 50 mm lens with 25 mm aperture is f/2. Image brightness for a distant extended scene is proportional to 1/N², because aperture area grows as D² while image area grows as f². Going from f/2 to f/4 cuts brightness by a factor of 4, two **stops**, where one stop means a factor of 2 in light. The standard sequence f/1.4, f/2, f/2.8, f/4, f/5.6, f/8 multiplies N by √2 each step, halving area. Memorise the pattern, not the list: each step, N × 1.41, light ÷ 2.

Aperture also controls which rays are used. Stopping down, using a smaller aperture, discards edge rays, which carry the worst aberrations, so images sharpen, until diffraction takes over. **Diffraction** is the wave spreading of light at an opening; even a perfect lens focuses a point to a small disc, the **Airy disc**, of angular radius about 1.22 λ/D. For green light λ = 550 nm and D = 25 mm, that is 2.7 × 10⁻⁵ rad, negligible for a camera but decisive for telescopes (Topic 8). At f/16 on a camera the Airy disc is about 21 micrometres across, larger than sensor pixels, so very small apertures soften images. There is an optimum aperture, typically f/5.6 to f/8 for camera lenses, where aberrations and diffraction balance. Engineering is often exactly this: two error curves crossing, choose the minimum.

## Aberrations: how real lenses fail

**Spherical aberration**: rays through the edge of a spherical surface focus closer than paraxial rays. The image of a point is a blur patch, not a point. Cures: stop down, use aspheric surfaces, or combine elements whose aberrations cancel. **Chromatic aberration**: n depends on colour, so f does too; blue focuses shorter than red, giving coloured fringes. Cure: pair a converging lens of low-dispersion glass with a weaker diverging lens of high-dispersion glass, an **achromatic doublet**, bringing two colours to one focus while keeping net positive power. Nearly every decent objective, from binoculars to telescope refractors, is at least a doublet. **Coma** and **astigmatism** blur off-axis points asymmetrically; **field curvature** focuses a flat object onto a curved surface; **distortion** bends straight lines without blurring, barrel or pincushion. You need the names and the cures at concept level: more elements, better glass, aspherics, stopping down, and software correction in phones.

The thin-lens equation is the first-order design; aberration control is the expensive part, which is why a large fast telescope objective costs more than tube and mount combined.

> **Misconception:** "Stopping down always makes the image sharper, so the smallest aperture is best." False past the optimum. Aberration blur shrinks as you stop down, but diffraction blur grows as 1/D. Total blur has a minimum in between. A landscape photographer at f/22 gains depth of field and loses fine detail to diffraction. Both effects are real; the skill is choosing the balance for the job.

## Worked examples

**Example 1 — contact pair.** Lenses +4.0 D and −1.5 D in contact: P = +2.5 D, f = 40 cm. Check by focal lengths: f₁ = 25 cm, f₂ = −67 cm; 1/f = 1/25 − 1/67 = 0.025 per cm, f = 40 cm. Same answer, more arithmetic. Powers are the working unit for a reason.

**Example 2 — separated pair.** Lens 1: f₁ = 10 cm, object s₁ = 30 cm, so s₁′ = 15 cm, m₁ = −0.50 (Topic 2). Lens 2, f₂ = 10 cm, sits 20 cm beyond lens 1. The intermediate image forms 5 cm before lens 2, so it is a real object for lens 2 with s₂ = 5.0 cm, inside f₂. Then 1/s₂′ = 1/10 − 1/5 = −1/10, s₂′ = −10 cm, m₂ = +2.0. Total m = (−0.50)(+2.0) = −1.0. Final image virtual, 10 cm in front of lens 2, same size as the original object, inverted. Check plausibility: stage two is a magnifier acting on a half-size inverted intermediate image, enlarging it upright relative to that image, hence inverted relative to the object. Signs tell the story if you let them.

**Example 3 — f-number and brightness.** A 50 mm f/1.8 lens stopped to f/5.6. Aperture diameters: 50/1.8 = 28 mm, then 50/5.6 = 8.9 mm. Brightness ratio: (5.6/1.8)² = 9.7, about ten times dimmer, a little over three stops. Exposure time must grow tenfold to compensate, all else equal. Check with the stop sequence: f/1.8 to f/2.5-ish is one stop, to f/3.5 two, to f/5.6 about three and a third. Factor 2 raised to 3.3 is about 10. Consistent.

## Calculation exercises

1. Lenses of +2.0 D, +3.0 D, and −1.0 D are in contact. Find total power and focal length.
2. A +5.0 D lens in contact with an unknown lens gives f = 50 cm overall. Find the unknown power.
3. Lens 1 f = 20 cm, object s = 60 cm. Lens 2 f = 10 cm is 40 cm beyond lens 1. Find the final image position relative to lens 2 and total magnification.
4. In Exercise 3, move lens 2 to 25 cm beyond lens 1, so it intercepts rays before the intermediate image forms. Find s₂ with sign, then s₂′ and total m.
5. A lens f = 100 mm has maximum aperture D = 25 mm. What is its fastest f-number? What D gives f/8?
6. Brightness at f/2.8 is taken as 1 unit. Find relative brightness at f/1.4, f/4, and f/11.
7. Green light λ = 550 nm passes an aperture D = 5.0 mm. Estimate the Airy disc angular radius and its size on a sensor at f = 50 mm.
8. An achromatic doublet has elements +6.0 D and −2.0 D in contact. Find net power and f. Why is the negative element not simply omitted?

## Essay prompts

1. Explain to a shopkeeper why two lenses stuck together add in dioptres but not in centimetres of focal length, with one numerical example where adding centimetres gives an absurd answer.
2. What would break in camera design if diffraction did not exist? Which settings would photographers then always choose, and what new limit would appear?
3. A cheap telescope advertises huge magnification but has a single-element objective. Use aberrations and empty magnification to explain what the buyer will actually see.

## Solutions

1. P = 2.0 + 3.0 − 1.0 = +4.0 D. f = 25 cm.
2. Overall P = 1/0.50 = +2.0 D. Unknown = 2.0 − 5.0 = −3.0 D.
3. Lens 1: 1/s₁′ = 1/20 − 1/60 = 2/60, s₁′ = 30 cm, m₁ = −0.50. Intermediate image 10 cm before lens 2, so s₂ = 10 cm = f₂. Image at infinity; outgoing rays parallel. Total magnification is angular at that point, not lateral. The system is a small telescope-like arrangement for that object distance.
4. Intermediate image would form 30 cm beyond lens 1, which is 5 cm beyond lens 2, so virtual object s₂ = −5.0 cm. 1/s₂′ = 1/10 − 1/(−5) = 3/10, s₂′ = 3.3 cm, real. m₂ = −3.3/(−5) = +0.67. Total m = (−0.50)(0.67) = −0.33. Final image real, 3.3 cm beyond lens 2, inverted, one third size.
5. Fastest N = 100/25 = 4, so f/4. At f/8, D = 100/8 = 12.5 mm.
6. Brightness proportional to 1/N². f/1.4: (2.8/1.4)² = 4 units. f/4: (2.8/4)² = 0.49, about half. f/11: (2.8/11)² = 0.065, about 1/15.
7. Angular radius 1.22 λ/D = 1.22 × 550 × 10⁻⁹ / 0.005 = 1.34 × 10⁻⁴ rad. At f = 50 mm, disc radius = 50 mm × 1.34 × 10⁻⁴ = 6.7 micrometres, diameter about 13 micrometres. Comparable to a few sensor pixels.
8. Net P = +4.0 D, f = 25 cm. The negative element, made of high-dispersion glass, cancels most of the colour spread of the positive element while removing only part of its power. Omitting it leaves chromatic aberration: coloured fringes and soft focus.

## Summary

Lenses in contact add powers. Separated lenses chain: image of one is object of the next, virtual objects included, magnifications multiply. Aperture, expressed as f-number N = f/D, sets brightness as 1/N² and trades aberration blur against diffraction blur, with an optimum in between. Spherical and chromatic aberration are the headline defects; achromatic doublets and aspherics are the standard cures.

**What you can now do:** design two-lens systems on paper, predict brightness changes in stops, and explain why real lenses have many elements and an optimum aperture.

Forward link: Topic 5 applies all of this to the camera, where the image lands on a sensor and exposure becomes arithmetic.
