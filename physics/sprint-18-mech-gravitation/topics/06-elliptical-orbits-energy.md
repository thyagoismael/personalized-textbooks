# 6. Elliptical Orbits and Energy

Real orbits are rarely perfect circles. A satellite launched with slightly wrong speed, a comet diving at the Sun, a transfer vehicle climbing from low orbit to geostationary altitude — all fly ellipses, trading speed for height and back, twice per revolution. Two conservation laws run the whole show: energy E and angular momentum L. From them comes one master equation for speed at any point of any orbit. Learn it and you can price any manoeuvre in this sprint.

## Energy of an elliptical orbit

For a bound orbit (E < 0) with semi-major axis a around mass with parameter μ, the total energy is

$$E = − μ m / (2a)$$

Remarkably, E depends only on a, not on eccentricity e. A circle of radius a and a needle-thin ellipse with the same a have the same energy and (Kepler 3) the same period. They differ in angular momentum: the thin ellipse has less L, diving close and swinging far. Energy sets the size; angular momentum sets the shape. That division of labour is worth stating plainly, because it tells you what a rocket burn must change: a burn along the velocity changes E (hence a and period); a burn sideways changes the orbit plane or shape at higher cost.

Combine E = (1/2)mv² − μ m/r with E = −μ m/(2a) and cancel m:

$$v² = μ (2/r − 1/a)$$

This is the **vis-viva equation** (Latin: "living force"). It gives speed at distance r on an orbit of semi-major axis a. Checks: circle r = a gives v² = μ/r, Topic 4 recovered. Escape corresponds to a → ∞, giving v² = 2μ/r, Topic 7 previewed. At perigee r_p = a(1−e) speed is maximum; at apogee r_a = a(1+e) minimum; and r_p v_p = r_a v_a must hold simultaneously — use it as an arithmetic check on vis-viva results.

Constants: μ_E = 3.984×10¹⁴ m³/s², R_E = 6370 km, G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg.

## Worked example 1: a stretched Earth orbit

Take a = 10,000 km, e = 0.50. Then r_p = 5000 km — below Earth's surface, impossible for an Earth satellite; the ellipse would intersect the planet. Choose instead a = 14,000 km, e = 0.50: r_p = 7000 km (630 km altitude), r_a = 21,000 km. Period: T = 2π√(a³/μ_E) = 2π√((1.40×10⁷)³/3.984×10¹⁴) ≈ 2π × 2625 ≈ 16,490 s ≈ 4.58 h. Perigee speed: v_p² = μ_E(2/r_p − 1/a) = 3.984×10¹⁴ × (2/7.00×10⁶ − 1/1.40×10⁷) = 3.984×10¹⁴ × 2.143×10⁻⁷ ≈ 8.54×10⁷, v_p ≈ 9.24 km/s. Apogee: v_a² = 3.984×10¹⁴ × (2/2.10×10⁷ − 1/1.40×10⁷) = 3.984×10¹⁴ × 2.381×10⁻⁸ ≈ 9.49×10⁶, v_a ≈ 3.08 km/s. Check angular momentum: r_p v_p = 7000 × 9.24 ≈ 64,700; r_a v_a = 21,000 × 3.08 ≈ 64,700 km²/s. Agrees. Note v_p (9.24) exceeds circular speed at r_p (7.55 km/s) — that excess is exactly why the satellite climbs out to 21,000 km instead of staying circular. Energy per kg: E/m = −μ_E/(2a) ≈ −14.2 MJ/kg.

## Transfers: changing orbit size

