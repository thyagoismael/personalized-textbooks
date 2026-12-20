# Topic 4 — Expectation Values, Variance, and Uncertainty

Prepare one million electrons in the same state. Measure position on each, once. You get one million numbers forming a distribution. Its average, its spread, and how the spread in position trades against spread in momentum are the practical outputs of quantum mechanics. Operators alone do not give numbers. Expectation values do. This topic is the bridge from ψ to laboratory data and to engineering tolerances at atomic scale.

## Expectation value

The **expectation value** of observable A in normalized state ψ is the average of measurement outcomes over many identically prepared systems:

$$ ⟨A⟩ = ∫_{−∞}^{∞} ψ* (A_op ψ) dx $$

Angle brackets denote expectation. For position, A_op ψ = xψ, so ⟨x⟩ = ∫ x |ψ|² dx, the probability-weighted average of x. For momentum:

$$ ⟨p⟩ = ∫_{−∞}^{∞} ψ* (−i (h/(2π)) ∂ψ/∂x) dx $$

For energy, ⟨E⟩ = ∫ ψ* H_op ψ dx. If ψ is an eigenfunction with eigenvalue a, then ⟨A⟩ = a ∫|ψ|² dx = a. Average equals the certain outcome. If ψ = c₁ψ₁ + c₂ψ₂ with orthogonal eigenfunctions, ⟨A⟩ = |c₁|²a₁ + |c₂|²a₂. Weighted average, weights are outcome probabilities. Consistent.

Expectation is not "the value you expect on the next measurement." Measure energy of ψ = (ψ₁ + ψ₂)/√2 with eigenvalues 1 eV and 3 eV. ⟨E⟩ = 2 eV, but no single measurement ever returns 2 eV. It returns 1 or 3. Expectation is an ensemble average. Confusing the two is a permanent source of false paradoxes.

If ψ is not normalized, divide by ∫|ψ|² dx. Always check normalization first. Half of student errors in this topic are normalization errors wearing disguise.

## Variance and standard deviation

Spread matters as much as average. The **variance** of A is:

$$ (ΔA)² = ⟨A²⟩ − ⟨A⟩² $$

where ⟨A²⟩ = ∫ ψ* A_op² ψ dx, and ΔA, the **standard deviation**, is its square root. ΔA = 0 exactly when ψ is an eigenfunction of A_op. Otherwise ΔA measures intrinsic spread of outcomes, present even with perfect instruments. This is different from measurement error. A perfect spectrometer still shows spread if the state has spread.

Compute ⟨x²⟩ and ⟨x⟩ separately, then subtract. For symmetric ψ about x = 0, ⟨x⟩ = 0, so (Δx)² = ⟨x²⟩. Symmetry arguments save integrals. Use them, but verify symmetry of |ψ|², not just ψ. ψ odd gives |ψ|² even, so ⟨x⟩ = 0 still holds.

## The uncertainty principle

For any state, position and momentum spreads obey:

$$ Δx Δp ≥ (h/(2π))/2 = h/(4π) $$

This is the **Heisenberg uncertainty principle**. It follows from [x_op, p_op] = i(h/(2π)) by general mathematics: ΔA ΔB ≥ |⟨[A_op, B_op]⟩|/2. It is a property of states, not a statement about clumsy measurement, though measurement disturbance is a related separate effect.

Numbers give it teeth. Confine an electron to Δx = 0.10 nm, atomic size. Then Δp ≥ h/(4πΔx) = 6.626 × 10⁻³⁴/(4π × 10⁻¹⁰) ≈ 5.3 × 10⁻²⁵ kg·m/s. Corresponding Δv = Δp/m ≈ 5.8 × 10⁵ m/s, and kinetic energy scale (Δp)²/(2m) ≈ 1.5 × 10⁻¹⁹ J ≈ 0.96 eV. Atomic electrons cannot sit still at the nucleus. Confinement forces motion and kinetic energy. That is why atoms have size: squeeze further and kinetic energy rises faster than potential energy falls. Chemistry rests on this balance.

Apply it to a macroscopic object: a 1 g ball localized to Δx = 1 μm gives Δv ≥ h/(4π m Δx) ≈ 5 × 10⁻²⁶ m/s. Utterly negligible. Quantum spread is not hidden by philosophy. It is hidden by h being small compared with macroscopic actions. Engineering at human scale safely uses classical mechanics, and now you can quantify why.

