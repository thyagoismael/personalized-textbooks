# Topic 5 — Orbits in Schwarzschild Geometry: The Perihelion of Mercury

In Newtonian gravity, a planet orbiting a spherical Sun traces a fixed ellipse, returning to the same perihelion — its closest point to the Sun — every revolution. Real planets do not quite do this: the pulls of the other planets make Mercury's ellipse slowly rotate, its perihelion advancing by about 531 arcseconds per century. But careful accounting in the nineteenth century, notably by Urbain Le Verrier in 1859, showed the observed advance was about 575 arcseconds per century. The unexplained residue, roughly 43 arcseconds per century, resisted every Newtonian fix: an unseen planet Vulcan inside Mercury's orbit, a dust ring, a slightly oblate Sun, a tweaked inverse-square law. It was the outstanding anomaly of celestial mechanics when Einstein, in November 1915, computed the orbit of a planet in Schwarzschild geometry and found the missing 43 arcseconds exactly. He later wrote that it gave him palpitations of the heart. This topic shows where the effect comes from and how the number arises.

## Geodesics and the orbit equation

A planet in free fall follows a geodesic of the Sun's Schwarzschild spacetime. Spherical symmetry confines the motion to a plane, which we take as the equatorial plane θ = π/2. Two conservation laws follow from the metric's symmetries: energy per unit mass and angular momentum per unit mass are constant along the geodesic, generalising their Newtonian counterparts. Eliminating time in favour of the angle φ gives an orbit equation for u = 1/r as a function of φ:

$$ d^{2}u/dφ^{2} + u = GM/h^{2} + (3GM/c^{2})u^{2} $$

