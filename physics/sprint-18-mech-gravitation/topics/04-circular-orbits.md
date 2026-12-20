# 4. Circular Orbits and Orbital Speed

Throw a ball horizontally from a rooftop: it arcs and lands. Throw it faster, it lands farther. Newton asked what happens if you throw it so fast that the ground curves away beneath it as fast as it falls. Then it never lands. It is in orbit: continuous free fall around Earth, gravity supplying exactly the centripetal acceleration that bends its velocity into a circle. This topic derives the speed and period for that condition. Every satellite number in this sprint comes from two lines of algebra here.

## Derivation

**Circular orbit**: constant radius r from Earth's centre, constant speed v, velocity always tangent to the circle. Uniform circular motion requires centripetal acceleration a_c = v²/r toward the centre. In orbit, gravity is the only force (idealisation: no drag, no thrust), so gravity must supply it:

$$m v² / r = G M m / r² \quad\Rightarrow\quad v = √(μ / r)$$

The satellite mass cancels again: a bolt and a station at the same r need the same speed. Note what r means: distance from Earth's centre, not altitude. The single most common student error in this subject is inserting altitude h where r = R_E + h belongs. At 400 km altitude that error gives v = √(μ/400 km), an absurd 31.6 km/s. If your orbit speed comes out above about 11 km/s near Earth, you have made this error or found an escape trajectory.

Period T is circumference over speed: T = 2πr/v = 2π√(r³/μ). So T² = (4π²/μ) r³ — Kepler's third law for circles, generalised in Topic 5. Speed falls as 1/√r; period grows as r^(3/2). Higher orbits are slower and longer. There is no choice in the matter: for a circular orbit, r fixes v and T completely. A satellite cannot circle at 400 km altitude slowly, any more than a dropped wrench can fall slowly.

Constants: μ_E = 3.984×10¹⁴ m³/s², R_E = 6370 km (G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg).

## The numbers

| Orbit | Altitude | r (km) | v (km/s) | Period |
|---|---|---|---|---|
| Grazing surface (ideal) | 0 | 6370 | 7.91 | 84.3 min |
| Space station | 400 km | 6770 | 7.67 | 92.4 min |
| 1000 km | 1000 km | 7370 | 7.35 | 105 min |
| GPS | 20,190 km | 26,560 | 3.87 | 11.97 h |
| Geostationary | 35,793 km | 42,164 | 3.07 | 23.93 h |
| Moon (approx. circle) | — | 384,400 | 1.02 | 27.5 days |

Check the station row by hand: v = √(3.984×10¹⁴/6.77×10⁶) = √(5.885×10⁷) ≈ 7670 m/s. T = 2π × 6.77×10⁶/7670 ≈ 5546 s ≈ 92.4 min. About 15.6 orbits per day; the crew sees a sunrise roughly every 92 minutes. Check the Moon: v = √(3.984×10¹⁴/3.844×10⁸) ≈ 1018 m/s; T = 2π × 3.844×10⁸/1018 ≈ 2.37×10⁶ s ≈ 27.5 days, matching the sidereal month. Same formula, station and Moon. That reach is why the formula is worth memorising with its derivation.

Energy in circular orbit: K = (1/2)mv² = μ m/(2r); U = −μ m/r; so E = −μ m/(2r), and K = −E, U = 2E. At station altitude, per kilogram: K ≈ 29.4 MJ, U ≈ −58.9 MJ, E ≈ −29.4 MJ. Compare Topic 3: lifting to 400 km cost only 3.7 MJ/kg of potential energy, but orbital kinetic energy is 29.4 MJ/kg. Orbit is mostly speed, not height. A sounding rocket that goes straight up 400 km and falls back has done the small part.

## Worked example 1: orbit at r = 7000 km

v = √(3.984×10¹⁴/7.00×10⁶) = √(5.691×10⁷) ≈ 7546 m/s ≈ 7.55 km/s. T = 2π√(r³/μ) = 2π√((7.00×10⁶)³/3.984×10¹⁴) = 2π√(8.61×10⁵) ≈ 2π × 928 ≈ 5831 s ≈ 97.2 min. Sanity: between station (92.4 min) and 1000 km orbit (105 min), closer to the station. Correct ordering is a real check; use it.

## Worked example 2: what if speed is wrong?

At station radius, circular speed is 7.67 km/s. Suppose a satellite there moves tangentially at 7.00 km/s instead. Gravity (8.69 m/s²) exceeds the centripetal need v²/r = (7000)²/6.77×10⁶ ≈ 7.24 m/s², so the path curves inward more than a circle: the satellite descends into an ellipse with this point as its highest point (apogee), Topic 6. At 8.50 km/s, v²/r ≈ 10.7 m/s² exceeds gravity; the path curves less, radius grows; this point becomes perigee of an ellipse. At 10.85 km/s = √2 × 7.67, E = 0: escape (Topic 7). Circular orbit is one exact speed in a continuum of ellipses and escape paths, all decided by energy and angular momentum. Real satellites still need occasional thrust: at 400 km, residual air drag slowly removes energy, the orbit decays, and reboost burns restore it. The idealisation fails gradually, measurably, and predictably.

