# Appendix — Symmetry, Conservation, and Fields in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Symmetry as a design tool

Engineers exploit symmetry to halve problems: a symmetric bridge, rotor, or antenna is modelled on one half or one sector with symmetry boundary conditions, cutting computation and revealing which vibration modes can exist. Broken symmetry is equally diagnostic — a turbine blade's asymmetric wear pattern localises a fault. In crystallography, the 230 space groups classify every possible crystal symmetry, and material properties such as piezoelectricity exist only in the 20 non-centrosymmetric crystal classes: symmetry decides what a material can do before any sample is made.

## A.2 Noether currents in simulation

Numerical simulation quietly depends on conservation laws. Symplectic integrators preserve the geometric structure behind energy conservation, so simulated orbits stay stable for millions of steps where naive integrators spiral. Particle-in-cell plasma codes are designed to conserve charge exactly, honouring the continuity equation at the discrete level; codes that violate it develop spurious electric fields. Conservation is not only physics but numerical hygiene: a scheme that respects the symmetry inherits the conservation law for free.

## A.3 Momentum and angular momentum in machines

Reaction wheels orient spacecraft by angular momentum exchange: spin a wheel one way, the craft rotates the other, total angular momentum fixed. Flywheels store energy as (1/2)Iω²; a 10 kg rim of radius 0.30 m at 3000 revolutions per minute (ω ≈ 314 rad/s) stores roughly (1/2)(10 × 0.09)(314)² ≈ 44 kJ. Rocket design is momentum bookkeeping with the Tsiolkovsky equation, and crash engineering is controlled momentum change: crumple zones stretch the collision time to cut peak force at fixed impulse.

## A.4 Charge conservation in circuits

Kirchhoff's current law is the continuity equation applied to a circuit node: charge does not accumulate, so currents sum to zero. It holds to the precision of charge conservation itself, and every circuit simulator enforces it. Charge quantisation underlies single-electron transistors, which switch by moving one electron at a time onto an island whose charging energy e²/(2C) must exceed thermal energy; with C ≈ 1 aF, that energy is about 80 meV, enough for operation only well below room temperature — a direct engineering consequence of e being finite and fixed.

## A.5 Fields in devices

Antennas, waveguides, and optical fibres are applied field theory: Maxwell's equations with boundary conditions. A fibre guides light by total internal reflection, a field solution, not by rays bouncing as particles. Magnetic resonance imaging uses field gradients to encode position into precession frequency. Electric motors convert field energy density B²/(2μ₀) into torque; with B ≈ 1 T in the air gap, magnetic pressure B²/(2μ₀) ≈ 4.0 × 10⁵ Pa sets the force scale that structures must withstand.

## A.6 Variational methods in practice

The action principle is a computational engine. Finite-element analysis minimises an energy functional equivalent to the action for statics; optical design uses Fermat's principle to trace rays; control theory's optimal trajectories come from variational calculus, and trajectory optimisation for spacecraft minimises fuel subject to dynamics. Even machine learning's training objective is a functional extremised over parameters — different physics, same mathematical grammar of stationarity.

## A.7 Gauge structure beyond particles

Gauge ideas appear in condensed matter engineering: superconductors are described by a phase field with gauge coupling, and Josephson junctions — two superconductors separated by a thin barrier — carry current depending on the phase difference, enabling SQUID magnetometers sensitive to field changes near 10⁻¹⁵ T. Topological insulators host surface states protected by time-reversal symmetry, robust against disorder that respects the symmetry. Symmetry classification has become a materials-design catalogue.

## A.8 Effective theories in engineering models

Every engineering model is an effective theory with a domain: beam theory for slender structures, lumped circuits when dimensions are far below wavelength, continuum fluid mechanics when scales exceed molecular spacing. The craft lies in knowing the small parameter that justifies the model and the scale where it fails — the same correspondence discipline that relates Newtonian gravity to relativity. Model-based engineering succeeds when its layers are respected and fails, instructively, at their boundaries.

## Closing note

Symmetry, conservation, fields, and action began as fundamental physics and became engineering infrastructure: simulation schemes, circuit laws, materials catalogues, and design methods all run on them. The unifying themes unify practice as well as theory.