To move between circular orbits, the standard cheap route is a **Hohmann transfer**: an ellipse tangent to both circles. Burn 1 at the low circle raises apogee to the target radius; coast half an ellipse; burn 2 at apogee circularises. Worked numbers, station altitude (r₁ = 6770 km) to geostationary (r₂ = 42,164 km): transfer a = (6770 + 42,164)/2 = 24,467 km. Speeds by vis-viva: at perigee of transfer, v = √(μ_E(2/r₁ − 1/a)) ≈ 10.07 km/s, so burn 1 adds 10.07 − 7.67 = 2.40 km/s. At apogee, v = √(μ_E(2/r₂ − 1/a)) ≈ 1.62 km/s; circular GEO speed is 3.07 km/s, so burn 2 adds 1.46 km/s. Total Δv ≈ 3.86 km/s, transfer time half the ellipse period: π√(a³/μ_E) ≈ 5.29 h. Δv (delta-v) is the currency of spaceflight: propellant needs grow exponentially with Δv (rocket equation), so 3.86 km/s is a serious, budgeted expense, not a detail. Note the paradox for later: the satellite ends slower (3.07) than it started (7.67) although both burns sped it up — gravity taxed the climb. This is the "higher is slower" rule of Topic 4, paid in full.

## Worked example 2: comet speed at perihelion

Halley at perihelion: r_p = 0.59 AU = 8.82×10¹⁰ m, a = 17.8 AU = 2.66×10¹² m, μ_S = 1.328×10²⁰ m³/s². v_p² = μ_S(2/r_p − 1/a) = 1.328×10²⁰ × (2.268×10⁻¹¹ − 3.76×10⁻¹³) ≈ 2.96×10⁹, v_p ≈ 54.4 km/s. At aphelion r_a = 35.0 AU: v_a ≈ 0.92 km/s. Ratio ≈ 59, matching Topic 5's area-law result. Two independent routes, same answer: that is what a check is for.

> **Misconception:** "An elliptical orbit needs thrust at perigee to avoid falling in, and satellites in ellipses are unstable." No thrust is needed in the ideal two-body problem: energy and angular momentum conservation guarantee the same ellipse forever, speed varying exactly as vis-viva says. Real perturbations — drag at low perigee, Earth's oblateness, Moon and Sun — slowly rotate and distort ellipses, and mission design either corrects them or exploits them (Topic 8). Instability is not the issue; bookkeeping of small extra forces is.

## Exercises

1. Elliptical orbit: a = 12,000 km, e = 0.25. Find r_p, r_a, period, v_p, v_a. Check r_p v_p = r_a v_a.
2. A satellite at r = 8000 km moves at 8.50 km/s (tangential). Use vis-viva solved for a to find its semi-major axis and period. Is this point perigee or apogee? Hint: compare with circular speed at 8000 km.
3. Compute E per kg for circular orbits at r = 6770 km and r = 42,164 km. How much energy per kg must be added to move between them (ideal, ignoring rocket inefficiency)? Compare with Δv total 3.86 km/s from the text — why are energy and Δv different currencies?
4. Hohmann transfer from r₁ = 6770 km to r₂ = 13,540 km (double). Find transfer a, both burn Δv values, and transfer time.
5. A comet has a = 9.00 AU, perihelion 0.50 AU (Topic 5, Exercise 7). Find perihelion speed using μ_S = 1.328×10²⁰ m³/s², 1 AU = 1.496×10¹¹ m.
6. Show from vis-viva that at r = a (crossing the semi-major distance), speed equals circular speed for radius a, whatever e is.
7. Molniya-type orbit: period 12.0 h, perigee altitude 500 km. Find a from Kepler 3, then r_a and e. Why would engineers want a long dwell near apogee? (One or two sentences; Topic 8 expands.)
8. An object at r = 10,000 km has E/m = −10.0 MJ/kg. Find a, and its speed at that r.

## Solutions

