# Topic 6 — Decoherence, Pointer States, and the Classical World

A large molecule sent through an interferometer can produce interference fringes, evidence that its center of mass explored two paths coherently. Admit a little gas, or let the molecule emit thermal radiation that carries path information away, and the fringes fade. The molecule has not necessarily been kicked hard enough to blur the pattern by momentum alone. It has become entangled with its surroundings, and the phase relation between paths is no longer accessible from the molecule alone. This process is **decoherence**. It explains why macroscopic objects do not display interference between plainly different positions, and why certain states form stable records. It does not, by itself, explain why one particular outcome occurs.

## System, environment, and entanglement

Divide the world, for a given problem, into a **system** we track and an **environment** we do not track in detail: air molecules, photons, phonons in a support, internal vibrations, or the many degrees of freedom of a detector. The division is practical, not absolute. What matters is which correlations we can observe and control.

Suppose the system begins in a superposition α|0⟩ + β|1⟩ and the environment begins in |E₀⟩. Interaction generally entangles them:

$$ (α|0⟩ + β|1⟩)|E₀⟩ → α|0⟩|E₀′⟩ + β|1⟩|E₁′⟩ $$

The environment states |E₀′⟩ and |E₁′⟩ record, perhaps imperfectly, which system state they interacted with. If a scattered photon's direction depends on whether an atom was at position A or B, the photon carries which-path information. Nobody needs to detect that photon. Entanglement alone removes interference from measurements restricted to the system, because the two branches now differ in the environment as well as in the system.

If |E₀′⟩ and |E₁′⟩ are identical, the environment learned nothing and coherence remains. If they are orthogonal, ⟨E₁′|E₀′⟩ = 0, the environment distinguishes the branches perfectly and system-only interference vanishes. Partial overlap gives partial visibility. Decoherence is therefore not primarily a mysterious destruction of the wavefunction. In the unitary description, coherence is transferred into system-environment correlations that are practically inaccessible.

## The reduced density matrix

A **density matrix** describes both pure states and statistical mixtures. For a pure state |ψ⟩, it is ρ = |ψ⟩⟨ψ|. For the equal superposition (|0⟩ + |1⟩)/√2,

$$ ρ = (1/2) [[1, 1], [1, 1]] $$

The diagonal entries, 1/2 and 1/2, are the probabilities for results 0 and 1. The **off-diagonal entries**, also 1/2, encode coherence: the definite phase relation that produces interference in another basis, such as the plus/minus basis.

After entanglement with an environment, we obtain the system's **reduced density matrix** by tracing over, that is, summing over and discarding, environmental degrees of freedom. For α|0⟩|E₀′⟩ + β|1⟩|E₁′⟩, the reduced matrix is

$$ ρ_system = [[|α|², αβ*⟨E₁′|E₀′⟩], [α*β⟨E₀′|E₁′⟩, |β|²]] $$

The diagonal probabilities are unchanged in this idealized interaction, while each off-diagonal term is multiplied by the environmental overlap. As more environmental particles scatter, the overlap typically shrinks rapidly, often modeled as exponential decay:

$$ ρ₀₁(t) = ρ₀₁(0) e^(−t/τ_dec) $$

Here τ_dec is the **decoherence time**. After several τ_dec, the reduced matrix is nearly diagonal:

$$ ρ_system ≈ [[|α|², 0], [0, |β|²]] $$

For all measurements on the system alone, this looks like a classical mixture: result 0 with probability |α|² or result 1 with probability |β|². The word looks matters. A diagonal reduced matrix obtained by tracing over an entangled environment is an **improper mixture**. Globally, if unitary evolution holds, both branches remain in the joint state. It is not automatically the same as a proper mixture in which the system really is in one unknown state. That distinction is central to what decoherence does not solve.

## Pointer states and einselection

Why does decoherence diagonalize the density matrix in one basis rather than another? The interaction Hamiltonian decides. Environments usually monitor position, charge distribution, or other local quantities through scattering and electromagnetic coupling. States that remain stable under this monitoring, becoming entangled without being rapidly disrupted, are **pointer states**. A dust grain localized here or there is robust; a superposition of here and there rapidly entangles with scattered light and air, losing observable coherence. This environment-induced selection is called **einselection**.

