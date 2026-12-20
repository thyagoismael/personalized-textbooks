# 7. Liouville's Theorem

Take a cloud of pendulum states — slightly different angles and momenta, representing your uncertainty about the exact state — and let them evolve. The cloud stretches, folds, and filaments, but its area in phase space never changes. Not approximately: exactly, for any Hamiltonian system, however complicated. That is **Liouville's theorem**, and it is one of the most consequential facts in mechanics. It forbids attractors in Hamiltonian systems, underwrites statistical mechanics, dictates how numerical integrators should be built, and explains why cooling a particle beam is hard. This topic proves it in five lines, then spends the consequences.

## Statement and proof

Consider a region R of phase space (for n = 1, an area in the (q, p) plane; in general a 2n-dimensional volume). Let every point of R evolve by Hamilton's equations for time t, carrying R to R(t). Liouville's theorem: volume(R(t)) = volume(R), for all t. Equivalently, the phase flow is **incompressible**: its divergence is zero.

Proof: the flow velocity is (q̇, ṗ) = (∂H/∂p, −∂H/∂q) for each pair. Divergence = Σᵢ [∂/∂qᵢ (∂H/∂pᵢ) + ∂/∂pᵢ (−∂H/∂qᵢ)] = Σᵢ [∂²H/∂qᵢ∂pᵢ − ∂²H/∂pᵢ∂qᵢ] = 0, since mixed partials are equal. Zero divergence means volume is preserved, exactly as an incompressible fluid preserves volume while deforming. That is the whole proof. Note it holds even if H depends explicitly on t: at each instant divergence is zero.

Density form: let ρ(q, p, t) be a probability density over phase space (an ensemble of systems, or your uncertainty). Incompressibility plus conservation of probability gives dρ/dt = 0 along trajectories: density is carried unchanged by the flow, like dye concentration in incompressible fluid. In bracket form, ∂ρ/∂t + {ρ, H} = 0, the **Liouville equation**. Statistical mechanics is largely the study of this equation and its stationary solutions ρ(H) (Topic 8).

## Worked checks

Oscillator rotation: in scaled variables (Topic 6) trajectories are circles traversed uniformly; a small disk of initial states rotates rigidly, area obviously preserved. In unscaled (x, p), ellipses: a patch shears as it goes around — inner ellipses and outer ellipses have the same period for the oscillator, so shear is mild; area still exact.

Free particle shear: ẋ = p/m, ṗ = 0. A rectangle in (x, p), width Δx, height Δp, evolves: points with larger p move right faster, rectangle shears into a parallelogram. Base Δx and height Δp unchanged in the area formula: area = Δx Δp forever, though the shape's x-extent grows like (Δp/m)t. Numbers: Δx = 0.10 m, Δp = 0.20 kg·m/s, m = 1.0 kg: area 0.020 J·s at t = 0 and t = 100 s, while x-spread grows to about 0.10 + 20 = 20.1 m. Uncertainty in position grows, uncertainty in momentum does not, and the product-like area is conserved. This is classical uncertainty propagation with an exact invariant.

Inverted oscillator / saddle: trajectories hyperbola; a patch near the saddle stretches exponentially along the unstable direction and compresses along the stable direction, area constant. Stretch factor e^{ωt}, compress e^{−ωt}. With ω = 10 s⁻¹, t = 0.5 s: stretch e⁵ ≈ 148, compress to 1/148. Filamentation: this stretch-and-fold, repeated in bounded chaotic systems, is how phase clouds become fractal-looking while area is preserved (mech-chaos). Sensitivity to initial conditions and area preservation coexist: the cloud gets long and thin, never smaller.

## Consequences

No attractors, no spiralling in. A Hamiltonian system cannot have a point or cycle that nearby trajectories approach as t → ∞, because that would shrink volumes to zero. Damped oscillator spirals are non-Hamiltonian: add friction ṗ = −k x − γ p/m and divergence becomes −γ/m < 0, area shrinks as e^{−γt/m}. Check: γ/m = 0.1 s⁻¹, after 30 s area factor e⁻³ ≈ 0.050. Friction is precisely phase-volume contraction; Hamiltonian mechanics is the frictionless idealization, and Liouville quantifies the difference.

