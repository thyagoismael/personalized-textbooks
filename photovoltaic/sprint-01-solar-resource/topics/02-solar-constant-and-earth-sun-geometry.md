# Topic 2 — The Solar Constant and Earth–Sun Geometry

The Sun radiates about 3.83 × 10^{26} W in all directions. Spread over a sphere of radius one astronomical unit (1 AU = 1.496 × 10^{11} m), that power gives an irradiance at Earth of L/(4πd²) ≈ 1361 W/m², the **solar constant**, more precisely the total solar irradiance at 1 AU. The name is slightly misleading: the value varies by about 0.1% over the solar cycle, and the actual irradiance outside the atmosphere varies by about ±3.3% over the year because Earth's orbit is elliptical. Earth is nearest the Sun (perihelion, about 0.983 AU) in early January and farthest (aphelion, about 1.017 AU) in early July. Since irradiance follows an inverse-square law, the ratio between perihelion and aphelion irradiance is (1.017/0.983)² ≈ 1.070, a 7% swing. This distance effect is real but secondary: seasons are caused mainly by axial tilt, not by distance, as shown by the fact that the two hemispheres have opposite seasons while sharing the same Earth–Sun distance.

Earth's rotation axis is tilted by 23.44° to the perpendicular of its orbital plane. As Earth orbits, the Sun's apparent declination δ — its angular position north or south of the celestial equator — varies through the year between +23.44° at the June solstice and −23.44° at the December solstice, crossing zero at the equinoxes. A usable approximation, with N the day number from 1 January, is δ ≈ −23.44° × cos(360° × (N + 10)/365). The formula gives δ ≈ −23.4° near 21 December (N = 355, N + 10 = 365, cos 360° = 1) and δ ≈ +23.4° near 21 June. Declination controls both the Sun's noon altitude and the length of the day at any latitude, and therefore the seasonal shape of the solar resource. At the equator the noon Sun is always high and days are near twelve hours; at latitude 30° the noon altitude swings between about 83° and 37° over the year; at latitude 50° it swings between about 63° and 17°, producing a much stronger seasonal contrast in energy.

Latitude φ is signed positive north of the equator and negative south of it. At solar noon the Sun crosses the local meridian, and its altitude α_noon satisfies α_noon = 90° − |φ − δ|. A site at φ = −15° (15° south) has noon altitude 90° − |−15° − (−23.44°)| = 90° − 8.44° = 81.6° at the December solstice, when the Sun is almost overhead, and 90° − |−15° − 23.44°| = 51.6° at the June solstice. A site at φ = +40° has noon altitudes 73.4° and 26.6° at the same dates. The formula also shows when the noon Sun is to the north or south: if δ > φ the noon Sun stands toward the north, if δ < φ toward the south. For a southern-hemisphere site at φ = −15°, δ exceeds φ for much of the year around December, so the noon Sun is slightly north of overhead then, and south of overhead in June. This is why fixed panels in the southern hemisphere generally face north, and in the northern hemisphere face south: they face the equator, where the Sun spends most of its time.

Day length follows from the hour angle at sunrise. Earth rotates 15° per hour; the solar hour angle ω is zero at solar noon, negative in the morning and positive in the afternoon, changing at 15° per hour. The Sun is on the horizon when cos ω_s = −tan φ tan δ, where ω_s is the sunrise/sunset hour angle magnitude. Day length is then 2ω_s/15 hours. At φ = −15° and δ = −23.44°, tan φ = −0.268 and tan δ = −0.434, so cos ω_s = −(0.116) = −0.116, ω_s = 96.7°, and the day lasts 12.9 h. At the June solstice δ = +23.44°, cos ω_s = +0.116, ω_s = 83.3°, day length 11.1 h. The seasonal day-length swing at this latitude is under two hours, while at φ = 50° it ranges from about 8.0 h to 16.0 h. Low-latitude sites therefore have a comparatively even resource through the year, and sizing for the worst month is less punishing than at high latitude.

