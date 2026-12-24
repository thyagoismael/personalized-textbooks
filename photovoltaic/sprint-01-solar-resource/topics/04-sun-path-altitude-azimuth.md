# Topic 4 — Sun Path: Altitude, Azimuth and Solar Time

Every question about orientation, shading and yield reduces to one geometric problem: where is the Sun, as seen from a given latitude, at a given date and time? Two angles fix the answer. **Altitude** α is the angle of the Sun above the horizon. **Azimuth** γ_s is the compass direction of the Sun, measured here from north, clockwise: north 0°, east 90°, south 180°, west 270°. (Some conventions measure azimuth from south; the convention must always be stated.) The inputs are latitude φ, declination δ (Topic 2) and hour angle ω, which advances 15° per hour from solar noon, negative in the morning. Solar time differs from clock time by the longitude correction — four minutes per degree of longitude from the time-zone meridian — plus the equation of time, a seasonal correction between about −14 and +16 minutes. A site 7.5° west of its zone meridian has solar noon about 30 minutes after clock noon, before the equation-of-time correction. Shadow observations and panel orientation must be planned in solar time; a panel aligned by a clock-time observation at a site far from its meridian can be misaligned by tens of degrees.

The altitude follows from spherical geometry:

$$ sin α = sin φ sin δ + cos φ cos δ cos ω $$

Note that sin α = cos θ_z, the same expression met in Topic 2, since altitude and zenith angle sum to 90°. At solar noon ω = 0 and the formula reduces to the noon-altitude result α_noon = 90° − |φ − δ|. At sunrise and sunset α = 0, giving cos ω_s = −tan φ tan δ as before. Between those extremes the altitude rises and falls symmetrically about solar noon (ignoring the slow change of δ during a day), so 9 a.m. and 3 p.m. solar time share the same altitude, while their azimuths are mirror images about the meridian.

Azimuth requires a second relation. One convenient form is:

$$ cos γ_s = (sin δ − sin α sin φ) / (cos α cos φ) $$

with γ_s taken as the morning value (less than 180°) before solar noon and 360° minus that value after solar noon, under the from-north convention. Consider a site at φ = −15° at an equinox (δ = 0) at 9 a.m. solar time, ω = −45°. Then sin α = cos(−15°) cos 0° cos(−45°) = 0.966 × 0.707 = 0.683, so α = 43.1°. The azimuth formula gives cos γ_s = (0 − sin 43.1° × sin(−15°))/(cos 43.1° cos(−15°)) = (0.683 × 0.259)/(0.730 × 0.966) = 0.177/0.705 = 0.251, so γ_s = 75.5°, east-northeast. At solar noon the Sun is due north (γ_s = 0°) at altitude 75°, since δ = 0 > φ = −15°. At 3 p.m. the azimuth is 360° − 75.5° = 284.5°, west-northwest, at the same altitude 43.1°. The Sun's path thus crosses the northern sky, as expected in the southern hemisphere outside the weeks near the December solstice when δ < φ and the noon Sun stands slightly south.

The annual envelope of sun paths is usually drawn as a sun-path diagram: altitude against azimuth, with one curve per month (or per declination) and hour lines crossing them. Three curves — the two solstices and an equinox — capture the extremes. Reading such a diagram for φ = −15°: at the December solstice the Sun rises at azimuth about 115° (south of east), climbs to 81.6° slightly south of overhead at noon, and sets near 245°. At the June solstice it rises near 65° (north of east), reaches only 51.6° in the north at noon, and sets near 295°. The sunrise azimuth swing, roughly ±25° about east at this latitude, grows with latitude: at φ = 50° the solstice sunrise azimuths are about 51° and 129°, a swing of ±39°. Any fixed obstruction — a tree, a wall, a neighbouring roof — blocks the Sun only when the sun path crosses the obstruction's altitude–azimuth profile, which is why shading analysis (Topic 6) is done on this diagram.

Rates of change matter for tracking and for interpreting measurements. The hour angle advances uniformly at 15° per hour, but altitude and azimuth do not: near noon at low latitude, when the Sun passes close to overhead, azimuth can swing rapidly through north or south while altitude barely changes. A two-axis tracker must slew quickly at that moment; a fixed panel simply accepts the geometry. The Sun's angular diameter is about 0.53°, so shadows have a penumbra: a sharp edge at distance d casts a blurred edge of width about d × tan 0.53° ≈ 0.0093d, roughly 9 mm at 1 m and 9 cm at 10 m. Partial shading is therefore never perfectly sharp, a detail that matters for hot-spot behaviour in PV-005.

