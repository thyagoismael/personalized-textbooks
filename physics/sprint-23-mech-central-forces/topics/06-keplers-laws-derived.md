# 6. Kepler's Laws Derived

In PHYS-018 Kepler's laws were stated as empirical facts and used. Now you own the machinery to prove them: central force (Topic 1), reduction (Topic 2), effective potential (Topic 3), energy classification (Topic 4), orbit equation (Topic 5). This topic assembles the proof, states each law with its exact domain and corrections, and shows where the laws bend in the real Solar System. The point is not ceremony. Knowing which assumption each law rests on tells you when to trust it for a satellite, a binary star, or an exoplanet, and when to reach for numerical integration instead.

Historical frame, one paragraph. Kepler published the first two laws in 1609 and the third in 1619, from Tycho Brahe's planetary positions, decades before Newton's Principia (1687). He had patterns without mechanism. Newton showed the patterns follow from universal gravitation plus laws of motion, and in doing so generalised them: ellipses became conics, the Sun's mass became total mass, planets became any two bodies. A derived law is stronger than a fitted law because its failure modes are visible in its assumptions.

## The three laws as theorems

**First law.** Bound two-body motion under inverse-square attraction is an ellipse with the centre of force (strictly, the COM for relative motion; each body ellipses about the COM) at one focus. Proof: Topic 5, r = p/(1 + e cos θ) with e < 1 from epsilon < 0. Generalisation Kepler did not have: epsilon at least 0 gives parabola or hyperbola. Correction: third bodies and non-spherical mass distributions make the ellipse precess and breathe; the instantaneous ("osculating") ellipse changes slowly. Osculating elements are how real orbits are catalogued: at each instant, the conic the body would follow if perturbations switched off.

**Second law.** The radius line sweeps equal areas in equal times: dA/dt = h/2, constant. Proof: Topic 1; this holds for ANY central force, not only inverse-square. It is angular momentum conservation in geometric dress. Correction: none within central-force physics; it fails exactly when torque appears (drag, thrust, third body, oblateness). Note the law is about area rate, not speed: speed varies, area rate does not.

**Third law.** T² = 4π² a³/(G(m₁+m₂)). Proof sketch, two routes. Route one, circular case plus vis-viva generality: for a circle, mu/r² = v²/r and v = 2π r/T give T² = 4π² r³/mu directly; the ellipse result replaces r with a, shown by integrating dA/dt = h/2 over the ellipse area π a b with b = a√(1−e²) and h = √(mu p) = √(mu a(1−e²)): T = area/(h/2) = 2π a b/h = 2π a²√(1−e²)/√(mu a(1−e²)) = 2π√(a³/mu). The e dependence cancels — that cancellation is the content of the law. Route two, dimensional: T can depend only on a and mu, [mu] = m³/s² forces T proportional to √(a³/mu); the 2π needs the real calculation above. Correction: mu = G(m₁+m₂), not GM alone (Topic 2). In solar units T² = a³ only approximately, only around the Sun, only neglecting planet mass.

## Worked check 1: weighing a binary and an exoplanet system

Binary stars, relative a = 3.0 AU, period measured T = 3.0 years. Total mass from T² = a³/M_total (solar units): M_total = a³/T² = 27/9 = 3.0 solar masses. If spectroscopy gives mass ratio 2:1, masses are 2.0 and 1.0 solar masses. No scale touches a star; Kepler's third law plus geometry is the scale. Every stellar mass in astronomy traces back to this.

Exoplanet transiting every 10.0 days around a Sun-like star: T = 0.0274 years, a = T^(2/3) ≈ 0.091 AU (PHYS-018). Add the correction: planet mass even Jupiter's (0.001 solar) changes M_total by 0.1%, a by 0.03% — negligible. Around a low-mass star or for a massive companion, include it. Judging correction size before computing is the professional habit this sprint is building.

## Worked check 2: Earth–Moon period with and without correction

a = 3.84×10⁸ m. With M_total = 6.04×10²⁴ kg: T = 2π√(a³/(G M_total)) ≈ 27.3 days (Topic 2). With Earth alone, 5.97×10²⁴ kg: T scales as 1/√M, ratio √(6.04/5.97) ≈ 1.0058, T ≈ 27.5 days. Difference 0.16 days, about 3.8 hours per month. A calendar built on the uncorrected value drifts visibly within a year. Meanwhile the Sun's perturbation on the Moon is larger still over long times; the real lunar orbit precesses with an 18.6-year cycle. Kepler gives the skeleton; perturbations dress it.

Real-world deviations, catalogued: Mercury perihelion precession (planetary perturbations plus general relativity, Topic 5). Moon: solar perturbation. Artificial satellites: oblateness J2 precession, drag decay, lunisolar perturbations — orbit determination software integrates numerically with force models; Keplerian elements are the reporting format, not the propagator, for precision work. Comets: outgassing thrust near perihelion, non-gravitational forces shifting periods by days.