Extraterrestrial irradiance on a horizontal surface combines all of this geometry: G_0 = G_sc × E_0 × cos θ_z, where G_sc = 1361 W/m², E_0 is the eccentricity correction (about 1.033 at perihelion, 0.967 at aphelion, approximated by 1 + 0.033 cos(360° N/365)), and cos θ_z = sin φ sin δ + cos φ cos δ cos ω. Integrating G_0 over the day gives the extraterrestrial daily insolation, the ceiling that the atmosphere then reduces. At the equator at an equinox, cos θ_z = cos ω, the day is twelve hours, and the integral gives H_0 = (24/π) × 1361 × E_0 × 1 ≈ 10.4 × E_0 kWh/m². Ground-level clear-day values of 6–7.5 kWh/m² thus represent an atmospheric transmittance of roughly 0.6–0.75 for the daily total. The ratio of measured GHI to H_0 is the clearness index K_t, typically 0.3–0.75 on daily scales, and it is the standard way to compare sites and seasons after geometry is removed.

Two practical consequences follow. First, solar noon is not clock noon: longitude within a time zone and the equation of time (the ±16-minute wobble from orbital ellipticity and axial tilt) shift it, so shadow and orientation checks must use solar time, not the clock. Second, the resource has a hard geometric envelope: no technology at a given latitude can exceed the extraterrestrial total, and seasonal variation from declination and day length must be designed for, not averaged away, when a load must be served in the worst month.

> **Misconception:** Summer is hotter because Earth is closer to the Sun. Earth is actually nearest the Sun in early January, during southern summer and northern winter; the seasons come from axial tilt changing noon altitude and day length in opposite senses in the two hemispheres.

## Worked examples

1. **Inverse-square variation.** At 0.983 AU, G = 1361/0.983² = 1361/0.966 ≈ 1409 W/m². At 1.017 AU, G = 1361/1.034 ≈ 1316 W/m². Ratio ≈ 1.070.
2. **Noon altitude.** φ = −25°, δ = +23.44° (June solstice): α_noon = 90° − |−25° − 23.44°| = 90° − 48.44° = 41.6°, with the Sun to the north.
3. **Day length.** φ = 40°, δ = −23.44°: cos ω_s = −tan 40° tan(−23.44°) = −(0.839)(−0.434) = 0.364, ω_s = 68.7°, day length = 2 × 68.7/15 = 9.2 h.

## Exercises

1. Using δ ≈ −23.44° cos(360°(N+10)/365), estimate δ on 21 March (N = 80) and 21 September (N = 264).
2. Find noon altitude at φ = −5° on both solstices, stating whether the noon Sun is north or south of overhead.
3. Find day length at φ = −30° at δ = −23.44° and δ = +23.44°. (tan 30° = 0.577, tan 23.44° = 0.434.)
4. Extraterrestrial daily insolation at a site is 11.0 kWh/m² and measured GHI is 6.6 kWh/m². Find the clearness index.
5. A planet orbits at 1.52 AU from a Sun-like star. Find the solar constant there, relative to 1361 W/m² at 1 AU.
6. At φ = 0°, δ = 23.44°, find noon altitude and day length.

## Solutions

1. N = 80: angle = 360 × 90/365 = 88.8°, cos ≈ 0.021, δ ≈ −0.5°. N = 264: angle = 360 × 274/365 = 270.2°, cos ≈ −0.004, δ ≈ +0.1°. Both near zero, as expected at equinoxes.
2. December: 90° − |−5° + 23.44°| = 71.6°, Sun south of overhead (δ < φ). June: 90° − |−5° − 23.44°| = 61.6°, Sun north of overhead (δ > φ).
3. cos ω_s = −tan(−30°)tan(−23.44°) = −0.250, ω_s = 104.5°, day = 13.9 h. June: cos ω_s = +0.250, ω_s = 75.5°, day = 10.1 h.
4. K_t = 6.6/11.0 = 0.60.
5. G = 1361/1.52² = 1361/2.31 ≈ 589 W/m².
6. α_noon = 90° − 23.44° = 66.6°. cos ω_s = −tan 0° tan δ = 0, ω_s = 90°, day length 12.0 h.

## Essay prompts

1. Separate the roles of Earth–Sun distance, declination and day length in producing seasonal variation of the solar resource at latitude −20° and at latitude +50°. Which dominates where, and why?
2. Explain the clearness index: what geometry it removes, what atmospheric information remains, and why two sites with equal GHI can have different clearness indices.