where h is the angular momentum per unit mass. The first term on the right is Newton's: without the second term, this is the equation of a fixed Kepler ellipse. The second term, (3GM/c^{2})u^{2}, is the entire general-relativistic correction. It is tiny — smaller than the Newtonian term by a factor of order GM/(rc^{2}), about 10^{−8} at Mercury — but it is not of inverse-square form, and that is the point. Bertrand's theorem says only inverse-square (and Hooke's-law) forces give closed ellipses; any additional term, however small, makes the ellipse fail to close, so each revolution the perihelion arrives at a slightly advanced angle. The orbit becomes a rosette: an ellipse whose major axis rotates slowly in the direction of motion.

## The advance per orbit

Treating the small term as a perturbation of the Kepler ellipse, the perihelion advance per orbit comes out as

$$ Δφ = 6πGM/(a(1 − e^{2})c^{2}) $$

in radians, where a is the semi-major axis and e the eccentricity. Note what the formula says: the effect grows for small a (close to the mass), for high eccentricity e, and for large M. Mercury wins on all counts among the planets: it is closest to the Sun and has the most eccentric orbit of the eight, e ≈ 0.206. Its semi-major axis is a = 5.79×10^{10} m (0.387 astronomical units) and its period is 88 days, so it completes about 415 orbits per century, accumulating the tiny per-orbit advance 415 times.

Now the numbers. GM for the Sun is 1.327×10^{20} SI units. The numerator 6πGM ≈ 2.50×10^{21}. The denominator a(1 − e^{2})c^{2} = 5.79×10^{10} × (1 − 0.0423) × 9×10^{16} ≈ 5.79×10^{10} × 0.958 × 9×10^{16} ≈ 4.99×10^{27}. The advance per orbit is therefore Δφ ≈ 5.0×10^{−7} radians. Converting, one radian is 206,265 arcseconds, so this is about 0.104 arcseconds per orbit. Times 415 orbits per century: about 43 arcseconds per century. The anomalous residue was 43 arcseconds per century. No parameters were adjusted: G and M were known from Newtonian astronomy, a and e from observation, c from the laboratory. The agreement was the first great triumph of the field equations — a known anomaly explained, not a new prediction, but explained with zero free parameters by a theory built on entirely different principles.

## Why Mercury, and checks elsewhere

The same formula applied to Earth, with a = 1.496×10^{11} m and e = 0.0167, gives about 3.8 arcseconds per century — smaller, and harder to isolate from planetary perturbations, but consistent with modern ephemerides, which now include general relativity as a matter of routine; spacecraft navigation would fail without it. Venus and Mars give similarly small, confirmed values. The effect is dramatically larger in stronger fields. The binary pulsar PSR B1913+16, two neutron stars orbiting each other with a period of 7.75 hours, shows a periastron advance of about 4.2 degrees per year — roughly 35,000 times Mercury's rate — measured by timing its radio pulses. More recently, stars orbiting the four-million-solar-mass black hole at the Galactic centre, with periods of years and speeds reaching a few percent of light speed, show the predicted rosette motion directly in their tracked positions. The formula Einstein applied to Mercury now operates across ten orders of magnitude in field strength.

## What the advance is not

It is worth being precise about the bookkeeping. The total observed perihelion motion of Mercury, about 575 arcseconds per century relative to distant stars, decomposes into roughly 531 from Newtonian perturbations by other planets (mostly Venus, Earth, and Jupiter), about 43 from general relativity, and a small contribution from the precession of the coordinate frame itself. Einstein did not explain the whole 575; Newtonian theory already handled most of it superbly. He explained the residue that Newtonian theory could not, and the residue was exactly the size his equations demanded. Precision astronomy since — radar ranging, spacecraft tracking, lunar laser ranging — has tightened the agreement to parts in 10^{4} or better, and searches for any additional advance, which would signal new physics, have found none.

A useful way to feel the size of the effect is to compare it with the orbit's own geometry. Mercury's distance from the Sun varies between about 46 million km at perihelion and 70 million km at aphelion, so the ellipse is markedly eccentric and its orientation is well defined observationally. The relativistic rotation of that ellipse, 43 arcseconds per century, corresponds to the perihelion point shifting along the orbit by roughly a hundred kilometres per century — tiny against the orbit's size, yet far above the precision of transit timings accumulated since the seventeenth century. Small cause, long lever arm of time: that combination is why Mercury, and not a more dramatic system, first exposed the flaw in Newtonian gravity.

> **Misconception:** Mercury's perihelion advance is a large, visible swivelling of its orbit, or Einstein explained the whole observed precession. The relativistic part is 43 arcseconds per century — about the angle a coin subtends at several kilometres, accumulated over a hundred years — and it is the small residue left after Newtonian planetary perturbations account for the bulk. A related error: the effect is caused by the Sun's rotation dragging Mercury around. Rotation (frame-dragging) is a separate, far smaller effect; the 43 arcseconds come from the static Schwarzschild geometry alone.

## Worked examples

**Example 1 — Mercury step by step.** a = 5.79×10^{10} m, e = 0.206, 1 − e^{2} = 0.958. Δφ = 6π × 1.327×10^{20}/(5.79×10^{10} × 0.958 × 9×10^{16}) = 2.50×10^{21}/4.99×10^{27} ≈ 5.01×10^{−7} rad per orbit = 0.103 arcseconds per orbit. Orbits per century: 36,525 days/87.97 days ≈ 415. Total: 0.103 × 415 ≈ 43.0 arcseconds per century, matching the anomalous 43.

**Example 2 — A hypothetical close planet.** A planet with a = 0.1 astronomical units (1.5×10^{10} m) and e = 0.5 around a Sun-like star: Δφ = 2.50×10^{21}/(1.5×10^{10} × 0.75 × 9×10^{16}) = 2.50×10^{21}/1.01×10^{27} ≈ 2.47×10^{−6} rad ≈ 0.51 arcseconds per orbit. Its period is (0.1)^{3/2} years ≈ 0.0316 years ≈ 11.5 days, so about 3160 orbits per century give roughly 1600 arcseconds, nearly half a degree, per century. Close-in eccentric exoplanets are natural laboratories for the effect.

**Example 3 — Circular orbit check.** For e = 0 the formula gives Δφ = 6πGM/(ac^{2}), but a circular orbit has no identifiable perihelion. The formula still means something: it is the angle by which a slightly perturbed, nearly circular orbit's point of closest approach advances, equivalently the difference between the orbital frequency and the radial oscillation frequency. For Earth, 6πGM/(ac^{2}) ≈ 6π × 1.327×10^{20}/(1.496×10^{11} × 9×10^{16}) ≈ 1.86×10^{−7} rad per orbit ≈ 0.038 arcseconds per orbit, or 3.8 arcseconds per century.

## Exercises

1. Compute the perihelion advance per century for Venus (a = 1.082×10^{11} m, e = 0.0068, period 224.7 days) around the Sun.
2. Mars has a = 2.279×10^{11} m, e = 0.0934, period 687 days. Compute its advance per century and rank Mercury, Venus, Earth, Mars by size of effect.
3. A star orbits a black hole of mass 4×10^{6} solar masses with a = 1.5×10^{13} m (100 astronomical units) and e = 0.88. Estimate Δφ per orbit in arcminutes. (Use GM = 4×10^{6} × 1.327×10^{20}.)
4. Explain why any small non-inverse-square correction to gravity makes orbits precess, referring to Bertrand's theorem.
5. The observed Mercury residue was 43 arcseconds per century. If the field equations had predicted half that, could Einstein have adjusted a parameter to fix it? Why or why not?
6. Mercury's orbital speed is about 47.9 km/s. Compute (v/c)^{2} and compare with GM/(ac^{2}). Why are they the same order?

### Solutions

1. Δφ = 2.50×10^{21}/(1.082×10^{11} × 1.000 × 9×10^{16}) ≈ 2.57×10^{−7} rad ≈ 0.053 arcseconds per orbit. Orbits per century: 36,525/224.7 ≈ 163. Total ≈ 8.6 arcseconds per century.
2. Δφ = 2.50×10^{21}/(2.279×10^{11} × (1 − 0.0087) × 9×10^{16}) ≈ 2.50×10^{21}/2.03×10^{28} ≈ 1.23×10^{−7} rad ≈ 0.025 arcseconds per orbit. Orbits per century: 36,525/687 ≈ 53. Total ≈ 1.35 arcseconds per century. Ranking: Mercury 43, Venus 8.6, Earth 3.8, Mars 1.35 arcseconds per century.
3. Numerator 6πGM = 6π × 5.31×10^{26} ≈ 1.00×10^{28}. Denominator a(1 − e^{2})c^{2} = 1.5×10^{13} × (1 − 0.774) × 9×10^{16} = 1.5×10^{13} × 0.226 × 9×10^{16} ≈ 3.05×10^{29}. Δφ ≈ 0.0328 rad ≈ 1.88 degrees ≈ 113 arcminutes per orbit — a visibly rotating rosette, as observed for stars near the Galactic centre.
4. Closed elliptical orbits occur only for inverse-square and Hooke's-law forces (Bertrand's theorem). The relativistic term (3GM/c^{2})u^{2} in the orbit equation is not inverse-square, so the orbit cannot close; the perihelion direction rotates by a small angle each revolution.
5. No. The coupling constant is fixed by the Newtonian limit and the theory has no other free parameters. A factor-of-two miss would have falsified the equations as written — which is precisely why the exact match was so convincing.
6. (47.9/3.0×10^{5})^{2} ≈ (1.6×10^{−4})^{2} ≈ 2.6×10^{−8}. GM/(ac^{2}) = 1.327×10^{20}/(5.79×10^{10} × 9×10^{16}) ≈ 2.5×10^{−8}. They match because Newtonian orbital mechanics gives v^{2} ≈ GM/a for a near-circular orbit; relativistic corrections are of order (v/c)^{2}, as expected for a theory that must reduce to Newton at low speeds.

## Essay prompts

1. Reconstruct the Mercury story: what Newtonian theory predicted, what was observed, what fixes were tried, and exactly what Einstein computed in 1915. Why did explaining a known anomaly, rather than predicting something new, carry such weight?
2. The relativistic correction term in the orbit equation is smaller than the Newtonian term by about 10^{−8} at Mercury, yet its effect accumulated to a measurable 43 arcseconds per century. Explain the accumulation, and discuss how the same effect appears, amplified, in binary pulsars and stars near the Galactic centre.
