# Topic 1 — How Accelerators Work

A particle accelerator does two jobs that are easily confused. It increases the kinetic energy of charged particles, and it steers and focuses them so that they arrive where they are wanted, in a beam narrow enough to be useful. Electric fields do the first job, because only an electric field along the direction of motion does work on a charge. Magnetic fields do the second, because the magnetic Lorentz force is always perpendicular to the velocity: it bends trajectories without changing the speed. Almost every design decision in accelerator physics follows from that division of labour, together with one relativistic fact: as a particle approaches the speed of light, adding energy barely changes its speed, so an accelerator is better understood as a machine for adding momentum and energy than for adding velocity.

## Acceleration by electric fields

A charge q crossing a potential difference V gains kinetic energy ΔK = qV. For a singly charged particle, crossing one volt gains one electronvolt, 1 eV = 1.602 × 10^-19 J. Particle physics uses electronvolts and their multiples: keV, MeV, GeV, and TeV, each a factor of a thousand larger. A proton at 1 TeV has kinetic energy 10^12 eV, about 1.6 × 10^-7 J. That is macroscopically tiny — roughly the kinetic energy of a flying mosquito — but concentrated in a single proton it is enormous, more than a thousand times the proton rest energy m_p c^2 = 938 MeV.

The simplest accelerator is an electrostatic machine: hold a terminal at a high voltage and let ions fall through it. Such machines reach a few megavolts before electrical breakdown, sparks, and insulation limits intervene. To go further, the same voltage must be used many times, or the field must be applied in many stages. The modern solution is the radio-frequency (RF) cavity: a hollow metal structure in which an oscillating electric field is maintained. A particle arriving at the right phase of the oscillation is pushed forward; by the time it reaches the next cavity, or returns to the same cavity after going around a ring, the field has oscillated back to the accelerating phase. Timing is everything. Particles arriving early or late gain less energy, and this phase dependence is what bunches a continuous beam into discrete packets, or bunches, each locked to the RF wave.

The strength of a linear accelerator is quoted as a gradient, energy gain per unit length. Superconducting RF cavities of the kind developed for large electron linacs sustain gradients around 31.5 MV/m, so a singly charged particle gains 31.5 MeV per metre of active cavity. Normal-conducting copper structures can reach higher gradients in short pulses but waste much more power as heat. Plasma wakefield acceleration, in which a laser or particle bunch drives a wave in an ionized gas, has demonstrated gradients tens of gigavolts per metre over centimetre scales, but turning that into a reliable collider with high luminosity remains an unsolved engineering problem.

## Bending and focusing with magnetic fields

A particle of charge q and momentum p moving perpendicular to a uniform magnetic field B follows a circle of radius ρ given by the magnetic rigidity relation:

$$ p = |q| B ρ $$

For a singly charged particle this becomes a handy rule: p in GeV/c equals 0.300 × B in tesla × ρ in metres. A 100 GeV/c proton in a 2 T field curves with radius 100/(0.300 × 2) ≈ 167 m. The relation explains why high-energy rings are large and why their magnets are strong: momentum is bought with the product of field and radius, and both are expensive. Doubling the energy at fixed field doubles the radius; doubling the field at fixed radius requires magnet technology — typically superconducting coils cooled to a few kelvin — that pushes against limits set by the critical field and current density of the superconductor.

Bending alone is not enough. A beam is a swarm of particles with a spread of positions, angles, and momenta, and left alone it would drift apart. Quadrupole magnets, whose field grows linearly with displacement from the axis, focus the beam in one transverse plane while defocusing it in the other. Alternating focusing and defocusing quadrupoles gives net focusing in both planes, exactly as a sequence of convex and concave lenses can focus light. This strong-focusing principle, introduced in the early 1950s, is what made large synchrotrons affordable: the beam stays narrow, so magnet apertures and vacuum chambers can be small.

## The main machine types

A **cyclotron** uses a uniform magnetic field and an RF voltage across two hollow electrodes. Non-relativistic particles take the same time for each orbit regardless of radius, so a fixed RF frequency stays in step as they spiral outward. That synchronism fails once particles become relativistic and their orbit period grows; cyclotrons are therefore limited to hundreds of MeV for protons, though they remain workhorses for isotope production and proton therapy. A **synchrotron** keeps the orbit radius fixed: as RF cavities raise the momentum, dipole fields are ramped up in proportion, and the RF frequency adjusts to the revolution frequency. The beam circulates in a ring of fixed geometry, passing the same cavities millions of times. A **linac** accelerates in a straight line, each cavity used once; it avoids bending losses entirely but must be as long as the energy divided by the gradient. A **storage ring** holds beams circulating for hours, either to collide them or to let them radiate synchrotron light for experiments.

Electrons and protons favour different designs because of synchrotron radiation. A charged particle forced around a curve radiates, and the energy lost per turn grows as the fourth power of energy and inversely as the fourth power of mass. For an electron ring the loss per turn is approximately U_0 in keV = 88.5 × E^4/ρ, with E in GeV and ρ in metres. An electron at 100 GeV in a ring of bending radius about 3.1 km loses roughly 2.9 GeV every turn, which the RF system must replace. For protons the same formula carries a suppression factor (m_e/m_p)^4 ≈ 10^-13, so a 7 TeV proton loses only about 6.7 keV per turn. That is why the highest-energy electron machines are linacs or very large rings, while proton colliders can be comparatively compact rings — and why electron storage rings make superb X-ray light sources: the radiation that limits them is the product.

