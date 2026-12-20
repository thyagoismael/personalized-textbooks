# 5. The Orbit Equation and Conic Sections

Energy and angular momentum tell you size, shape, and speeds, but not yet the path: r as a function of angle θ. Getting the path is the classic calculation of celestial mechanics, and the trick is a change of variable, u = 1/r, plus using θ instead of time as the independent variable. The reward is startlingly simple: for inverse-square force, u(θ) is a cosine. The orbit is a conic section — ellipse, parabola, or hyperbola — with the centre of force at a focus. Kepler's first law falls out of Newton's law in about a page. This topic does that page, slowly enough to reuse.

You need: polar coordinates, h = r² θ-dot constant, radial equation of motion, and solving a simple harmonic oscillator equation (PHYS-025 previews it; the cosine solution is enough here).

## Derivation

Radial equation for a particle under central force f(r) (force per unit mass, negative for attraction): r-double-dot − r θ-dot² = f(r). The −r θ-dot² term is the centripetal part of polar acceleration. Substitute θ-dot = h/r². Then change variable to u = 1/r and independent variable to θ. Standard manipulation (do it once by hand; it is in the exercises) gives the **Binet equation**:

$$d²u/dθ² + u = −f(1/u) / (h² u²)$$

For gravity f(r) = −mu/r² = −mu u², so the right side is −(−mu u²)/(h² u²) = mu/h², a constant. The equation becomes

$$d²u/dθ² + u = mu/h²$$

This is a harmonic oscillator about the constant offset mu/h². General solution:

$$u(θ) = mu/h² + C cos(θ − θ₀), \quad r(θ) = p / (1 + e cos(θ − θ₀))$$

where **semi-latus rectum** p = h²/mu and eccentricity e = C h²/mu, with C and θ₀ set by initial conditions; θ₀ points toward periapsis (smallest r, largest u, cos term maximal). Choose θ₀ = 0 by rotating axes: r = p/(1 + e cos θ), periapsis at θ = 0 with r_p = p/(1+e).

That r(θ) is the polar equation of a conic section with focus at the origin. e = 0 circle radius p. 0 < e < 1 ellipse, r oscillates between p/(1+e) and p/(1−e); note a = p/(1−e²), consistent with Topic 4 since p = h²/mu and e² = 1 + 2 epsilon h²/mu². e = 1 parabola, r → infinity as θ → 180 degrees. e > 1 hyperbola, r → infinity where 1 + e cos θ = 0, i.e. cos θ = −1/e, giving asymptote directions. One formula, all cases; e alone selects the family, matching the energy classification because e and epsilon are linked.

Why u = 1/r works: inverse-square force becomes constant forcing in u, and constant forcing plus oscillator equals shifted cosine. For other force laws the Binet equation still holds but rarely solves so cleanly — one reason gravity and Coulomb (both 1/r²) dominate textbook mechanics, and why Bertrand's theorem (Topic 7) singles out 1/r² and Hooke's law as the only central forces giving closed bound orbits for all initial conditions.

## Worked check 1: the running satellite example

Perigee 6870 km, apogee 7870 km, a = 7370 km, e = 1000/14,740 ≈ 0.0678. p = a(1−e²) = 7370 × (1 − 0.00460) ≈ 7336 km. Check via h: h = 5.41×10¹⁰, p = h²/mu = 2.927×10²¹/3.984×10¹⁴ ≈ 7.336×10⁶ m. Agrees. Orbit equation: r(θ) = 7336/(1 + 0.0678 cos θ) km. At θ = 0: 7336/1.0678 ≈ 6870 km, perigee. At θ = 180 degrees: 7336/0.9322 ≈ 7870 km, apogee. At θ = 90 degrees: r = p = 7336 km, the semi-latus rectum point, where the radius is perpendicular to the apsidal line. Speed there from vis-viva: v² = mu(2/7.336×10⁶ − 1/7.37×10⁶) ≈ 3.984×10¹⁴ × 1.369×10⁻⁷ ≈ 5.45×10⁷, v ≈ 7385 m/s. Transverse component v_t = h/r = 5.41×10¹⁰/7.336×10⁶ ≈ 7375 m/s; radial component is small, √(7385² − 7375²) ≈ 385 m/s, since e is small. Numbers hang together.

