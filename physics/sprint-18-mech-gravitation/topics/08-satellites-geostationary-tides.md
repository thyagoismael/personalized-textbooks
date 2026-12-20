# 8. Satellites, Geostationary Orbit, and Tides

A weather image of a coastline, a GPS position fix in a small town, a tide table for a coastal port: all three are applied gravitation. Satellites are Kepler orbits chosen for a job — period, altitude, inclination, eccentricity as design variables. Tides are gravity's difference across Earth's diameter, a small subtraction with large consequences. This topic assembles the sprint into systems, with the numbers that decide real designs.

## Choosing an orbit for a job

**Low Earth orbit (LEO)**, roughly 300–2000 km altitude: period 90–127 min, speed about 7.8–6.9 km/s. Close to the ground means sharp imaging, low signal delay (light travels 300 km in 1 ms), but small ground footprint per satellite and drag below about 600 km that decays the orbit over years to months. Earth observation, the space station (400 km, 92.4 min), and large communications constellations live here, trading many satellites for coverage.

**Medium Earth orbit (MEO)**: navigation constellations. GPS: r = 26,560 km, altitude 20,190 km, period 11.97 h (half a sidereal day), speed 3.87 km/s. Each satellite sees a large fraction of Earth; about 24+ satellites guarantee at least four in view for a position fix (three coordinates plus receiver clock error). Period exactly half a day makes ground tracks repeat daily, simplifying operations. Galileo and GLONASS use similar altitudes by the same logic.

**Geostationary orbit (GEO)**: period equal to Earth's rotation relative to the stars, one **sidereal day** = 23 h 56 min = 86,164 s (not 24 h; Earth rotates once relative to stars in 23.93 h, and the extra 4 minutes is orbital motion around the Sun). Kepler 3: r = (μ_E (T/2π)²)^(1/3) = (3.984×10¹⁴ × (86,164/6.283)²)^(1/3) ≈ 42,164 km from the centre, altitude 35,793 km above the equator, speed 3.07 km/s. Circular, equatorial, prograde: the satellite hangs fixed over one longitude. One GEO satellite sees about 42% of Earth's surface; three, spaced 120° apart, cover nearly all but the poles. Costs: signal delay about 0.24 s round trip to ground and back (2 × 35,793 km / 300,000 km/s), noticeable in conversation; launch Δv large (Hohmann total 3.86 km/s from LEO, Topic 6); and the GEO ring is a finite resource, slots allocated internationally. A **geosynchronous** orbit has the same period but may be inclined or eccentric, tracing a daily figure-eight or line in the sky; only the circular equatorial special case is geostationary. Confusing the two words is a standard error; now you will not make it.

**Highly elliptical orbit (HEO)**, e.g. Molniya: period 12 h, e ≈ 0.74, perigee about 500 km, apogee about 39,000 km altitude (Topic 6, Exercise 7). The satellite loiters near apogee (Kepler 2: slow there) for hours over high northern latitudes, where GEO satellites sit near the horizon and are useless. Three such satellites, phased, give continuous polar coverage. Eccentricity as a feature, not a defect.

Constants: μ_E = 3.984×10¹⁴ m³/s², R_E = 6370 km, G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg, M_Moon = 7.35×10²² kg, Earth–Moon distance 3.84×10⁸ m.

## Perturbations: the ideal orbit is a starting point

Real satellites feel more than point-mass Earth gravity. Earth's equatorial bulge (oblateness) makes orbit planes precess; chosen correctly, this precession keeps a LEO satellite's lighting constant (**sun-synchronous orbit**, inclination near 98°, period about 100 min) — perturbation as tool. Atmospheric drag decays LEO; solar radiation pressure pushes large light structures; Moon and Sun tug GEO satellites, requiring station-keeping burns of roughly 50 m/s per year, mostly to hold inclination. Propellant for station-keeping sets GEO satellite lifetime, typically 15 years. The two-body formulas of this sprint give the design; perturbation budgets give the operating cost. Both are engineering.

## Tides: gravity's difference

