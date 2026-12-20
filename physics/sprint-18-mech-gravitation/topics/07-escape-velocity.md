# 7. Escape Velocity

A stone thrown upward slows, stops, falls back. Thrown faster, it rises higher before returning. Is there a speed at which it never returns? Yes — and it is not infinite, because gravity weakens with distance and the total work needed to climb out of Earth's well is finite: 62.5 MJ per kilogram from the surface (Topic 3). Escape velocity is the speed whose kinetic energy exactly pays that bill. It is the boundary between bound ellipses and unbound trajectories, and every interplanetary mission must cross it or its local equivalent.

## Derivation

Escape means reaching infinity with zero residual speed: E = 0. At distance r from a body with parameter μ, a mass m with speed v has E = (1/2)mv² − μ m/r. Setting E = 0:

$$v_esc = √(2μ / r) = √2 · v_circular(r)$$

Escape speed at any r is exactly √2 ≈ 1.414 times circular-orbit speed at that r. Direction does not matter for the energy condition (provided the trajectory does not hit the body): straight up, sideways, or at an angle, the same speed escapes. Direction decides where you go, not whether you are bound. Speeds above escape leave with hyperbolic excess speed v_inf given by (1/2)v² = (1/2)v_esc² + (1/2)v_inf², i.e. v_inf² = v² − v_esc². Mission designers specify v_inf (or its square, C3 = v_inf²) as the requirement a launcher must deliver.

Constants: μ_E = 3.984×10¹⁴ m³/s², R_E = 6370 km, G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg.

## Numbers

Earth surface: v_esc = √(2 × 3.984×10¹⁴/6.37×10⁶) = √(1.251×10⁸) ≈ 11,180 m/s ≈ 11.2 km/s. That is about Mach 33, or 40,000 km/h. From station altitude (r = 6770 km): v_esc = √2 × 7.67 ≈ 10.85 km/s, only 3.18 km/s beyond circular speed — which is why a modest burn from low orbit sends probes to other planets, while getting to low orbit in the first place (7.67 km/s plus losses) is the hard part. From geostationary radius: √2 × 3.07 ≈ 4.35 km/s. The Moon's surface escape: √(2μ_M/R_M) with μ_M = 4.90×10¹² m³/s², R_M = 1.74×10⁶ m gives ≈ 2.38 km/s. Mars: μ = G × 6.42×10²³ ≈ 4.28×10¹³, R = 3.39×10⁶ m, v_esc ≈ 5.03 km/s. The Sun's escape speed at Earth's distance: √2 × 29.8 ≈ 42.1 km/s. A probe leaving Earth must still reckon with the Sun: Earth already moves at 29.8 km/s around the Sun, so escaping the solar system from Earth, launching prograde (with Earth's motion), needs heliocentric 42.1 km/s, i.e. v_inf relative to Earth of about 12.3 km/s in the right direction. Nested wells, added as vectors — bookkeeping, not mystery.

Why the Moon has almost no atmosphere and Earth keeps hers: gas molecules have thermal speeds; at a given temperature, lighter molecules move faster. Hydrogen at room temperature averages roughly 1.9 km/s, with a tail of faster molecules. Against lunar escape 2.38 km/s, that tail leaks away over geological time; against Earth's 11.2 km/s, nitrogen and oxygen (mean speeds near 0.5 km/s) are retained essentially forever, while hydrogen and helium slowly escape Earth too. Escape velocity thus explains planetary atmospheres, not just rockets. Titan, Saturn's moon, keeps a thick nitrogen atmosphere despite low gravity because it is very cold: molecular speeds are low. Two variables, escape speed and temperature, decide retention.

## Worked example 1: leaving from low orbit

A probe in circular orbit at 400 km (7.67 km/s) burns to 11.50 km/s. v_inf² = 11.50² − 10.85² = 132.25 − 117.72 = 14.53 (km/s)², so v_inf ≈ 3.81 km/s relative to Earth. Added prograde to Earth's 29.8 km/s heliocentric motion, that yields about 33.6 km/s around the Sun — enough to reach Mars's orbit (which needs roughly 32.7 km/s heliocentric at departure in a Hohmann-like transfer), not enough to escape the Sun (42.1). The arithmetic of interplanetary flight is this paragraph with better geometry.

## Worked example 2: how high does a sub-escape throw go?

Throw upward at 10.0 km/s from the surface (ignore air; no real cannon survives this). Energy per kg: E/m = (1/2)(10,000)² − 62.5×10⁶ = 50.0×10⁶ − 62.5×10⁶ = −12.5 MJ/kg. Bound, as expected (10.0 < 11.2). At maximum height, v = 0 momentarily for a radial throw, so −μ_E/r_max = −12.5×10⁶, giving r_max = 3.984×10¹⁴/1.25×10⁷ ≈ 3.19×10⁷ m ≈ 31,900 km from the centre, altitude ≈ 25,500 km. Then it falls back, returning at 10.0 km/s. Note the leverage near escape: 10.0 km/s (89% of escape) reaches 25,500 km; 11.0 km/s would reach r_max from E/m = 60.5 − 62.5 = −2.0 MJ/kg, r_max ≈ 199,000 km, over halfway to the Moon. The last 10% of speed buys most of the distance. Energy, quadratic in v, is why.

> **Misconception:** "Escape velocity is the speed a rocket must reach, so rockets must hit 11.2 km/s or fall back; and once at escape speed you are free of gravity." Both wrong. A rocket under continuous thrust can climb at any speed and still leave, given propellant; escape velocity is the ballistic (unpowered) threshold. And gravity never switches off: an escaping probe decelerates forever, approaching v_inf asymptotically, still feeling Earth's pull at any finite distance. "Escape" means the books balance (E ≥ 0), not that force vanishes. Also note 11.2 km/s is from the surface; from orbit the additional Δv needed is far smaller, as computed above.

