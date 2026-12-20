# Appendix — Relativistic Electromagnetism in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 One field, two names, in machines

Every electric motor and generator is field transformation at work: conductors moving through B experience E′ = v × B, and the same machine run backwards converts between electrical and mechanical power with efficiency above 95 percent in large units. The design question is always which frame's description makes the calculation easy — rotor frame or stator frame — exactly the choice relativity formalizes.

## A.2 Transformation rules in beamlines

Accelerator magnets of 1–8 T steer beams whose particles, in their rest frames, see electric fields of γvB: at γ = 7000 in a 8.3 T dipole, E′ approaches 1.7×10¹³ V/m, enough to strip loosely bound electrons from ions (Lorentz stripping) and to polarize atoms. Beamline design, collimation, and ion-source choice all budget for motional fields computed by Topic 2's formulas.

## A.3 Invariants as design limits

Whether E or cB dominates decides device physics. Magnetic confinement of fusion plasma works because cB vastly exceeds E: in a tokamak with B = 5 T, cB = 1.5×10⁹ V/m, while applied electric fields are volts per metre, so particles gyrate and drift rather than run away. Conversely, pulsed-power switches and lightning leaders live in electrically dominated regions where runaway electrons appear once E exceeds a threshold set by the invariants and collisions.

## A.4 Magnetism from relativity, in every wire

The force between busbars in a power station is Topic 4's derivation with engineering numbers: parallel conductors carrying 10 kA at 10 cm spacing attract or repel with μ₀I²/(2πr) = 200 N/m, and fault currents of 100 kA raise this a hundredfold to 20 kN/m, enough to tear unbraced buswork apart. Short-circuit bracing is applied relativistic electrostatics, whether or not the datasheet says so.

## A.5 Moving-charge fields in beams and detectors

Space-charge forces in a beam cancel by 1/γ² between electric repulsion and magnetic attraction, which is why high-energy beams are dense and low-energy injectors are space-charge limited. The transverse field pulse of a passing bunch is used non-destructively to measure bunch charge and position: pickup electrodes sense the pancake field of Topic 5, with signal duration set by bunch length over c.

## A.6 Tensor methods in simulation

Electromagnetic simulation codes for antennas, cavities, and particle-in-cell plasma modelling solve Maxwell's equations in forms descended from the covariant structure: fields on staggered grids, charge-conserving current deposition enforcing ∂(μ)J(μ) = 0 discretely. Violating discrete charge conservation produces spurious fields, the numerical echo of Topic 6's theorem that conservation follows from antisymmetry.

## A.7 Covariant Maxwell in communications

Radio, radar, and optical links are null fields in flight: E = cB, invariants zero, energy flux S = E × B/μ₀. Link budgets are Poynting-vector accounting; radiation pressure from the same tensor perturbs satellite orbits and is modelled in precision navigation, with solar pressure near 4.5×10⁻⁶ Pa at Earth's distance doubling on reflective surfaces.

## A.8 Radiation as tool and tax

Synchrotron light sources bend 2–8 GeV electrons to produce X-rays billions of times brighter than laboratory tubes, for crystallography, imaging, and materials science; the same γ⁴ law caps electron collider energy and forced the move to linear colliders and proton rings. Bremsstrahlung in X-ray tubes converts about 1 percent of electron energy to X-rays, the rest heat. Antenna engineering is controlled Larmor radiation from oscillating currents, with efficiency set by how coherently charges accelerate.

## Closing note

Relativistic electromagnetism is not an exotic correction layered on electrical engineering; it is the reason motors turn, beams steer, plasmas confine, and light travels at c in every frame. The tensor is the machine's true description; E and B are its shadows on a chosen frame.