1. r_p = 9000 km, r_a = 15,000 km. T = 2π√((1.20×10⁷)³/3.984×10¹⁴) ≈ 13,090 s ≈ 3.64 h. v_p² = μ_E(2/9.00×10⁶ − 1/1.20×10⁷) = 3.984×10¹⁴ × 1.389×10⁻⁷ ≈ 5.53×10⁷, v_p ≈ 7.44 km/s. v_a² = μ_E(2/1.50×10⁷ − 1/1.20×10⁷) = 3.984×10¹⁴ × 5.00×10⁻⁸ ≈ 1.99×10⁷, v_a ≈ 4.46 km/s. Check: 9000 × 7.44 ≈ 67,000; 15,000 × 4.46 ≈ 67,000. Agrees.
2. 1/a = 2/r − v²/μ_E = 2/8.00×10⁶ − (8500)²/3.984×10¹⁴ = 2.500×10⁻⁷ − 1.813×10⁻⁷ = 6.87×10⁻⁸, so a ≈ 1.456×10⁷ m = 14,560 km. T = 2π√(a³/μ_E) ≈ 17,500 s ≈ 4.86 h. Circular speed at 8000 km is √(μ_E/r) ≈ 7.06 km/s; 8.50 exceeds it, so the point is perigee (fastest, closest).
3. E/m = −μ_E/(2r): at 6770 km, −29.4 MJ/kg; at 42,164 km, −4.72 MJ/kg. Difference ≈ 24.7 MJ/kg must be added. Δv measures velocity change the rocket must produce; energy added depends also on speed at burn (burning while fast adds more energy per Δv — the Oberth effect), so mission design budgets Δv, not raw energy.
4. a = (6770 + 13,540)/2 = 10,155 km. Transfer perigee speed: √(μ_E(2/6.77×10⁶ − 1/1.0155×10⁷)) ≈ √(3.984×10¹⁴ × 1.969×10⁻⁷) ≈ 8.86 km/s; burn 1 Δv ≈ 8.86 − 7.67 = 1.19 km/s. Apogee speed: √(μ_E(2/1.354×10⁷ − 1/1.0155×10⁷)) ≈ 4.43 km/s; circular at r₂: √(μ_E/r₂) ≈ 5.42 km/s; burn 2 Δv ≈ 0.99 km/s. Total ≈ 2.18 km/s. Transfer time π√(a³/μ_E) ≈ 5090 s ≈ 1.41 h.
5. r_p = 0.50 AU = 7.48×10¹⁰ m; a = 9.00 AU = 1.346×10¹² m. v_p² = 1.328×10²⁰ × (2/7.48×10¹⁰ − 1/1.346×10¹²) = 1.328×10²⁰ × 2.660×10⁻¹¹ ≈ 3.53×10⁹; v_p ≈ 59.4 km/s.
6. Set r = a in vis-viva: v² = μ(2/a − 1/a) = μ/a. Yes, independent of e. Energy alone fixes speed at given r and a; e affects where and in what direction, not the speed magnitude there.
7. a = (μ_E (T/2π)²)^(1/3), T = 43,200 s: a ≈ 26,600 km. r_p = 6870 km, r_a = 2a − r_p ≈ 46,300 km, e = (46,300 − 6870)/(53,200) ≈ 0.74. High apogee dwell gives long viewing time over high latitudes, where geostationary satellites sit too low on the horizon.
8. E/m = −μ_E/(2a) gives a = μ_E/(2 × 1.00×10⁷) = 1.992×10⁷ m ≈ 19,920 km. Speed: v² = μ_E(2/1.00×10⁷ − 1/1.992×10⁷) = 3.984×10¹⁴ × 1.498×10⁻⁷ ≈ 5.97×10⁷; v ≈ 7.73 km/s.

## Essay prompts

1. Explain to a shopkeeper why a satellite that burns its engine to go faster ends up in a slower orbit. Use the Hohmann numbers (7.67 → 10.07 → 1.62 → 3.07 km/s) and say where the speed went.
2. Energy fixes orbit size, angular momentum fixes shape. Explain what each of two burns — along velocity versus perpendicular to the orbit plane — changes, and why plane changes are so expensive.
3. Vis-viva contains circular orbit, ellipse, and escape as special cases. Show each reduction and argue why one equation covering all three is more trustworthy than three memorised formulas.

## Summary

Bound orbits: E = −μ m/(2a), period from a alone, speed from vis-viva v² = μ(2/r − 1/a). Perigee is fastest, apogee slowest, with r_p v_p = r_a v_a as a check. Hohmann transfer from station altitude to geostationary costs Δv ≈ 2.40 + 1.46 = 3.86 km/s over 5.29 h, ending slower than it began. Energy sets size, angular momentum sets shape.

What you can now do: compute speeds anywhere on an ellipse, price a Hohmann transfer, and infer a from a measured speed and radius.

Forward link: Topic 7 takes a → ∞ for escape; Topic 8 applies transfers and eccentric orbits to real satellite systems (mech-gravitation).
