# Topic 6 — Molecular Dynamics: Newton's Laws for a Box of Atoms

Molecular dynamics (MD) is conceptually the simplest simulation in physics: put N atoms in a box, compute the force on each from a model of interatomic interactions, integrate Newton's equations with Verlet, repeat a million times. From this loop emerge diffusion coefficients, phase transitions, protein folding pathways, and material strengths. MD is also where every earlier theme converges: ODE integration, stability, conservation laws, boundary conditions, and the negotiation between system size, time step, and simulated duration.

## The model: potentials

Atoms interact through a **potential energy function**. The simplest useful model is a pair potential: total energy is a sum over pairs of a function of their separation. The classic is **Lennard-Jones**,

$$ U(r) = 4ε [ (σ/r)¹² − (σ/r)⁶ ] $$

where σ is roughly the atomic diameter (U = 0 at r = σ) and ε is the depth of the attractive well. The r⁻⁶ term models van der Waals attraction; the r⁻¹² term is a convenient, steep repulsion standing in for Pauli exclusion. The minimum sits at r = the sixth root of 2 times σ ≈ 1.12σ with U = −ε. For argon, σ ≈ 0.34 nm and ε/k_B ≈ 120 K, so the equilibrium spacing is about 0.38 nm and the well depth per atom is about 1.7 × 10⁻²¹ J. At r = 2σ the energy has risen to about −0.062ε — attraction is short-ranged — while at r = 0.9σ it is already +6.6ε, violently repulsive. Real materials need richer potentials: bonded terms for molecules, angular terms for covalent solids, charges for ionic systems, and increasingly machine-learned potentials fitted to quantum-mechanical calculations. The potential is the model, and its fidelity caps everything downstream: MD with a poor potential is an exact simulation of a substance that does not exist.

Force is the negative gradient of U. For a pair, the force on atom i from atom j acts along their separation with magnitude −dU/dr. Computing all pairs costs N(N − 1)/2 evaluations: about 5 × 10⁵ for N = 1000, 5 × 10⁷ for N = 10,000, and 5 × 10¹¹ for N = 10⁶ — impossible per step. The rescue is the **cutoff**: truncate interactions beyond r_c ≈ 2.5σ, where U is already below 0.02ε in magnitude, and use neighbour lists or cell lists so each atom only checks nearby atoms. Cost becomes proportional to N. Every MD code is, at heart, an efficient neighbour-finding machine wrapped around a force law.

## Integration and time step

Velocity Verlet (Topic 3) is the standard integrator: symplectic, time-reversible, one force evaluation per step. The time step must resolve the fastest motion — bond vibrations with periods near 10 fs for light atoms, collision dynamics for simple liquids. Argon atoms at 300 K have root-mean-square speed √(3k_B T/m) ≈ 433 m/s, crossing σ = 0.34 nm in about 0.79 ps; steps of 1–10 fs resolve the interaction comfortably. Typical MD uses Δt = 1–2 fs for molecular systems with bonds (constraints such as SHAKE, freezing bond lengths, allow 2 fs or more), so one nanosecond needs about 5 × 10⁵ to 10⁶ steps. Energy conservation is the running diagnostic: in a well-set-up simulation total energy drifts by a tiny fraction over the run; systematic drift signals too large a step, a cutoff discontinuity, or a bug.

## Boundary conditions and ensembles

A box of 10⁴ atoms has most atoms near its surface, nothing like bulk matter. **Periodic boundary conditions** solve this: the box tiles space, an atom leaving one face re-enters opposite, and each atom interacts with the nearest periodic image of its neighbours (the minimum-image convention, valid when r_c is less than half the box length). Periodic boundaries model bulk material well but suppress long-wavelength fluctuations and can stabilise artificial order if the box is commensurate with a crystal; box-size checks are part of validation.

What is held fixed defines the **ensemble**. Plain Verlet conserves energy, volume, and particle number: the microcanonical (NVE) ensemble. Experiments usually fix temperature or pressure instead, so MD adds **thermostats** (velocity rescaling, Nosé–Hoover dynamics, Langevin friction-plus-noise) and **barostats** (box rescaling) to sample NVT or NPT ensembles. Temperature itself is measured from kinetic energy via equipartition: (1/2)m⟨v²⟩ per atom corresponds to (3/2)k_B T. A thermostat is not a detail: a careless one distorts dynamics, so transport properties are often measured in NVE after equilibration in NVT.

## Equilibration and measurement

An MD run has two phases. **Equilibration**: starting from an artificial configuration (atoms on a lattice, random velocities), the system relaxes; energy, temperature, and pressure settle to fluctuating steady values. Data from this phase are discarded. **Production**: the equilibrated system is sampled, and observables are time-averaged — radial distribution function g(r) for structure, mean-squared displacement for diffusion (⟨|r(t) − r(0)|²⟩ = 6Dt in three dimensions), velocity autocorrelation for spectra, stress for elastic constants. Averages carry statistical error shrinking as 1/√(number of independent samples), and samples separated by less than the correlation time are not independent. Reporting an MD observable without an error bar and an equilibration check is the atomistic version of reporting a single step size.

A minimal MD loop in pseudocode shows how little machinery the idea needs, and how much the details matter:

```python
# positions x, velocities v, masses m; force(x) returns forces
a = force(x) / m
for step in range(nsteps):
    x = x + dt * v + 0.5 * dt * dt * a
    a_new = force(x) / m          # includes periodic boundaries, cutoff
    v = v + 0.5 * dt * (a + a_new)
    a = a_new
    if step % 100 == 0:
        record(energy(x, v), temperature(v))
```

## Limits of MD

