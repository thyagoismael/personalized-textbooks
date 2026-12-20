# Topic 1 — Why Collisions Reveal Structure

Suppose a worklocal shop receives a sealed metal box. You cannot open it. You can throw small steel balls at it from many directions. You record how many balls bounce back, how many deflect sideways, and how fast they leave. A hollow box, a solid block, and a box with one heavy bolt inside give different patterns. The pattern of deflections is data about the inside.

Scattering theory is the same idea at atomic and nuclear scale. We send a known particle at an unknown target and measure what comes out: directions, energies, and types. From that we infer forces, sizes, and internal structure no microscope can photograph. Almost everything known about nuclei and elementary particles was learned this way.

## The scattering setup

A scattering experiment has three parts.

First, a **beam**: projectiles of known type, energy, and direction — electrons from a gun, alpha particles from a source, neutrons from a reactor, protons from an accelerator. Real beams have a small spread in energy and direction.

Second, a **target**: a thin foil, gas, liquid, or crystal containing many identical scattering centres, such as gold nuclei in gold foil. It is kept thin so each projectile interacts with at most one centre; double scattering would hide the single interaction.

Third, a **detector** at some angle from the beam. It counts arriving particles and often measures their energy. Moving it, or using many detectors, maps the output at each angle.

The angle between the incoming direction and the outgoing direction is the **scattering angle**, written θ. θ = 0 means the particle continued straight ahead. θ = 90° means it deflected sideways. θ = 180° means it bounced straight back. Large-angle scattering is especially informative: something strong and compact must have turned the particle around.

## Incident flux

We need a number that says how intense the beam is. That number is the **incident flux**, written here as Φ (the Greek letter phi). Flux is the number of projectile particles crossing unit area per unit time:

$$ Φ = (number of particles per second) / (beam cross-sectional area) $$ The units are particles per square metre per second. If a beam carries 10¹² protons per second and its cross-section is 1 mm², which is 10⁻⁶ m², then Φ = 10¹² / 10⁻⁶ = 10¹⁸ protons per square metre per second. Flux matters because raw counts mean nothing alone. A detector may count more particles simply because the beam was stronger or ran longer. Dividing the count rate by the flux removes the beam intensity and leaves a property of the target interaction itself. That property, the cross section, is the subject of the next topic. Flux multiplied by running time is the **fluence**, the total number crossing unit area. Flux is a rate; fluence is an accumulated total. ## Elastic and inelastic scattering In **elastic scattering**, the projectile and target emerge as the same particles they were before, and their total kinetic energy is unchanged. Only directions and the sharing of kinetic energy change. A billiard ball glancing off another billiard ball is the everyday picture. Elastic scattering probes the force between projectile and target without changing either one's internal state. In **inelastic scattering**, something internal changes. The target may be left in an excited state, with extra internal energy taken from the projectile's kinetic energy. The projectile may lose energy, break the target apart, or transform into different particles. In a nuclear reaction, for example, an incoming neutron may be captured and a gamma ray emitted. The outgoing particles are then not the same as the incoming ones. If the outgoing energy is lower than elastic scattering allows, the missing energy went somewhere internal. Its size gives the target's excitation energy. This is how nuclear and atomic energy levels are mapped. In **absorption**, the projectile is captured or triggers a reaction and does not emerge as itself. Absorbed and scattered particles are both removed from the straight-ahead beam. ## Laboratory frame and centre-of-mass frame A **frame** is a choice of coordinates for describing motion. The **laboratory frame** (lab frame) is the frame of the experimenter: the target is (nearly) at rest, and the projectile comes in with kinetic energy E_lab. This is what the apparatus measures directly. The **centre-of-mass frame** (CM frame) moves with the centre of mass of projectile plus target. In that frame, the total momentum is zero: projectile and target approach each other head-on with equal and opposite momenta. Theory is usually simpler in the CM frame, because the motion separates into the drift of the whole system plus the relative motion of the two particles. Only the relative motion feels the interaction. The key quantity is the **reduced mass** μ (mu). For projectile mass m and target mass M: $$ μ = mM / (m + M) $$ The kinetic energy of relative motion, which is the energy actually available for the collision, is: $$ E_cm = (1/2) μ v_rel² = E_lab × M / (m + M) $$ where v_rel is the relative speed. The rest of E_lab is kinetic energy of the centre of mass drifting through the lab. That part cannot be converted into excitation or breakup, because total momentum must be conserved. Two limits build intuition. If the target is much heavier than the projectile, M >> m, then E_cm ≈ E_lab. An electron hitting a gold nucleus is like a ball hitting a wall: nearly all the energy is available, and the target barely recoils. If the masses are equal, E_cm = E_lab / 2. A neutron hitting a proton shares its energy evenly between relative motion and centre-of-mass drift. Half the lab energy is locked away. Angles also differ between frames: centre-of-mass drift carries particles forward, so lab angles are generally smaller than CM angles. Always ask which frame an angle belongs to. ## Length scales: what a probe can see A projectile does not probe all sizes equally. In quantum mechanics every particle has a **de Broglie wavelength**: $$ λ = h / p $$

