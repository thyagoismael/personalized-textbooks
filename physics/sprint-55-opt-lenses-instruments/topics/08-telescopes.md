# Topic 8 — Telescopes: Magnification, Light Grasp, and Resolution

Point a cardboard tube with a long-focus lens at one end and a short-focus lens at the other toward a distant building, never toward the Sun, and the building jumps closer, upside down. That is a Keplerian telescope, the instrument that opened modern astronomy. Its design numbers are three: magnification from focal lengths, light grasp from aperture area, and resolution from aperture diameter. Confusing the three is how beginners buy the wrong telescope.

## The refracting telescope

A **refracting telescope** uses a converging **objective** lens of long focal length f objective to form a real image of a distant object in its focal plane. An **eyepiece** of short focal length f eyepiece then acts as a magnifier on that intermediate image, placed at the eyepiece focal point so the final virtual image is at infinity and the eye is relaxed. Tube length is about f objective + f eyepiece. Angular magnification is:

$$ M = −f objective / f eyepiece $$

The minus sign is inversion, irrelevant for stars, annoying for landscapes. Derivation: the objective image of an object subtending angle θ has height f objective × θ; the eyepiece presents it at angle (f objective × θ)/f eyepiece; ratio is f objective/f eyepiece. Check with numbers: f objective = 900 mm, f eyepiece = 25 mm, M = −36. Swap in a 10 mm eyepiece, M = −90. Magnification is cheap: shorter eyepiece, more M. That cheapness is the trap, because the other two numbers do not follow.

A **Galilean telescope** uses a diverging eyepiece placed before the objective focal plane. Image upright, tube shorter, field of view narrow. Opera glasses and cheap toy telescopes use it; the formula M = −f objective/f eyepiece still holds with f eyepiece negative, giving positive M, upright. Galileo's original instruments were of this type, about 20×, with all the aberrations of single lenses, and still revealed Jupiter's moons. Instrumentation quality matters, but pointing a flawed instrument at the right place beats owning a perfect one indoors.

## Aperture: light grasp and resolution

The objective diameter D sets **light grasp**: collected light proportional to area, D². Compared with a dark-adapted pupil of 7 mm, a 150 mm objective collects (150/7)² = 459 times more light. In astronomical magnitudes, gain = 2.5 × log₁₀(459) = 6.7 magnitudes: stars about 6.7 magnitudes fainter than the naked-eye limit become visible. This, not magnification, is why telescopes show faint galaxies. A bigger mirror or lens is a bigger bucket for photons.

Resolution is diffraction-limited (Topic 4): angular radius of the Airy disc about 1.22 λ/D. For D = 200 mm and λ = 550 nm, that is 3.4 × 10⁻⁶ rad = 0.69 arcseconds. Double stars closer than that merge. In practice the atmosphere usually limits ground telescopes to 1 to 3 arcseconds of **seeing**, turbulent blurring, which is why observatories sit on mountains and why space telescopes, above the air, are sharp for their size. The Hubble mirror is 2.4 m; its diffraction limit near 0.05 arcseconds is achieved because there is no seeing in orbit.

Useful magnification matches resolution to the eye: magnify until the Airy disc or seeing blur is a few arcminutes apparent. Rule of thumb: maximum useful M about 2 × D in millimetres, so 300× for a 150 mm telescope, and often less under real seeing. Beyond that, empty magnification again: bigger, dimmer, no new detail. Minimum useful M is set by the **exit pupil**, the image of the objective formed by the eyepiece, diameter D/|M|. If the exit pupil exceeds your eye pupil, about 7 mm young and less with age, light misses your eye and is wasted. For D = 150 mm, M below about 21 wastes light. Between roughly D/7 and 2D lies the working range; a set of eyepieces covers it.

Extended objects, nebulae, galaxies, the Moon, do not get brighter per unit area through a telescope than to the naked eye, ignoring losses; magnification spreads collected light over a larger apparent area. Stars, being points, do brighten with aperture. Faint galaxies remain faint smudges, bigger ones, and dark skies matter more than aperture for them.

## Reflecting telescopes

A **reflecting telescope** replaces the objective lens with a concave mirror (PHYS-054), focal length f = R/2. Mirrors have no chromatic aberration, can be supported from behind, and are cheaper per centimetre of aperture, so all large research telescopes are reflectors. In a **Newtonian** design, a small flat diagonal mirror folds the converging beam to an eyepiece on the side of the tube. In a **Cassegrain** design, a convex secondary mirror sends the beam back through a hole in the primary, folding a long focal length into a short tube; most amateur Schmidt-Cassegrain telescopes and many professional ones follow this layout. The secondary mirror blocks the centre of the aperture, a central obstruction that costs some contrast but not resolution in the simple sense.

Binoculars are two small refracting telescopes with prisms to fold the path and erect the image, specified as magnification × aperture: 10×50 means M = 10, D = 50 mm, exit pupil 5 mm, good for night use. 8×42 is a common general-purpose size. The specification format itself teaches the topic: magnification first, aperture second, both needed.

Mounts matter as much as optics: a shaky mount at 200× shows vibration, not planets. An **alt-azimuth** mount moves in altitude and azimuth. An **equatorial** mount has one axis parallel to Earth's rotation axis, so tracking needs motion about one axis only. Earth rotates 15 degrees per hour; at 200× with a half-degree field, a star crosses in about two minutes untracked.

> **Misconception:** "A telescope advertised at 600× is more powerful than one at 200×, and aperture is a detail." Backwards. Aperture sets light grasp and resolution, the information collected. Magnification only presents it, and any telescope can reach 600× with a short enough eyepiece, uselessly. Judge by D, optical quality, and mount; treat headline magnification as a warning sign.

