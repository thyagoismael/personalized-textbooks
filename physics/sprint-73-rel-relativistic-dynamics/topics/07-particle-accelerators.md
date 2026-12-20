# Topic 7 — Particle Accelerators: An Introduction

Accelerators are relativistic dynamics built in steel and copper. Every design decision — how strong the magnets must be, how large the ring, how the radio-frequency cavities are timed — follows from p = γmv, E = γmc², and the magnetic bending relation p = qBr. This topic introduces the main accelerator types, shows why relativity forced the move from cyclotrons to synchrotrons, and computes the headline numbers of real machines. It is an introduction: the goal is to see the physics of this sprint operating at engineering scale.

## Bending: magnets measure momentum

A charged particle in a magnetic field B perpendicular to its velocity moves in a circle. The magnetic force qvB supplies the perpendicular acceleration, and with relativistic momentum the orbit radius r satisfies

$$ p = q B r $$

This one relation governs accelerator and spectrometer design. Momentum, not velocity or energy directly, is what magnets control; the product Br is called magnetic rigidity. For a proton with p = 7 TeV/c in the Large Hadron Collider, qBr = p gives Br = p/q. In practical units, p in GeV/c equals 0.300 × B in tesla × r in metres for singly charged particles. With B = 8.3 T superconducting dipoles, r = 7000/(0.300 × 8.3) = 2810 m, matching the LHC bending radius within its 27 km circumference (the rest is straight sections and other magnets). A Newtonian estimate using p = mv with v = c would give p = mc = 0.938 GeV/c and a radius under half a metre: relativity is the difference between a tabletop and a tunnel under two countries.

The same relation in reverse is a momentum spectrometer: measure r in a known B and read off p. Combined with energy measurement, invariant mass follows from Topic 4, which is how detectors identify particles.

## Accelerating: electric fields do the work

Magnetic fields bend but do no work, since the force is perpendicular to velocity. Energy gain comes only from electric fields, in practice radio-frequency (RF) cavities: resonant structures where an oscillating electric field is timed so bunches of particles arrive when the field points forward. Each cavity crossing adds q times the effective voltage, typically megavolts per cavity, and particles circulate or pass through many cavities to accumulate giga- or tera-electron-volts. Because β is essentially 1 for high-energy particles, bunch timing is set by c and the ring circumference; the RF frequency is a harmonic of the revolution frequency, about 11 kHz for the LHC (c/27 km) times a large harmonic number giving 400 MHz cavities.

Linear accelerators (linacs) pass the beam through cavities once, in a straight line. They suit electrons, which radiate strongly when bent (synchrotron radiation, below), and serve as injectors for rings. The longest linac, at SLAC, reached 3.2 km and 50 GeV electrons. Circular machines reuse cavities every turn, economical for protons, which radiate far less at the same energy because radiation power scales steeply with γ and inversely with mass.

## Cyclotron to synchrotron: relativity intervenes

The cyclotron, invented in 1930, uses a constant magnetic field and constant RF frequency: Newtonian particles orbit with frequency qB/(2πm), independent of radius and speed, so a fixed-frequency alternating voltage stays in step as the spiral grows. Relativity breaks this: orbit frequency becomes qB/(2πγm), falling as γ rises. By β = 0.5, γ = 1.155 and the frequency has dropped 13 percent; particles fall out of step with the RF and acceleration stalls. Classical cyclotrons are therefore limited to protons of a few tens of MeV (modern isochronous cyclotrons shape the field to compensate, reaching hundreds of MeV for medical and research use).

The synchrotron solves the problem by ramping both B and RF frequency in step with γ, keeping orbit radius fixed while momentum climbs. That is why large machines are rings of fixed radius with magnets whose field rises during each acceleration cycle, then the beam is extracted or collided, and the cycle repeats. The LHC ramps protons from 450 GeV injection to 7 TeV, raising dipole field from about 0.54 T to 8.3 T in proportion to momentum, exactly as p = qBr demands at fixed r.

## Synchrotron radiation: the electron's tax

Charged particles radiate when accelerated, and for circular motion the radiated power grows as γ⁴/r² for a given particle type. Electrons, with small mass, reach huge γ at modest energy: a 100 GeV electron has γ = 195,000, while a 100 GeV proton has γ = 107. Electron storage rings therefore lose megawatts to synchrotron radiation, which must be replaced by RF power; this capped the LEP collider at about 104 GeV per beam in a 27 km ring, and it is why future electron colliders are planned as long linacs. The same radiation, bright and tunable from infrared to X-rays, is a prized tool: synchrotron light sources are built deliberately to produce it for materials science, chemistry, and biology. One physics, two engineering verdicts.

Protons at LHC energy radiate comparatively little, about kilowatts per beam, because γ is only about 7460. A future 100 TeV proton collider would radiate far more, and managing that heat in superconducting magnets becomes a design driver.

## What accelerators are for

Energy buys two things. First, invariant mass: Topic 5 showed colliding beams convert beam energy into new particle mass with maximum efficiency, which is how the Higgs boson (125 GeV/c²) was produced and how heavier states are searched for. Second, resolution: a particle of momentum p probes distances of order h/p (de Broglie), so TeV momenta resolve structure near 10⁻¹⁸ m. Lower-energy accelerators serve medicine (proton therapy, isotope production), industry (sterilisation, materials testing), and light sources. Worldwide there are tens of thousands of accelerators; only a handful do particle physics. All of them obey p = γmv.

