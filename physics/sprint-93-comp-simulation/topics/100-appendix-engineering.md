# Appendix — Simulation in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Simulation as an engineering department

Aircraft, vehicles, buildings, and chips are now designed largely in simulation, with physical prototypes confirming rather than exploring. A single crash simulation may use millions of elements and run for hours on a cluster; the engineering skill is choosing model fidelity per question — a coarse model for concept screening, a fine one for certification — because computer time, like wind-tunnel time, is a budgeted resource.

## A.2 Euler's method in embedded control

Simple explicit stepping survives where processors are tiny and deadlines hard: motor controllers, thermostats, and flight-control loops integrate at kilohertz rates with first-order updates, relying on small steps and feedback to absorb error. The stability analysis of Topic 2 is a design constraint there: a control loop stepped too coarsely oscillates or diverges exactly as Euler does on decay.

## A.3 Integrators in mission design

Spacecraft trajectory design uses high-order adaptive integrators for precision arcs and symplectic or variational methods for long-term orbital stability studies. Energy and angular-momentum diagnostics run continuously; a drift budget is part of the error budget, alongside gravity-model and manoeuvre uncertainties that usually dominate it.

## A.4 Finite differences in thermal design

Heat-sink, battery-pack, and building thermal models are diffusion simulations with engineering boundary conditions: convection coefficients, contact resistances, phase change. Explicit schemes suit small models; implicit solvers handle stiff, multi-material assemblies where the fastest cell would otherwise dictate the step for the whole product.

## A.5 CFD, acoustics, and the CFL tax

Computational fluid dynamics and room-acoustics simulation pay the CFL condition daily: fine grids near walls or for high frequencies force small steps everywhere in explicit codes. Mesh design — grading cell size, aligning with flow, resolving boundary layers with stretched cells — is largely the art of spending cells only where physics demands them.

## A.6 Molecular dynamics in materials engineering

MD screens alloys, polymers, lubricants, and battery electrolytes before synthesis, predicting diffusion, viscosity, and interfacial behaviour from potentials. Machine-learned potentials now approach quantum accuracy at a fraction of quantum cost, shifting the bottleneck to training data and validation against experiment.

## A.7 Verification and validation as professional standards

Regulated industries formalise Topic 7: documented verification (convergence, benchmarks), validation against test data, uncertainty quantification, and configuration control of code and inputs. A simulation result entering a safety case carries its error budget with it; undocumented simulation is treated as opinion.

## A.8 Visualisation in the design review

Engineering decisions are made in front of pictures: stress contours, flow animations, thermal maps. Colour-scale discipline and fixed comparison scales are therefore professional ethics, not aesthetics. The most valuable simulation picture in a design review is often the difference plot — new design minus old — because it shows exactly what a change bought.

## Closing note

Simulation began as a way to solve equations that resisted analysis. It became a way to design, certify, and discover — provided its practitioners keep the habits of this sprint: state the model, respect stability, prove convergence, validate against reality, and draw honest pictures.
