# Topic 8 — Weak-Field Geometry and the Classical Tests

Most of the solar system lives in the weak-field regime: GM/rc² is at most about 2 × 10⁻⁶ at the Sun's surface and far smaller where planets move. Yet curved-spacetime effects there are measured to extraordinary precision, because small fractional effects accumulate over many orbits, long light paths, and stable clocks. This closing topic assembles the weak-field metric, derives the remaining classical tests — Mercury's perihelion advance and the Shapiro time delay — alongside light bending and redshift, and states clearly what has been established and what the next sprint must still supply: the field equations that determine the metric from matter, rather than taking the Schwarzschild geometry as given.

## The weak-field metric

When |Φ|/c² is much less than 1, with Φ = −GM/r the Newtonian potential, the Schwarzschild metric can be rewritten in isotropic coordinates, where space is conformally flat, as

$$ ds² ≈ −(1 + 2Φ/c²) c² dt² + (1 − 2γΦ/c²) (dx² + dy² + dz²) $$

General relativity predicts γ = 1: spatial curvature, measured by the second coefficient, equals in magnitude the time curvature in the first. Alternative metric theories generally predict γ ≠ 1, which is why γ is the best-measured parameter in gravitational physics. At Earth's surface 2Φ/c² ≈ −1.39 × 10⁻⁹; both coefficients differ from flatness by about a part in a billion. Slow bodies respond overwhelmingly to the time coefficient, recovering Newtonian gravity (Topic 4). Light responds to both, giving the (1 + γ)/2 factor in deflection: θ = ((1 + γ)/2) × 4GM/bc², so γ = 0 would halve the bending and γ = 1 gives the observed value.

This parametrisation, part of the parametrised post-Newtonian framework, turns "is general relativity right in the weak field?" into measurement questions with numbers attached. Current bounds: γ = 1 within about 2 × 10⁻⁵ (Cassini spacecraft Shapiro measurement), with lunar laser ranging and planetary ephemerides constraining companion parameters comparably. Any successor theory must reproduce curved-spacetime geometry to this precision in the solar system, whatever it does elsewhere.

## Mercury's perihelion advance

Mercury's elliptical orbit does not quite close: its perihelion direction rotates. Most of the observed advance, about 5600 arcseconds per century as seen from Earth, is Newtonian — perturbations from other planets plus the precession of the reference frame. After those are subtracted, a residual of about 43 arcseconds per century remained unexplained in the nineteenth century, prompting searches for a hypothetical inner planet. General relativity predicts, for an orbit of semi-major axis a and eccentricity e around mass M, an extra advance per orbit of

$$ Δφ = 6πGM/(a(1 − e²)c²) $$

For Mercury, a = 5.79 × 10¹⁰ m, e = 0.206: Δφ = 6π × 1.327 × 10²⁰/(5.79 × 10¹⁰ × 0.958 × 9.0 × 10¹⁶) ≈ 5.02 × 10⁻⁷ rad per orbit, about 0.104 arcseconds. With about 415 orbits per century, that is 43.0 arcseconds per century — the residual, with no adjustable parameters. Einstein reportedly recognised the match as decisive before the eclipse expeditions. The effect is a geodesic phenomenon: in curved spacetime the radial oscillation and angular revolution of an orbit have slightly different periods, so the ellipse precesses. Earth gets the same effect at 3.8 arcseconds per century; the binary pulsar of later sprints shows periastron advance of degrees per year, the strong-field version of the same geometry.

## The Shapiro delay

Light passing near a mass takes longer, in coordinate time, than flat-space travel over the same coordinate distance — not because local light speed changes, but because the geometry along the path is curved. For a signal passing the Sun with impact parameter b, travelling between distances r_1 and r_2 much larger than b, the round-trip excess delay is approximately

$$ Δt ≈ (4GM/c³) ln(4 r_1 r_2/b²) $$

