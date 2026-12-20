# Topic 4 — Spherical Mirrors and the Mirror Equation

A shaving mirror magnifies your face. A shop security mirror shows the whole store, small and wide. A satellite dish collects weak signals at one point. A car headlight reflector sends bulb light out as a near-parallel beam. All four are curved mirrors. This topic treats the simplest curved mirror, part of a sphere, and derives the one equation that locates its image. The same equation, with a sign change, will describe lenses in the next sprint, so the investment is double.

## Geometry and terms

A **spherical mirror** is a reflecting surface that is part of a sphere of radius R, the **radius of curvature**. The centre of that sphere is the **centre of curvature**, point C. The middle of the mirror surface is the **vertex**, point V. The line through C and V is the **optical axis**. A **concave mirror** curves inward toward the incoming light, like the inside of a spoon; it can converge parallel rays to a point. A **convex mirror** bulges toward the incoming light, like the back of a spoon; it diverges parallel rays. The **focal point** F is where rays parallel to the axis meet after reflection, for a concave mirror, or where their backward extensions meet, for a convex mirror. The **focal length** f is the distance from V to F.

For rays close to the axis, called **paraxial rays**, geometry gives:

$$ f = R / 2 $$

The focal point is halfway between vertex and centre of curvature. This holds only paraxially. Rays far from the axis focus at slightly different points, an imperfection called **spherical aberration**. Telescope makers use paraboloid mirrors to remove it for parallel light. For this sprint, assume paraxial rays and a mirror small compared with R, and state that assumption when it matters.

## Sign convention, stated once and used always

Sign errors are the main failure mode here. Use this convention throughout the sprint. Distances are measured from the vertex. Object distance s is positive if the object is in front of the mirror, the real side, which is the normal case. Image distance s′ is positive if the image is in front of the mirror, real and catchable on a screen; negative if behind the mirror, virtual. Focal length f is positive for a concave mirror, negative for a convex mirror. Radius R has the sign of f, since f = R/2, with C in front for concave, behind for convex. Heights are positive upward. Magnification m is positive for an upright image, negative for inverted.

## The mirror equation and magnification

For paraxial rays, object distance s, image distance s′, and focal length f obey the **mirror equation**:

$$ 1/s + 1/s′ = 1/f $$

The **magnification** is:

$$ m = −s′/s = y′/y $$

where y is object height and y′ is image height. The minus sign encodes inversion when the image is real: s′ positive gives m negative, inverted. A virtual image behind a convex mirror has s′ negative, so m positive, upright and reduced.

Check the equation against known cases. Object very far away, s → ∞, 1/s → 0, so s′ = f: parallel rays focus at F. Correct. Object at C, s = 2f, then 1/s′ = 1/f − 1/(2f) = 1/(2f), s′ = 2f, m = −1: image at C, same size, inverted. Correct, and a useful alignment test. Object at F, s = f, then 1/s′ = 0, s′ → ∞: reflected rays are parallel. That is the headlight and searchlight configuration, run in reverse. Plane mirror limit: R → ∞, f → ∞, 1/s′ = −1/s, s′ = −s, m = +1. Topic 1 recovered. An equation that survives four limiting cases is probably being applied correctly.

## Reading the cases

For a concave mirror, f > 0. Object beyond C: image between F and C, real, inverted, reduced. Camera and telescope objective regime. Object between C and F: image beyond C, real, inverted, magnified. Projector regime. Object inside F, s < f: s′ negative, image behind the mirror, virtual, upright, magnified. Shaving and makeup mirror regime. The closer to F from inside, the larger the magnification, and the more sensitive to position.

For a convex mirror, f < 0. The image is always virtual, upright, and reduced, for a real object. That is why convex mirrors are used for wide field of view: passenger-side car mirrors and shop security mirrors. The price is distance judgement: objects appear smaller and farther than they are, hence the printed warning on car mirrors. It is not decoration. It is the magnification equation.

## Worked examples

**Example 1 — concave, magnified real image.** A concave mirror has R = 40 cm, so f = 20 cm. An object 4.0 cm tall stands s = 30 cm in front. 1/s′ = 1/f − 1/s = 1/20 − 1/30 = (3 − 2)/60 = 1/60 cm⁻¹. s′ = 60 cm in front of the mirror, real. m = −60/30 = −2.0. Image height y′ = −8.0 cm: 8.0 cm tall, inverted. Check regime: object between F (20 cm) and C (40 cm), image beyond C, magnified, inverted. Matches. Units: cm throughout; mixing cm and m inside reciprocals is the classic arithmetic trap.

**Example 2 — convex security mirror.** A convex mirror has f = −15 cm. A person stands s = 30 cm in front, in a scaled-down model. 1/s′ = 1/f − 1/s = −1/15 − 1/30 = −3/30 = −1/10. s′ = −10 cm: virtual image 10 cm behind the mirror. m = −(−10)/30 = +0.33. Upright, one-third size. Check limits: object at infinity gives s′ = f = −15 cm, m → 0. Object at the surface gives m → +1. The values sit between, as they must.