## Worked check 2: hyperbolic flyby geometry

A probe approaches Earth with v_inf = 3.00 km/s and periapsis r_p = 7000 km. epsilon = (1/2)(3000)² = 4.50×10⁶ J/kg. Speed at periapsis: v_p² = v_inf² + 2mu/r_p = 9.00×10⁶ + 2 × 3.984×10¹⁴/7.00×10⁶ = 9.00×10⁶ + 1.138×10⁸ = 1.228×10⁸, v_p ≈ 11,082 m/s. h = r_p v_p ≈ 7.76×10¹⁰. p = h²/mu ≈ 1.512×10⁷ m = 15,120 km. e from r_p = p/(1+e): 1+e = 15,120/7000 = 2.16, e ≈ 1.16. Check via energy formula: e = √(1 + 2 epsilon h²/mu²) = √(1 + 2 × 4.50×10⁶ × 6.02×10²¹/1.587×10²⁹) = √(1 + 0.341) = √1.341 ≈ 1.158. Agrees. Asymptote angle: cos θ_inf = −1/e = −0.864, θ_inf ≈ 149.8 degrees from periapsis direction. The velocity direction turns by the **deflection angle** delta = 2 arcsin(1/e) ≈ 2 × 59.7 ≈ 119 degrees... verify: arcsin(1/1.158) = arcsin(0.864) ≈ 59.7 degrees, delta ≈ 119.4 degrees. A gravity assist can swing a probe's velocity vector by that much around Earth, exchanging momentum with the planet. Topic 8 derives deflection from impact parameter; here it comes from e.

