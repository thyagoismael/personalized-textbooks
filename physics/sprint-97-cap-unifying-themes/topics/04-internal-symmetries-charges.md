# Topic 4 — Internal Symmetries and Charges

Spacetime symmetries move a system in space and time. Internal symmetries transform something else: the phase of a wave function, the identity of a particle within a family, the orientation of a field in an abstract space that has no direction in the laboratory. They are invisible to the eye and responsible for some of the most exact conservation laws known — electric charge above all. This topic explains how a symmetry nobody can see produces a charge everybody can measure, and how the pattern generalises to the strong and weak interactions.

## Phase symmetry and electric charge

A quantum wave function ψ is complex, and observable probabilities depend on |ψ|². Multiplying ψ everywhere by a constant phase factor, ψ → e raised to iα times ψ with constant real α, changes no probability and no expectation value. If the dynamics — the Lagrangian or Hamiltonian — is invariant under this global phase rotation, Noether's theorem assigns it a conserved charge. For a charged field, that charge is electric charge, in units set by the coupling to electromagnetism.

The symmetry group is U(1), the group of phase rotations, with one parameter α. One parameter, one conserved quantity:

$$ dQ/dt = 0 $$ Charge conservation is therefore not an extra postulate pasted onto quantum mechanics; it is the Noether charge of phase symmetry. The local version of the statement is the continuity equation of Topic 2: charge density and current density obey ∂ρ/∂t + ∇·j = 0, so charge flows but is never created or destroyed at a point.

The precision of charge conservation is extreme. Experiments limit any charge non-conservation in electron decay to lifetimes beyond roughly 10²⁸ years, and the neutrality of matter is tested to about one part in 10²¹ per atom. A symmetry this exact is a load-bearing wall of theory: any proposed fundamental theory must build it in.

## Why charge is quantised — and what symmetry alone does not say

