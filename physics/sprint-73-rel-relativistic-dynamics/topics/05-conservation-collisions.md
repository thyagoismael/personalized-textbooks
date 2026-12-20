# Topic 5 — Conservation Laws in Relativistic Collisions

Collisions are where relativistic dynamics earns its keep. Two conservation laws govern every collision, decay, and reaction: total energy E = Σγmc² (including rest energies and photons) is conserved, and total momentum p = Σγmv is conserved as a vector. Everything else — what products can appear, how much kinetic energy survives, how much beam energy a reaction needs — follows from those two statements plus E² = (pc)² + (mc²)² for each particle. This topic works through elastic and inelastic collisions, the centre-of-momentum frame, and threshold energies, the calculations that decide how accelerators are built.

## The two conservation laws

In any isolated process,

$$ Σ E_before = Σ E_after, \qquad Σ p_before = Σ p_after $$

with E = γmc² for massive particles and E = pc for photons. Note what is not separately conserved: rest mass. The sum of rest masses can increase, paid for by kinetic energy, which is how new particles are created; or decrease, releasing kinetic energy, which is how decays and nuclear reactions power themselves. Newtonian mechanics conserved mass and kinetic energy separately in elastic collisions; relativity conserves only the totals above, and elastic versus inelastic becomes a statement about rest masses: a collision is elastic if the same particles emerge with the same rest masses, so total kinetic energy is also conserved; otherwise some kinetic energy converts to or from rest mass.

Because E and p transform together, if both are conserved in one inertial frame they are conserved in all. The invariant mass of the whole system, Mc² = √(E_total² − (p_total c)²) from Topic 4, is therefore conserved too, and it is the single most useful number in collision analysis: it equals the total energy available in the centre-of-momentum frame, the budget from which new rest mass must be paid.

## Centre-of-momentum frame

The centre-of-momentum (COM) frame is the frame where total momentum is zero. In it, the total energy is exactly Mc², and no energy is wasted on bulk motion of the system as a whole. Any other frame has extra kinetic energy of overall motion that conservation of momentum forbids converting into new particles. This is why colliding beams are so powerful: two beams aimed at each other put the laboratory already in (or near) the COM frame, so nearly all beam energy is available. A beam striking a fixed target wastes much of its energy carrying the products forward, because total momentum cannot vanish.

Quantitatively, for a particle of total energy E and mass m hitting an identical stationary particle, the invariant mass satisfies (Mc²)² = 2(mc²)² + 2E mc². At high energy Mc² grows only as √(2E mc²), the square-root penalty of fixed-target geometry. Doubling the available COM energy requires quadrupling the fixed-target beam energy, but only doubling each colliding beam. Exercise 5 in Topic 4 gave a concrete case: two 2 GeV protons head-on yield Mc² = 4.00 GeV, while one 2 GeV proton on a stationary proton yields only 2.35 GeV.

## Perfectly inelastic collisions

When two particles stick together, the composite mass is not the sum of the masses. Consider two identical particles, each mass m, approaching at 0.6c from opposite directions. Total momentum is zero; total energy is 2 × 1.25mc² = 2.50mc². The composite is at rest with mass M = 2.50m. The extra 0.50m is the converted kinetic energy: each particle had K = 0.25mc². If the composite later decays or cools by radiating, it loses that extra mass again. Mass of a composite genuinely includes internal kinetic energy, exactly as Topic 2 promised for hot objects, here with numbers large enough to see.

The same calculation in the laboratory frame, one particle at 0.6c hitting an identical stationary one and sticking, gives a composite moving at less than 0.6c with mass between 2m and 2.5m; momentum conservation fixes its velocity, and invariant mass, which must match the COM calculation done properly, fixes its mass. Working such examples in both frames is the standard drill, and the invariant-mass method is the shortcut that avoids frame-by-frame algebra.

## Threshold energy

A reaction can occur only if the invariant mass is at least the sum of the product rest masses, with equality when products are created at rest in the COM frame. That condition gives the threshold beam energy. Classic example: creating a proton-antiproton pair in proton-proton collisions, p + p → p + p + p + antiproton. Product rest mass total is 4 × 938 = 3752 MeV/c², so Mc² must reach 3752 MeV. With a fixed target, (Mc²)² = 2(mc²)² + 2E mc² gives E = ((3752)² − 2 × 938²)/(2 × 938) MeV. Computing: 3752² = 14,077,504; 2 × 938² = 1,759,688; difference 12,317,816; divided by 1876 gives 6566 MeV total energy, i.e. kinetic energy 6566 − 938 = 5628 MeV ≈ 5.63 GeV. Historically, antiprotons were first produced with a 6.2 GeV proton beam, just above this threshold, a direct experimental confirmation of the relativistic conservation laws. In a collider with equal beams, each proton needs total energy only 3752/2 = 1876 MeV, kinetic energy 938 MeV each.

Threshold logic also forbids processes. A single photon in empty space cannot convert into an electron-positron pair, however energetic, because a photon has invariant mass zero while the pair has invariant mass at least 2 × 0.511 MeV/c². Pair production needs a nearby nucleus to absorb momentum. Conservation laws, properly relativistic, are selection rules for what nature allows.

## Elastic scattering preview