> **Misconception:** "The orbit equation r = p/(1+e cos θ) is a definition or an empirical fit." It is a derived theorem for inverse-square force, and it fails for other forces. Add a small 1/r³ perturbation (as general relativity effectively does for Mercury, or Earth's oblateness does for satellites) and the ellipse precesses: periapsis direction θ₀ slowly rotates, the orbit is a rosette, not a closed conic. Mercury's perihelion precession beyond Newtonian perturbations, 43 arcseconds per century, was a famous confirmation of general relativity. Closed conics are the ideal two-body answer; precession is the real world knocking.

Also distinguish p, a, r_p: p = h²/mu is set by angular momentum alone; a by energy alone; r_p by both. Confusing p with a is harmless only for near-circular orbits and badly wrong for e near 1.

## Exercises

1. Orbit with p = 10,000 km, e = 0.50 around Earth. Find r_p, r_a, a, h, period.
2. Given r(θ) = 8000/(1 + 0.25 cos θ) km, find r at θ = 0, 90, 180 degrees, and identify apsides.
3. Hyperbola e = 2.0, p = 12,000 km around Earth. Find r_p, asymptote angle θ_inf, deflection angle delta = 2 arcsin(1/e).
4. Parabolic trajectory with periapsis 7000 km around Earth: find p, h, and periapsis speed. Compare with circular and escape speeds at 7000 km.
5. Derive the Binet equation steps: starting from r-double-dot − r θ-dot² = f(r), h = r²θ-dot, u = 1/r, show dr/dt = −h du/dθ and then obtain d²u/dθ² + u = −f/(h²u²). (Hint: r-dot = dr/dθ × θ-dot.)
6. A comet orbit: p = 1.00 AU, e = 0.90. Find r_p, r_a, a in AU and period in years.
7. Satellite circular r = 7000 km receives a small tangential boost to 8000 m/s. Find epsilon, a, e, p, and r_a. Write r(θ) with periapsis at θ = 0. Where is the boost point in that equation?
8. Show that for e < 1, a = p/(1−e²) follows from r_p = p/(1+e), r_a = p/(1−e), a = (r_p+r_a)/2.

## Solutions

1. r_p = 10,000/1.50 ≈ 6667 km. r_a = 10,000/0.50 = 20,000 km. a = 13,333 km (check p/(1−e²) = 10,000/0.75 = 13,333). h = √(mu p) = √(3.984×10¹⁴ × 1.00×10⁷) = √(3.984×10²¹) ≈ 6.31×10¹⁰ m²/s. T = 2π√(a³/mu) = 2π√(2.370×10²¹/3.984×10¹⁴) = 2π√(5.949×10⁶) ≈ 2π × 2439 ≈ 15,320 s ≈ 4.26 h.
2. θ=0: 8000/1.25 = 6400 km (perigee, near Earth's surface — actually inside, radius 6370 km, so this orbit grazes; flag it). θ=90: 8000 km. θ=180: 8000/0.75 ≈ 10,667 km (apogee).
3. r_p = 12,000/3.0 = 4000 km — inside Earth; as pure geometry fine, as Earth flyby impossible. State that. cos θ_inf = −1/2, θ_inf = 120 degrees. delta = 2 arcsin(0.50) = 60 degrees.
4. e = 1, r_p = p/2, so p = 14,000 km. h = √(mu p) = √(3.984×10¹⁴ × 1.40×10⁷) ≈ 7.47×10¹⁰. v_p = h/r_p ≈ 10,669 m/s, exactly escape speed at 7000 km, and √2 times circular 7544 m/s. Parabola at periapsis moves at local escape speed, consistent with epsilon = 0.
5. θ-dot = h/r² = h u². r = 1/u, dr/dθ = −(1/u²) du/dθ. r-dot = (dr/dθ)θ-dot = −(1/u²)(du/dθ)(h u²) = −h du/dθ. Differentiate again: r-double-dot = −h d/dt(du/dθ) = −h θ-dot d²u/dθ² = −h²u² d²u/dθ². Radial equation: −h²u² d²u/dθ² − (1/u)(h u²)² = f, i.e. −h²u²(d²u/dθ² + u) = f. Divide: d²u/dθ² + u = −f/(h²u²). Done.
6. r_p = 1.00/1.90 ≈ 0.526 AU. r_a = 1.00/0.10 = 10.0 AU. a = 5.26 AU. T = a^(3/2) ≈ 5.26 × 2.29 ≈ 12.1 years.
7. epsilon = (1/2)(8000)² − mu/7.00×10⁶ = 3.20×10⁷ − 5.69×10⁷ = −2.49×10⁷ J/kg. a = mu/(2|epsilon|) ≈ 8.00×10⁶ m = 8000 km. h = r v = 7.00×10⁶ × 8000 = 5.60×10¹⁰. p = h²/mu ≈ 7.87×10⁶ m = 7870 km. e from r_p = 7000 = p/(1+e): 1+e = 7870/7000 = 1.124, e ≈ 0.124. r_a = 2a − r_p = 9000 km. r(θ) = 7870/(1 + 0.124 cos θ) km; boost point is periapsis, θ = 0, because tangential speed above circular at that radius makes it the closest point.
8. (r_p + r_a)/2 = (p/2)[1/(1+e) + 1/(1−e)] = (p/2)[(1−e+1+e)/(1−e²)] = (p/2)(2/(1−e²)) = p/(1−e²). QED.

## Essay prompts

1. The Binet substitution u = 1/r looks like a trick. Explain why it is natural for inverse-square force, and what goes wrong (or merely harder) for a force like f(r) = −mu/r² − beta/r³. What orbit shape results qualitatively?
2. Kepler fitted ellipses to data; Newton derived conics from a force law. Explain what the derivation adds beyond the fit: name two predictions the conic result makes that Kepler's first law alone does not.
3. A satellite's perigee precesses measurably because Earth is oblate. Explain why that does not refute the orbit equation, and how engineers use the precession instead of fighting it (Sun-synchronous orbits).

## Summary

Binet equation d²u/dθ² + u = −f/(h²u²) with u = 1/r turns inverse-square force into a shifted oscillator, giving r(θ) = p/(1 + e cos θ), p = h²/mu: conic section with focus at the centre, family selected by e, matching energy classification. Deflection for hyperbola: delta = 2 arcsin(1/e).

What you can now do: write the orbit equation from (h, e) or (r_p, r_a), extract apsides and asymptotes, and derive it via Binet.

Forward link: Topic 6 assembles Kepler's three laws as derived theorems with their corrections; Topic 8 reuses hyperbola geometry for scattering.