Observed charges come in multiples of the elementary charge e ≈ 1.602 × 10⁻¹⁹ C, with quarks carrying fractional multiples of e/3. Global U(1) symmetry alone does not force quantisation; a classical field could carry any charge. Quantisation enters through deeper structure: if the U(1) is part of a larger unified group, or if magnetic monopoles exist (Dirac's argument), or through consistency conditions (anomaly cancellation) in the full Standard Model, the allowed charges become discrete and their ratios fixed. The near-exact cancellation of proton and electron charges, which keeps atoms neutral, is explained by these constraints rather than being a coincidence.

This is a recurring lesson: symmetry constrains but does not always uniquely determine. Knowing the group tells us the form of interactions and the conservation laws; the values of couplings and masses are further facts, some explained by deeper theory and some, for now, measured inputs.

## Non-abelian symmetries: SU(2) and SU(3)

Phase rotations commute: rotating by α then β equals rotating by β then α. Such groups are called abelian. The weak and strong interactions rest on non-abelian groups whose transformations do not commute, like rotations in ordinary space. SU(2), the symmetry of a two-component complex doublet, underlies the weak interaction; its three parameters give three conserved currents in the unbroken theory. SU(3), acting on three-component colour triplets, underlies the strong interaction; its eight parameters correspond to eight gluons, the carriers of the strong force.

For quarks, colour is an internal label with three values, conventionally called red, green, and blue — names with no optical meaning. Observable hadrons are colour-neutral combinations: baryons contain one quark of each colour, mesons contain a colour and its anticolour. The symmetry is exact in the Lagrangian of quantum chromodynamics, yet its charges are confined: isolated colour charge is never observed, because the force between colour charges grows with separation rather than fading. Symmetry and observability are separate questions; a conserved charge need not be measurable on an isolated object if isolated objects carrying it cannot exist.

Isospin was the historical precursor: protons and neutrons form a doublet under an approximate SU(2) that rotates one into the other, reflecting the near-equality of their masses and the charge-independence of the strong force. The symmetry is approximate because electromagnetism and quark mass differences break it, but it organised nuclear physics decades before quarks. Approximate internal symmetries remain useful wherever the breaking is small compared with the symmetric dynamics.

## Global versus local: the fork in the road

An internal symmetry can be global — the same transformation applied everywhere — or local — an independent transformation at each spacetime point. Global symmetries give conserved charges by Noether's first theorem. Local symmetries are far more demanding: if the phase of ψ can be chosen independently at each point, ordinary derivatives of ψ no longer transform cleanly, and consistency forces the introduction of a compensating field. That field is the electromagnetic potential, and the requirement that physics be indifferent to local phase choices dictates the form of the electromagnetic interaction. This is the gauge principle, developed in Topic 7.

The same fork appears classically. Electrodynamics can be written with potentials φ and A; shifting A by the gradient of an arbitrary function, with a compensating shift of φ, leaves the electric and magnetic fields unchanged. That redundancy of description is gauge freedom. In quantum theory the redundancy and the phase symmetry merge into one structure, and charge conservation, the existence of the photon, and the form of the coupling all trace back to it.

## Discrete internal symmetries: C, P, T, and CPT

Charge conjugation C replaces particles with antiparticles; parity P mirrors space; time reversal T reverses motion. The weak interaction violates C and P separately and even their combination CP by a small amount, measured in neutral kaon and B-meson decays. That small CP violation is physically momentous: it is one of the ingredients required for matter to have survived over antimatter in the early universe, though the amount observed in the Standard Model appears too small to explain the full asymmetry.

The combination CPT, however, is exact in any local, Lorentz-invariant quantum field theory with the usual spin-statistics connection. CPT invariance implies particles and antiparticles have equal masses and equal total lifetimes, predictions tested to high precision: the electron and positron masses agree to better than one part in 10⁸, and proton–antiproton comparisons are comparably stringent. A discrete symmetry with no Noether charge still constrains the world profoundly.

> **Misconception:** Internal symmetries are mathematical decorations, while spacetime symmetries are physical. The opposite ordering is closer to the truth: charge conservation, a consequence of phase symmetry, is among the most precisely verified facts in science, and the internal symmetry groups determine which forces exist and what their carriers are. A second error is to think a conserved charge must be visible on isolated objects; colour charge is exactly conserved and exactly confined, so it is never seen in isolation. A third is to assume symmetry fixes all numbers: it fixes structure and ratios, while coupling strengths and most masses remain measured parameters or products of deeper dynamics.

## Worked examples

**Example 1 — Charge bookkeeping in a decay.** A neutron (charge 0) decays to a proton (+e), an electron (−e), and an antineutrino (0). Total charge before: 0. After: +e − e + 0 = 0. Charge is conserved, as phase symmetry requires. The decay also conserves energy and momentum, with the antineutrino carrying the share that once seemed missing.

**Example 2 — Counting parameters and carriers.** U(1) has 1 parameter and 1 gauge boson, the photon. SU(2) has 3 parameters and, in the electroweak theory combined with U(1), contributes to the W⁺, W⁻, and Z bosons. SU(3) has 8 parameters and 8 gluons. The pattern — one carrier per group parameter — is the gauge principle's signature: each independent local transformation direction needs its own compensating field.

**Example 3 — Neutrality constraint.** Suppose the proton charge exceeded the electron charge magnitude by a fraction δ. A macroscopic body with N atoms would carry net charge Nδe, and electrostatic repulsion would overwhelm gravity unless δ is extraordinarily small. For a body of about 10²⁵ atoms, even δ = 10⁻²¹ gives net charge 10⁴ e ≈ 1.6 × 10⁻¹⁵ C, already near experimental limits from neutrality tests. The observed neutrality is therefore a precision fact that theory must explain, and anomaly cancellation in the Standard Model does so.

## Exercises

1. A reaction produces particles of charges +2e/3, −e/3, and −e/3 from an initial state of total charge 0. Is charge conserved? What additional particle charge would be needed if the products were only +2e/3 and −e/3?
2. State the symmetry group, number of parameters, and associated conserved quantity or carriers for: (a) electromagnetism; (b) the strong interaction; (c) rotations in space.
3. A meson consists of a quark of colour red and an antiquark. What anticolour must the antiquark carry for the meson to be colour-neutral? A baryon contains red and green quarks; what is the third quark's colour?
4. Explain in two or three sentences why global phase symmetry implies charge conservation but does not by itself imply charge quantisation.
5. The electron charge magnitude is e. If matter neutrality held only to one part in 10¹⁰ per atom, estimate the net charge, in coulombs, of a body containing 10²⁵ atoms. (Take e = 1.6 × 10⁻¹⁹ C.)
6. Which of C, P, T, CP, CPT are violated by the weak interaction, and which is exact in local relativistic quantum field theory? Give one experimental consequence of the exact one.

### Solutions

1. Sum of products: 2e/3 − e/3 − e/3 = 0, so charge is conserved. With only +2e/3 and −e/3, the sum is +e/3, so an additional particle of charge −e/3 would be required.
2. (a) U(1), 1 parameter, electric charge conserved, photon as carrier. (b) SU(3), 8 parameters, colour charge, 8 gluons. (c) SO(3), 3 parameters, angular momentum conserved; no carrier, since it is a spacetime symmetry of the laws rather than a gauged internal symmetry in this context.
3. Antired. The third quark is blue, so the baryon holds one of each colour and is colour-neutral overall.
4. Noether's theorem applied to the one-parameter phase symmetry yields one conserved charge, identified with electric charge. But a U(1) representation can in principle carry any real charge value; discreteness requires extra structure such as embedding in a larger group, monopole existence, or anomaly cancellation.
5. Net charge per atom ≈ 10⁻¹⁰ e, times 10²⁵ atoms gives 10¹⁵ e ≈ 10¹⁵ × 1.6 × 10⁻¹⁹ C = 1.6 × 10⁻⁴ C, an enormous macroscopic charge that would be glaringly obvious. Hence neutrality is far more exact.
6. C and P are violated strongly, CP is violated weakly, and T correspondingly; CPT is exact. Consequence: particle and antiparticle have equal masses (and equal total lifetimes).

## Essay prompts

1. "Charge conservation is the shadow of a symmetry nobody can see." Explain the phase-symmetry argument, the local continuity equation, and one piece of evidence for how exact the conservation is.
2. Compare global and local internal symmetries: what each implies, why the local version forces new fields into existence, and why that forcing is a strength of the theory rather than an added assumption.
