# 5. Kepler's Laws

Before Newton, Johannes Kepler spent years fitting Tycho Brahe's naked-eye planetary positions and extracted three empirical laws (1609–1619). He had no theory of gravity; he had data and refused to accept errors larger than the observations. Newton later showed all three laws follow from F = G m₁m₂/r². That is the pattern of good physics: pattern in data first, mechanism after, then the mechanism predicts far beyond the original data — satellites Kepler never imagined obey his laws exactly.

## The three laws

**First law (ellipses).** Each planet moves in an ellipse with the Sun at one focus. An **ellipse** is the curve of points whose distances to two fixed points (foci) sum to a constant, 2a, where a is the **semi-major axis** (half the longest diameter). **Eccentricity** e measures elongation: e = 0 is a circle, e near 1 is a long thin ellipse. Earth's orbit has e = 0.0167, nearly circular; Mercury e = 0.206; Halley's comet e = 0.967, extremely elongated. The closest point to the central body is **periapsis** (perihelion for the Sun, perigee for Earth), distance r_p = a(1−e); the farthest is **apoapsis**, r_a = a(1+e). Note a = (r_p + r_a)/2.

**Second law (equal areas).** The line from Sun to planet sweeps equal areas in equal times. Consequence: the planet moves faster near periapsis, slower near apoapsis. This is conservation of **angular momentum**, L = m r v_tangential, which holds because gravity is a central force (pointing along r, exerting no torque about the centre). In usable form at the apsides, where velocity is purely tangential: r_p v_p = r_a v_a. A comet falling toward the Sun speeds up for the same reason a spinning skater speeds up pulling in her arms — same conservation law, different scale.

**Third law (periods).** T² is proportional to a³, with the same constant for all bodies orbiting the same central mass:

$$T² = (4π² / μ) a³$$

For circles a = r and this is Topic 4's result. For ellipses, only a matters, not e: a long thin orbit and a circle with the same semi-major axis have the same period. In solar-system units (T in years, a in AU), the constant is 1 for the Sun: T² = a³. That simple form is a gift of unit choice, valid only around the Sun (approximately, neglecting planet mass). Around Earth use μ_E = 3.984×10¹⁴ m³/s² with SI units.

Constants: G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg, R_E = 6370 km, μ_E = 3.984×10¹⁴ m³/s², 1 AU = 1.496×10¹¹ m.

## Worked example 1: planetary periods from a

Mars, a = 1.524 AU: T = a^(3/2) = 1.524 × √1.524 ≈ 1.524 × 1.235 ≈ 1.88 years. Jupiter, a = 5.20 AU: T ≈ 5.20 × 2.280 ≈ 11.86 years. Saturn, a = 9.54 AU: T ≈ 9.54 × 3.089 ≈ 29.5 years. Mercury, a = 0.387 AU: T ≈ 0.241 years ≈ 88 days. All match observation. Run it backward: an asteroid with period 4.69 years has a = T^(2/3) = 4.69^(0.667) ≈ 2.80 AU, in the main asteroid belt. Period measurement alone locates the orbit size. This is how exoplanet distances are inferred from transit periods, and how a satellite's altitude is known from its period.

## Worked example 2: Halley's comet speeds