Two derived quantities recur. The **solar window** is the portion of sky, in altitude and azimuth, through which the Sun passes during the hours a system is meant to generate — often taken as 9 a.m. to 3 p.m. solar time for fixed arrays, the hours carrying the bulk of daily energy. Keeping that window unobstructed is the classic siting rule. And the **profile angle**, the Sun's altitude projected onto a vertical plane facing a given direction, governs shadow length on a tilted row from the row in front: tan(profile angle) = tan α / cos(γ_s − γ_plane), where γ_plane is the direction the plane faces. Row-spacing design in PV-005 and later sprints uses this angle at the worst design hour, typically mid-morning on the winter solstice.

Accuracy expectations should be modest and explicit. The approximations here — declination formula, no refraction, solar time — locate the Sun within about a degree, ample for orientation and shading design. Refraction lifts the apparent Sun by about 0.5° at the horizon and negligibly above 20° altitude. What errors actually damage designs are convention errors: azimuth from south versus north, clock versus solar time, magnetic versus true north (magnetic declination can exceed 20° in some regions and must be corrected when using a compass). Stating conventions and correcting the compass are worth more than extra decimal places.

> **Misconception:** The Sun rises due east and sets due west every day, so east- and west-facing surfaces are symmetric year-round. That holds only at the equinoxes; at the solstices sunrise and sunset are displaced by tens of degrees, toward the summer hemisphere, which shifts morning and afternoon shading and yield between seasons.

## Worked examples

1. **Altitude mid-morning.** φ = 30°, δ = 0°, ω = −60° (8 a.m. solar time): sin α = cos 30° cos 60° = 0.866 × 0.500 = 0.433, α = 25.7°.
2. **Solar noon offset.** A site is 10° west of its time-zone meridian. Solar noon occurs 10 × 4 = 40 minutes after clock noon, plus the equation-of-time correction for the date.
3. **Shadow length.** A vertical pole 3 m tall, Sun altitude 35°: shadow length = 3/tan 35° = 3/0.700 = 4.3 m, pointing opposite the solar azimuth.

## Exercises

1. Find α at φ = −20°, δ = −10°, ω = 0° and ω = −45°. (sin(−20°) = −0.342, cos 20° = 0.940, sin(−10°) = −0.174, cos 10° = 0.985, cos 45° = 0.707.)
2. A site lies 5° east of its time-zone meridian. When is solar noon by the clock, ignoring the equation of time?
3. A 6 m wall casts a shadow when α = 25°. Find shadow length. (tan 25° = 0.466.)
4. At φ = −15°, δ = −23.44°, find noon altitude and state whether the noon Sun is north or south. Repeat for δ = +23.44°.
5. Penumbra width: estimate the blurred edge width of a shadow cast from 8 m away.
6. Hour angle at 10:30 a.m. solar time, and the corresponding time for ω = +37.5°.

## Solutions

1. Noon: sin α = (−0.342)(−0.174) + (0.940)(0.985) = 0.0595 + 0.926 = 0.985, α = 80.1° (check: 90° − |−20° + 10°| = 80°). At ω = −45°: sin α = 0.0595 + 0.926 × 0.707 = 0.714, α = 45.6°.
2. East of the meridian, solar noon is earlier: 5 × 4 = 20 minutes before clock noon, i.e. about 11:40.
3. Length = 6/0.466 = 12.9 m.
4. December: 90° − |−15° + 23.44°| = 81.6°, Sun south of overhead. June: 90° − |−15° − 23.44°| = 51.6°, Sun north.
5. Width ≈ 8 × 0.0093 = 0.074 m, about 7 cm.
6. 10:30 is 1.5 h before noon: ω = −22.5°. ω = +37.5° is 2.5 h after noon: 2:30 p.m. solar time.

## Essay prompts

1. Explain how a sun-path diagram is constructed and read, and how the solstice and equinox curves bound the shading problem for a fixed array.
2. A compass is used to orient an array without correcting magnetic declination, and shadows are checked at clock noon. Quantify the possible errors and describe a correct procedure.