Energy-time uncertainty, ΔE Δt ≥ h/(4π), is a related but distinct statement about lifetimes and linewidths. An excited state living Δt = 10 ns has energy spread at least h/(4πΔt) ≈ 5.3 × 10⁻²⁷ J ≈ 3.3 × 10⁻⁸ eV, tiny but measurable as spectral line width. Time is not an operator like x in this theory, so treat ΔE Δt as a lifetime-width relation, not the same theorem.

## Ehrenfest: averages obey classical-looking laws

Expectation values evolve in time. For a particle in potential V(x):

$$ d⟨x⟩/dt = ⟨p⟩/m,    d⟨p⟩/dt = −⟨dV/dx⟩ $$

These are **Ehrenfest's theorem**. Averages move like a classical particle under average force. If ψ is a narrow packet and V varies slowly across it, ⟨dV/dx⟩ ≈ dV/dx at ⟨x⟩, and the packet follows a Newtonian trajectory. That is the correspondence principle in action: classical mechanics emerges for narrow packets in smooth potentials. When ψ spreads or V varies sharply, averages deviate from any single trajectory, and full quantum treatment is required. This is why electron beams in old cathode-ray tubes trace classical paths, while electrons in transistors do not.

> **Misconception:** "Uncertainty means our instruments are too crude, and better instruments will reveal exact x and p together." Wrong. Δx and Δp are spreads over identically prepared systems measured with ideal instruments. No state exists with both spreads zero, Topic 3. Better instruments reduce added measurement noise toward zero. They do not reduce intrinsic spread below h/(4π).

## Estimating before integrating

Professional work estimates spreads before exact integrals. Rule: Δp is at least h/(4πΔx), kinetic scale at least (Δp)²/(2m), and for confined states actual values are within small factors of these bounds. Box ground state product 0.569(h/(2π)) versus minimum 0.5 shows factor near unity. Use bounds to reject impossible claims quickly. A claimed electron state in 0.1 nm with kinetic energy 0.01 eV fails uncertainty arithmetic and needs no further review. A claimed macroscopic quantum spread at millimetre scale fails in opposite direction.

Expectation values also obey inequalities worth memorising: ⟨x²⟩ ≥ ⟨x⟩², ⟨E⟩ ≥ E_ground for any state, variance never negative. If algebra gives negative variance, error is certain, not subtle. Check ⟨A²⟩, ⟨A⟩, normalization, and orthogonality in that order. These cheap checks catch sign, factor, and basis mistakes before they propagate into design numbers. Treat them as unit tests for hand calculation.

## Worked examples

**Example 1 — ⟨x⟩ and Δx in a box state.** ψ = √(2/L) sin(πx/L) on 0 ≤ x ≤ L. By symmetry of |ψ|² about L/2, ⟨x⟩ = L/2. ⟨x²⟩ = (2/L) ∫_0^L x² sin²(πx/L) dx = L²(1/3 − 1/(2π²)) ≈ 0.283 L². Then (Δx)² = 0.283L² − 0.25L² = 0.0327L², Δx ≈ 0.181L. Check bounds: Δx less than L/2, reasonable for a peaked distribution.

**Example 2 — ⟨p⟩ and Δp for the same state.** ψ real, so ⟨p⟩ = 0: standing wave, equal ± momentum. ⟨p²⟩ = ∫ ψ* (−(h/(2π))² d²ψ/dx²) dx = ((h/(2π))π/L)², since d²ψ/dx² = −(π/L)²ψ. So Δp = π(h/(2π))/L. Product ΔxΔp ≈ 0.181L × π(h/(2π))/L = 0.569 (h/(2π)). Compare minimum 0.5 (h/(2π)). Satisfies uncertainty, close to minimum. Good consistency check between two independent calculations.

**Example 3 — minimum packet.** A Gaussian packet saturates ΔxΔp = h/(4π). If Δx = 1.0 nm for an electron, Δp = h/(4π × 10⁻⁹) ≈ 5.3 × 10⁻²⁶ kg·m/s, Δv ≈ 5.8 × 10⁴ m/s. In 1 μs, velocity spread alone spreads position by about 5.8 × 10⁻² m if free. Wave packets spread. That is why free electrons do not stay as nanometre balls in flight.

## Calculation exercises

