# 2. Reduction to the One-Body Problem and Reduced Mass

Earth does not orbit a fixed Sun. Earth and Sun both orbit their common centre of mass, which Jupiter alone displaces about 743,000 km from the Sun's centre — just outside the Sun's surface, since its radius is 696,000 km. Astronomers detect exoplanets precisely by watching the star wobble. So the fixed-centre picture of Topic 1 is an approximation. The good news: the exact two-body problem reduces, with no approximation, to the one-body problem you already know, plus a centre of mass drifting at constant velocity. The price is one new quantity, the reduced mass, and remembering which mass goes where.

This reduction is one of the most useful moves in mechanics. It works for Earth–Moon, binary stars, a hydrogen atom (proton plus electron), two colliding carts with a spring between them, and a spacecraft near an asteroid. Whenever two bodies interact only with each other through a force depending on their separation, do this reduction first and argue later.

## The reduction

Two masses m₁ and m₂ at positions r₁ and r₂ interact through a potential U that depends only on the separation vector r = r₁ − r₂ (relative position), with r = |r|. Gravity: U = −G m₁ m₂/r. Coulomb: U = k q₁ q₂/r. Spring: U = (1/2) k (r − r₀)² in the simplest model.

Define the **centre of mass** (COM) position R = (m₁ r₁ + m₂ r₂)/(m₁ + m₂) and total mass M_total = m₁ + m₂. Newton's equations for the two bodies, added together, give M_total R-double-dot = external force. With no external force, R moves at constant velocity: the COM drifts uniformly forever. That part of the motion is trivial and carries no interaction physics.

Subtracting the equations instead gives the relative motion. The result is a single fictitious particle: mass equal to the **reduced mass**

$$mu_red = m₁ m₂ / (m₁ + m₂)$$

