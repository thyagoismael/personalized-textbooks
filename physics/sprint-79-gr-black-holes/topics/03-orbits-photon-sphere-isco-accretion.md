# Topic 3 — Orbits Around Black Holes: Photon Sphere, ISCO, and Accretion

Newtonian gravity allows a stable circular orbit at any radius: go closer, orbit faster, without limit. General relativity removes that freedom. Around a black hole there is a radius where light itself can orbit, a closer region where circular orbits exist but are unstable, and an innermost stable circular orbit — the ISCO — inside which matter plunges. These radii organise everything we observe: the inner edge of accretion disks, the efficiency with which black holes convert infalling mass into light, the size of the black hole shadow, and the highest orbital frequencies of gas spiralling in. This topic derives the key radii for a non-rotating black hole and follows the consequences for accretion, the process that makes black holes the most luminous objects in the universe.

## Effective potential and circular orbits

For a test particle orbiting a Schwarzschild black hole, energy and angular momentum are conserved, and the radial motion can be described by an effective potential. For a particle of mass m with angular momentum per unit mass l, the effective potential energy per unit mass is

$$ V_eff(r) = −GM/r + l²/(2r²) − GMl²/(c²r³) $$

The first two terms are Newtonian: gravitational attraction and the centrifugal barrier. The third term, smaller by a factor of order r_s/r, is the relativistic correction, and it is attractive. Far away it is negligible and the familiar picture holds: the centrifugal barrier rises steeply at small r and prevents infall. Close in, the −1/r³ term overwhelms the +1/r² barrier, the potential turns over and plunges to −∞ at the horizon, and no barrier remains. Circular orbits sit at extrema of V_eff; stability requires a minimum. As l decreases, the minimum and the neighbouring maximum approach each other and merge at a critical radius. That merger defines the ISCO.

For a Schwarzschild black hole the result is clean:

$$ r_ISCO = 6GM/c² = 3r_s $$

Inside 3r_s, no stable circular orbit exists for massive particles. Gas spiralling inward through an accretion disk can orbit stably down to the ISCO, then plunges through the remaining distance to the horizon in roughly an orbital time, radiating comparatively little on the way because the plunge is fast.

## The photon sphere

Light has no rest mass, but it follows the same geometry, with an effective potential proportional to (1 − r_s/r)/r². This potential has a maximum where its derivative vanishes, at

$$ r_ph = 3GM/c² = 1.5r_s $$

the **photon sphere**. A light ray aimed exactly tangentially there can circle the black hole, but the orbit is unstable: the slightest perturbation sends the ray either out to infinity or down through the horizon. The photon sphere matters observationally because it sets the capture cross-section for light. A ray arriving from far away with impact parameter b (its perpendicular distance from the centre if it travelled straight) is captured if b is less than a critical value,

$$ b_c = 3√3 GM/c² ≈ 2.60r_s $$

and escapes, deflected, if b is larger. The black hole therefore presents a target for light considerably bigger than its horizon: the capture area πb_c² is 6.75 times πr_s². The dark shadow imaged by the Event Horizon Telescope (Topic 8) has radius b_c, not r_s — the shadow is the photon sphere's doing.

Orbital speeds near these radii are extreme. A particle at the ISCO moves, as measured by a local stationary observer, at c/2. Its orbital period as timed from far away is P = 2π × 6^(3/2) GM/c³. For a 10 M_sun black hole that is about 4.5 ms, a frequency of about 220 Hz. For Sagittarius A∗ the ISCO period is about 33 minutes. Gas at the ISCO of a stellar-mass black hole orbits hundreds of times per second, which is why X-ray variability from accreting black holes flickers on millisecond timescales.

## Accretion disks and efficiency

Gas falling toward a black hole almost always carries angular momentum, so it settles into a rotating accretion disk and spirals slowly inward, losing angular momentum through friction-like processes — in practice, magnetic turbulence — and heating as gravitational potential energy becomes thermal energy, then radiation. The total energy radiated per unit mass between infinity and the ISCO is fixed by the orbit energy at the ISCO. A particle in a circular orbit at the ISCO has total energy (including rest energy) √(8/9) mc² ≈ 0.943mc², so about 5.7 percent of its rest mass has been radiated away:

$$ η_Schwarzschild = 1 − √(8/9) ≈ 0.057 $$

Compare hydrogen fusion, which converts about 0.7 percent of mass to energy. Accretion onto a non-rotating black hole is roughly eight times more efficient than fusion, and onto a rapidly spinning black hole it can reach over 40 percent (Topic 4). This is why quasars — supermassive black holes accreting gas — can outshine entire galaxies from a region light-days across, and why accretion powered the bright phase of galaxy growth.

There is a ceiling on steady luminosity. Radiation pushing outward on electrons (coupled to protons) balances gravity pulling inward at the Eddington luminosity,

$$ L_Edd ≈ 1.26 × 10³¹ W × (M/M_sun) $$

For Sagittarius A∗, L_Edd ≈ 5.4 × 10³⁷ W, yet its actual luminosity is around 10²⁹ W, eight orders of magnitude below the limit: our own black hole is starving. A quasar radiating 10⁴⁰ W needs a mass of at least about 8 × 10⁸ M_sun if it shines at or below the Eddington limit, which is how astronomers first knew quasars required billion-solar-mass black holes.

## Jets and the plunging region

