# Appendix — Monte Carlo Methods in Engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Random numbers in production systems

Every engineering simulation inherits the quality of its generator. Modern practice uses tested generators with enormous periods, explicit seeding for reproducibility, and independent streams for parallel workers so that cores do not unknowingly repeat each other's sequences. Cryptographic randomness is a separate requirement with separate tools; simulation generators are optimized for statistical quality and speed, not unpredictability.

## A.2 Monte Carlo integration in design

Radiation transport, neutron shielding, and optical ray tracing are Monte Carlo integration in engineering dress: sample particle histories from physical distributions and average tallies. A reactor shielding calculation may follow 10^{8} or more histories, and the reported dose is meaningless without its statistical error. Variance reduction, not brute force, is what makes deep-penetration problems tractable.

## A.3 Importance sampling and rare events

Estimating a failure probability of 10^{−6} by direct simulation needs well over 10^{7} trials to see even a handful of failures. Importance sampling biases trials toward the failure region and reweights, and subset simulation and cross-entropy methods automate the search for good biasing distributions. The effective-sample-size diagnostic guards against a bias that produces confident nonsense.

## A.4 Markov chains in inference

Bayesian data analysis is Markov chain Monte Carlo applied to posterior distributions: parameters are sampled in proportion to likelihood times prior, and credible intervals are read off the samples. Weather forecasting, epidemiology, and financial risk models all run chains whose mixing properties determine whether the output can be trusted. Convergence diagnostics are part of the engineering deliverable, not decoration.

## A.5 Metropolis in materials design

Atomistic Monte Carlo — swapping atom identities in an alloy, inserting and deleting particles in a porous material — uses Metropolis acceptance with energy differences from interatomic potentials. Grand-canonical simulations predict adsorption isotherms for gas storage and separation materials before synthesis. Acceptance rates, equilibration, and finite-size checks decide whether a predicted isotherm is evidence or artefact.

## A.6 Fluctuations, errors, and qualification

Engineering qualification demands uncertainty budgets. Simulation reports that state effective sample sizes, autocorrelation times, and finite-size extrapolations can be audited; bare numbers cannot. The fluctuation formulas also run in reverse: measured noise spectra in sensors and circuits reveal temperatures, resistances, and dissipation through fluctuation–dissipation relations.

## A.7 Ising-like models beyond magnets

Binary-state models with neighbour coupling describe alloys, lattice gases, binary image restoration, and opinion dynamics. Simulated annealing, Metropolis sampling at slowly decreasing temperature, is an optimization heuristic borrowed directly from Ising simulation and still used in scheduling, layout, and network design. Knowing T_{c}-like behaviour — where the system is most susceptible and slowest — informs cooling schedules.

## A.8 Advanced samplers at scale

Cluster algorithms, parallel tempering, and Hamiltonian Monte Carlo run on clusters and graphics processors, where the bottleneck shifts to communication and memory bandwidth. Replica exchange across hundreds of temperatures, and gradient-based sampling in millions of dimensions for lattice field theory, are routine in research computing. The diagnostics discipline of Topic 8 scales with them: more compute without more checking only produces wrong answers faster.

## Closing note

Monte Carlo began as a wartime expedient for neutron diffusion and became a general instrument: wherever a quantity is an average over a distribution too large to enumerate, sampling with honest errors is an engineering option. The craft lies in choosing what to sample, proving the sampler correct, and pricing the information obtained.
