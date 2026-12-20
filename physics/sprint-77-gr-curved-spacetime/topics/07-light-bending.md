# Topic 7 — Light Bending and Gravitational Lensing

In 1919, during a total solar eclipse, astronomers photographed stars near the Sun's limb and found their apparent positions shifted outward by about 1.75 arcseconds, as Einstein's 1915 theory predicted and as no Newtonian account matched. The result made general relativity famous, and the phenomenon has since grown into an astronomical tool: galaxies bend light from more distant galaxies into arcs and rings, stars briefly magnify background stars as they pass in front of them, and the bending of radio waves by the Sun is measured routinely to parts in ten thousand. Light follows null geodesics; this topic computes the bending, explains the famous factor of two, and introduces gravitational lensing as applied geometry.

## The deflection formula

For a light ray passing a spherical mass M with impact parameter b — the distance of closest approach the ray would have had in flat space, essentially its minimum r for weak fields — the total change in direction is, to first order in GM/bc²,

$$ θ = 4GM/(bc²) $$

directed toward the mass, so the source appears displaced away from the mass. For a ray grazing the Sun, b = R_sun = 6.96 × 10⁸ m and GM_sun = 1.327 × 10²⁰ m³/s², giving θ = 4 × 1.327 × 10²⁰/(6.96 × 10⁸ × 9.0 × 10¹⁶) ≈ 8.48 × 10⁻⁶ rad ≈ 1.75 arcseconds. At twice the solar radius the deflection halves to 0.875 arcseconds; it falls as 1/b without cutoff, so even rays passing far from the Sun are bent measurably: at b = 1750 solar radii, roughly the whole sky as seen from Earth over a year, the deflection is still 1 milliarcsecond, within reach of modern astrometry, which must model solar bending for all precision star positions.

The formula's structure repays attention. The combination GM/bc² is the compactness at the distance of closest approach, and the coefficient 4 is the theory's fingerprint. A naive equivalence-principle or Newtonian-corpuscle calculation — light as particles falling with acceleration GM/r² while travelling at c — gives θ = 2GM/bc², exactly half. Einstein published the half value in 1911 from equivalence reasoning alone. The full theory doubles it because light, moving at c, responds equally to curvature of space and curvature of time, whereas slow bodies respond almost only to time curvature. In the Schwarzschild metric both changed coefficients, g_tt and g_rr, contribute; the elevator argument captures only g_tt. Light bending is therefore the cleanest evidence that space itself is curved, not merely clock rates.

## How the bending is derived, in outline

The calculation integrates the null geodesic equation in the Schwarzschild metric, using conserved energy and angular momentum from the metric's t and φ symmetry to reduce the path to an orbit equation for u = 1/r as a function of φ. To first order the solution is a straight line plus a small correction; the asymptotic direction change is 4GM/bc². The details belong to a fuller treatment, but the logic is the sprint's logic: metric given, geodesics computed, invariant prediction extracted. The prediction is achromatic — independent of wavelength — because geometry bends all null geodesics alike, unlike refraction in a medium. Radio, optical, and X-ray deflections agree, as they must if the cause is geometry rather than interaction with matter.

Strong fields break the first-order formula. As b approaches the critical value for capture, rays can loop around the mass at the photon sphere r = 1.5 r_s before escaping, and deflection grows without bound. Near a neutron star surface, GM/rc² ≈ 0.17, bending is tens of degrees and more than half the star's surface is visible at once, an effect included in modelling X-ray pulsar profiles. The weak-field formula is the first term of an expansion whose small parameter must be checked, as with every approximation in this sprint.

## Gravitational lensing

A mass between observer and source acts as a lens, but a strange one: deflection decreases with impact parameter, opposite to a glass lens, so there is no focal point, only a focal line, and images are distorted as well as displaced. For a point mass with perfect alignment, the image is a ring, the **Einstein ring**, of angular radius

$$ θ_E = √((4GM/c²) (D_ls/(D_l D_s))) $$

