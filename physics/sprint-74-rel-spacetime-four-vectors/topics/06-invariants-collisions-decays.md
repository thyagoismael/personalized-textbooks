# Topic 6 — Invariants in Collisions and Decays

This topic is where four-vectors start paying rent. In a collision or decay, the lab frame is usually the awkward frame: particles fly in at angles, recoil, and share energy in complicated ways. But the total four-momentum P^{μ}, summed over all particles, is conserved, and its norm is an invariant that every frame agrees on. Computing that one invariant in the easy frame and interpreting it in the hard frame solves threshold problems, decay kinematics, and collider design questions in a few lines each. The method is always the same: assemble P^{μ}, square it with the metric, and read off the physics.

## The invariant mass of a system

For any system of particles, define the total four-momentum P^{μ} = Σ p^{μ} over all particles. Its norm defines the **invariant mass** M of the system:

$$ M²c² = P·P = (E_total/c)² − p_total²,    or    (Mc²)² = E_total² − (p_total c)² $$

M is the mass the system would have as a single object: in the frame where p_total = 0 — the **centre-of-momentum frame** (CM frame, also called centre-of-mass frame) — the total energy is exactly Mc². That energy is the total budget available for creating new particles, exciting internal states, or sharing as kinetic energy of products. Note that M is generally not the sum of the individual rest masses. Two photons flying in opposite directions have M > 0 although each has m = 0; two photons flying in the same direction have M = 0, since their total four-momentum is null. Invariant mass measures the energy of relative motion and internal structure, not a count of material.

Particle physicists denote s = (Mc²)², the square of the CM energy, and quote √s as "the collision energy". A collider advertised at √s = 14 TeV delivers 14 TeV of CM energy; that single number, not the beam energies separately, determines what can be created.

## Thresholds: the invariant method

To create new particles, the CM energy must at least equal the sum of the rest energies of everything in the final state. At **threshold**, the products are produced at rest relative to each other in the CM frame — any relative motion would waste energy that could have lowered the required beam energy. So the threshold condition is

$$ Mc² (initial system) = Σ m_final c² $$

Compute the left side as an invariant in whatever frame is convenient (usually the lab, where the target is at rest), set it equal to the final rest-energy sum, and solve for the beam energy. No Lorentz transformation to the CM frame is ever performed explicitly; the invariant does the journey for you.

The same method handles decays. A particle of mass M decaying at rest has P^{μ} = (Mc, 0), invariant M²c². If it decays to two particles of masses m₁ and m₂, energy and momentum conservation in the rest frame fix both energies completely: E₁ = (M² + m₁² − m₂²)c²/(2M) and E₂ = (M² + m₂² − m₁²)c²/(2M). Two-body decay products are monoenergetic in the parent rest frame — a sharp experimental signature. Three-body decays, by contrast, share energy continuously, because three momenta can balance in infinitely many ways; the endpoint of the spectrum still comes from invariant arguments.

## Why colliders beat fixed targets

If a beam particle of energy E_lab hits a stationary target of mass m, the invariant mass grows only like √(2mE_lab) at high energy: most of the beam energy goes into motion of the CM itself, unavailable for creating particles, because momentum conservation forces the products to keep moving forward. If instead two beams collide head-on, all of both energies count toward √s. Quantitatively, matching a 14 TeV proton-proton collider with a fixed target would require a beam energy near 10⁸ GeV — a hundred PeV, far beyond any conceivable accelerator. This square-root penalty is the entire reason high-energy physics builds colliders, and it falls out of one invariant calculation.

The same penalty, in miniature, governs everyday collisions: a car hitting an identical stationary car can at most convert half its kinetic energy into damage and heat (the rest remains as motion of the wreck), while a head-on collision of two cars at the same speed can convert all of it. Newtonian mechanics gives the same conclusion there, but the invariant-mass language shows it is one instance of a universal geometric fact.

## Elastic scattering and momentum transfer

For scattering where particle identities survive, the useful invariant is built from the change in four-momentum, q^{μ} = p^{μ}_initial − p^{μ}_final for one particle. Its norm q·q is negative (spacelike) for ordinary scattering and measures how hard the collision was: small |q·q| means a gentle deflection, large |q·q| a violent one. Cross sections are naturally functions of such invariants, because a law of nature cannot depend on the lab frame the experimenter happened to choose. This is the practical meaning of Lorentz invariance in data analysis: plot against invariants, and measurements from different machines and frames fall on the same curve.

> **Misconception:** The invariant mass of a system is the sum of the masses of its parts, so two photons can never make a massive particle. In fact M depends on the relative motion: two 0.511 MeV photons colliding head-on have Mc² = 1.022 MeV, exactly enough to create an electron-positron pair, while the same photons moving in the same direction have M = 0 and can create nothing. A related error is assuming all beam kinetic energy is available for particle creation in a fixed-target experiment; momentum conservation locks most of it into CM motion, which the invariant calculation accounts for automatically.

## Worked examples

