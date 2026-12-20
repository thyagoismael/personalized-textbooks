# 3. Normal Frequencies by the Eigenvalue Method

A machine frame carries two motors of different masses on different mounts, linked by the frame's own flexibility. No symmetry to guess from, yet the frame still has exactly two vibration patterns it prefers, and if a motor's rotation frequency lands on one of them the frame shakes violently. Finding those patterns without guessing is a standard piece of linear algebra: the eigenvalue problem. This topic builds it for two oscillators, including unequal ones, so that Topic 5 can scale it to chains, buildings, and molecules, where nobody guesses anything by hand.

## Setting up: assume a mode, solve for its frequency

A normal mode means both coordinates oscillate at one frequency ω with fixed amplitudes A₁, A₂ (signs included): x₁ = A₁ cos(ωt + φ), x₂ = A₂ cos(ωt + φ). Substitute into the equations of motion from Topic 1. Since x'' = −ω²x for such motion, the time dependence cancels, leaving purely algebraic equations for the amplitudes:

$$( \omega_0^2 + \kappa - \omega^2) A_1 - \kappa A_2 = 0$$
$$- \kappa A_1 + (\omega_0^2 + \kappa - \omega^2) A_2 = 0$$

In matrix form, M A = ω² A, where A is the column (A₁, A₂) and

$$M = \begin{pmatrix} \omega_0^2+\kappa & -\kappa \\ -\kappa & \omega_0^2+\kappa \end{pmatrix}$$

Definitions: an **eigenvalue** of a matrix M is a number λ such that M A = λ A for some non-zero vector A; that A is an **eigenvector**. Here λ = ω², so eigenvalues are squared normal frequencies and eigenvectors are mode shapes. The word eigen is German for "own": the system's own frequencies and patterns, properties of the hardware, not of how you start it.

## The determinant condition

The amplitude equations are homogeneous: A₁ = A₂ = 0 always solves them, but that is no motion at all. A non-trivial solution exists only when the determinant of the coefficient matrix is zero:

$$(\omega_0^2 + \kappa - \omega^2)^2 - \kappa^2 = 0$$

So ω₀² + κ − ω² = ±κ, giving ω² = ω₀² or ω² = ω₀² + 2κ — exactly Topic 2's results, now derived rather than guessed. For each frequency, one amplitude equation fixes the ratio: ω² = ω₀² gives κA₁ − κA₂ = 0, so A₂ = A₁, shape (1, 1). ω² = ω₀² + 2κ gives −κA₁ − κA₂ = 0, so A₂ = −A₁, shape (1, −1). Only ratios are determined; overall scale is set by initial conditions. That is why mode shapes are quoted normalised, for example (1, 1)/√2, so that the sum of squares is 1.

This determinant condition, det(M − λI) = 0, is the **characteristic equation**. For N oscillators it is a polynomial of degree N in λ = ω², with N roots: N modes, as promised. For N beyond about 4 nobody expands it by hand; computers solve the eigenvalue problem numerically, which is what modal-analysis software does for a bridge or an engine block with millions of degrees of freedom.

## Unequal oscillators

Now let the two oscillators have different natural frequencies, ω₁ and ω₂ (different masses or springs), still coupled by κ (take equal masses so κ is the same both ways; the general mass case needs one extra step, noted below). The matrix becomes

$$M = \begin{pmatrix} \omega_1^2+\kappa & -\kappa \\ -\kappa & \omega_2^2+\kappa \end{pmatrix}$$

The characteristic equation is quadratic in λ = ω²:

$$\lambda = \frac{\omega_1^2+\omega_2^2}{2} + \kappa \pm \sqrt{ \left(\frac{\omega_1^2-\omega_2^2}{2}\right)^2 + \kappa^2 }$$

Read this formula; it contains the physics of Topic 1's detuning. If κ = 0, the roots are ω₁² and ω₂²: uncoupled, each mode is one oscillator alone, shapes (1, 0) and (0, 1). If ω₁ = ω₂, the roots are ω₀² and ω₀² + 2κ: the symmetric case. In between, the square root is always larger than |ω₁² − ω₂²|/2, so the two frequencies are pushed apart by coupling — **level repulsion**. The modes never cross; as you tune ω₂ through ω₁, the frequencies approach, repel, and exchange character. Atomic physics, molecular orbitals, and coupled resonators all show the same avoided crossing, because it is the same 2-by-2 matrix.

Mode shapes tilt accordingly. With strong detuning, |ω₁² − ω₂²| much larger than κ, each mode is mostly one oscillator with a small admixture of the other, of relative size about κ/(ω₁² − ω₂²). That small admixture is why a detuned neighbour barely moves: the mode that mass 1 excites contains almost no mass 2.

## Worked check 1: detuned bench system

Keep m = 0.50 kg, k_c = 5.0 N/m (κ = 10 s⁻²), but soften spring 2 so ω₁ = 10 rad/s (k₁ = 50 N/m) and ω₂ = 8.0 rad/s (k₂ = mω₂² = 32 N/m). Then (ω₁² + ω₂²)/2 = (100 + 64)/2 = 82; half-difference = 18. λ = 82 + 10 ± √(18² + 10²) = 92 ± √424 = 92 ± 20.6. So λ₁ = 71.4, λ₂ = 112.6, giving ω = 8.45 and 10.61 rad/s. Check limits: uncoupled frequencies were 8.0 and 10; coupling pushed them apart to 8.45 and 10.61, each moved away from the other, as level repulsion requires. Shapes: for λ₂ = 112.6, first row: (100 + 10 − 112.6)A₁ − 10A₂ = 0, so A₂ = −0.26A₁. The fast mode is mostly mass 1, with mass 2 moving oppositely at 26% amplitude. For λ₁, A₂ = 3.86A₁, i.e. shape (0.26, 1) after rescaling: mostly mass 2. Note the shapes are orthogonal as vectors: (1, −0.26)·(0.26, 1) = 0.26 − 0.26 = 0. That is general for symmetric matrices and is what makes mode decomposition clean.