Recurrence: Poincaré's recurrence theorem (a corollary in spirit): a bounded Hamiltonian system returns arbitrarily close to its initial state, given enough time — because the trajectory keeps laying down equal-volume patches in a finite volume, so they must eventually overlap the start. Recurrence times for macroscopic systems are astronomically large; the theorem is a statement of principle, not a practical prediction, and it does not contradict irreversibility in practice (Topic 8).

Numerical integration: a generic integrator (explicit Euler) does not preserve phase area; oscillator energy grows or decays secularly. Symplectic integrators (leapfrog / velocity Verlet) are built to preserve the canonical structure: they exactly preserve a slightly modified Hamiltonian, so energy error oscillates instead of drifting, and long runs (planetary orbits over millions of years, molecular dynamics) stay qualitatively correct. Practical rule: for Hamiltonian systems over long times, use a symplectic integrator and monitor H as audit (Topic 5). Step size still controls accuracy; structure controls long-term sanity.

Beam physics: particle accelerators transport beams through magnets; Liouville says phase area (emittance) cannot shrink under Hamiltonian optics (magnets are Hamiltonian). Cooling a beam requires non-Hamiltonian tricks: radiation damping, electron cooling, stochastic cooling with measurement and feedback. Same theorem, industrial consequence: you cannot focus a beam to a point in both position and angle; emittance is conserved, optics only reshapes it. Camera and electron-microscope design obey the same invariant in optical form.

> **Misconception:** "Liouville's theorem says nothing interesting happens; the cloud just keeps its area." Area preservation is compatible with violent stretching, folding, filamentation, and practical unpredictability — the cloud can become so thin and convoluted that any coarse-grained description sees it as spread everywhere, which is exactly how statistical irreversibility emerges from reversible mechanics. The theorem constrains the fine-grained volume, not the coarse-grained appearance. Confusing those two levels is the standard error in popular accounts of entropy.

## Ensemble thinking

Liouville licenses the ensemble picture: instead of one system, imagine many copies distributed with density ρ in phase space, evolving by the same H. Averages over the ensemble predict measurement statistics when initial conditions are uncertain or when the system is one of many (gas molecules). Stationary ensembles, ∂ρ/∂t = 0, require {ρ, H} = 0; any ρ that is a function of H alone qualifies, ρ = ρ(H), since {ρ(H), H} = ρ′(H){H, H} = 0. Microcanonical (ρ constant on an energy shell) and canonical (ρ proportional to exp(−H/(k_B T))) ensembles are both of this form. Topic 8 builds on this; the point here is that Liouville's equation is the bridge from mechanics to statistics, and its proof was five lines.

## Exercises

1. Compute divergence of phase flow for H = p²/(2m) + V(x) and for damped system ẋ = p/m, ṗ = −k x − γ p/m. Area after time t in each case, starting area A₀.
2. Free particle, m = 2.0 kg, initial rectangle Δx = 0.05 m, Δp = 0.40 kg·m/s. Area? x-extent after t = 10 s? Momentum spread after 10 s?
3. Oscillator patch: small disk radius r₀ in scaled (Q, P) variables, ω = 20 rad/s. Describe evolution; area after half period? In unscaled variables what shape, roughly?
4. Saddle H = (p² − x²)/2. A square patch side 0.01 centred at origin: stretch/compress factors at t = 2.0 s, area, and approximate side lengths along stable/unstable directions (rotate 45°).
5. Show ρ(H) is stationary under Liouville equation for any function ρ. Then show ρ depending only on p_θ for central-force H is also stationary, and explain why (which bracket vanishes?).
6. A numerical scheme for oscillator multiplies phase area by 1.001 each period (T = 0.314 s). Area/energy growth factor after 1 hour? After 1 day? Why is this unacceptable for long runs even though per-step error is tiny?
7. Beam emittance: beam with Δx = 1.0 mm, Δpₓ/p = 1.0×10⁻⁴ (angular spread). Optics focuses to Δx = 0.10 mm. Minimum angular spread after focusing, by Liouville? State assumption.
8. Prove no-attractor claim: suppose all trajectories in a disk of area A₀ approach a fixed point. Contradiction with Liouville? Make the argument in three sentences, including what friction changes.