where h is Planck's constant, 6.626 × 10⁻³⁴ J·s, and p is the momentum magnitude. For a non-relativistic particle, p = √(2mE). A short wavelength means a fine probe. A long wavelength means a coarse probe that averages over small details.

The rule of thumb: a probe resolves structure of size a only if λ is comparable to a or smaller. Visible light has λ near 500 nm. It resolves cells and bacteria, but not atoms, which are near 0.1 nm. Electrons accelerated through 100 V have λ near 0.12 nm, so they resolve atomic arrangements in crystals. Protons with energy 10 MeV have λ near 9 fm (1 fm = 10⁻¹⁵ m), so they probe nuclear sizes, since nuclei are a few fm across.

There is a second way to state the same idea. To localize an interaction within a region of size a, the momentum must change by roughly Δp ~ (h/(2π)) / a. Large momentum transfer means a close, hard collision with fine detail. Small momentum transfer, corresponding to small scattering angles, probes only the overall size and total charge. This is why large-angle data carry the structural news: Rutherford's alpha particles bouncing back from gold foil revealed that the atom's positive charge sits in a tiny nucleus, not spread through the whole atom.

Higher energy gives finer detail but more violent collisions that may break the target. Match the energy to the scale: electron-volts for atoms, mega-electron-volts for nuclei, giga-electron-volts and above for proton interiors.

> **Misconception:** "A faster projectile always gives a clearer picture." Not always. If λ is far smaller than the structure, the projectile may pass through with little deflection, or smash the target into pieces whose pattern is harder to interpret. The useful condition is λ comparable to the size being probed, with enough energy to reach it but not so much that the measurement becomes a different experiment.

## Worked examples

**Example 1 — Flux of an electron beam.** An electron gun emits a current of 1.0 μA (10⁻⁶ C/s) in a beam of diameter 2.0 mm. Find the incident flux. The number of electrons per second is current divided by the elementary charge: 10⁻⁶ / (1.602 × 10⁻¹⁹) = 6.24 × 10¹² electrons/s. The beam area is π r² = π (1.0 × 10⁻³ m)² = 3.14 × 10⁻⁶ m². Therefore Φ = 6.24 × 10¹² / 3.14 × 10⁻⁶ ≈ 2.0 × 10¹⁸ electrons per square metre per second.

**Example 2 — Available energy in the CM frame.** A neutron with E_lab = 2.0 MeV strikes (a) a proton, mass nearly equal to the neutron, and (b) a carbon-12 nucleus, mass 12 times the neutron mass. (a) E_cm = E_lab × M/(m+M) = 2.0 × 1/2 = 1.0 MeV. Only half the energy can excite or break anything. (b) E_cm = 2.0 × 12/13 ≈ 1.85 MeV. The heavy target wastes little energy on centre-of-mass drift. This is why hydrogenous material, full of protons, slows neutrons efficiently: each equal-mass collision can transfer a large fraction of the neutron's energy.