> **Misconception:** Accelerators work by pushing particles ever closer to the speed of light, so a 7 TeV proton must be vastly faster than a 1 TeV proton. In fact both move at essentially c: a 1 TeV proton already has γ ≈ 1066 and β differs from 1 by about 4 × 10^-7, while at 6.8 TeV, γ ≈ 7247 and 1 − β ≈ 10^-8. The extra energy goes into momentum, centre-of-mass energy for collisions, and the ability to create heavy particles — not into noticeable speed. A related error is crediting magnets with acceleration: a static magnetic field changes direction only, never energy.

## Worked examples

**Example 1 — Magnetic rigidity.** What dipole field bends a 6.8 TeV/c proton beam with radius 2.80 km? Using p = 0.300 B ρ with p in GeV/c: B = 6800/(0.300 × 2800) = 6800/840 ≈ 8.1 T. More precisely, with 0.2998 in place of 0.300, B ≈ 8.10 T. This is why large proton colliders need superconducting dipoles operating above 8 T, cooled with superfluid helium near 1.9 K, rather than room-temperature iron magnets that saturate near 2 T.

**Example 2 — Linac length.** An electron linac uses cavities at gradient 31.5 MV/m. How much active cavity is needed to reach 250 GeV from rest, ignoring the injector? Length = 250,000 MeV / 31.5 MeV per metre ≈ 7940 m, about 7.9 km of active structure. Real machines are longer because cavities occupy only part of the tunnel, with quadrupoles, diagnostics, and gaps between them, and because a safety margin below the maximum gradient is kept for reliable operation.

**Example 3 — Synchrotron loss, electron versus proton.** An electron of 50 GeV circulates with bending radius 1000 m. Its loss per turn is U_0 = 88.5 × 50^4/1000 keV = 88.5 × 6.25 × 10^6/1000 keV ≈ 553,000 keV ≈ 0.55 GeV per turn. A proton of the same energy and radius loses less by the factor (m_e/m_p)^4 ≈ (1/1836)^4 ≈ 8.8 × 10^-14, an utterly negligible amount. The RF system of the electron ring must supply over half a gigavolt of effective accelerating voltage just to stand still in energy.

## Exercises

1. A proton crosses an RF cavity with effective voltage 2.0 MV at the crest of the wave. How much energy does it gain in MeV? How many such cavity crossings are needed to gain 450 GeV, if every crossing is at the crest?
2. A 10 GeV/c muon travels through a 1.5 T dipole. Find its bending radius. Repeat for a 10 GeV/c particle of charge 2e.
3. Using p = 0.300 B ρ, what radius is needed for a 50 TeV/c proton ring with 16 T dipoles? What circumference does that imply if dipoles fill two thirds of the ring?
4. An electron ring has bending radius 500 m. Estimate the energy loss per turn at 5 GeV and at 10 GeV, and state the ratio.
5. A cyclotron has B = 1.0 T. Compute the revolution frequency for non-relativistic protons, using f = qB/(2π m_p). Why must the frequency change, or the field shape change, once protons reach a few hundred MeV?
6. A beam contains 10^11 protons each of 7 TeV. Compute the total stored energy in megajoules and compare with the chemical energy of 1 kg of TNT, about 4.2 MJ.

### Solutions

1. Gain per crossing is 2.0 MeV. To gain 450 GeV = 450,000 MeV needs 450,000/2.0 = 225,000 crossings. In a ring the same cavities are reused each turn, which is the economic point of circular machines.
2. ρ = p/(0.300 B) = 10/(0.300 × 1.5) ≈ 22 m. For charge 2e the rigidity doubles, so ρ ≈ 11 m at the same momentum and field.
3. ρ = 50,000/(0.300 × 16) ≈ 10,400 m. If dipoles fill two thirds, circumference ≈ 2π × 10,400/(2/3) ≈ 98,000 m, about 98 km. This is the scale discussed for a future 100 TeV proton collider.
4. U_0 = 88.5 × 5^4/500 keV = 88.5 × 625/500 ≈ 111 keV. At 10 GeV: 88.5 × 10,000/500 = 1770 keV ≈ 1.77 MeV. The ratio is 16, the fourth power of the energy ratio 2.
5. f = (1.602 × 10^-19 × 1.0)/(2π × 1.673 × 10^-27) ≈ 1.52 × 10^7 Hz, about 15 MHz. Relativistic protons have γ > 1, so their period grows by γ; fixed-frequency synchronism is lost unless the field rises with radius (isochronous cyclotron) or the frequency is swept (synchrocyclotron).
6. Each proton carries 7 × 10^12 eV × 1.602 × 10^-19 J/eV ≈ 1.12 × 10^-6 J. For 10^11 protons: ≈ 1.12 × 10^5 J = 0.11 MJ, about one fortieth of the TNT figure. A full collider beam with thousands of bunches stores hundreds of megajoules, which is why beam dumps and collimation are serious engineering.

## Essay prompts

1. Explain why circular electron colliders become impractical above roughly 100 GeV per beam while circular proton colliders do not, quantifying the argument with the synchrotron-radiation scaling. What design alternatives exist for high-energy electron collisions, and what do they sacrifice?
2. "An accelerator is a machine for adding momentum, not speed." Discuss this claim quantitatively from 1 GeV to 7 TeV for protons, and explain what the added energy actually buys in a collision experiment.