Pointer states are not always exact energy eigenstates or exact position eigenstates. For a harmonic oscillator coupled weakly to a bath, coherent states are often the most robust. For a qubit undergoing pure dephasing, the eigenstates of the monitored observable are pointer states. The general criterion is predictability: pointer states produce environmental records while retaining their identity, so repeated monitoring gives consistent results. Superpositions of distinct pointer states are fragile precisely because the environment distinguishes them.

This addresses the preferred-basis problem from the previous topic. Detector pointers, ink marks, and memory bits are stable because their alternative configurations interact differently with their surroundings and continually leave records. We do not observe interference between a pointer reading 0 and reading 1 because maintaining phase coherence between such different macroscopic configurations would require isolating and controlling an enormous number of environmental degrees of freedom.

## Timescales: why the macroscopic world looks classical

Decoherence times vary enormously. An isolated superconducting qubit in a dilution refrigerator may retain coherence for tens or hundreds of microseconds, sometimes longer. A trapped ion can do far better. A dust grain in air, by contrast, suffers vast numbers of collisions and scatters enormous numbers of photons; superpositions separated by even a tiny fraction of its size decohere on timescales far below anything directly observable, often estimated at 10⁻³⁰ s or shorter for macroscopic separations under ordinary conditions. Such estimates are model-dependent, but the conclusion is robust: bigger separation, stronger coupling, more scattering, and more environmental particles mean faster loss of observable coherence.

A useful scaling, in simple scattering models, is that the decoherence rate grows with the square of the separation Δx when Δx is small compared with the environmental particles' wavelength, then saturates when each scattering event fully resolves the separation. Thus doubling Δx can quadruple the rate in the small-separation regime. Once one collision or photon can distinguish the branches, decoherence can occur in roughly one scattering time. This is why quantum computers need isolation, error correction, and carefully chosen encodings, while tables do not need shielding to remain in one place.

Decoherence also explains the practical irreversibility of measurement records. Reversing it would require gathering every scattered photon, air molecule, phonon, and thermal excitation and undoing their correlations with exquisite precision. The global evolution may be reversible in principle, but not by any feasible laboratory operation once amplification has spread correlations widely. Classicality is therefore an emergent, practical regime, not necessarily a fundamental boundary between quantum and classical matter.

## What decoherence solves and does not solve

Decoherence solves, or greatly clarifies, three problems. First, it selects a preferred basis of robust pointer states through the system-environment interaction. Second, it explains the disappearance of interference for macroscopic superpositions and the emergence of effectively classical probabilities for local observations. Third, it explains why records are stable and why recohering a measured system is practically impossible.

It does not solve the outcome problem. A reduced density matrix that is diagonal still contains both diagonal entries. It tells us that, for system-only measurements, the statistics match a mixture with Born weights |α|² and |β|². It does not tell us why this run gave 0 rather than 1, nor does it derive the Born rule from nothing without additional assumptions. Interpretations use decoherence differently: many-worlds treats decohered branches as effectively separate worlds; Copenhagen-style views add collapse or an update when a record is obtained; objective-collapse theories add real dynamical collapse, with decoherence describing environmental effects as well; Bohmian mechanics adds definite configurations. Decoherence is common ground physics across these views, not a complete interpretation by itself.

> **Misconception:** Decoherence is collapse, so once off-diagonal terms vanish the system must really be in one state and the measurement problem is finished. The vanishing terms show that interference is inaccessible locally. Under unitary evolution the global entangled state still contains both branches, so selecting one actual outcome requires further interpretation or modified dynamics.

## Worked examples