where D_l, D_s, D_ls are distances to lens, to source, and between them (angular-diameter distances in cosmology). For a galaxy of 10¹² solar masses midway to a source at 1000 Mpc (lens at 500 Mpc), θ_E ≈ 2.9 arcseconds, matching observed rings and arcs. Misalignment breaks the ring into multiple images — doubles and quadruples of quasars, giant arcs of background galaxies — whose positions and magnifications map the lensing mass, including dark matter that emits no light. Lensing is thus a weighing instrument for the invisible.

At stellar scale, **microlensing** occurs when a foreground star passes near the line of sight to a background star. The Einstein radius is of order a milliarcsecond — unresolvable as separate images — but the total magnification rises and falls characteristically as alignment improves and worsens, by a factor (u² + 2)/(u√(u² + 4)) for separation u in units of θ_E: about 1.34 at u = 1, 2.18 at u = 0.5, and 10 at u = 0.1. Surveys monitoring millions of stars use these brightening events to detect planets around the lensing star, which add brief extra bumps. Geometry, again, turned into instrumentation.

## Bending as a precision test

Modern measurements far exceed the 1919 eclipse precision. Very-long-baseline radio interferometry measures solar deflection to about 10⁻⁴ of itself, and spacecraft radio links passing near the Sun measure the related Shapiro delay (Topic 8) to similar precision. These results are often summarised by a parameter γ measuring spatial curvature per unit mass: general relativity predicts γ = 1, the half-deflection theories correspond to γ = 0, and measurements give γ = 1 within about 2 × 10⁻⁵ from the Cassini spacecraft experiment. The factor of two that made Einstein famous is now a five-decimal-place constraint on any alternative theory of gravity.

> **Misconception:** Light bends because gravity pulls on photons as if they had mass, accelerating them sideways. Photons follow null geodesics — straightest paths — and locally always move at c in straight lines in freely falling frames; the bending is the global geometry those local straight lines compose. The Newtonian-corpuscle picture happens to give half the right answer for the wrong reason, and it cannot explain achromaticity or the full coefficient. A related error: lensing focuses light like a magnifying glass to a point. Deflection falling as 1/b gives a focal line, rings, and multiple images, not a focal point.

## Worked examples

**Example 1 — Deflection by Jupiter and Earth.** Jupiter: GM = 1.267 × 10¹⁷ m³/s², grazing b = 6.991 × 10⁷ m. θ = 4 × 1.267 × 10¹⁷/(6.991 × 10⁷ × 9.0 × 10¹⁶) = 5.07 × 10¹⁷/6.29 × 10²⁴ ≈ 8.06 × 10⁻⁸ rad ≈ 0.0166 arcseconds. Earth grazing: θ ≈ 2.78 × 10⁻⁹ rad ≈ 0.00057 arcseconds. Planetary bending is a precision-astrometry correction, not an eclipse observable; the Sun dominates because of its compactness at its limb.

**Example 2 — Einstein ring of a galaxy.** M = 10¹² M_sun = 1.989 × 10⁴² kg, D_l = D_ls = 500 Mpc = 1.543 × 10²⁵ m, D_s = 1000 Mpc. Then 4GM/c² = 4 × 6.674 × 10⁻¹¹ × 1.989 × 10⁴²/9.0 × 10¹⁶ ≈ 5.90 × 10¹⁵ m. The distance factor D_ls/(D_l D_s) = 1/(2 × 1.543 × 10²⁵) ≈ 3.24 × 10⁻²⁶ m⁻¹. Product ≈ 1.91 × 10⁻¹⁰, square root θ_E ≈ 1.38 × 10⁻⁵ rad ≈ 2.85 arcseconds. A ring a few arcseconds across: exactly the scale of observed galaxy-scale lenses.

**Example 3 — Microlensing magnification.** A background star's separation from perfect alignment shrinks from u = 1.0 to u = 0.20 Einstein radii. Magnification at u = 1.0: (1 + 2)/(1 × √5) = 3/2.236 ≈ 1.34. At u = 0.20: (0.04 + 2)/(0.20 × √4.04) = 2.04/(0.20 × 2.01) ≈ 5.07. The star brightens by a factor 5.07/1.34 ≈ 3.8 over the approach, then fades symmetrically — the signature surveys search for, with no colour change, distinguishing lensing from intrinsic variability.

