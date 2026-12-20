# Topic 7 — Light in Curved Spacetime: Bending and Delay

If spacetime is curved and light follows geodesics, then light passing near a mass must bend. This was the prediction that made Einstein famous: during the total solar eclipse of May 1919, expeditions led by Arthur Eddington and others measured stars near the eclipsed Sun displaced outward by about the predicted amount, and the result made headlines worldwide. The full story is subtler and more interesting than the headline — Einstein himself had first computed half the correct deflection in 1911, using only the equivalence principle, and the 1919 measurements were rough by modern standards. This topic derives the deflection in Schwarzschild geometry, explains the factor of two, and adds the related Shapiro time delay, now measured to a precision of parts in 10^{5}.

## Null geodesics and the deflection formula

Light travels on null geodesics: paths with ds^{2} = 0, the boundary of the light cone at each event. For a ray passing a mass M with impact parameter b — the distance of closest approach it would have had in flat space — the Schwarzschild geodesic equation gives, in the weak-field limit, a total deflection angle

$$ θ = 4GM/(bc^{2}) = 2r_s/b $$

directed toward the mass. For a ray grazing the Sun's limb, b = R_sun = 6.96×10^{8} m, so θ = 4 × 1.327×10^{20}/(6.96×10^{8} × 9×10^{16}) ≈ 8.5×10^{−6} radians. One radian is 206,265 arcseconds, giving θ ≈ 1.75 arcseconds. That is the famous number: starlight passing the Sun's edge is bent by 1.75 arcseconds, shifting the star's apparent position outward by that amount. At twice the solar radius the deflection halves to 0.88 arcseconds, falling as 1/b.

The factor of 4 deserves attention, because a Newtonian calculation treating light as particles moving at c, attracted by gravity, gives 2GM/(bc^{2}) — exactly half. Einstein's 1911 equivalence-principle calculation also gave the half value, because it captured only the effect of curved time (the varying clock rate, hence varying coordinate speed of light) and missed the curvature of space itself. The full field equations contribute both halves equally in the weak field: time curvature bends light by 2GM/(bc^{2}) and space curvature by another 2GM/(bc^{2}). Slow-moving planets, by contrast, respond almost entirely to time curvature, which is why Newtonian gravity — effectively a theory of curved time only — works so well for them while failing by a factor of two for light. The 1919 eclipse result, for all its measurement difficulties, was decisive between 0.87 and 1.75 arcseconds, and modern measurements have settled the question beyond doubt.

## How the deflection is measured now

Eclipses are no longer needed. Radio interferometry measures the positions of distant quasars as the Sun passes near their line of sight, tracking deflections of milliarcseconds across the whole sky; the deflection is detectable, at the microarcsecond level, even for rays passing 90 degrees from the Sun. The Cassini spacecraft, tracked by radio as its signals grazed the Sun in 2002, tested the related time delay to a precision of about 2 parts in 10^{5}. Gravitational lensing — the same deflection by galaxies and clusters — is now an astronomical tool: multiple images of distant quasars, Einstein rings, and magnified galaxies map the mass distribution of the lens, including its dark matter. The deflection formula, applied to a galaxy of 10^{11} solar masses with impact parameter 10 kiloparsecs (3×10^{20} m), gives θ = 4 × 6.674×10^{−11} × 2×10^{41}/(3×10^{20} × 9×10^{16}) ≈ 2×10^{−6} radians, about 0.4 arcseconds, the right scale for observed lensing arcs. What was a daring prediction in 1915 is now a measuring instrument.

## The Shapiro delay

Curved spacetime also delays light. A radar signal sent from Earth past the Sun to a planet or spacecraft and back takes longer than the flat-space travel time, partly because the path is bent and partly because coordinate speed of light is reduced in the potential well — equivalently, clocks along the path tick slower. Irwin Shapiro predicted the effect in 1964; for a signal grazing the Sun to Mercury and back, the excess delay is about 240 microseconds. The scale is set by GM/c^{3} for the Sun, which is about 4.9 microseconds, multiplied by a logarithmic factor depending on the geometry. The delay was first measured with radar to Venus and Mercury in the late 1960s and 1970s, confirming the prediction, and is now included routinely in spacecraft tracking and pulsar timing. Like the deflection, it tests the space-curvature half of the theory that Newtonian gravity lacks.

In strong fields the bending becomes extreme. At r = 1.5r_s around a black hole lies the photon sphere, where light can orbit in unstable circles; rays aimed within a critical impact parameter of about 2.6r_s are captured entirely. The dark shadow imaged by the Event Horizon Telescope in 2019, surrounded by a bright ring of bent light, is this strong-field lensing made visible — the same geodesic equation, taken far beyond the weak-field formula. The next sprint develops that regime.

## Microlensing and the everyday sky

Between the solar-limb measurement and galaxy-scale lensing lies a third regime: microlensing, where a star or compact object passes in front of a more distant star and briefly magnifies it. The relevant angle is the Einstein radius, the impact parameter at which deflection focuses light into a ring; for a solar-mass lens halfway to a source 8 kiloparsecs away, it is of order a milliarcsecond, far too small to image, but the magnification as the alignment improves and worsens is easily measured photometrically. Surveys monitoring millions of stars have used these events to detect planets around the lens stars — a planet adds a brief spike to the magnification curve — and to constrain the abundance of compact dark objects in the Galactic halo. The deflection law θ = 4GM/(bc^{2}) is doing quantitative work in every one of these detections.

It is also worth noting how pervasive the small-deflection regime is. Every astrometric measurement — star positions, spacecraft tracking, the orientation of Earth's axis — is now reduced with a model that includes solar light deflection across the whole sky, because at microarcsecond precision there is nowhere on the sky where the Sun's bending is negligible. The 1.75 arcseconds at the limb falls as 1/b, but modern instruments measure a million times more finely than Eddington could, so the tail of the effect reaches everywhere. Curved spacetime is not a correction applied on special occasions; it is part of the default model of where things appear to be.