moving at position r relative to a fixed centre, under the same force law F = f(r) r-hat. (Warning on notation: this sprint also uses mu for GM of a central body, as in mu_E. Reduced mass will always be written mu_red here to keep them apart. Many textbooks use mu for reduced mass and GM spelled out; check any book's convention before copying formulas.)

The kinetic energy splits cleanly: total KE = (1/2) M_total V_COM² + (1/2) mu_red v_rel², where v_rel = dr/dt is the relative velocity. Total angular momentum about the COM is L = mu_red r × v_rel. So every Topic 1 result applies to the relative motion with m replaced by mu_red: L conserved, planar relative motion, h_rel = r² θ-dot conserved per unit reduced mass. Once r(t) is solved, the individual positions follow from r₁ = R + (m₂/M_total) r and r₂ = R − (m₁/M_total) r. Each body traces a scaled copy of the relative orbit, on opposite sides of the COM, with sizes inversely proportional to their masses. The heavier body moves less. That is the wobble.

Limits worth memorising. If m₂ is much smaller than m₁, mu_red ≈ m₂ (1 − m₂/m₁), nearly m₂, and the heavy body is nearly fixed: Topic 1 recovered. If m₁ = m₂ = m, mu_red = m/2. Reduced mass is always smaller than either mass; it is half the harmonic mean. In the relative equation for gravity, mu_red cancels against the m₁m₂ in the force, leaving r-double-dot = −G(m₁ + m₂) r-hat/r². So Kepler's third law for the relative orbit reads T² = 4π² a³/(G(m₁ + m₂)): the sum of masses, not just the central one. That correction is how binary-star masses are weighed.

## Worked check 1: Earth–Moon

m_E = 5.97×10²⁴ kg, m_Moon = 7.35×10²² kg, separation 3.84×10⁸ m. Reduced mass mu_red = (5.97×10²⁴ × 7.35×10²²)/(6.04×10²⁴) ≈ 7.26×10²² kg, about 1.2% less than the Moon's mass. The COM sits at distance (m_Moon/M_total) × separation from Earth's centre: (7.35×10²²/6.04×10²⁴) × 3.84×10⁸ ≈ 4670 km from Earth's centre, inside Earth (radius 6370 km) but well off-centre. Earth circles that point monthly at speed (m_Moon/M_total) × relative speed ≈ 0.0122 × 1023 m/s ≈ 12.5 m/s. Small, but real, and the same effect scaled up is how exoplanets are found. Period check with total mass: T = 2π√(a³/(G M_total)) = 2π√((3.84×10⁸)³/(6.674×10⁻¹¹ × 6.04×10²⁴)) ≈ 2.36×10⁶ s ≈ 27.3 days. Correct. Using Earth mass alone gives 27.5 days, a 0.6% error — visible in precise work, invisible in rough estimates. Knowing which regime you are in is the skill.

## Worked check 2: hydrogen and equal binaries

Hydrogen: electron mass m_e, proton mass 1836 m_e. mu_red = m_e × 1836/1837 ≈ 0.99946 m_e. Atomic energy levels scale with mu_red, so hydrogen's spectrum is shifted by about 0.05% from the infinite-proton-mass value — measured easily, and historically part of how the proton-electron mass ratio was pinned down. Deuterium (proton plus neutron, about 3672 m_e) has mu_red ≈ 0.99973 m_e, giving slightly different spectral lines; that tiny shift is how deuterium was discovered spectroscopically in 1931. Reduced mass is not pedantry; it is a discovery tool.

Equal binary stars, each 1 solar mass (1.989×10³⁰ kg), separation a = 1 AU = 1.496×10¹¹ m for the relative orbit. mu_red = 0.5 solar masses. Period from T² = 4π² a³/(G × 2 solar masses): T ≈ 0.707 years ≈ 258 days. Each star orbits the midpoint at radius 0.5 AU with that same period. Check the naive fixed-centre estimate: treating one star as fixed gives T = 1.00 year, wrong by 41%. When masses are comparable, the reduction is mandatory, not a refinement.

> **Misconception:** "Reduced mass is a fudge factor, and the lighter body orbits the heavier one." Both halves fail. The reduction is exact for two bodies with a separation-dependent force and no external forces; no approximation enters. And neither body orbits the other: both orbit the COM, tracing scaled copies of the relative orbit. "Moon orbits Earth" is shorthand that hides Earth's 4670 km monthly circuit. The shorthand is fine for tides and calendars; it is wrong for precision ephemerides, exoplanet detection, and binary-star masses.

Scope limits, stated plainly: three bodies do not reduce this way (no general closed-form solution; numerical integration or perturbation theory instead). External forces — Sun pulling on Earth–Moon — break exact COM drift and exact relative-motion separation, though if the external field is nearly uniform across the pair, the COM falls freely and relative motion is nearly unaffected; the residual is the tidal effect. Topic 8 and later sprints meet these limits again.

## Exercises

1. Compute mu_red for (a) m₁ = m₂ = 4.0 kg; (b) m₁ = 100 kg, m₂ = 1.0 kg; (c) m₁ = 3.0 kg, m₂ = 6.0 kg. In each case compare with the smaller mass.
2. Two stars of masses 2.0 and 1.0 solar masses have relative semi-major axis a = 3.0 AU. Find the period in years using T² = a³/(M_total in solar masses). Find each star's distance from the COM at separation 3.0 AU.
3. Earth–Sun COM distance from the Sun's centre: use m_E/M_Sun = 3.0×10⁻⁶ and 1 AU = 1.496×10¹¹ m. Compare with the solar radius 6.96×10⁸ m.
4. A spacecraft of 1000 kg near an asteroid of 1.0×10¹² kg: compute mu_red and state whether the fixed-asteroid approximation is justified, with a number.
5. Positronium is an electron bound to a positron (equal masses). Its energy levels scale with mu_red. By what factor do its levels differ from hydrogen's, approximately? (Hydrogen mu_red ≈ m_e.)
6. Two carts, 2.0 kg and 3.0 kg, connected by a spring, slide frictionlessly. COM speed is 1.0 m/s; relative speed at some instant is 2.0 m/s. Compute total kinetic energy via the split formula.
7. Show that mu_red is always less than the smaller of m₁, m₂. Hint: write 1/mu_red = 1/m₁ + 1/m₂.
8. Jupiter mass is about 1/1047 of the Sun's, orbital radius 5.20 AU. Estimate the Sun's displacement from the Sun–Jupiter COM and its wobble speed, given Jupiter's orbital speed 13.1 km/s.

## Solutions

1. (a) mu_red = 16/8 = 2.0 kg, half of either. (b) mu_red = 100/101 ≈ 0.990 kg, 1% below the smaller mass. (c) mu_red = 18/9 = 2.0 kg, two-thirds of the smaller mass (3.0 kg).
2. M_total = 3.0 solar masses. T² = 27/3.0 = 9.0, T = 3.0 years. COM distances: heavier star (1.0/3.0) × 3.0 = 1.0 AU; lighter star (2.0/3.0) × 3.0 = 2.0 AU, opposite sides.
3. Distance = 3.0×10⁻⁶ × 1.496×10¹¹ ≈ 4.49×10⁵ m = 449 km. Wait — check: 1.496×10¹¹ × 3×10⁻⁶ = 4.49×10⁵ m, only 449 km, far inside the Sun. (The introduction's 449,000 km figure includes Jupiter and the other planets; Earth alone displaces the Sun by just 449 km. Jupiter dominates the solar wobble, as Exercise 8 shows.) Ratio to solar radius: 4.49×10⁵/6.96×10⁸ ≈ 0.00065. Utterly negligible for Earth alone.
4. mu_red = (1000 × 1.0×10¹²)/(1.0×10¹² + 1000) ≈ 1000 × (1 − 10⁻⁹) kg. Fixed-asteroid approximation is exact to one part in 10⁹. Justified.
5. mu_red = m_e/2, so levels are about half hydrogen's (binding energy about 6.8 eV instead of 13.6 eV). Equal masses make reduced mass a factor-of-two effect, not a correction.
6. M_total = 5.0 kg, mu_red = 6.0/5.0 = 1.2 kg. KE = (1/2)(5.0)(1.0)² + (1/2)(1.2)(2.0)² = 2.5 + 2.4 = 4.9 J.
7. 1/mu_red = 1/m₁ + 1/m₂ is greater than 1/m₁ and greater than 1/m₂, so mu_red is smaller than both m₁ and m₂.
8. Displacement ≈ (1/1047) × 5.20 AU ≈ 0.00497 AU ≈ 7.43×10⁸ m, slightly more than one solar radius (6.96×10⁸ m) — the Sun–Jupiter COM sits just outside the Sun's surface. Wobble speed ≈ 13.1 km/s / 1047 ≈ 12.5 m/s. That 12.5 m/s stellar wobble is the scale radial-velocity exoplanet searches measure; modern spectrographs reach below 1 m/s.

## Essay prompts

1. Explain why the two-body reduction is exact while the three-body problem has no general closed-form solution. What changes when a third body is added, in terms of conserved quantities and separability?
2. An astronomer measures a star wobbling with period 4.0 years and wobble speed 15 m/s, and claims a Jupiter-like planet. Explain the chain of reasoning from wobble to planet mass, and name what cannot be determined from radial velocity alone (the inclination problem).
3. "The Moon orbits the Earth" — defend this sentence for a calendar maker and attack it for a precision-navigation engineer. Use the 4670 km COM figure and the period correction.

## Summary

Two bodies interacting through a separation-dependent force split exactly into uniform COM drift plus relative motion of a fictitious particle of reduced mass mu_red = m₁m₂/(m₁+m₂) under the same central force. Energy and angular momentum split accordingly. Each body orbits the COM on a scaled copy of the relative orbit. Gravity's relative equation uses total mass: T² = 4π²a³/(G(m₁+m₂)).

What you can now do: compute mu_red, locate the COM, decide when the fixed-centre approximation is safe, and weigh binary systems from period and separation.

Forward link: Topic 3 takes the one-body relative problem and, using conserved h, collapses it to one dimension with an effective potential.