**Example 1 — Off-diagonal decay and visibility.** A qubit begins in (|0⟩ + |1⟩)/√2, so ρ₀₁(0) = 0.50. Suppose τ_dec = 40 μs. At t = 40 μs, ρ₀₁ = 0.50 e⁻¹ ≈ 0.50 × 0.368 = 0.184. Interference visibility, proportional to 2|ρ₀₁| for this state, falls from 1.00 to about 0.368. At t = 120 μs, which is 3τ_dec, ρ₀₁ = 0.50 e⁻³ ≈ 0.0249 and visibility is about 0.0498. The diagonal probabilities remain 0.50 and 0.50 in this pure-dephasing model.

**Example 2 — Environmental overlap.** Let α = 0.6 and β = 0.8, both real. Before decoherence, ρ₀₁ = αβ = 0.48. After interaction, the environmental overlap is ⟨E₁′|E₀′⟩ = 0.10. Then ρ₀₁ becomes 0.48 × 0.10 = 0.048. The reduced matrix is approximately [[0.36, 0.048], [0.048, 0.64]]. Result probabilities are still 0.36 and 0.64, but coherence is reduced tenfold. If a second independent environmental record also gives overlap 0.10, the total factor is 0.01 and ρ₀₁ falls to 0.0048.

**Example 3 — Separation scaling.** In a small-separation scattering model, take the decoherence rate Γ = k(Δx)² with k = 2.0 × 10¹⁸ s⁻¹·m⁻². For Δx = 1.0 × 10⁻⁷ m, Γ = 2.0 × 10¹⁸ × 1.0 × 10⁻¹⁴ = 2.0 × 10⁴ s⁻¹, so τ_dec = 1/Γ = 5.0 × 10⁻⁵ s = 50 μs. Doubling the separation to 2.0 × 10⁻⁷ m gives Γ = 8.0 × 10⁴ s⁻¹ and τ_dec = 12.5 μs. The rate quadrupled, as expected, within the regime where the quadratic model applies.

## Exercises

1. A qubit in (|0⟩ + |1⟩)/√2 has τ_dec = 25 μs. Find ρ₀₁ at t = 50 μs.
2. For α = √(0.30) and β = √(0.70), with environmental overlap 0.20, write the reduced density matrix entries.
3. Interference visibility falls from 0.90 to 0.30 under exponential decay. How many decoherence times elapsed?
4. Using Γ = k(Δx)² with k = 5.0 × 10¹⁶ s⁻¹·m⁻², find τ_dec for Δx = 2.0 × 10⁻⁶ m.
5. Each of 20 independent environmental particles reduces the overlap by a factor 0.95. Find the total overlap factor.
6. A reduced density matrix is [[0.75, 0.02], [0.02, 0.25]]. Give the result probabilities and compare its coherence with the maximum possible for those diagonals.

### Solutions

1. ρ₀₁(0) = 0.50 and t/τ_dec = 2, so ρ₀₁ = 0.50 e⁻² ≈ 0.0677.
2. Diagonals are 0.30 and 0.70. The off-diagonal magnitude is √(0.30 × 0.70) × 0.20 ≈ 0.458 × 0.20 ≈ 0.0917. The matrix is approximately [[0.30, 0.0917], [0.0917, 0.70]] for real positive amplitudes.
3. The ratio is 0.30/0.90 = 1/3 = e^(−t/τ_dec), so t/τ_dec = ln 3 ≈ 1.10 decoherence times.
4. Γ = 5.0 × 10¹⁶ × 4.0 × 10⁻¹² = 2.0 × 10⁵ s⁻¹. Thus τ_dec = 5.0 × 10⁻⁶ s = 5.0 μs.
5. The factor is 0.95²⁰ ≈ 0.358. Coherence is reduced to about 35.8 percent of its initial value.
6. Probabilities are 0.75 and 0.25. Maximum off-diagonal magnitude for a pure state with these diagonals is √(0.75 × 0.25) ≈ 0.433. The actual value 0.02 is about 4.6 percent of that maximum, so the state is strongly decohered in this basis.

## Essay prompts

1. Explain how entanglement with an environment suppresses interference without requiring anyone to observe the environment. Use the reduced density matrix and distinguish diagonal probabilities from off-diagonal coherence.
2. State precisely what decoherence explains about pointer states and classical records, and what remains unexplained about single outcomes. Why is calling decoherence simply collapse misleading?
