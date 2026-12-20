# Appendix — Spacetime and Four-Vectors in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 The interval in navigation systems

Satellite navigation is applied spacetime geometry. Each satellite broadcasts its clock reading; a receiver solves for its own position and clock offset from signal arrival events, using the null interval condition Δs² = 0 for each light signal. Special-relativistic clock slowing for a satellite at about 3.9 km/s is roughly 7 microseconds per day, and general relativity adds about 45 microseconds per day of opposite sign; uncorrected, position errors would grow by kilometres per day. The system works because engineers take proper time seriously as a physical, path-dependent quantity.

## A.2 Light cones as design constraints

Every communication network lives inside light cones. A signal across 10,000 km of fibre takes at least 33 microseconds in vacuum, nearer 50 microseconds in glass, and no protocol design can beat the cone. High-frequency trading, distributed databases, and deep-space links all budget around this: a Mars rover at up to about 22 light-minutes away cannot be joystick-driven, so autonomy is forced by causal structure, not by preference. Spacelike separation is the precise statement that two control rooms cannot coordinate instantly.

## A.3 Rapidity in accelerator operations

Accelerator physicists steer beams whose β is indistinguishable from 1 while γ ranges over thousands. Rapidity is the natural dial: each accelerating cavity adds a small increment of rapidity (equivalently, of γβ), and the beam's momentum p = γmv tracks the additions linearly even as speed saturates. Beam optics, injection energies, and transfer lines are all specified in momentum or rigidity, never in speed, because momentum is the component that keeps responding.

## A.4 Four-acceleration and felt loads

An accelerometer measures proper acceleration, the norm of four-acceleration. This matters wherever coordinate acceleration misleads: a particle in a storage ring at γ in the thousands experiences enormous proper acceleration toward the ring centre, and radiates synchrotron light accordingly, even though its speed never changes. Spacecraft trajectory design likewise budgets proper acceleration — what crew and structure feel — while navigation tracks coordinate motion in an inertial frame. The two descriptions are related by exactly the γ factors of Topic 4.

## A.5 Energy-momentum bookkeeping in detectors

Particle detectors are four-momentum accounting machines. A calorimeter measures E, a tracking chamber in a magnetic field measures p from track curvature, and the invariant E² − (pc)² identifies the particle species. Missing transverse momentum — the imbalance of the spatial components — is how neutrinos and other invisible particles are inferred. Every event display in a collider experiment is a set of four-vectors required to sum to the beam four-momentum.

## A.6 Invariant mass and collider design

The square-root penalty for fixed targets decided the architecture of high-energy physics. Reaching √s = 14 TeV with a fixed target would need a beam near 100 PeV; colliding two 7 TeV beams achieves it directly. Invariant-mass reconstruction is equally central on the analysis side: a bump in the invariant mass of decay products, at a value independent of how fast the parent was moving, is how new particles from the J/ψ to the Higgs boson were discovered.

## A.7 Minkowski diagrams in mission planning

Spacetime diagrams are working tools in relativity-aware engineering: plotting worldlines of spacecraft, signals, and ground stations shows immediately which messages can arrive, where simultaneity conventions bite, and whether a proposed rendezvous is causally possible. The calibration-hyperbola discipline matters in practice too — reading a diagram with Euclidean ruler distances instead of intervals is the classic route to wrong time-transfer budgets in precision timing networks.

## A.8 Doppler engineering

The relativistic Doppler formula is routine engineering at both extremes. Police radar and lidar use the low-β limit; satellite links correct frequency for relative motion including the transverse, purely relativistic term; astronomers read cosmic expansion from redshift z, with z = 1 corresponding to recession at β = 0.60 in the special-relativistic formula. Aberration corrections tilt telescopes and star trackers by v/c — about 20 arcseconds for Earth's orbital motion — and must be included for precision pointing.

## Closing note

Four-vectors began as geometry and became infrastructure: clocks in orbit, beams in rings, detectors, networks, and telescopes all run on interval invariance. The formalism earns its keep every time a frame-dependent description would have hidden the quantity that actually matters.