For a radar signal from Earth to a planet on the far side of the Sun, grazing the limb, 4GM_sun/c³ ≈ 19.7 μs and the logarithm is about 12, giving Δt ≈ 240 μs round trip. Irwin Shapiro proposed the test in 1964; radar ranging to Mercury and Venus, then spacecraft transponders, confirmed it, culminating in the Cassini measurement of γ during solar conjunction in 2002. The delay and the deflection are two readings of the same null geodesics: bent paths and delayed arrivals, both fixed by the metric.

## Clocks, geodesy, and the everyday weak field

Weak-field geometry is also engineering. Satellite navigation clocks require the combined special- and general-relativistic rate correction of about +38.5 μs per day for GPS-altitude orbits; uncorrected, positions would drift by kilometres per day. Optical atomic clocks now resolve fractional rate differences of 10⁻¹⁸, corresponding to height differences of about a centimetre through Δf/f = g Δh/c²: a 1 m height difference gives 1.09 × 10⁻¹⁶, about 9.4 ns per day. Geodesy is becoming relativistic chronometry — measuring height by measuring time — a direct application of g_tt. Lunar laser ranging tracks the Moon's orbit to millimetres and tests the equivalence principle and weak-field dynamics simultaneously. None of this requires strong fields; it requires taking small curvature seriously with precise instruments.

The classical tests together — redshift, deflection, perihelion, delay — probe different combinations of metric coefficients, which is their collective strength. A theory could mimic one and fail another; general relativity passes all with the single γ = 1 geometry. What weak-field tests cannot do is verify the strong-field regime: neutron stars, black-hole horizons, and gravitational waves test curvature where GM/rc² approaches unity and the linearised metric fails. Those belong to the following sprints, as do the field equations explaining why the metric near a mass is Schwarzschild rather than something else. This sprint has taken geometry as given and derived motion and light propagation from it; the dynamics of geometry itself is next.

> **Misconception:** Weak-field effects are negligible because GM/rc² is tiny in the solar system, so Newtonian gravity plus small corrections is "basically" the truth and geometry is an optional reinterpretation. The corrections are measured to five decimal places, accumulate without bound over orbits and baselines, and are load-bearing in navigation and timekeeping. A related error: Mercury's 43 arcseconds per century is the whole perihelion motion. It is the small residual after Newtonian perturbations are subtracted from about 5600 arcseconds per century; the test's power lies in predicting the residual exactly with no free parameters.

## Worked examples

**Example 1 — Mercury's advance assembled.** Per orbit Δφ ≈ 5.02 × 10⁻⁷ rad = 5.02 × 10⁻⁷ × 206265 ≈ 0.104 arcseconds. Orbital period 88.0 days gives 36525/88.0 ≈ 415 orbits per century. Total ≈ 415 × 0.104 ≈ 43.0 arcseconds per century. Compare the Newtonian planetary perturbation contribution, about 531 arcseconds per century, and frame precession about 5026: the relativistic term is under 1 percent of the total motion, extracted by careful bookkeeping over centuries of observations.

**Example 2 — Shapiro delay for a grazing signal.** Earth to a distant spacecraft and back, signal grazing the Sun: r_1 = 1.496 × 10¹¹ m, r_2 = 2.28 × 10¹¹ m (Mars-like distance), b = 6.96 × 10⁸ m. The logarithm: ln(4 × 1.496 × 10¹¹ × 2.28 × 10¹¹/(6.96 × 10⁸)²) = ln(1.365 × 10²³/4.85 × 10¹⁷) = ln(2.82 × 10⁵) ≈ 12.55. Delay = 19.7 μs × 12.55 ≈ 247 μs round trip. Ranging systems time signals to nanoseconds, so this is an enormous, easily resolved effect; the challenge is modelling plasma delays in the solar corona, which are frequency-dependent while the geometric delay is not.

**Example 3 — Height from clock rate.** Two optical clocks differ in height by Δh = 0.30 m. Fractional rate difference = g Δh/c² = 9.81 × 0.30/9.0 × 10¹⁶ ≈ 3.27 × 10⁻¹⁷. Over one day the higher clock gains 3.27 × 10⁻¹⁷ × 86400 ≈ 2.8 × 10⁻¹² s, about 2.8 picoseconds. Clocks with 10⁻¹⁸ fractional stability resolve this in hours of averaging: tabletop height differences are now chronometric observables, weak-field geometry in the laboratory.