The Moon pulls the near side of Earth harder than Earth's centre, and the centre harder than the far side. Relative to the centre, ocean water is pulled outward on both near and far sides, producing two bulges. Earth rotates through the bulges: roughly two high tides per day, period about 12 h 25 min (half a lunar day; the Moon advances in its orbit meanwhile). The tidal acceleration scale is the difference of g_Moon across Earth: approximately 2 G M_Moon R_E / d³. Numerically: 2 × 6.674×10⁻¹¹ × 7.35×10²² × 6.37×10⁶ / (3.84×10⁸)³ ≈ 1.1×10⁻⁶ m/s², about one ten-millionth of g. Tiny acceleration, ocean-scale response over hours, amplified or suppressed by basin shape and resonance — which is why tide range is centimetres in some seas and over 10 m in the Bay of Fundy, and why local tide tables are empirical, not just formula.

The Sun raises tides too: tidal effect scales as M/d³. Ratio Sun/Moon = (M_Sun/M_Moon) × (d_Moon/d_Sun)³ = (1.99×10³⁰/7.35×10²²) × (3.84×10⁸/1.496×10¹¹)³ ≈ 0.46. Solar tides are 46% of lunar, despite the Sun's total pull on Earth being 180 times the Moon's (Topic 1) — the 1/d³ difference scaling punishes distance. When Sun, Moon, and Earth align (new and full Moon), effects add: **spring tides**, larger range. At quarter Moon they partially cancel: **neap tides**. Tidal friction slowly transfers Earth's rotational angular momentum to the Moon's orbit: days lengthen by about 2.3 ms per century, the Moon recedes about 3.8 cm per year (measured by laser ranging to reflectors left by Apollo crews). The system is evolving; Kepler orbits with slowly changing a.

> **Misconception:** "There is one tidal bulge, under the Moon, and high tide is when the Moon is overhead; also GEO satellites are beyond gravity and tides prove the Moon pulls water up against gravity." The far-side bulge exists because the centre is pulled away from far-side water; high tides occur roughly twice daily, often offset from Moon transit by local basin response. GEO gravity is 0.224 m/s², fully sufficient to hold the orbit (Topic 2 table). Tidal acceleration (10⁻⁶ m/s²) does not lift water against g; it drives horizontal flow that piles water up over hours. Vertical lift language misleads; horizontal convergence is the mechanism.

## Worked example 1: GEO delay and coverage

One-way signal time ground–GEO–ground: distance at least 2 × 35,793 km = 71,586 km; at c = 3.00×10⁵ km/s, time ≈ 0.239 s. A phone call via GEO has about a quarter-second lag each way; humans notice above roughly 0.15 s. Hence GEO for broadcast (one-way, delay irrelevant) and weather imaging, LEO constellations for interactive low-latency links. Same physics, different service: altitude choice is a latency-versus-coverage trade, priced in Δv and satellite count.

## Worked example 2: spring versus neap range ratio

Let lunar tidal amplitude be 1.00 unit, solar 0.46. Spring: 1.46. Neap: 1.00 − 0.46 = 0.54. Ratio spring/neap ≈ 2.7. Real harbours show roughly this modulation over the 14-day spring–neap cycle, distorted by local resonance. If your local table shows springs about two to three times neaps, the simple model is working; if not, basin geometry dominates and the table, not the formula, is authoritative for navigation.

## Exercises

1. Compute GEO radius from T = 86,164 s and μ_E, showing steps. What altitude and speed follow? Why sidereal, not 86,400 s?
2. A LEO imaging satellite flies at 550 km altitude. Compute period and speed. How many orbits per day?
3. GPS period is 11.97 h. Verify r = 26,560 km from Kepler 3. Why is half a sidereal day a convenient period?
4. Signal delay: LEO satellite at 550 km overhead versus GEO at 35,793 km. Compute one-way ground-to-satellite light time for each (c = 3.00×10⁸ m/s) and comment on interactive use.
5. Compute the lunar tidal acceleration estimate 2 G M_Moon R_E/d³ with given constants. Compare with g. Then compute the solar value using M_Sun = 1.99×10³⁰ kg, d = 1.496×10¹¹ m, and the ratio.
6. Spring and neap amplitudes with solar/lunar ratio 0.46: compute both in units of lunar amplitude and their ratio (check against Worked example 2 by independent arithmetic).
7. A Molniya orbit has T = 12.0 h and perigee altitude 500 km. Find a, apogee altitude, and e. Where does it spend most time, and why (name the law)?
8. Station-keeping: a GEO satellite budgets 50 m/s per year for 15 years. Total Δv? Compare with Hohmann LEO-to-GEO Δv 3.86 km/s. What limits satellite life?

## Solutions