## Worked check 2: strong coupling

Bench system with k_c = 50 N/m, as stiff as the wall springs: κ = 100 s⁻². ω_s = 10 rad/s still (spring unstretched in phase), ω_a = √(100 + 200) = √300 ≈ 17.3 rad/s. Splitting Δω = 7.3 rad/s, no longer small. The weak-coupling estimate κ/ω₀ = 10 rad/s overshoots badly. Lesson: Δω ≈ κ/ω₀ is a weak-coupling approximation; the exact square-root formulas cost nothing, so use them and keep the approximation for intuition and order-of-magnitude checks.

A note on unequal masses: with m₁ ≠ m₂ the matrix in coordinates x is not symmetric, but rescaling coordinates by √m (mass-weighted coordinates) restores symmetry, eigenvalues stay real and positive, and shapes are orthogonal in the mass-weighted sense. Software does this automatically via the generalised eigenvalue problem K A = ω² M A, with stiffness matrix K and mass matrix M. You only need the idea: frequencies come from stiffness versus inertia, mode by mode.

> **Misconception:** "Eigenvalues are a maths trick with no physical meaning; the real frequencies are ω₁ and ω₂ of the parts." Backwards. ω₁ and ω₂ are frequencies the parts *would* have alone, which they never are once connected. The measurable resonances of the assembled system — the peaks you find by shaking it, Topic 6 — are the eigenvalues. Parts do not vibrate; systems do.

## Exercises

Calculation (solutions at the end):

1. Bench system: write M, its eigenvalues, frequencies, and normalised shapes.
2. κ = 30 s⁻², ω₀ = 10 rad/s. Find both frequencies exactly and by Δω ≈ κ/ω₀; compare.
3. ω₁ = 12, ω₂ = 9.0 rad/s, κ = 15 s⁻². Find both normal frequencies.
4. For Exercise 3, find the amplitude ratio A₂/A₁ in each mode.
5. Two identical oscillators, ω₀ = 20 rad/s, measured modes at 20 and 21 rad/s. Find κ and k_c if m = 0.25 kg.
6. Show from the general formula that κ = 0 returns λ = ω₁², ω₂² (assume ω₁ > ω₂).
7. ω₁ = 10, ω₂ = 10.5 rad/s, κ = 10 s⁻². Find frequencies and say whether modes look symmetric-like or localised.
8. A mode shape is (3, 4) in some units. Normalise it. What fraction of (squared-amplitude) motion is in coordinate 2?

Essay:

1. Explain level repulsion to a colleague using two tuning forks and a sliding mass that tunes one fork through the other's frequency. What is observed?
2. Why must eigenvalues ω² be positive for a stable structure, and what would a negative eigenvalue mean physically? Connect to a column buckling.
3. Modal software reports frequencies and shapes for a machine frame. Explain why those two outputs, plus damping estimates, are nearly everything an engineer needs to predict vibration response.

### Solutions

1. M = [[110, −10], [−10, 110]] s⁻². λ = 100, 120 s⁻²; ω = 10, 10.95 rad/s. Shapes (1, 1)/√2 and (1, −1)/√2.
2. ω_s = 10; ω_a = √(100 + 60) = 12.65 rad/s; Δω = 2.65. Approximation κ/ω₀ = 3.0 rad/s, 13% high.
3. Mean of squares: (144 + 81)/2 = 112.5; half-difference 31.5. λ = 127.5 ± √(31.5² + 15²) = 127.5 ± 34.9. λ = 92.6, 162.4; ω = 9.62, 12.74 rad/s.
4. Fast mode λ = 162.4: (144 + 15 − 162.4)A₁ = 15A₂, A₂/A₁ = −0.23. Slow mode: (159 − 92.6)A₁ = 15A₂, A₂/A₁ = 4.43. Mostly one oscillator each.
5. ω_a² = ω₀² + 2κ: 441 = 400 + 2κ, κ = 20.5 s⁻². k_c = mκ = 5.1 N/m.
6. λ = mean + 0 ± |half-difference| = the larger and smaller of ω₁², ω₂² respectively.
7. Mean squares (100 + 110.25)/2 = 105.1; half-diff 5.1; λ = 115.1 ± √(26 + 100) = 115.1 ± 11.2; ω = 10.19, 11.24 rad/s. Detuning small versus coupling: shapes near (1, ±1), symmetric-like, full energy exchange expected.
8. Norm = 5, normalised (0.6, 0.8). Coordinate 2 carries 0.64, i.e. 64% of squared amplitude.

## Summary

Assuming modal motion x = A cos(ωt + φ) turns the coupled equations into the eigenvalue problem M A = ω² A; the determinant condition gives normal frequencies, amplitude ratios give shapes. Coupling repels frequencies (avoided crossing) and mixes shapes; strong detuning localises modes on single oscillators. You can now find modes for unequal pairs and read modal-analysis output. Forward: Topic 4 uses the two frequencies to explain beats and complete energy exchange, and Topic 5 scales the eigenvalue idea to N oscillators.
