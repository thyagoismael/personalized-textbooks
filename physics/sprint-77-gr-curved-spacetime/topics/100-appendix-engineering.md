# Appendix — Curved Spacetime and Geodesics in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Flat versus curved geometry in surveying and navigation

Geodesy lives on Topic 1: survey triangles of side 100 km carry angle excess near 0.006°, and national mapping grids, satellite geodesy, and inertial navigation all model Earth as curved, with latitude/longitude geodesics replacing straight lines. Aircraft great-circle routing saves percent-level distance on long routes — the 400 km saving of Topic 4's example is fuel, time, and emissions. Flat approximations are kept only where their error budget is proven small.

## A.2 The metric as a data structure

Every mapping projection is a metric choice: coordinates plus scale factors that convert label differences into ground distances. Map projections distort because a sphere's metric cannot be flattened — the obstruction of Topic 2 made visible as Greenland's inflated size on Mercator maps. Geographic information systems store the metric implicitly in projection formulas; engineers who ignore scale factors misplace infrastructure by metres to kilometres.

## A.3 Metric tensor in relativity software and timing systems

Numerical relativity codes evolve the metric components g_{μν} on grids to model merging black holes and neutron stars, extracting gravitational waveforms matched against detectors. At the gentler end, satellite navigation and deep-space tracking software integrate proper time along worldlines using weak-field metrics: GPS clock corrections near 38.5 μs/day, and interplanetary ranging models that include Shapiro delay, are metric-tensor bookkeeping in production systems.

## A.4 Geodesics as trajectories

Orbit determination is geodesic integration with perturbations: spacecraft follow timelike geodesics of Earth's (and the Sun's) metric, nudged by thrust, drag, and radiation pressure. Mission design exploits geodesic structure — free-return trajectories, Lagrange-point halo orbits, gravity assists that exchange momentum with a planet by following its curved geometry. Light-time and clock models in the same software follow null geodesics.

## A.5 Curvature, tides, and structures

Tidal gradients set design loads: ocean-tide models for coastal engineering, tidal forces on satellites that torque gravity-gradient-stabilised spacecraft into alignment, and Roche-limit calculations for rubble asteroids and planetary rings, where tidal stretching exceeds self-gravity. Gravity gradiometers in orbit measure the tidal tensor directly, mapping mass distribution below — curvature as a remote-sensing instrument.

## A.6 Schwarzschild geometry in compact-object astrophysics

The Schwarzschild metric (and its rotating Kerr extension) is the working geometry for X-ray binary modelling, accretion-disc spectra, and black-hole imaging: the dark shadow surrounded by a bright ring, imaged in 2019 for a galaxy-centre black hole, has angular size set by photon geodesics near r = 1.5 r_s. Neutron-star radius measurements from X-ray pulse profiles include light bending in this metric as a first-order effect, not a correction.

## A.7 Light bending as an instrument

Gravitational lensing is production astronomy: cluster mass maps from arc distortions, dark-matter distribution from weak-lensing shear surveys covering large sky areas, exoplanet detection by microlensing events with magnification following the (u² + 2)/(u√(u² + 4)) curve, and precision astrometry that models solar deflection across the whole sky at milliarcsecond level. The 1/b deflection law that began as an eclipse test is now a calibration term and a discovery tool.

## A.8 Weak-field tests as metrology

The classical tests matured into metrology infrastructure: optical clocks resolving centimetre height differences through g_tt, lunar laser ranging at millimetre precision constraining gravitational parameters, planetary ephemerides fitting γ and companion parameters, and spacecraft radio science measuring Shapiro delay during solar conjunctions. Engineering consequence: time, height, and position standards are now defined and realised inside weak-field curved spacetime, and the metric is part of the specification.

## Closing note

Curved spacetime began as the most abstract geometry in physics and became infrastructure: navigation satellites, clock networks, lensing surveys, and orbit software all compute with the metric daily. The abstraction did not shrink; it got instrumented, exactly as entanglement did in its own domain.