Halley: period 75.3 years, so a = 75.3^(2/3) ≈ 17.8 AU. e = 0.967, so perihelion r_p = a(1−e) ≈ 17.8 × 0.033 ≈ 0.59 AU (inside Venus's orbit), aphelion r_a = a(1+e) ≈ 35.0 AU (beyond Neptune). Speed ratio from the second law: v_p/v_a = r_a/r_p ≈ 35.0/0.59 ≈ 59. The comet whips around the Sun about 59 times faster than it crawls at aphelion, spending most of its 75 years in the cold far region and months in the bright inner passage. That asymmetry — equal areas, unequal speeds — is why comets appear briefly and vanish for decades. Energy check comes in Topic 6: vis-viva gives v_p ≈ 54 km/s, v_a ≈ 0.9 km/s.

## Why Newton implies Kepler

Sketch, honestly labelled as sketch. Central force gives angular momentum conservation, which gives the second law. Inverse-square force plus angular momentum conservation gives conic-section orbits (ellipse, parabola, hyperbola) with the centre of force at a focus: the first law, generalised. The third law follows from the period integral, or dimensionally: T can depend only on a and μ, and [μ] = m³/s² forces T ∝ √(a³/μ); the 4π² needs the real calculation. Also note the correction: μ should be G(M + m), including the orbiting mass. For Earth–Sun, m/M is 3×10⁻⁶, negligible. For the Earth–Moon system, m/M ≈ 0.012, a 1% correction — visible in precise work. For two equal stars, essential. Kepler's laws as stated are the m much smaller than M limit; state your limit when you use them.

> **Misconception:** "Kepler's laws are about planets and seasons; Earth's elliptical orbit causes summer when we are closer to the Sun." Two errors. First, the laws govern anything orbiting under gravity: satellites, the Moon, binary stars, comets. Second, Earth is actually closest to the Sun in early January (perihelion), during southern-hemisphere summer but northern winter; seasons come from axial tilt (23.4°), not distance. The distance varies by only ±1.7% (e = 0.0167), changing solar flux by about ±3.4% — real, but not the seasons. In an equatorial town, near the equator, tilt effects are modest and the rainy season is set by atmospheric circulation, not by perihelion.

## Exercises

1. Venus has a = 0.723 AU. Find its period in years and days. Neptune a = 30.1 AU: find its period in years.
2. A satellite in an elliptical Earth orbit has perigee altitude 500 km and apogee altitude 1500 km. Find a, e, and period.
3. Using r_p v_p = r_a v_a, if the satellite of Exercise 2 has perigee speed 8.00 km/s, find apogee speed. (Topic 6 will let you compute both from energy.)
4. An exoplanet transits every 10.0 days around a Sun-like star. Find a in AU using T² = a³ with T in years. Compare with Mercury's 0.387 AU.
5. Earth: a = 1 AU, e = 0.0167. Compute perihelion and aphelion distances in AU and the percentage variation in solar flux (flux ∝ 1/r²) between them.
6. Two satellites orbit Earth with a₁ = 7000 km and a₂ = 28,000 km. Find the ratio of periods without computing either. Then compute T₁ in minutes.
7. A comet has perihelion 0.50 AU and period 27.0 years. Find a, aphelion, and e.
8. State Kepler's three laws in one sentence each, and name the Newtonian conservation law or force property behind the second law.

## Solutions

1. Venus: T = 0.723^(3/2) ≈ 0.615 years ≈ 225 days. Neptune: T = 30.1^(3/2) ≈ 30.1 × 5.49 ≈ 165 years.
2. r_p = 6370 + 500 = 6870 km; r_a = 6370 + 1500 = 7870 km. a = (6870 + 7870)/2 = 7370 km. e = (r_a − r_p)/(r_a + r_p) = 1000/14,740 ≈ 0.068. T = 2π√(a³/μ_E) = 2π√((7.37×10⁶)³/3.984×10¹⁴) ≈ 6310 s ≈ 105 min — same as the circular 1000 km orbit of Topic 4, since a matches. Third law in action.
3. v_a = v_p r_p/r_a = 8.00 × 6870/7870 ≈ 6.98 km/s. Faster at perigee, as required.
4. T = 10.0/365.25 ≈ 0.0274 years. a = T^(2/3) ≈ 0.091 AU. Much closer than Mercury; such "hot" planets are common in transit surveys precisely because short periods repeat often.
5. r_p = 0.983 AU, r_a = 1.017 AU. Flux ratio = (1.017/0.983)² ≈ 1.070: about 7% more flux at perihelion than aphelion. Small next to tilt effects at mid-latitudes.
6. T₂/T₁ = (a₂/a₁)^(3/2) = 4^(3/2) = 8. T₁: r = 7000 km gave 97.2 min in Topic 4, so T₂ ≈ 778 min ≈ 13.0 h.
7. a = 27.0^(2/3) = 9.00 AU. r_a = 2a − r_p = 18.0 − 0.50 = 17.5 AU. e = (17.5 − 0.50)/(18.0) ≈ 0.944. A Halley-like orbit, smaller.
8. (1) Orbits are ellipses with the central mass at one focus. (2) The radius line sweeps equal areas in equal times. (3) T² ∝ a³ with constant 4π²/μ. Second law = angular momentum conservation, from zero torque of a central force.

## Essay prompts

1. Kepler had data and no gravity theory; Newton had a force law. Explain what each contributed and why the combination is stronger than either. Use the satellite case: what would Kepler's laws alone not let you design?
2. Explain to a shopkeeper why a comet spends decades invisible and months bright, using the second law and Halley's numbers.
3. "T² = a³" is true only in special units around one particular star. Explain why such unit tricks are useful and dangerous, with the Earth-orbit version T² = (4π²/μ_E)a³ as the safe form.

## Summary

Kepler: ellipses with the central mass at a focus (r_p = a(1−e), r_a = a(1+e)); equal areas in equal times (angular momentum conservation, r_p v_p = r_a v_a); T² = (4π²/μ)a³, depending only on semi-major axis. Around the Sun, T² = a³ in years and AU. Mars 1.88 yr, Jupiter 11.86 yr, Halley a ≈ 17.8 AU with speed ratio ≈ 59 between apsides. All three laws follow from Newton's inverse-square force in the m much smaller than M limit.

What you can now do: get period from orbit size and orbit size from period, for planets and satellites, and use area-law speed ratios at the apsides.

Forward link: Topic 6 adds energy (vis-viva) to get speed at any point of an ellipse; Kepler's third law returns in Topic 8 for geostationary and navigation constellations.