## Solutions

1. Hamiltonian: ∂(p/m)/∂x + ∂(−V′(x))/∂p = 0; area A₀ always. Damped: divergence = −γ/m; A(t) = A₀ e^{−γt/m}.
2. Area = 0.05 × 0.40 = 0.020 J·s, constant. Velocity spread Δp/m = 0.20 m/s; x-extent after 10 s ≈ 0.05 + 0.20 × 10 = 2.05 m (parallelogram). Δp unchanged 0.40 kg·m/s.
3. Rigid rotation at ω; after half period disk is opposite side, same radius, area π r₀². Unscaled: ellipse-like patch, sheared mildly, area same (scaling Q, P by λ, 1/λ preserves area).
4. ω = 1 s⁻¹. Stretch e² ≈ 7.39, compress e⁻² ≈ 0.135. Area = 0.0001 (units J·s) unchanged. Sides along unstable/stable diagonals ≈ 0.01 × 7.39 ≈ 0.074 and 0.01 × 0.135 ≈ 0.00135, approximately, ignoring rotation of axes.
5. {ρ(H), H} = ρ′(H){H, H} = 0, so ∂ρ/∂t = −{ρ, H} = 0. For central force, p_θ conserved: {ρ(p_θ), H} = ρ′(p_θ){p_θ, H} = 0 since θ cyclic. Any function of conserved quantities is stationary.
6. Periods per hour: 3600/0.314 ≈ 11,465. Factor 1.001^11465 = e^{11465 × 0.001} ≈ e^{11.5} ≈ 9.8×10⁴. Per day exponent ×24: e^{275}, absurd. Tiny systematic area error compounds exponentially; structure-preserving integrators avoid secular drift.
7. Area Δx × Δ(angle) conserved (pₓ proportional to angle at fixed p): 1.0 mm × 1.0×10⁻⁴ = 0.10 mm × Δθ, so Δθ = 1.0×10⁻³ rad. Assumes Hamiltonian optics, no cooling/scattering; emittance conserved, only reshaped.
8. Disk area A₀ > 0 evolves to region of same area A₀ for all t (Liouville). If all points approach a fixed point, region eventually fits in arbitrarily small disk, area → 0. Contradiction. Friction gives negative divergence, area shrinks, attractors allowed.

## Essay prompts

1. Prove Liouville's theorem and explain the incompressible-fluid analogy, including where the analogy misleads (dimension, folding).
2. "Friction is phase-volume contraction." Defend quantitatively with the damped oscillator, and explain why Hamiltonian mechanics is still the right starting point for systems with small friction.
3. Emittance conservation limits beam focusing and microscope design. Explain to an engineer why better magnets/lenses alone cannot beat it, and what class of tricks can (non-Hamiltonian cooling).

## Summary

Liouville's theorem: Hamiltonian phase flow has zero divergence, so phase volumes are exactly preserved and density ρ is constant along trajectories (∂ρ/∂t + {ρ, H} = 0). Consequences: no attractors without friction, recurrence in principle, symplectic integrators for long simulations, emittance conservation in beam optics, and stationary ensembles ρ(H). Stretching and filamentation are compatible with exact area preservation; coarse-grained spreading is how irreversibility appears.

What you can now do: prove the theorem, compute divergence and area change for Hamiltonian and damped flows, estimate shear/stretch of phase patches, and use Liouville to audit integrators and focusing claims.

Forward link: Topic 8 uses ensembles ρ(H) for statistical mechanics and phase-area counting for quantum states (mech-hamiltonian).