## Exercises

1. Compute the deflection for a ray grazing a white dwarf (M = 2.0 × 10³⁰ kg, b = 5.8 × 10⁶ m) in arcseconds. Is the weak-field formula trustworthy here? (Check GM/bc².)
2. At what impact parameter, in solar radii, is solar deflection exactly 0.10 arcseconds?
3. A galaxy lens has θ_E = 1.0 arcsecond with D_l = D_ls = D_s/2 and D_s = 2000 Mpc (1 Mpc = 3.086 × 10²² m). Estimate the lens mass in solar masses.
4. Microlensing: find the magnification at u = 0.50 and u = 2.0, and the ratio.
5. Explain quantitatively why the equivalence-principle estimate gives half the observed deflection, identifying the two metric coefficients involved.
6. A star's apparent position is measured 90° from the Sun in the sky. Estimate the solar deflection of its light, taking b ≈ 1 AU = 1.496 × 10¹¹ m, in milliarcseconds. Why must astrometry missions model this?

### Solutions

1. θ = 4GM/bc² = 4 × 6.674 × 10⁻¹¹ × 2.0 × 10³⁰/(5.8 × 10⁶ × 9.0 × 10¹⁶) = 5.34 × 10²⁰/5.22 × 10²³ ≈ 1.02 × 10⁻³ rad ≈ 211 arcseconds (about 3.5 arcminutes). GM/bc² ≈ 2.6 × 10⁻⁴, much less than 1, so the first-order formula is accurate to about that fraction.
2. Deflection scales as 1/b: b = (1.75/0.10) R_sun = 17.5 solar radii.
3. θ_E = 1.0 arcsecond = 4.848 × 10⁻⁶ rad. From θ_E² = (4GM/c²)(D_ls/(D_l D_s)) with D_ls/(D_l D_s) = 1/(2 D_l) = 1/(2000 Mpc) = 1/(6.17 × 10²⁵ m) ≈ 1.62 × 10⁻²⁶ m⁻¹. So 4GM/c² = θ_E²/1.62 × 10⁻²⁶ = 2.35 × 10⁻¹¹/1.62 × 10⁻²⁶ ≈ 1.45 × 10¹⁵ m, and M = 1.45 × 10¹⁵ × c²/(4G) = 1.45 × 10¹⁵ × 9.0 × 10¹⁶/(2.67 × 10⁻¹⁰) ≈ 4.9 × 10⁴¹ kg ≈ 2.5 × 10¹¹ solar masses.
4. u = 0.50: (0.25 + 2)/(0.50 × √4.25) = 2.25/(0.50 × 2.06) ≈ 2.18. u = 2.0: (4 + 2)/(2.0 × √8) = 6/5.66 ≈ 1.06. Ratio ≈ 2.06.
5. The elevator argument captures clock-rate variation, the g_tt coefficient (1 − 2GM/rc²), which contributes θ_time = 2GM/bc². Light at speed c also samples spatial curvature, the g_rr coefficient 1/(1 − 2GM/rc²), contributing an equal θ_space = 2GM/bc². Total 4GM/bc². Slow bodies sample almost only g_tt, which is why Newtonian gravity, a pure time-curvature effect in this language, works for planets but not for light.
6. θ = 4GM/(bc²) = 5.31 × 10²⁰/(1.496 × 10¹¹ × 9.0 × 10¹⁶) ≈ 3.94 × 10⁻⁸ rad ≈ 8.1 milliarcseconds. (More careful geometry gives about 4 milliarcseconds at 90° elongation; the order is the point.) Astrometry at microarcsecond precision must model solar bending over the whole sky, since it exceeds measurement noise by orders of magnitude.

## Essay prompts

1. The 1919 eclipse result is often told as a single decisive experiment. Assess that story: what exactly was measured, what alternative values were in play (0, 0.87, 1.75 arcseconds), and how modern γ measurements have changed the epistemic situation.
2. Gravitational lensing turns geometry into a weighing instrument for invisible mass. Explain how Einstein rings, multiple images, and microlensing each work, what each measures, and why achromaticity is the tell-tale sign that geometry, not matter interaction, is responsible.
