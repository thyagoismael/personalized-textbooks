# Topic 4 — The Energy-Momentum Relation and Photons

Energy and momentum look like separate quantities, one a scalar and one a vector, each with its own conservation law. Relativity reveals that they are components of a single object, and that for any particle they obey one exact relation connecting E, p, and the invariant mass m. That relation is the workhorse of particle physics: given any two of E, p, and m, it gives the third; applied to photons it explains how massless particles carry momentum; applied to systems it defines invariant mass, the quantity that identifies particles created in collisions. If one equation from this sprint is memorised, it should be this one.

## Deriving E² = (pc)² + (mc²)²

Start from the definitions of Topics 1 and 3: E = γmc² and p = γmv. Compute E² − (pc)². Factor out γ²m²c⁴: the bracket is 1 − β², since (pc)² = γ²m²v²c² = γ²m²c⁴β². And γ²(1 − β²) = 1 by the definition of γ. What remains is m²c⁴. Hence

$$ E² = (p c)² + (m c²)² $$

Every quantity here is frame-dependent except m and c, yet the combination E² − (pc)² is the same in all frames, equal to (mc²)². That invariance is why m is called the invariant mass (or rest mass). Different observers disagree about E and p individually, but agree exactly about E² − (pc)². The structure mirrors the spacetime interval of the previous sprint, c²Δt² − Δx², and that is no coincidence: (E/c, p) transforms under Lorentz transformations exactly as (ct, x) does, forming the energy-momentum four-vector of the next sprint.

Useful rearrangements follow immediately. Given E and m, pc = √(E² − (mc²)²). Given p and m, E = √((pc)² + (mc²)²). Given E and p, mc² = √(E² − (pc)²). Speed comes from dividing the definitions: v = pc²/E, or β = pc/E. Since pc is always less than E for a massive particle, β is always less than 1, with equality only if m = 0.

## Photons: massless but not momentum-free

For a photon, m = 0, and the relation collapses to

$$ E = p c, \qquad p = E/c $$

A photon has energy and momentum but no rest frame and no rest energy; it moves at c in every frame, and β = pc/E = 1 identically. Quantum theory adds E = hf, so p = hf/c = h/λ, the momentum measured in Compton scattering and radiation pressure. Sunlight at Earth carries about 1360 W/m²; the corresponding radiation pressure on a perfect absorber is intensity divided by c, about 4.5 × 10⁻⁶ Pa, tiny but measurable, and doubled on a perfect reflector. Solar sails are engineering built directly on p = E/c.

The photon also clarifies what mass means. Mass is not "amount of stuff" that a particle must have to carry momentum. Mass is the invariant √(E² − (pc)²)/c². A photon has E = pc exactly, so the invariant vanishes. A system of two photons moving in opposite directions, however, has total p = 0 and total E = 2E_photon, so the system has invariant mass 2E_photon/c², even though each photon is massless. Invariant mass belongs to systems, not only to elementary particles, and it depends on internal motion and configuration. This point is essential for collisions in Topic 5.

## Invariant mass of a system

For any system, define total energy E_total and total momentum vector p_total by summing over constituents. The invariant mass M of the system is defined by

$$ (M c²)² = E_total² − (p_total c)² $$

M is the same in all frames. In the frame where p_total = 0, the centre-of-momentum frame, Mc² is simply the total energy in that frame: rest energies plus internal kinetic and potential energies. A hot gas in a sealed box has larger M than the same gas cold. A bound nucleus has smaller M than its separated nucleons. An excited atom has larger M than the same atom in its ground state, by the excitation energy divided by c².

Particle physicists use invariant mass to identify short-lived particles. A particle that decays into two photons, for example, is never seen directly, but the invariant mass computed from the two photons' measured energies and opening angle clusters at the parent mass. The neutral pion, mass 135 MeV/c², was and is identified exactly this way. The Higgs boson discovery in 2012 rested on invariant-mass peaks in decay products: the bump in a histogram of M is the particle.

## Ultra-relativistic approximation

When E is much larger than mc², pc = √(E² − (mc²)²) ≈ E(1 − (mc²)²/(2E²)), so pc ≈ E to high accuracy and β ≈ 1 − (mc²)²/(2E²). A proton with E = 7 TeV, as in the Large Hadron Collider, has mc²/E = 0.938/7000 ≈ 1.34 × 10⁻⁴, so 1 − β ≈ 9 × 10⁻⁹: it travels only about 2.7 m/s slower than light. Yet its momentum and energy are thousands of times its rest values. For such particles the distinction between E and pc is negligible in most calculations, but the tiny difference is precisely the mass, and precision experiments live in that difference.

Conversely, for a slow particle pc is much smaller than mc², E ≈ mc² + p²/(2m), and the familiar Newtonian kinetic energy p²/(2m) reappears as the first correction to rest energy. One formula, E = √((pc)² + (mc²)²), contains Newton and the photon as opposite limits.

> **Misconception:** If E = pc for photons and E = mc² at rest, then a moving massive particle has E = mc² + pc. Adding the limits is wrong; the correct relation is the Pythagorean-looking E² = (pc)² + (mc²)². At β = 0.6, E = 1.25mc² and pc = 0.75mc²; the sum mc² + pc = 1.75mc² is badly wrong, while √(0.75² + 1) mc² = 1.25mc² is exact. Energy, momentum, and mass form a right triangle with E as hypotenuse.