> **Misconception:** "Satellites stay up because they are beyond gravity, or because centrifugal force balances gravity so net force is zero." Both wrong. Gravity at station altitude is 8.69 m/s² and is the net force; if net force were zero the satellite would fly off in a straight line (Newton's first law). The satellite accelerates toward Earth continuously — its velocity direction rotates — while its speed stays constant because the force is perpendicular to velocity. "Balance" language hides the acceleration that makes orbit possible.

## Exercises

1. Compute v and T for a circular orbit at altitude 800 km.
2. A satellite circles at r = 2R_E. Compute v and T. Compare T with the surface-grazing period using the r^(3/2) scaling.
3. GPS satellites have period 11.97 h. Use T = 2π√(r³/μ_E) to find r and altitude. (Answer should match the table.)
4. Compute kinetic, potential, and total energy per kg for the 1000 km orbit. Verify E = −K.
5. At r = 6770 km, what tangential speed gives escape? How much faster than circular speed, as a percentage and in km/s?
6. A low lunar orbit at 100 km altitude: Moon μ_M = G M_M = 4.90×10¹² m³/s², R_M = 1740 km. Compute v and T.
7. Earth orbits the Sun at r = 1 AU = 1.496×10¹¹ m, μ_S = G M_S = 1.328×10²⁰ m³/s². Compute Earth's orbital speed and period. Compare period with one year.
8. A student computes station speed as √(μ_E/h) with h = 400 km and gets 31.6 km/s. Explain the error and give two independent reasons the answer is impossible for a bound orbit.

## Solutions

1. r = 7170 km. v = √(3.984×10¹⁴/7.17×10⁶) ≈ 7455 m/s ≈ 7.46 km/s. T = 2π × 7.17×10⁶/7455 ≈ 6043 s ≈ 100.7 min.
2. r = 12,740 km. v = 7.91/√2 ≈ 5.59 km/s. T = 84.3 × 2^(3/2) ≈ 84.3 × 2.828 ≈ 238 min ≈ 3.97 h. Direct: 2π√(r³/μ) gives the same.
3. r = (μ_E (T/2π)²)^(1/3). T = 43,092 s; T/2π ≈ 6859 s; (T/2π)² ≈ 4.70×10⁷; μ_E × that ≈ 1.874×10²²; cube root ≈ 2.656×10⁷ m = 26,560 km. Altitude ≈ 20,190 km. Matches.
4. r = 7.37×10⁶ m. K/kg = μ_E/(2r) ≈ 27.0 MJ/kg. U/kg = −μ_E/r ≈ −54.1 MJ/kg. E/kg ≈ −27.0 MJ/kg = −K/kg. Verified.
5. v_esc = √2 × 7.67 ≈ 10.85 km/s. That is 41% faster, +3.18 km/s. Escape is not "a bit more speed"; it is 41% more, and double the kinetic energy.
6. r = 1840 km. v = √(4.90×10¹²/1.84×10⁶) ≈ 1632 m/s ≈ 1.63 km/s. T = 2π × 1.84×10⁶/1632 ≈ 7085 s ≈ 118 min. Lunar orbits are slow and stately compared with Earth orbits — weaker μ.
7. v = √(1.328×10²⁰/1.496×10¹¹) ≈ 29,800 m/s ≈ 29.8 km/s. T = 2π × 1.496×10¹¹/2.98×10⁴ ≈ 3.15×10⁷ s ≈ 365 days. The year, recovered.
8. r must be measured from Earth's centre: r = 6770 km, not 400 km. Impossibility: (a) 31.6 km/s exceeds escape speed at that radius (10.85 km/s), so the object would not be bound at all; (b) period would be 2π × 6770/31.6 ≈ 22 min, far below the minimum possible Earth orbit period (~84 min at the surface). Either check kills it.

## Essay prompts

1. Explain to a shopkeeper what an orbit is, using Newton's cannonball picture and the station numbers (7.67 km/s, 92.4 min, g = 8.69 m/s²). Why do the astronauts float?
2. "Higher satellites move slower" surprises people. Derive it from v = √(μ/r) and explain physically why a faster satellite cannot stay in a low circular orbit — what happens instead?
3. Orbit is mostly kinetic energy, not height (29.4 versus 3.7 MJ/kg at station altitude). What does that imply for launch vehicle design and for why "space tourism" hops that go up and come down are not orbit?

## Summary

Circular orbit requires gravity to supply centripetal acceleration: v = √(μ/r), T = 2π√(r³/μ), with r from the centre. Station: 7.67 km/s, 92.4 min. GPS: 3.87 km/s, 11.97 h. Geostationary: 3.07 km/s, 23.93 h. Moon: 1.02 km/s, 27.5 days. Energy per unit mass E = −μ/(2r), with K = −E. Radius alone fixes circular speed and period; wrong speed means ellipse or escape, not a slower circle.

What you can now do: compute speed, period, and energy for any circular orbit, and catch the altitude-versus-radius error on sight.

Forward link: Topic 5 generalises T² ∝ r³ to ellipses (Kepler); Topic 8 uses the period formula to place geostationary and navigation satellites.