## Exercises

1. Compute escape speed from altitude 1000 km. Compare with circular speed there (7.35 km/s) via the √2 rule.
2. Compute escape speed at the surface of Mars (M = 6.42×10²³ kg, R = 3.39×10⁶ m) and of the Moon (M = 7.35×10²² kg, R = 1.74×10⁶ m).
3. A probe at station altitude burns from 7.67 to 10.00 km/s. Is it bound? If so, find a of its new orbit using vis-viva. If not, find v_inf.
4. What v_inf results from burning to 12.00 km/s at station altitude (v_esc there 10.85 km/s)? What heliocentric speed if launched prograde (add 29.8 km/s)?
5. Radial throw from surface at 8.00 km/s: find r_max and altitude reached. Repeat mentally for 11.0 km/s using the text result, and comment on sensitivity.
6. Jupiter: M = 1.90×10²⁷ kg, R = 6.99×10⁷ m. Compute surface (cloud-top) escape speed. Why does Jupiter retain hydrogen?
7. A molecule at the top of Earth's atmosphere moves at 11.2 km/s outward. A second, identical, moves at 11.2 km/s tangentially. Compare their fates, ignoring collisions and other bodies.
8. Show that v_esc = √(2gR) for a planet with surface gravity g and radius R. Verify for Earth with g = 9.82, R = 6.37×10⁶ m.

## Solutions

1. r = 7370 km. v_esc = √2 × 7.35 ≈ 10.40 km/s. Direct: √(2μ_E/r) = √(2 × 3.984×10¹⁴/7.37×10⁶) ≈ 10,400 m/s. Agrees.
2. Mars: μ = 4.28×10¹³; v_esc = √(2 × 4.28×10¹³/3.39×10⁶) ≈ 5.03 km/s. Moon: μ_M = 4.90×10¹²; v_esc = √(2 × 4.90×10¹²/1.74×10⁶) ≈ 2.38 km/s.
3. 10.00 < 10.85, so bound. Vis-viva: 1/a = 2/r − v²/μ_E = 2/6.77×10⁶ − (10,000)²/3.984×10¹⁴ = 2.954×10⁻⁷ − 2.510×10⁻⁷ = 4.44×10⁻⁸; a ≈ 2.25×10⁷ m = 22,500 km. A long ellipse with perigee at station altitude, apogee r_a = 2a − r_p ≈ 38,200 km. Close to escape, hence the huge apogee from a 2.33 km/s burn.
4. v_inf = √(12.00² − 10.85²) = √(144 − 117.7) = √26.3 ≈ 5.13 km/s. Heliocentric prograde ≈ 29.8 + 5.13 ≈ 34.9 km/s. Still bound to the Sun (needs 42.1), headed for the outer planets' region.
5. E/m = (1/2)(8000)² − 62.5×10⁶ = 32.0×10⁶ − 62.5×10⁶ = −30.5 MJ/kg. r_max = μ_E/3.05×10⁷ ≈ 1.306×10⁷ m = 13,060 km; altitude ≈ 6690 km. At 11.0 km/s, r_max ≈ 199,000 km (text). Going from 8 to 11 km/s (37% faster) multiplies reach by about 15; near escape, small Δv changes fate. This nonlinearity is why precise burn cutoff matters.
6. μ_J = G M = 6.674×10⁻¹¹ × 1.90×10²⁷ ≈ 1.268×10¹⁷. v_esc = √(2 × 1.268×10¹⁷/6.99×10⁷) ≈ 60.2 km/s. Hydrogen thermal speeds (~2 km/s, less when cold) are far below this; essentially no leakage. Hence a hydrogen-helium atmosphere retained since formation.
7. Both have E = 0 (same speed, same r), so both escape in the ideal model. The radial one goes straight out, decelerating to rest at infinity. The tangential one follows a parabolic trajectory, curving as it leaves, also reaching infinity with zero residual speed. Direction changes path, not bound/unbound status — provided neither path intersects Earth.
8. g = μ/R², so μ = gR². v_esc = √(2μ/R) = √(2gR). Earth: √(2 × 9.82 × 6.37×10⁶) = √(1.251×10⁸) ≈ 11,190 m/s ≈ 11.2 km/s. Verified. Useful form: only g and R needed, both measurable at the surface.

## Essay prompts

1. Explain to a shopkeeper why 11.2 km/s is not a speed limit rockets must hit, yet still governs whether a probe returns. Use the ballistic-versus-thrust distinction and the station-altitude numbers.
2. The Moon lost its atmosphere, Earth kept nitrogen but leaks hydrogen, Titan kept nitrogen while cold and low-gravity. Build the explanation from escape speed and molecular thermal speed. What two measurements would you want for a newly found exoplanet?
3. Nested wells: Earth escape, then Sun escape. Explain why launching prograde versus retrograde changes the required v_inf so much, and what that implies for missions to inner versus outer planets.

## Summary

Escape speed v_esc = √(2μ/r) = √2 × circular speed at that r; direction affects path, not bound status. Earth surface 11.2 km/s, station altitude 10.85 (only +3.18 beyond circular), Moon 2.38, Mars 5.03, Sun at Earth 42.1 km/s. Excess speed obeys v_inf² = v² − v_esc². E ≥ 0 means unbound; gravity still acts. Escape speed versus molecular thermal speed explains which worlds keep atmospheres.

What you can now do: compute escape speeds anywhere, convert burn speed to v_inf, and find maximum height of sub-escape throws from energy.

Forward link: Topic 8 assembles orbits, transfers, and escape into satellite systems; the E = 0 boundary returns for stellar and galactic escape in astrophysics.