In elastic scattering the particles survive and only exchange energy and momentum. At relativistic energies the scattering angle and energy loss are linked tightly by the conservation laws; measuring one determines the other for a known target. This is the basis of Compton scattering of photons off electrons, where the photon wavelength shift depends only on scattering angle, and of deep-inelastic scattering experiments that revealed quarks inside protons. The full treatment belongs to later sprints; here the point is that two conservation equations plus the energy-momentum relation fully constrain two-body final states.

> **Misconception:** In a collision, kinetic energy is conserved unless friction or deformation wastes it, and mass is always conserved. Relativistically, neither holds separately: kinetic energy converts into rest mass of new particles or of a hot composite, and rest mass converts back into kinetic energy in decays. Only total energy (rest plus kinetic) and total momentum are conserved. A collision can be perfectly clean and still lose half its kinetic energy into creating mass.

## Worked examples

**Example 1 — Sticking collision, head-on.** Two particles of mass m approach at ±0.8c (γ = 1.667) and stick. Total E = 2 × 1.667mc² = 3.333mc², total p = 0, so the composite mass is M = 3.333m at rest. Kinetic energy converted: initial K total = 2 × 0.667mc² = 1.333mc², exactly M − 2m = 1.333m times c². Consistent.

**Example 2 — Beam on fixed target, sticking.** A particle mass m at 0.6c (γ = 1.25, E = 1.25mc², pc = 0.75mc²) hits an identical stationary particle (E = mc², p = 0) and sticks. Totals: E = 2.25mc², pc = 0.75mc². Composite mass: Mc² = √(2.25² − 0.75²) mc² = √(5.0625 − 0.5625) = √4.5 = 2.121mc², so M = 2.121m. Composite speed: β = pc/E = 0.75/2.25 = 0.333. Check γ of composite: 1/√(1 − 0.111) = 1.061, and γMc² = 1.061 × 2.121 = 2.25mc², matching total energy.

**Example 3 — Threshold for pion production.** Reaction p + p → p + p + π⁰, with pion mass 135 MeV/c², fixed target. Required Mc² = 2 × 938 + 135 = 2011 MeV. Beam total energy E = ((2011)² − 2 × 938²)/(2 × 938) = (4,044,121 − 1,759,688)/1876 = 2,284,433/1876 = 1218 MeV. Threshold kinetic energy = 1218 − 938 = 280 MeV. Note the beam must supply more than twice the pion rest energy (135 MeV) because momentum conservation forces the products to keep moving forward in the laboratory.

## Exercises

1. Two electrons approach head-on, each with K = 0.511 MeV, and stick (ignore charge repulsion). Find the composite mass in MeV/c² and each electron's β.
2. A proton with total energy 3.00 GeV hits a stationary proton. Find Mc² of the system and the total kinetic energy available in the COM frame.
3. Repeat Exercise 2 for two protons of total energy 3.00 GeV colliding head-on. Compare available energies.
4. A particle of mass m and total energy 2mc² hits a stationary identical particle and sticks. Find composite mass and speed.
5. What minimum total energy must each beam have in an electron-positron collider to create a particle of mass 100 GeV/c² (plus nothing else)? What fixed-target electron energy on a stationary electron would the same invariant mass require, approximately? Use (Mc²)² = 2(mc²)² + 2E mc² with mc² = 0.000511 GeV.
6. A photon of energy 10 MeV strikes a stationary electron and is absorbed completely (hypothetically). Show from invariant mass that the resulting single particle would need mass greater than the electron mass, and compute it. Why does this not happen in reality? (Hint: a real final state must also satisfy charge and the particle must be an electron.)

### Solutions

1. Each electron: γ = 2, β = 0.866, E = 1.022 MeV. Total E = 2.044 MeV, p = 0, composite mass = 2.044 MeV/c², four times one electron mass, twice the sum of rest masses.
2. (Mc²)² = 2 × 0.938² + 2 × 3.00 × 0.938 = 1.760 + 5.628 = 7.388 GeV², Mc² = 2.718 GeV. COM kinetic available = Mc² − 2mc² = 2.718 − 1.876 = 0.842 GeV, although laboratory kinetic energy was 3.00 − 0.938 = 2.062 GeV. Most is locked in forward motion.
3. Head-on: Mc² = 6.00 GeV, available kinetic = 6.00 − 1.876 = 4.124 GeV, about five times the fixed-target case at the same beam energy per proton.
4. Moving particle pc = √(4 − 1) mc² = 1.732mc². Totals: E = 3mc², pc = 1.732mc². Mc² = √(9 − 3) = √6 = 2.449mc², M = 2.449m. β = 1.732/3 = 0.577.
5. Collider: each beam E = 50 GeV. Fixed target: (100)² = 2E × 0.000511 approximately, so E = 10,000/0.001022 ≈ 9.8 × 10⁶ GeV. Absurd; this is why high-mass production uses colliders.
6. Totals: E = 10 + 0.511 = 10.511 MeV, pc = 10 MeV. Mc² = √(10.511² − 10²) = √(110.48 − 100) = √10.48 = 3.237 MeV. The product would need mass 3.24 MeV/c², but no such charged particle exists; a single electron has fixed mass 0.511 MeV/c², so complete absorption by a free electron is forbidden. Real photons scatter (Compton) instead.

## Essay prompts

1. Explain why colliding beams beat fixed targets for creating heavy particles, deriving the square-root penalty and illustrating with one numerical comparison. Why are fixed-target experiments still done?
2. "Mass is conserved" and "kinetic energy is conserved" both fail relativistically, yet physics became more constrained, not less. Discuss what replaced them and how threshold calculations test the replacement.