**Example 1 — Two-photon invariant mass.** Two photons, each of energy 1.00 MeV, collide head-on. Total energy E = 2.00 MeV, total momentum zero, so Mc² = 2.00 MeV: the system could create any particle pair with total rest energy up to 2.00 MeV, including e⁺e⁻ (1.022 MeV). If instead the photons move in the same direction, E = 2.00 MeV and p_total c = 2.00 MeV, so (Mc²)² = 4.00 − 4.00 = 0. Same photons, same total energy, utterly different creative power — the difference is pure geometry.

**Example 2 — Pion production threshold.** A proton beam strikes stationary protons to create a neutral pion: p + p → p + p + π⁰, with m_p c² = 938 MeV and m_π c² = 135 MeV. At threshold the CM energy equals 938 + 938 + 135 = 2011 MeV. In the lab, with beam total energy E, the invariant is (Mc²)² = E² + (938)² + 2E(938) − (p_beam c)², and since E² − (p_beam c)² = 938², this simplifies to (Mc²)² = 2(938)² + 2(938)E. Setting Mc² = 2011 MeV: E = (2011² − 2 × 938²)/(2 × 938) = (4,044,121 − 1,759,688)/1876 = 2,284,433/1876 ≈ 1218 MeV. The required kinetic energy is 1218 − 938 = 280 MeV — more than double the pion rest energy, the fixed-target penalty in action.

**Example 3 — Two-body decay at rest.** A particle of Mc² = 1000 MeV decays at rest into two identical particles of mc² = 300 MeV each. By symmetry each product has E = 500 MeV, so pc = √(500² − 300²) = √160,000 = 400 MeV and β = 400/500 = 0.80. The products fly back to back at 0.80c. If the parent instead moves through the lab, the product energies spread between γ(E* − βp*c) and γ(E* + βp*c) depending on emission angle — the Doppler broadening of a decay line, computed by boosting the rest-frame four-momenta.

## Exercises

1. Two particles, each mc² = 500 MeV, collide head-on with equal energies E = 800 MeV each. Find the invariant mass Mc² of the system and each particle's β.
2. A particle of Mc² = 1200 MeV decays at rest into particles of mc² = 400 MeV and 200 MeV. Find both product energies and the common pc.
3. What beam kinetic energy is needed for a proton on a stationary proton to reach √s = 10 GeV? Compare with a symmetric collider (energy per beam).
4. An electron (0.511 MeV) with total energy 10.511 MeV hits a stationary electron. Find Mc² of the system. How much energy is available above the two rest energies?
5. Two photons of energies 3 MeV and 4 MeV move at 90 degrees to each other. Find the invariant mass of the pair.
6. A stationary particle decays into a photon and a particle of mc² = 800 MeV; the parent has Mc² = 1000 MeV. Find the photon energy.

### Solutions

1. Total momentum zero, total energy 1600 MeV, so Mc² = 1600 MeV. Each particle: γ = 800/500 = 1.60, β = √(1 − 1/2.56) = √0.609 = 0.781. (pc = √(800² − 500²) = √390,000 = 624 MeV; β = 624/800 = 0.780.)
2. E₁ = (M² + m₁² − m₂²)c²/(2M) = (1,440,000 + 160,000 − 40,000)/2400 = 1,560,000/2400 = 650 MeV. E₂ = 1200 − 650 = 550 MeV. pc = √(650² − 400²) = √(422,500 − 160,000) = √262,500 = 512 MeV. Check with particle 2: √(550² − 200²) = √(302,500 − 40,000) = √262,500.
3. Fixed target: (Mc²)² = 2m²c⁴ + 2mc²E gives E = ((10,000)² − 2 × 938²)/(2 × 938) MeV = (100,000,000 − 1,759,688)/1876 ≈ 52,370 MeV ≈ 52.4 GeV total, so kinetic energy ≈ 51.4 GeV. A symmetric collider needs √s/2 = 5 GeV per beam. The fixed target needs ten times more beam energy for the same physics.
4. (Mc²)² = 2(0.511)² + 2(0.511)(10.511) = 0.522 + 10.742 = 11.264 MeV², so Mc² = 3.356 MeV. Available above rest energies: 3.356 − 1.022 = 2.334 MeV, although the beam kinetic energy was 10 MeV. Most of it is locked in CM motion.
5. E_total = 7 MeV. Momentum components: p_x c = 3 MeV, p_y c = 4 MeV, so (p_total c)² = 9 + 16 = 25 MeV². (Mc²)² = 49 − 25 = 24 MeV², Mc² = 4.90 MeV. Between the head-on value (7 MeV) and the same-direction value (0), as expected.
6. E_photon = (M² − m²)c²/(2M) = (1,000,000 − 640,000)/2000 = 180 MeV. The massive product has E = 820 MeV and pc = 180 MeV (balancing the photon), check: √(820² − 800²) = √(672,400 − 640,000) = √32,400 = 180.

## Essay prompts

1. Explain why invariant mass, not total energy, decides what a collision can create. Use the two-photon example and the fixed-target penalty in your answer.
2. "Colliders exist because of momentum conservation." Develop this claim quantitatively: compare fixed-target and collider scaling of √s with beam energy, and discuss one practical consequence for accelerator design.