> **Misconception:** A bigger accelerator mainly makes particles go faster. Above a few GeV, protons already move at 0.999999c or better; extra energy buys momentum and invariant mass, not appreciable speed. The LHC's achievement is not speed but 7 TeV per proton, γ ≈ 7460, stored in a beam whose total kinetic energy, hundreds of megajoules, equals a fast train's, concentrated in a hair-thin stream of protons. Respect for beam energy, not beam speed, is the safety culture of accelerator laboratories.

## Worked examples

**Example 1 — Bending radius for a therapy proton.** Proton therapy uses about 230 MeV kinetic energy to reach deep tumours. Total E = 938 + 230 = 1168 MeV, pc = √(1168² − 938²) = √(1,364,224 − 879,844) = √484,380 = 696 MeV. With B = 1.5 T magnets, r = 0.696/(0.300 × 1.5) = 1.55 m. A gantry rotating such magnets around a patient is room-sized, as built in hospitals.

**Example 2 — Cyclotron frequency drop.** A cyclotron with B = 1.0 T accelerates protons. Newtonian orbit frequency f = qB/(2πm) = 1.602 × 10⁻¹⁹ × 1.0/(2π × 1.67 × 10⁻²⁷) = 1.53 × 10⁷ Hz = 15.3 MHz. At K = 100 MeV, γ = 1 + 100/938 = 1.107, so f falls to 15.3/1.107 = 13.8 MHz. A fixed 15.3 MHz RF would be badly out of step, illustrating the cyclotron limit.

**Example 3 — LHC proton speed and γ.** E = 7.00 TeV, mc² = 0.938 GeV, γ = 7000/0.938 = 7463. β = √(1 − 1/γ²) ≈ 1 − 1/(2γ²) = 1 − 9.0 × 10⁻⁹. Speed shortfall below c: 9.0 × 10⁻⁹ × 3.00 × 10⁸ = 2.7 m/s, a jogging pace slower than light, while carrying 7 TeV. Revolution frequency: c/26,659 m ≈ 11,245 Hz, matching the machine's roughly 11.2 kHz.

## Exercises

1. An electron beam of momentum 10 GeV/c is bent by 1.0 T magnets. Find the bending radius. Repeat for a proton of the same momentum and comment.
2. A synchrotron ring has bending radius 100 m and maximum field 1.5 T. What maximum proton momentum and kinetic energy can it reach?
3. An RF cavity gives 2.0 MV effective voltage per turn. How many turns to accelerate protons from rest (ignore injection) to K = 1.0 GeV, if every turn gains the full amount? Why is the real number larger?
4. Compute γ for a 50 GeV electron and a 50 GeV proton (total energies). Using radiation scaling γ⁴ at fixed radius and charge, estimate the ratio of radiated powers, and state the caveat that mass also enters the full formula.
5. A cyclotron accelerates deuterons (mass 1876 MeV/c²) to K = 20 MeV. Find γ and the percentage frequency drop from the Newtonian value.
6. Beam stored energy: the LHC stores about 3.2 × 10¹⁴ protons per beam at 7 TeV. Compute total kinetic energy in joules and compare with 1 kg of TNT, 4.2 × 10⁶ J.

### Solutions

1. r = p/(0.300 B) with p in GeV/c: r = 10/(0.300 × 1.0) = 33 m. Same for the proton: magnets respond to momentum and charge only. The electron's total energy is about 10 GeV, the proton's √(10² + 0.938²) = 10.04 GeV; nearly equal here because both are ultra-relativistic.
2. p_max = 0.300 × 1.5 × 100 = 45 GeV/c. E = √(45² + 0.938²) = 45.01 GeV, K ≈ 44.1 GeV.
3. Turns = 1000 MeV/2.0 MeV = 500 turns minimum. In practice the synchronous phase uses only part of the voltage for stability, injection starts at finite energy, and ramping takes many turns for magnet and control reasons, so real cycles use far more turns.
4. Electron γ = 50,000/0.511 = 97,800. Proton γ = 50/0.938 = 53.3. Ratio of γ⁴: (97,800/53.3)⁴ = (1835)⁴ ≈ 1.13 × 10¹³. The full Larmor formula also carries mass dependence through the acceleration, but the conclusion stands: electrons radiate astronomically more at the same total energy.
5. γ = 1 + 20/1876 = 1.0107. Frequency scales as 1/γ, drop = 1 − 1/1.0107 = 1.06 percent. Small, which is why cyclotrons work well at tens of MeV.
6. Energy per proton 7 TeV = 7 × 10¹² × 1.602 × 10⁻¹⁹ = 1.12 × 10⁻⁶ J. Total = 3.2 × 10¹⁴ × 1.12 × 10⁻⁶ = 3.6 × 10⁸ J = 360 MJ, about 86 kg of TNT equivalent. Hence beam dumps are engineered to absorb the full beam safely.

## Essay prompts

1. Trace how one equation, p = qBr, plus p = γmv, determines the size and magnet technology of a collider. Use LHC numbers and explain what a Newtonian designer would have built instead, and how it would have failed.
2. Synchrotron radiation is a curse for electron colliders and a product for light sources. Explain the γ dependence behind both verdicts and how it shapes the choice between linear and circular machines for electrons versus protons.