Many accreting black holes launch narrow jets of plasma at near light speed along the rotation axis, extending thousands of light-years in the case of M87. Jets are powered by magnetic fields threading the disk and, for spinning holes, by extraction of rotational energy. Between the ISCO and the horizon lies the plunging region: matter there is in near-free-fall, density drops, and although it still radiates, its contribution is usually smaller than the disk's. Measuring where the disk's thermal emission cuts off — the inner edge — is one way astronomers estimate black hole spin, because spin moves the ISCO.

> **Misconception:** Matter orbits a black hole just as planets orbit the Sun, only faster, and the disk extends right down to the horizon. In reality the ISCO imposes a hard inner edge to stable orbiting at 3r_s for a non-rotating hole; inside it, matter plunges. A related error is imagining the photon sphere as a glowing shell of trapped light that should be visible as a bright surface. The photon orbits are unstable, so light does not accumulate there; instead the photon sphere defines the shadow's edge, with a thin bright ring of rays that looped around before escaping.

## Worked examples

**Example 1 — ISCO and photon sphere for Sagittarius A∗.** With M = 4.3 × 10⁶ M_sun, r_s ≈ 1.27 × 10⁷ km. The photon sphere sits at 1.5r_s ≈ 1.9 × 10⁷ km and the ISCO at 3r_s ≈ 3.8 × 10⁷ km, about a quarter of an astronomical unit. The ISCO orbital period, scaling from 4.5 ms at 10 M_sun by the mass ratio 4.3 × 10⁵, is about 1950 s, roughly 33 minutes. Flares from gas near Sagittarius A∗ indeed vary on tens-of-minutes timescales.

**Example 2 — Accretion luminosity.** Gas accretes onto a 10 M_sun black hole at 10⁻⁸ M_sun per year. The mass flow is Ṁ = 10⁻⁸ × 1.99 × 10³⁰/(3.16 × 10⁷) ≈ 6.3 × 10¹⁴ kg/s. At efficiency η = 0.057, the luminosity is L = ηṀc² ≈ 0.057 × 6.3 × 10¹⁴ × 9.00 × 10¹⁶ ≈ 3.2 × 10³⁰ W, about 8400 times the Sun's luminosity, emitted mostly as X-rays because the small disk is hot. The Eddington limit for this mass is 1.26 × 10³² W, so the flow is at a few percent of Eddington.

**Example 3 — Shadow size versus horizon.** For M87∗, r_s ≈ 1.9 × 10¹⁰ km, so the shadow radius is b_c ≈ 2.60r_s ≈ 5.0 × 10¹⁰ km and the shadow diameter about 1.0 × 10¹¹ km, roughly 670 AU. At M87's distance of 16.8 Mpc, this subtends about 40 microarcseconds — matching the ring diameter of about 42 microarcseconds measured by the Event Horizon Telescope. The agreement is a direct check of the photon-sphere calculation.

## Exercises

1. For a 20 M_sun black hole, compute r_s, the photon-sphere radius, the ISCO radius, and the shadow radius b_c, all in km.
2. Compute the ISCO orbital period and frequency for a 20 M_sun black hole, scaling from 4.5 ms at 10 M_sun.
3. How much mass must a quasar of luminosity 10³⁹ W accrete per year at efficiency 0.057? Give the answer in M_sun per year.
4. What minimum black hole mass can sustain a luminosity of 10³⁹ W at the Eddington limit?
5. The capture cross-section for light is πb_c². Compare it with the horizon area 4πr_s²: which is larger, and by what factor?
6. Explain, using the effective potential, why stable circular orbits cease to exist below the ISCO, and why Newtonian gravity has no such limit.

### Solutions

1. r_s = 20 × 2.95 = 59 km. Photon sphere: 1.5 × 59 ≈ 88.5 km. ISCO: 3 × 59 = 177 km. Shadow radius: 2.60 × 59 ≈ 153 km.
2. Period scales linearly with mass: 4.5 ms × 2 = 9.0 ms, so the frequency is about 110 Hz. Heavier black holes have slower inner orbits.
3. Ṁ = L/(ηc²) = 10³⁹/(0.057 × 9.00 × 10¹⁶) ≈ 1.95 × 10²³ kg/s. Per year: 1.95 × 10²³ × 3.16 × 10⁷ ≈ 6.2 × 10³⁰ kg ≈ 3.1 M_sun per year. A bright quasar consumes a few Suns per year.
4. M_min = 10³⁹/(1.26 × 10³¹) ≈ 7.9 × 10⁷ M_sun. Sustained quasar luminosities demand supermassive black holes.
5. πb_c² = π(2.60r_s)² ≈ 6.75πr_s², while the horizon area is 4πr_s². The capture cross-section is larger, by a factor 6.75/4 ≈ 1.7. Light bending makes the black hole a bigger target than its surface area suggests.
6. The relativistic −GMl²/(c²r³) term makes V_eff turn over at small r instead of rising forever. Stable orbits are minima of V_eff; below the ISCO the minimum and maximum merge and vanish, leaving only a slope toward the horizon. Newtonian V_eff has only −GM/r + l²/(2r²), whose centrifugal barrier always wins at small enough r, guaranteeing a minimum at some radius for any l.

## Essay prompts

1. Accretion is often called the most efficient known way to convert mass into energy. Justify this quantitatively against fusion, explain where the radiated energy comes from in terms of orbital energy, and state what limits the luminosity.
2. The photon sphere is unstable and invisible as a surface, yet it determines the size of the black hole shadow. Explain how an unstable orbit can produce a sharp observational feature.