MD's limits are scale limits. Accessible systems run to millions or (on large machines) billions of atoms — still far from a macroscopic sample, so finite-size effects must be extrapolated. Accessible times run to nanoseconds or microseconds for all-atom models, so slow processes (nucleation, folding of large proteins, creep) need enhanced sampling or coarse-graining: replacing groups of atoms by single beads with effective potentials, trading chemical detail for reach. And classical MD itself fails where quantum effects matter: light atoms at low temperature, bond breaking without a reactive potential, electronic excitations. Knowing which limit binds a given question is the expertise.

> **Misconception:** Molecular dynamics simulates reality directly, so its results need no validation beyond running long enough. MD simulates a potential. Lennard-Jones argon is a decent model of argon and a poor model of almost everything else; bonded, charged, and reactive systems live or die by potential quality. Longer runs reduce statistical error only. Potential error, finite-size error, and finite-time error remain, and each needs its own check.

## Worked examples

**Example 1 — Lennard-Jones forces.** For argon (σ = 0.34 nm, ε/k_B = 120 K), the equilibrium pair spacing is the sixth root of 2 times σ ≈ 0.382 nm. Two atoms at r = σ feel attraction or repulsion? U crosses zero at σ with negative slope dU/dr < 0 there (energy still decreasing toward the minimum), so force −dU/dr is positive, i.e. attractive: atoms at r = σ pull together. At r = 0.9σ, U ≈ +6.6ε ≈ 6.6 × 120 k_B ≈ 790 k_B in temperature units — a collision at 300 K rarely penetrates this far, which is why atoms behave as nearly hard spheres of diameter near σ.

**Example 2 — Cost scaling.** Direct pair forces for N = 10⁵ atoms need about 5 × 10⁹ pair evaluations per step; at 10⁸ evaluations per second that is 50 s per step, and 10⁶ steps would take over a year. With a cutoff and neighbour lists, each atom interacts with roughly 50 neighbours, so evaluations per step fall to about 2.5 × 10⁶ — a factor of 2000 saving — and the same run takes hours. Algorithm choice, not hardware, is the difference.

**Example 3 — Diffusion from mean-squared displacement.** In a liquid simulation, atoms' mean-squared displacement grows linearly reaching 6.0 nm² after 1.0 ns. Then D = ⟨r²⟩/(6t) = 6.0/(6 × 1.0) nm²/ns = 1.0 nm²/ns = 1.0 × 10⁻⁹ m²/s, a typical liquid diffusion coefficient (water self-diffusion is about 2.3 × 10⁻⁹ m²/s at room temperature). The check: MSD must be linear in t (diffusive regime), not ballistic (∝ t², short times) or plateaued (caged or solid).

## Exercises

1. For Lennard-Jones, find U/ε at r = 1.5σ and r = 2.5σ, and comment on the standard cutoff choice r_c = 2.5σ.
2. A simulation box is a cube of side 5 nm containing argon-like atoms with σ = 0.34 nm. Is r_c = 2.5σ compatible with the minimum-image convention? What is the largest allowed cutoff?
3. Velocities in a simulation give mean kinetic energy per atom of 6.2 × 10⁻²¹ J. Estimate the temperature.
4. MD with Δt = 2 fs runs 5 × 10⁷ steps. How much physical time is simulated? If each step takes 20 ms of computer time, how long is the run?
5. Mean-squared displacement reaches 2.4 nm² at 0.4 ns and 4.8 nm² at 0.8 ns. Estimate D and state the regime check you would apply.
6. Explain why transport coefficients are often measured in NVE after NVT equilibration, rather than directly under a strong thermostat.

### Solutions

1. U/ε = 4[(1/1.5)¹² − (1/1.5)⁶] = 4[0.0077 − 0.0878] ≈ −0.32. At 2.5σ: 4[(0.4)¹² − (0.4)⁶] = 4[1.7 × 10⁻⁵ − 0.0041] ≈ −0.016. Beyond 2.5σ the pair energy is under 2 percent of ε, so truncating there (with a small tail correction for energy and pressure) loses little while keeping neighbour lists short.
2. r_c = 2.5 × 0.34 = 0.85 nm. Minimum image requires r_c < L/2 = 2.5 nm. Satisfied with room to spare; largest allowed cutoff is just under 2.5 nm.
3. (3/2)k_B T = 6.2 × 10⁻²¹ J, so T = 6.2 × 10⁻²¹/(1.5 × 1.381 × 10⁻²³) ≈ 299 K. Room temperature, as expected.
4. Physical time: 5 × 10⁷ × 2 × 10⁻¹⁵ s = 10⁻⁷ s = 100 ns. Computer time: 5 × 10⁷ × 0.02 s = 10⁶ s ≈ 11.6 days. The ratio, about 10¹³, is the MD time-scale problem in one number.
5. Slope = (4.8 − 2.4) nm²/(0.4 ns) = 6.0 nm²/ns, so D = slope/6 = 1.0 nm²/ns = 10⁻⁹ m²/s. Check linearity over a longer window and that short-time ballistic curvature and any plateau are excluded from the fit.
6. Thermostats modify the equations of motion — rescaling velocities or adding friction and noise — which perturbs the very dynamics (velocity correlations, diffusion) being measured. Equilibrate under the thermostat to reach the target temperature, then switch it off and measure in NVE, where dynamics are Newtonian and unperturbed, verifying temperature stays near target.

## Essay prompts

1. "MD is an exact simulation of a substance that may not exist." Unpack this with reference to potentials, ensembles, and scale limits. How would you validate an MD prediction of, say, a melting temperature or diffusion coefficient before trusting it?
2. Coarse-graining trades chemical detail for size and time reach. Discuss what is lost and gained, using the time-step and system-size numbers from this topic, and give criteria for when the trade is scientifically sound rather than merely convenient.