## Exercises

1. Compute the relativistic perihelion advance per century for Earth (a = 1.496 × 10¹¹ m, e = 0.0167, period 1 year) around the Sun.
2. Using Δt ≈ (4GM/c³) ln(4 r_1 r_2/b²), estimate the round-trip Shapiro delay for a signal from Earth (r_1 = 1.496 × 10¹¹ m) to Mercury at superior conjunction (r_2 = 5.79 × 10¹⁰ m), grazing the Sun (b = 6.96 × 10⁸ m).
3. If γ were 0.99998 instead of 1, by how many arcseconds would solar-limb deflection differ from 1.75 arcseconds? Compare with 1919 measurement precision (about 0.1 arcseconds) and modern precision.
4. A clock is raised 1.0 km. Find the fractional rate change and the gain per day in nanoseconds, ignoring temperature and motion effects.
5. Satellite clocks at GPS altitude gain a net 38.5 μs per day relative to ground clocks. If uncorrected, what ranging error accumulates per day (error = c × time error)? Why does this force relativistic modelling in navigation?
6. List the four classical tests, state which metric coefficient or combination each probes, and give one modern precision figure or application for each.

### Solutions

1. Δφ per orbit = 6πGM/(a(1 − e²)c²) = 6π × 1.327 × 10²⁰/(1.496 × 10¹¹ × 0.99972 × 9.0 × 10¹⁶) ≈ 1.86 × 10⁻⁷ rad ≈ 0.0384 arcseconds. One orbit per year gives about 3.84 arcseconds per century.
2. Logarithm: ln(4 × 1.496 × 10¹¹ × 5.79 × 10¹⁰/4.85 × 10¹⁷) = ln(3.46 × 10²²/4.85 × 10¹⁷) = ln(7.14 × 10⁴) ≈ 11.18. Delay ≈ 19.7 × 11.18 ≈ 220 μs round trip.
3. Deflection scales as (1 + γ)/2: fractional change = Δγ/2 = −2 × 10⁻⁵/2 = −1 × 10⁻⁵. Difference = 1.75 × 10⁻⁵ arcseconds, about 18 microarcseconds. Far below 1919 precision, which distinguished γ = 0 from γ = 1; modern radio interferometry and Cassini-class ranging resolve microarcsecond-equivalent effects, hence the 2 × 10⁻⁵ bound on γ.
4. Fractional change = g Δh/c² = 9.81 × 1000/9.0 × 10¹⁶ ≈ 1.09 × 10⁻¹³. Gain per day = 1.09 × 10⁻¹³ × 86400 ≈ 9.4 × 10⁻⁹ s, about 9.4 ns per day.
5. Ranging error = 3.00 × 10⁸ × 38.5 × 10⁻⁶ ≈ 11,550 m per day, about 11.6 km per day. Navigation fixes positions from signal travel times, so clock-rate errors map directly into position errors; relativistic rate modelling is not optional refinement but a condition of the system working at all.
6. Redshift: g_tt alone; optical clocks resolve centimetre height differences. Deflection: g_tt and g_rr equally, i.e. (1 + γ); radio interferometry to about 10⁻⁴ of the solar value. Perihelion advance: geodesic motion in the full weak-field metric; Mercury residual 43.0 arcseconds per century, binary-pulsar periastron degrees per year. Shapiro delay: null geodesics, (1 + γ); Cassini bound γ = 1 within about 2 × 10⁻⁵.

## Essay prompts

1. "The classical tests probe different combinations of metric coefficients, which is their collective strength." Develop this claim test by test, explaining what each would show if spatial curvature were absent (γ = 0) and why no single test, however precise, would settle the theory alone.
2. This sprint took the metric as given and derived motion from it. State precisely what remains unexplained — what determines the metric near a mass, how curvature is sourced, how it propagates — and why weak-field success does not by itself validate the strong-field regime.