**Example 3 — Wavelength matched to the nucleus.** Find the de Broglie wavelength of a 10 MeV proton, and compare it with a nuclear radius of about 5 fm. Energy in joules: E = 10 × 10⁶ × 1.602 × 10⁻¹⁹ = 1.602 × 10⁻¹² J. Momentum: p = √(2mE) = √(2 × 1.67 × 10⁻²⁷ × 1.602 × 10⁻¹²) = √(5.35 × 10⁻³⁹) ≈ 7.3 × 10⁻²⁰ kg·m/s. Wavelength: λ = h/p = 6.626 × 10⁻³⁴ / 7.3 × 10⁻²⁰ ≈ 9.1 × 10⁻¹⁵ m = 9.1 fm. The wavelength is comparable to the nuclear diameter, so this proton is a suitable probe of nuclear size. A 10 eV proton would have λ about 1000 times larger and would see the atom as a whole, not the nucleus.

## Exercises

1. A beam delivers 5.0 × 10¹⁰ alpha particles per second through a circular spot of radius 0.50 mm. Find the incident flux in particles per square metre per second.
2. An electron is accelerated from rest through 400 V. Using λ (nm) ≈ 1.227 / √(V), find its de Broglie wavelength and state what size of structure it can resolve.
3. A proton with E_lab = 6.0 MeV hits a stationary helium-4 nucleus (mass 4 times the proton mass). Find E_cm and the reduced mass in units of the proton mass.
4. A neutron beam has flux 10¹⁶ neutrons per square metre per second and runs for 30 minutes. Find the fluence.
5. An alpha particle of energy 5.0 MeV approaches a gold nucleus head-on. The Coulomb potential energy is U(r) = (1/(4π ε₀)) Z₁Z₂e²/r, with (1/(4π ε₀)) e² = 1.44 MeV·fm, Z₁ = 2, Z₂ = 79. Find the distance of closest approach, where U = E, and compare with a gold nuclear radius near 7 fm.
6. A particle scatters elastically from a much heavier target. Explain, using E_cm, why the projectile's lab energy after scattering is nearly unchanged at any angle, while for an equal-mass target a head-on collision can stop it completely. State how much of the lab energy is locked in centre-of-mass drift in the equal-mass case.

### Solutions

1. Area = π (5.0 × 10⁻⁴ m)² = 7.85 × 10⁻⁷ m². Φ = 5.0 × 10¹⁰ / 7.85 × 10⁻⁷ ≈ 6.4 × 10¹⁶ particles per square metre per second.
2. λ ≈ 1.227 / √400 = 1.227 / 20 ≈ 0.061 nm. This is smaller than typical atomic spacings near 0.1–0.3 nm, so the electron can resolve crystal lattice structure.
3. E_cm = 6.0 × 4/(1+4) = 4.8 MeV. μ = mM/(m+M) = (1 × 4/5) m_p = 0.80 m_p.
4. Fluence = Φ × t = 10¹⁶ × 1800 s = 1.8 × 10¹⁹ neutrons per square metre.
5. r_min = Z₁Z₂ × 1.44 MeV·fm / E = 2 × 79 × 1.44 / 5.0 ≈ 45 fm. This is far larger than the 7 fm nuclear radius, so a 5 MeV alpha particle never touches the gold nucleus; it scatters from the Coulomb field of a point-like charge. That is why Rutherford scattering worked cleanly at these energies.
6. For M >> m, E_cm ≈ E_lab and the target recoils negligibly, so elastic scattering only redirects the projectile. For m = M, E_cm = E_lab/2, and the other half, E_lab/2, is centre-of-mass drift energy that momentum conservation protects. In a head-on elastic collision the two particles exchange velocities: the projectile stops and the target leaves with the projectile's original speed, carrying away the full lab energy. The drift energy is not destroyed; it is carried by whichever particle is moving after the collision.

## Essay prompts

1. A sealed box, a gold foil, and a proton are all probed by scattering. Explain what the three experiments have in common, and what changes when the probe wavelength becomes much larger than the structure being probed.
2. Why is the centre-of-mass energy, not the lab energy, the quantity that decides whether a collision can excite or break up a target? Answer with a concrete example involving two different target masses.