## Worked examples

**Example 1 — Momentum from energy.** An electron has total energy E = 2.00 MeV. Then pc = √(E² − (mc²)²) = √(4.00 − 0.261) = √3.739 = 1.934 MeV, so p = 1.934 MeV/c. Its speed: β = pc/E = 1.934/2.00 = 0.967. Kinetic energy K = E − mc² = 1.489 MeV.

**Example 2 — Photon momentum and radiation pressure.** A photon of wavelength 500 nm has E = hc/λ. Using hc = 1240 eV·nm, E = 1240/500 = 2.48 eV, and p = E/c = 2.48 eV/c. In SI, E = 2.48 × 1.602 × 10⁻¹⁹ = 3.97 × 10⁻¹⁹ J and p = 3.97 × 10⁻¹⁹/3.00 × 10⁸ = 1.32 × 10⁻²⁷ kg·m/s. A 1 W laser beam reflecting off a mirror exerts force 2P/c = 2/3.00 × 10⁸ = 6.7 × 10⁻⁹ N, the principle of optical tweezers and light sails.

**Example 3 — Invariant mass of two photons.** Two photons, each 100 MeV, move in opposite directions. Total E = 200 MeV, total p = 0, so Mc² = 200 MeV: the system mass is 200 MeV/c². If instead they move in the same direction, total pc = 200 MeV and Mc² = √(200² − 200²) = 0. Same photons, different system mass, because invariant mass depends on relative motion. At 90 degrees to each other, p_total c = √(100² + 100²) = 141 MeV and Mc² = √(200² − 141²) = √20,000 = 141 MeV.

## Exercises

1. A proton has momentum p = 2.00 GeV/c. Find its total energy and kinetic energy in GeV (mc² = 0.938 GeV).
2. An electron has pc = 1.00 MeV. Find E, K, and β.
3. A particle has E = 10.0 GeV and pc = 9.95 GeV. Find its mass in GeV/c². Which known particle is this close to? (Proton 0.938, neutron 0.940.)
4. Sunlight intensity at Earth is 1360 W/m². Compute radiation pressure on a perfect absorber and on a perfect reflector. What force acts on a 10 m × 10 m reflective sail?
5. Two protons, each with total energy 2.00 GeV, collide head-on. Find the invariant mass of the system. Repeat if one proton is at rest and the other has total energy 2.00 GeV; you will need p of the moving proton.
6. A neutral pion (mc² = 135 MeV) at rest decays into two photons. Find each photon's energy and momentum. Then the pion moves with γ = 2: what are the maximum and minimum possible photon energies in the laboratory? (Use energy-momentum conservation; photons emitted forward and backward along the motion.)

### Solutions

1. E = √((2.00)² + 0.938²) = √(4.00 + 0.880) = √4.880 = 2.209 GeV. K = 2.209 − 0.938 = 1.271 GeV.
2. E = √(1.00² + 0.511²) = √(1.261) = 1.123 MeV. K = 1.123 − 0.511 = 0.612 MeV. β = pc/E = 1.00/1.123 = 0.890.
3. mc² = √(10.0² − 9.95²) = √(100 − 99.0025) = √0.9975 = 0.999 GeV. Close to the proton/neutron mass, within rounding of the given numbers.
4. Absorber: P = I/c = 1360/3.00 × 10⁸ = 4.53 × 10⁻⁶ Pa. Reflector: double, 9.07 × 10⁻⁶ Pa. Force on 100 m²: 9.07 × 10⁻⁶ × 100 = 9.1 × 10⁻⁴ N, about the weight of 0.09 gram, applied continuously and for free.
5. Head-on: total E = 4.00 GeV, total p = 0, so Mc² = 4.00 GeV. One at rest: moving proton pc = √(2.00² − 0.938²) = √(4.00 − 0.880) = 1.767 GeV. Total E = 2.938 GeV, total pc = 1.767 GeV, Mc² = √(2.938² − 1.767²) = √(8.632 − 3.122) = √5.510 = 2.347 GeV. Head-on collisions give far more invariant mass for the same beam energy; Topic 5 develops this.
6. At rest: each photon has E = 135/2 = 67.5 MeV, p = 67.5 MeV/c, opposite directions. Moving with γ = 2 (β = 0.866): forward photon maximum E = γ(1 + β) × 67.5 = 2 × 1.866 × 67.5 = 252 MeV; backward minimum E = γ(1 − β) × 67.5 = 2 × 0.134 × 67.5 = 18.1 MeV. Sum check for a forward-backward pair: 252 + 18.1 = 270 MeV = γmc², correct.

## Essay prompts

1. E² − (pc)² is invariant while E and p separately are not. Explain why this invariance is the right definition of mass, using the two-photon system to show that mass is a property of a system and its internal motion, not a sum of constituent masses.
2. Photons have momentum without mass and massive particles have mass without necessarily having momentum. Discuss what this pair of facts does to the everyday notion of mass as "amount of matter," and what replaces it.