> **Misconception:** "Kepler's laws are exact laws of nature, so deviations mean the data or the theory of gravity is wrong." Kepler's laws are exact theorems of an idealised model: two point masses, inverse-square force, nothing else. Deviations measure how the real system departs from that model, and are usually information, not refutation — Mercury's residual precession being the exception that did point to new physics (general relativity) after all Newtonian perturbations were accounted. The skill is ordering: model, corrections by size, then claim anomaly.

## Exercises

1. Mars a = 1.524 AU. Period from T² = a³. Then state two corrections and their rough size for Mars.
2. Derive T = 2π√(a³/mu) from area law: T = (π a b)/(h/2) with b = a√(1−e²), h = √(mu a(1−e²)). Show e cancels.
3. A satellite has a = 26,560 km (GPS-like). Compute period in hours. Why is a half-sidereal-day period useful for navigation?
4. Two equal stars, each 1.5 solar masses, relative a = 2.0 AU. Find period and each star's orbital radius about the COM.
5. Halley's comet a = 17.8 AU, e = 0.967. Verify period, and compute fraction of period spent beyond r = 10 AU qualitatively: use area law reasoning, no integration — explain why most time is spent far out. (Estimate acceptable.)
6. An asteroid period is 4.69 years. Find a. If its e = 0.30, find perihelion and aphelion.
7. State which Kepler law fails first, and how, for (a) a satellite with strong drag; (b) a planet in a tight binary star system; (c) a charged dust grain near a magnetised planet.
8. Earth a = 1 AU, T = 1 year defines solar units. A planet around a 4-solar-mass star has a = 4 AU. Find T. Then find a for T = 1 year around that star.

## Solutions

1. T = 1.524^(3/2) ≈ 1.88 years. Corrections: Mars mass in M_total, ratio about 3×10⁻⁷, utterly negligible; perturbations from Jupiter and Earth, small periodic terms, arcminutes in position over years. General relativistic precession, far smaller than Mercury's. Kepler is excellent for Mars.
2. T = 2π a b/h = 2π a × a√(1−e²)/√(mu a(1−e²)) = 2π a²/√(mu a) = 2π√(a³/mu). The √(1−e²) factors cancel. Period depends on a alone.
3. T = 2π√((2.656×10⁷)³/3.984×10¹⁴) = 2π√(1.874×10²²/3.984×10¹⁴) = 2π√(4.703×10⁷) = 2π × 6858 ≈ 43,080 s ≈ 11.97 h, half a sidereal day. Ground tracks repeat daily, constellation geometry over a region repeats, simplifying coverage and receiver acquisition.
4. M_total = 3.0 solar masses. T² = a³/M_total = 8.0/3.0 = 2.667, T ≈ 1.63 years. Equal masses: each orbits at a/2 = 1.0 AU from COM.
5. T = 17.8^(3/2) ≈ 17.8 × 4.22 ≈ 75.1 years, matching the known roughly 76-year return (perturbations shift it). Area law: dA/dt constant, but far from Sun the radius is long and angular speed θ-dot = h/r² tiny; the comet spends most of its period crawling through the far arc. Quantitatively, time beyond 10 AU is the large majority, roughly 90% by Kepler-equation calculation; the qualitative point — equal areas, unequal times per angle — is what the law gives free.
6. a = 4.69^(2/3) ≈ 2.80 AU. r_p = a(1−e) = 1.96 AU; r_a = a(1+e) = 3.64 AU.
7. (a) Drag is non-central and dissipative: second law fails (h decreases), third law's a shrinks, orbit spirals; first law's fixed ellipse becomes a decaying spiral. (b) Third body torque and force: all three laws approximate; orbit precesses, may be unstable if too wide. (c) Lorentz force depends on velocity and field geometry, not central: angular momentum about planet not conserved, second law fails first conceptually.
8. T² = a³/M_total = 64/4 = 16, T = 4.0 years. For T = 1: a³ = M_total T² = 4, a ≈ 1.59 AU.

## Essay prompts

1. Kepler had patterns, Newton mechanism. Using the third law's mass correction as example, explain a measurement Newton-plus-Kepler enables that Kepler alone cannot, and why derived laws expose their own failure modes.
2. Osculating elements: explain to an engineer why satellite catalogues report Keplerian elements even though real orbits are not Keplerian, and what "epoch" means in that context.
3. Mercury's precession: reconstruct the logic by which a 43 arcsecond-per-century residual became evidence for general relativity rather than an unseen planet (Vulcan). What had to be computed first?

## Summary

Kepler derived: first law from Binet equation (conics, ellipse for bound), second from angular momentum conservation (any central force, dA/dt = h/2), third from area law plus ellipse geometry (T² = 4π²a³/(G(m₁+m₂)), e cancels). Corrections: total mass, perturbations, oblateness, drag, relativity — ordered by size before claiming anomaly.

What you can now do: prove each law from sprint machinery, apply third law to weigh systems, and state each law's domain.

Forward link: Topic 7 asks whether circular orbits — the minimum of u_eff — are stable, and for which force laws; Topic 8 leaves bound orbits for scattering.