> **Misconception:** Light bends because gravity pulls on photons as if they had mass, and the Newtonian estimate should therefore be correct. Photons have no rest mass; they follow null geodesics of curved spacetime. The Newtonian particle calculation accidentally captures half the effect — the time-curvature half — and misses spatial curvature entirely. A related error: the 1919 eclipse proved the theory single-handedly and precisely. It was suggestive evidence between two well-separated values; the precision confirmation came from decades of radio, radar, and spacecraft measurements since.

## Worked examples

**Example 1 — Grazing the Sun.** θ = 4GM/(Rc^{2}) with GM = 1.327×10^{20}, R = 6.96×10^{8} m: numerator 4GM = 5.31×10^{20}; denominator Rc^{2} = 6.96×10^{8} × 9×10^{16} = 6.26×10^{25}; θ ≈ 8.5×10^{−6} rad ≈ 1.75 arcseconds. The Newtonian half-value would be 0.87 arcseconds.

**Example 2 — Deflection by Jupiter.** Jupiter's mass is 1.90×10^{27} kg and radius 6.99×10^{7} m. θ = 4 × 6.674×10^{−11} × 1.90×10^{27}/(6.99×10^{7} × 9×10^{16}) = 5.07×10^{17}/6.29×10^{24} ≈ 8.1×10^{−8} rad ≈ 0.017 arcseconds, about 17 milliarcseconds — small, but within reach of radio interferometry, and indeed measured.

**Example 3 — Deflection by Earth.** For a ray grazing Earth, θ = 2r_s/R = 2 × 8.9×10^{−3}/6.37×10^{6} ≈ 2.8×10^{−9} rad ≈ 0.00058 arcseconds, about 0.6 milliarcseconds. Utterly negligible for everyday optics, yet the same formula, scaled by mass and geometry, bends quasar light around galaxies into rings.

## Exercises

1. Compute the deflection of light grazing a white dwarf of one solar mass and radius 6×10^{6} m, in arcseconds.
2. At what impact parameter from the Sun is the deflection 1 milliarcsecond? Give the answer in astronomical units.
3. A galaxy cluster of mass 10^{14} solar masses lenses light with impact parameter 100 kiloparsecs (3.1×10^{21} m). Estimate the deflection in arcseconds. Why is the point-mass formula only a rough guide here?
4. Explain the factor of two between the Newtonian and relativistic deflections, identifying the two contributions in general relativity.
5. The Shapiro delay scale is GM/c^{3}. Compute it for the Sun and for Earth. Why is the measured solar delay, about 240 microseconds round trip, much larger than GM/c^{3}?
6. Light orbits a black hole at the photon sphere r = 1.5r_s. For a 10-solar-mass black hole (r_s ≈ 30 km), compute the orbital circumference and the period as measured by a distant observer, using coordinate speed from the metric: a photon there has dφ/dt = c/(1.5√3 r_s) approximately; equivalently period = 2π × 1.5√3 r_s/c. Evaluate.

### Solutions

1. θ = 4GM/(Rc^{2}) = 5.31×10^{20}/(6×10^{6} × 9×10^{16}) = 5.31×10^{20}/5.4×10^{23} ≈ 9.8×10^{−4} rad ≈ 203 arcseconds, about 3.4 arcminutes — over a hundred times the solar value.
2. θ = 4GM/(bc^{2}) = 10^{−3} arcseconds = 4.85×10^{−9} rad. b = 5.31×10^{20}/(4.85×10^{−9} × 9×10^{16}) ≈ 1.22×10^{12} m ≈ 8.1 astronomical units. Deflection at the milliarcsecond level reaches across the inner Solar System.
3. M = 10^{14} × 1.99×10^{30} ≈ 2×10^{44} kg. θ = 4 × 6.674×10^{−11} × 2×10^{44}/(3.1×10^{21} × 9×10^{16}) = 5.34×10^{34}/2.79×10^{38} ≈ 1.9×10^{−4} rad ≈ 39 arcseconds. Rough because the cluster's mass is extended, not a point; only mass within the impact parameter contributes fully, and the distribution matters.
4. Newtonian gravity, and Einstein's 1911 equivalence argument, capture only the effect of the varying rate of time (variable coordinate light speed), giving 2GM/(bc^{2}). The full theory adds an equal contribution from curvature of space itself, totalling 4GM/(bc^{2}).
5. Sun: GM/c^{3} = 1.327×10^{20}/2.7×10^{25} ≈ 4.9×10^{−6} s. Earth: 3.99×10^{14}/2.7×10^{25} ≈ 1.5×10^{−11} s. The measured delay includes a logarithmic factor of order ln(4r_Earth r_planet/R_sun^{2}) ≈ 10–12 and a factor of 2 for the round trip and 2 from the formula, giving roughly 4 × 4.9 × 12 ≈ 240 microseconds.
6. Circumference = 2π × 1.5r_s = 2π × 45 km ≈ 283 km. Period = 2π × 1.5√3 × 3.0×10^{4}/3.0×10^{8} ≈ 2π × 2.60 × 10^{−4} ≈ 1.63×10^{−3} s, about 1.6 milliseconds per orbit as timed from far away.

## Essay prompts

1. Einstein computed 0.87 arcseconds in 1911 and 1.75 in 1915. Explain what physics the first calculation included, what it missed, and why slow planets are insensitive to the missing part while light is not.
2. Trace light deflection from a 1919 eclipse measurement to a modern astronomical tool. What is measured today, to what precision, and how does gravitational lensing turn the effect into a way of weighing galaxies and clusters?