**Example 3 — shaving mirror.** Concave mirror f = 25 cm, face at s = 15 cm, inside the focal length. 1/s′ = 1/25 − 1/15 = (3 − 5)/75 = −2/75. s′ = −37.5 cm, virtual, 37.5 cm behind the mirror. m = 37.5/15 = +2.5. Upright, magnified 2.5 times. Move the face to s = 20 cm: 1/s′ = 1/25 − 1/20 = −1/100, s′ = −100 cm, m = +5.0. Closer to F, much larger magnification, and the image recedes. At s = f exactly, no finite image. Sensitivity near F is a design constraint, not a curiosity.

> **Misconception:** "A concave mirror always magnifies, and a convex mirror always reduces, so the equation is just bookkeeping." Half true and therefore dangerous. A concave mirror reduces when the object is beyond C, as in a telescope forming a small image of a distant scene. Magnification depends on object position relative to F and C, not on the mirror alone. Anyone who skips the equation and guesses from the mirror type will misplace screens and misjudge sizes.

## Principal rays for diagrams

Three rays are enough to locate an image graphically and to check algebra. A ray parallel to the axis reflects through F, concave, or as if from F, convex. A ray through F, or toward F for convex, reflects parallel to the axis. A ray through C strikes the mirror along its normal and returns on itself. Draw two, find their intersection, or the intersection of their extensions for a virtual image. If the diagram and the equation disagree, one of them has a sign or geometry error. Find it before proceeding. That cross-check habit is worth more than any single formula.

## Calculation exercises

1. A concave mirror has R = 60 cm. Find f. An object at s = 90 cm: find s′ and m.
2. A concave mirror, f = 20 cm, object at s = 60 cm. Find s′, m, and describe the image.
3. A concave mirror, f = 20 cm, object at s = 10 cm. Find s′ and m, and describe the image.
4. A convex mirror, f = −20 cm, object at s = 60 cm. Find s′ and m.
5. An object 3.0 cm tall is placed s = 40 cm from a concave mirror, f = 15 cm. Find image position, height, and orientation.
6. A dentist's mirror must form an upright image magnified 3 times of a tooth 2.0 cm in front of it. Find the required f and state the mirror type.
7. A concave mirror forms a real image 30 cm in front of it of an object 15 cm in front. Find f and R.
8. A car side mirror is convex with R = −1.2 m. A car 6.0 m behind, effectively s = 6.0 m, height 1.5 m. Find s′ and image height. Comment on distance judgement.

## Essay prompts

1. Explain to a driver why the passenger mirror warns that objects are closer than they appear, using magnification and field of view. Why not use a plane mirror instead?
2. What would break if spherical mirrors were used at large aperture without correction? Connect spherical aberration to telescope mirror shapes and headlight design.
3. A searchlight and a satellite dish are the same geometry run in opposite directions. Explain using reversibility and the focal point, and state where the bulb and the receiver go.

## Solutions

1. f = R/2 = 30 cm. 1/s′ = 1/30 − 1/90 = 2/90, s′ = 45 cm, real. m = −45/90 = −0.50, inverted, half size. Object beyond C (60 cm), image between F and C. Consistent.
2. 1/s′ = 1/20 − 1/60 = 2/60, s′ = 30 cm. m = −30/60 = −0.50. Real, inverted, reduced.
3. 1/s′ = 1/20 − 1/10 = −1/20, s′ = −20 cm. m = +2.0. Virtual, upright, magnified, behind the mirror. Object inside F, as required for this regime.
4. 1/s′ = −1/20 − 1/60 = −4/60, s′ = −15 cm. m = +15/60 = +0.25. Virtual, upright, quarter size.
5. 1/s′ = 1/15 − 1/40 = (8 − 3)/120 = 5/120, s′ = 24 cm. m = −24/40 = −0.60. y′ = −1.8 cm: 1.8 cm tall, inverted, real.
6. Upright magnified means concave with object inside F, m = +3. m = −s′/s gives s′ = −6.0 cm. 1/f = 1/s + 1/s′ = 1/2.0 − 1/6.0 = 2/6.0, f = 3.0 cm. Concave, R = 6.0 cm. Check: s = 2.0 cm < f = 3.0 cm, inside F. Consistent.
7. 1/f = 1/15 + 1/30 = 3/30, f = 10 cm. R = 20 cm, concave.
8. f = R/2 = −0.60 m. 1/s′ = −1/0.60 − 1/6.0 = −1.833 m⁻¹, s′ = −0.545 m. m = 0.545/6.0 = 0.091. Image height = 0.14 m. The following car appears about one-eleventh size, as if much farther. Judging gaps by apparent size alone underestimates closeness, hence the warning.

## Summary

A spherical mirror has f = R/2 for paraxial rays. With the stated sign convention, 1/s + 1/s′ = 1/f and m = −s′/s locate and size the image. Concave mirrors, f > 0, give real inverted images beyond F and virtual upright magnified images inside F. Convex mirrors, f < 0, always give virtual upright reduced images with wide field of view. Limiting cases, far object, object at C, object at F, plane limit, verify the equation. Spherical aberration limits large apertures; paraboloids correct it for parallel light.

**What you can now do:** compute image position, size, and orientation for both mirror types, choose a mirror for magnification or field of view, and cross-check algebra with principal rays.

Forward link: Topic 5 bends light through a prism, where two refractions add up to deviation and colour separation. Lenses in node opt-lenses reuse this topic's equation form.