1. T/2π = 86,164/6.283 ≈ 13,713 s. (T/2π)² ≈ 1.881×10⁸. μ_E × that ≈ 7.49×10²². Cube root ≈ 4.216×10⁷ m = 42,164 km. Altitude = 42,164 − 6370 = 35,793 km. v = √(μ_E/r) ≈ 3.07 km/s. Sidereal because the satellite must match Earth's rotation relative to inertial space (the stars), 23 h 56 min; the 24 h solar day includes Earth's orbital advance.
2. r = 6920 km. v = √(3.984×10¹⁴/6.92×10⁶) ≈ 7587 m/s ≈ 7.59 km/s. T = 2π × 6.92×10⁶/7587 ≈ 5731 s ≈ 95.5 min. Orbits per day ≈ 1440/95.5 ≈ 15.1.
3. T = 43,092 s; T/2π ≈ 6859 s; squared ≈ 4.70×10⁷; × μ_E ≈ 1.874×10²²; cube root ≈ 2.656×10⁷ m = 26,560 km. Verified. Half-sidereal-day period repeats ground tracks daily, so coverage geometry recurs predictably.
4. LEO: 5.50×10⁵/3.00×10⁸ ≈ 1.8 ms. GEO: 3.5793×10⁷/3.00×10⁸ ≈ 119 ms one way, 239 ms ground–satellite–ground. LEO delay is imperceptible; GEO delay is noticeable in conversation, fine for broadcast.
5. Lunar: numerator 2 × 6.674×10⁻¹¹ × 7.35×10²² × 6.37×10⁶ ≈ 6.25×10¹⁹; d³ = (3.84×10⁸)³ ≈ 5.66×10²⁵; ratio ≈ 1.10×10⁻⁶ m/s², about 1.1×10⁻⁷ of g. Solar: 2 G M_Sun R_E/d_Sun³ ≈ 5.05×10⁻⁷ m/s². Ratio ≈ 0.46. Matches text.
6. Spring 1.46, neap 0.54, ratio ≈ 2.70. Independent arithmetic agrees.
7. a = (μ_E (T/2π)²)^(1/3), T = 43,200 s: a ≈ 26,600 km. r_p = 6870 km; r_a = 2a − r_p ≈ 46,300 km; apogee altitude ≈ 39,900 km. e = (46,300 − 6870)/(53,200) ≈ 0.74. Most time near apogee, by Kepler's second law (equal areas: slow when far).
8. Total station-keeping Δv ≈ 15 × 50 = 750 m/s = 0.75 km/s, about one fifth of the 3.86 km/s transfer. Life is limited by station-keeping propellant (and component ageing); when propellant ends, inclination drifts and the satellite leaves its slot, though its electronics may still work. Graveyard-orbit disposal burn is budgeted before that point.

## Essay prompts

1. Choose orbits for three services — weather imaging of South America, phone calls with low delay, navigation — and defend each choice with period, altitude, delay, and coverage numbers from this topic.
2. Explain to a shopkeeper on an equatorial coast why there are two high tides a day, why springs exceed neaps, and why the Sun matters less than the Moon despite pulling Earth 180 times harder.
3. Ideal Kepler orbits never decay; real satellites need station-keeping and disposal. List the perturbations, say which dominates in LEO versus GEO, and explain sun-synchronous orbit as exploiting a perturbation.

## Summary

Orbit choice is system design: LEO (400 km, 92.4 min) for imaging and low delay; GPS MEO (r = 26,560 km, 11.97 h) for navigation geometry; GEO (r = 42,164 km, altitude 35,793 km, sidereal-day period, 3.07 km/s) for fixed coverage at 0.24 s round-trip delay; Molniya HEO for polar dwell. Perturbations (bulge, drag, third bodies) set operating costs. Tides are the 1/d³ difference effect: lunar tidal acceleration ≈ 1.1×10⁻⁶ m/s², solar 46% of lunar, springs/neaps ratio ≈ 2.7, with Earth–Moon angular momentum exchange lengthening days and receding the Moon.

What you can now do: size an orbit for a service, compute GEO from first principles, and estimate tidal effects and their spring–neap modulation.

Forward link: this closes mech-gravitation. Next mechanics nodes (oscillations, rigid-body dynamics, celestial mechanics refinements) reuse energy, angular momentum, and Kepler structure; relativity later corrects GPS clocks and Mercury.