1. ψ normalized, ⟨x⟩ = 2.0 nm, ⟨x²⟩ = 5.0 nm². Find Δx.
2. Energy outcomes 1 eV (probability 0.36) and 3 eV (0.64). Find ⟨E⟩ and ΔE.
3. Electron confined Δx = 0.050 nm. Find minimum Δp, Δv, and (Δp)²/(2m) in eV.
4. A 70 kg person localized Δx = 1.0 mm. Find minimum Δv. Comment.
5. For ψ = √(2/L) sin(2πx/L) on 0 ≤ x ≤ L, state ⟨x⟩, ⟨p⟩, Δp by adapting Example 2.
6. Excited state lifetime 1.0 ns. Estimate minimum ΔE in eV.
7. ψ real and normalized, vanishing at infinities. Show ⟨p⟩ = 0 by noting the integrand structure or integration by parts.
8. Packet ⟨p⟩ = 1.0 × 10⁻²⁴ kg·m/s, electron mass. Using Ehrenfest with V = 0, how fast does ⟨x⟩ move, and what is ⟨p⟩ later?

## Essay prompts

1. Distinguish intrinsic spread, measurement error, and ignorance of a hidden exact value. Which does ΔA measure, and what experiment separates them?
2. Use uncertainty to explain why atoms do not collapse, with numbers. Where does the argument become hand-waving, and what replaces it?
3. Ehrenfest's theorem looks classical. State precisely when packet averages follow Newton and when they do not, with one device example each way.

## Solutions

1. (Δx)² = 5.0 − 4.0 = 1.0 nm², Δx = 1.0 nm.
2. ⟨E⟩ = 0.36 + 1.92 = 2.28 eV. ⟨E²⟩ = 0.36 + 5.76 = 6.12 eV². Variance 6.12 − 5.20 = 0.92 eV², ΔE ≈ 0.96 eV.
3. Δp ≥ 6.626 × 10⁻³⁴/(4π × 5.0 × 10⁻¹¹) ≈ 1.05 × 10⁻²⁴ kg·m/s. Δv ≈ 1.16 × 10⁶ m/s. Energy ≈ (1.05 × 10⁻²⁴)²/(2 × 9.11 × 10⁻³¹) ≈ 6.1 × 10⁻¹⁹ J ≈ 3.8 eV.
4. Δv ≥ 6.626 × 10⁻³⁴/(4π × 70 × 10⁻³) ≈ 7.5 × 10⁻³⁴ m/s. No practical consequence.
5. ⟨x⟩ = L/2 by symmetry, ⟨p⟩ = 0, Δp = 2π(h/(2π))/L = h/L.
6. ΔE ≥ h/(4π × 10⁻⁹) ≈ 5.3 × 10⁻²⁶ J ≈ 3.3 × 10⁻⁷ eV.
7. ⟨p⟩ = −i(h/(2π)) ∫ ψ dψ/dx dx = −i(h/(2π)) [ψ²/2] at infinities = 0, since ψ vanishes there.
8. d⟨x⟩/dt = ⟨p⟩/m ≈ 1.1 × 10⁶ m/s. With V = 0, d⟨p⟩/dt = 0, ⟨p⟩ constant.

Ensemble thinking prevents most interpretation disputes. One measurement gives eigenvalue. Many measurements give distribution, mean ⟨A⟩, spread ΔA. Theory predicts distribution. Comparing single outcome to expectation and declaring failure is category error, like comparing one coin toss to probability one half. Experiments therefore report counts, means, variances, and sample size. Standard error of mean falls as ΔA/√N for N trials, separate from intrinsic ΔA. Large N pins mean precisely while individual outcomes stay spread. Quantum randomness and statistical precision coexist without contradiction.

## Summary

Expectation ⟨A⟩ = ∫ ψ* A_op ψ dx is the ensemble average of outcomes, not a promised single result. Variance (ΔA)² = ⟨A²⟩ − ⟨A⟩² measures intrinsic spread, zero only for eigenfunctions. Uncertainty ΔxΔp ≥ h/(4π) follows from the commutator and sets atomic energy and size scales while vanishing macroscopically. Ehrenfest's theorem moves averages classically when packets are narrow and potentials smooth.

**What you can now do:** compute ⟨x⟩, ⟨p⟩, ⟨E⟩, variances, apply uncertainty quantitatively, and judge when classical trajectories approximate quantum averages.

Forward link: Topic 5 separates time from space when V does not depend on time, giving the time-independent equation and stationary states.