## Worked examples

**Example 1 — eyepiece choice.** Objective f = 1200 mm, D = 200 mm, so f/6. Eyepieces 25 mm, 10 mm, 6 mm give M = 48, 120, 200. Exit pupils: 200/48 = 4.2 mm, 1.7 mm, 1.0 mm. All within the useful range, maximum about 400 by the 2D rule, seeing permitting. The 25 mm eyepiece is the finder and deep-sky choice, brightest and widest field; the 6 mm is for planets on steady nights. Check tube length: about 1200 mm plus eyepiece, a 1.2 m tube. Plausible for a Dobsonian reflector.

**Example 2 — resolution and seeing.** D = 100 mm refractor. Diffraction limit: 1.22 × 550 × 10⁻⁹/0.10 = 6.7 × 10⁻⁶ rad = 1.4 arcseconds. On a night of 2 arcsecond seeing, the atmosphere, not the lens, sets the limit; a 200 mm telescope that night shows brighter but not sharper stars, though its light grasp still helps faint objects. Check scaling: halving D doubles the diffraction angle. Correct.

**Example 3 — binoculars.** 10×50 binoculars: exit pupil 50/10 = 5.0 mm, matching a middle-aged dark pupil. Light grasp versus 5 mm pupil: (50/5)² = 100 times, 5 magnitudes gain. Field of view typically about 6 degrees, twelve Moon diameters. That combination, modest M, real aperture, wide field, is why binoculars are the correct first astronomy instrument for most people, ahead of a shaky high-M telescope.

## Calculation exercises

1. A refractor has f objective = 800 mm. Find M with eyepieces of 20 mm and 8.0 mm, and the approximate tube length in each case.
2. A Galilean telescope has f objective = +300 mm and f eyepiece = −30 mm. Find M and tube length, and state image orientation.
3. Compare light grasp of D = 80 mm and D = 250 mm telescopes, as a ratio and in magnitudes.
4. Find the diffraction resolution in arcseconds for D = 60 mm and D = 600 mm at λ = 550 nm.
5. A D = 150 mm telescope is used at M = 30, 100, and 450. Find exit pupils and comment on each against a 6 mm eye pupil and the 2D useful maximum.
6. Binoculars marked 7×50: find exit pupil and state who they suit. Repeat for 12×25 compact binoculars and comment on night use.
7. A star drifts across a 0.50 degree field. Earth rotation is 15 degrees per hour. How long does the crossing take? What changes at twice the magnification, field halved?
8. A Cassegrain has primary f = 600 mm but effective f = 2000 mm with D = 200 mm. Find its f-number and M with a 25 mm eyepiece. Why is the tube much shorter than 2 m?

## Essay prompts

1. Explain to a shopkeeper why a 10×50 binocular usually shows more of the night sky than a cheap telescope advertised at 525×, using aperture, exit pupil, and empty magnification.
2. What would break in telescope design if diffraction did not exist? Which limit would replace it for ground-based and space telescopes?
3. Reflectors dominate large telescopes and refractors dominate small ones and camera lenses. Explain the crossover using chromatic aberration, support, cost per aperture, and central obstruction.

## Solutions

1. M = −800/20 = −40, tube about 820 mm. M = −800/8.0 = −100, tube about 808 mm. Inverted images.
2. M = −300/(−30) = +10, upright. Tube length about f objective + f eyepiece = 300 − 30 = 270 mm. Shorter than the Keplerian equivalent, narrow field.
3. Ratio (250/80)² = 9.8. Magnitude gain 2.5 × log₁₀(9.8) = 2.5 magnitudes. The larger telescope sees stars about ten times fainter.
4. D = 60 mm: 1.22 × 550 × 10⁻⁹/0.060 = 1.12 × 10⁻⁵ rad = 2.3 arcseconds. D = 600 mm: 0.23 arcseconds, below typical seeing, so the site and atmosphere decide.
5. Exit pupils: 150/30 = 5.0 mm, good; 150/100 = 1.5 mm, fine for planets; 150/450 = 0.33 mm, very dim, and M = 450 exceeds the 2D = 300 useful maximum. Empty magnification territory.
6. 7×50: exit pupil 7.1 mm, suits young dark-adapted eyes, classic night binocular. 12×25: exit pupil 2.1 mm, dim at night, shaky at 12× hand-held; a daytime compact, whatever the box implies.
7. Time = 0.50/15 hour = 0.033 hour = 2.0 minutes. Double M, field about 0.25 degree, crossing about 1.0 minute. Tracking or nudging becomes constant work.
8. f-number = 2000/200 = 10, f/10. M = −2000/25 = −80. The convex secondary magnifies the primary image and folds the path back through the primary, so effective focal length is several times the physical tube length.

## Summary

Telescope angular magnification is −f objective/f eyepiece, cheap to increase and therefore not the measure of quality. Aperture D sets light grasp, proportional to D², and diffraction resolution, about 1.22 λ/D, with atmospheric seeing often the real limit. Exit pupil D/|M| and the useful range near D/7 to 2D bound sensible eyepiece choices. Reflectors win at large aperture; binocular specifications encode the same physics.

**What you can now do:** choose eyepieces by magnification and exit pupil, compare telescopes by aperture in magnitudes and arcseconds, and reject magnification-only claims.

Forward link: the evaluation tests the whole sprint together; after it, wave optics explains the diffraction limits this sprint used as given facts.
