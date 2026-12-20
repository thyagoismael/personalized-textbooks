# 3. Separation of Variables for the Heat Equation

A piano string sounds one note, but analysis shows it is a sum of harmonics. A hot rod is similar: its temperature profile is a sum of sine-shaped **modes**, each decaying exponentially at its own rate, finer modes dying faster. Separation of variables is the machine that finds those modes. You already own the parts: ODEs (PHYS-007) and Fourier series (PHYS-009). This topic assembles them.

## The problem

Rod 0 ≤ x ≤ L, ends held at 0 (subtract any steady part first if ends are held at nonzero values; see Exercise 7):

uₜ = α²uₓₓ, u(0, t) = u(L, t) = 0, u(x, 0) = f(x).

We want u for t > 0 given the initial profile f.

## Step 1: assume a product

Try u(x, t) = X(x)T(t), a shape X whose amplitude T changes in time. Substitute: X T′ = α² X″ T. Divide by α²XT:

T′/(α²T) = X″/X.

Left side depends only on t, right only on x, yet they are equal for all x and t. Both must equal one constant, call it −λ (the minus sign is a choice we justify below):

X″ + λX = 0, T′ + α²λT = 0.

One PDE became two ODEs. The BCs become X(0) = X(L) = 0 (T is not identically zero). The spatial ODE with its BCs is an **eigenvalue problem**: nontrivial solutions X exist only for special values of λ, the **eigenvalues**, with corresponding **eigenfunctions** X.

## Step 2: solve the eigenvalue problem

Case λ < 0: write λ = −μ². X″ − μ²X = 0 gives exponentials; X(0) = 0 forces X = C sinh(μx), and X(L) = C sinh(μL) = 0 forces C = 0. Only the trivial solution. Case λ = 0: X = Ax + B; both BCs give A = B = 0. Trivial again. Case λ > 0: X = A cos(√λ x) + B sin(√λ x). X(0) = 0 gives A = 0. X(L) = B sin(√λ L) = 0 with B ≠ 0 requires √λ L = nπ, n = 1, 2, 3, …

Eigenvalues λₙ = (nπ/L)², eigenfunctions Xₙ(x) = sin(nπx/L).

This is why we wrote −λ: only λ > 0 gives nontrivial modes, and then T′ = −α²λT gives decay, Tₙ(t) = e^(−α²λₙt), as physics demands. Had we chosen the other sign convention, the algebra would force it back. Each mode is

uₙ(x, t) = e^(−α²(nπ/L)²t) sin(nπx/L).

Verify by substitution: ∂ₜuₙ = −α²(nπ/L)²uₙ; ∂ₓₓuₙ = −(nπ/L)²uₙ; so α²∂ₓₓuₙ = ∂ₜuₙ. Ends: sin 0 = sin nπ = 0. Correct.

## Step 3: superpose and fit the initial condition

The PDE and BCs are linear and homogeneous, so any sum of modes is a solution:

u(x, t) = Σₙ₌₁^∞ bₙ e^(−α²(nπ/L)²t) sin(nπx/L).

At t = 0: f(x) = Σ bₙ sin(nπx/L), a Fourier sine series. From PHYS-009, orthogonality gives

bₙ = (2/L) ∫₀^L f(x) sin(nπx/L) dx.

That completes the solution. Three ideas did all the work: product ansatz, eigenvalue problem from BCs, superposition plus Fourier coefficients from the IC. Every separation problem in this sprint is this same skeleton with different ODEs.

## Reading the solution

Mode n has n half-waves along the rod and decay rate α²(nπ/L)², proportional to n². Fine structure (large n) dies fast; after time of order L²/(α²π²), essentially only n = 1 remains, then it too decays to the steady state 0. This is the mathematics behind smoothing: the rod forgets details of f quickly and remembers only its broad shape, briefly. It also explains irreversibility: running backwards would multiply mode n by e^(+α²(nπ/L)²t), so microscopic noise in high modes explodes. Backward heat flow is ill-posed, exactly as Topic 1 warned.

> **Misconception:** "Separation assumes the solution is a product X(x)T(t), so it only finds special solutions." The product is an ansatz for building blocks, not a claim about the full solution. Superposition of infinitely many product modes represents general f, via Fourier's theorem. One mode is special; the sum is general.

## Worked example 1: constant initial temperature

f(x) = 100 (rod uniformly 100 °C, ends suddenly held at 0). bₙ = (200/L)∫₀^L sin(nπx/L)dx = (200/(nπ))(1 − cos nπ). So bₙ = 400/(nπ) for odd n, 0 for even n.

u(x, t) = (400/π)[e^(−α²π²t/L²)sin(πx/L) + (1/3)e^(−9α²π²t/L²)sin(3πx/L) + …].

Check t = 0 at x = L/2: (400/π)[1 − 1/3 + 1/5 − …] = (400/π)(π/4) = 100. Correct (Leibniz series). Check symmetry: f is symmetric about L/2, even modes are antisymmetric about L/2, so their absence is expected. Numbers: steel, L = 0.5 m, α² = 1.7×10⁻⁵. Fundamental time constant τ₁ = L²/(α²π²) ≈ 1,490 s ≈ 25 min (Topic 2). Mode 3 decays 9 times faster, τ₃ ≈ 2.8 min. At t = 25 min, centre temperature ≈ (400/π)e⁻¹ sin(π/2) ≈ 127 × 0.368 ≈ 47 °C, higher modes negligible. Limiting behaviour: t → ∞ gives 0, the steady state. Correct.

## Worked example 2: insulated ends

Change BCs to uₓ(0, t) = uₓ(L, t) = 0 (insulated). Eigenvalue problem X″ + λX = 0, X′(0) = X′(L) = 0. Now λ = 0 works: X₀ = constant. For λ > 0: X = A cos(√λ x) (X′(0) = 0 kills the sine), X′(L) = 0 gives √λ L = nπ. Eigenfunctions cos(nπx/L), n = 0, 1, 2, …, eigenvalues (nπ/L)². Solution:

u = a₀/2 + Σₙ₌₁^∞ aₙ e^(−α²(nπ/L)²t) cos(nπx/L), aₙ = (2/L)∫₀^L f(x) cos(nπx/L)dx.

The n = 0 mode never decays: a₀/2 is the spatial average of f. Physics check: insulated rod conserves total heat, so it must settle to the average temperature, not zero. The mathematics knew. Always run this check: what does the t → ∞ limit say, and does conservation agree?

## Exercises

1. For f(x) = sin(2πx/L) + 3sin(5πx/L), write u(x, t) directly (ends at 0). Which term survives longer?
2. Compute bₙ for f(x) = x on 0 ≤ x ≤ L, ends at 0. (Integrate by parts.)
3. A rod L = 1 m, α² = 10⁻⁴ (copper-like), f = 50 sin(πx). Temperature at centre after 100 s? After 1000 s?
4. Show λ < 0 gives only trivial X for Neumann BCs too, except check λ = 0 separately.
5. Insulated rod, f(x) = 20 + 10cos(πx/L). Write u(x, t) and its limit as t → ∞. Verify total heat conservation qualitatively.
6. Ends at 0, f(x) = 100 for 0 < x < L/2, 0 for L/2 < x < L. Compute b₁ and b₂. (Integrals of sine over half interval.)
7. Ends held at u(0,t) = 0, u(L,t) = 60, initial f(x) = 0. Find steady part v(x), set w = u − v, state the problem for w and its first coefficient.
8. Estimate how many modes matter at time t if α²t/L² = 0.01. Use decay factor e^(−n²π²×0.01) and find n where it falls below e⁻³ ≈ 0.05.

## Solutions

1. u = e^(−4α²π²t/L²)sin(2πx/L) + 3e^(−25α²π²t/L²)sin(5πx/L). The n = 2 term survives longer (rate ∝ n²); the initially larger n = 5 term is gone first.
2. bₙ = (2/L)∫₀^L x sin(nπx/L)dx = (2L/(nπ))(−cos nπ) = 2L(−1)^(n+1)/(nπ). Check dimensions: bₙ has units of f, here length. Correct.
3. u = 50e^(−α²π²t)sin(πx); centre sin(π/2) = 1. t = 100: exponent −10⁻⁴×9.87×100 = −0.0987, u ≈ 50×0.906 ≈ 45.3. t = 1000: exponent −0.987, u ≈ 50×0.373 ≈ 18.6. Units °C if f was.
4. λ = −μ²: X = A cosh(μx) + B sinh(μx); X′ = μ(A sinh μx + B cosh μx); X′(0) = μB = 0 gives B = 0; X′(L) = μA sinh(μL) = 0 gives A = 0. Trivial. λ = 0: X = Ax + B, X′ = A = 0, X = B constant: nontrivial, the conserved average mode.
5. u = 20 + 10e^(−α²π²t/L²)cos(πx/L). Limit 20, the average of f (cosine averages to zero). Heat moves from left half to right half until uniform; none leaves. Consistent.
6. bₙ = (200/L)∫₀^(L/2) sin(nπx/L)dx = (200/(nπ))(1 − cos(nπ/2)). b₁ = 200/π ≈ 63.7. b₂ = (100/π)(1 − cos π) = 200/π ≈ 63.7. (b₄ = 0, pattern period 4 in n.)
7. v = 60x/L (steady, satisfies BCs, vₓₓ = 0). w = u − v satisfies heat equation, w(0,t) = w(L,t) = 0, w(x,0) = −60x/L. Coefficients from Exercise 2 with f = −60x/L: bₙ = −120(−1)^(n+1)/(nπ) = 120(−1)ⁿ/(nπ). So u = 60x/L + Σ 120(−1)ⁿ/(nπ) e^(−α²(nπ/L)²t) sin(nπx/L). Limit t → ∞: 60x/L. Correct.
8. Need n²π²(0.01) > 3, n² > 30.4, n ≥ 6 negligible. Keep about 5 modes. At α²t/L² = 0.1, n ≥ 2 already negligible: one mode suffices. This is why numerical and analytical truncations work after short times.

## Essay prompts

1. Why do high modes decay as n² rather than n? Connect curvature of sin(nπx/L) to the heat equation's uₓₓ.
2. A colleague proposes reconstructing yesterday's temperature profile from today's measurements. Use the mode decay factors to explain why this fails in practice even with good instruments.
3. Explain, without equations first and then with them, why an insulated rod settles to its average temperature while a rod with ends at 0 settles to 0.

## Summary

Separation u = X(x)T(t) splits the heat equation into X″ + λX = 0 with BCs (eigenvalues λₙ = (nπ/L)², eigenfunctions sin or cos depending on BCs) and T decaying as e^(−α²λₙt). Superposition plus Fourier coefficients from the initial profile gives the full solution. Fine modes die as n²; long-time behaviour is the steady state, or the conserved average if insulated.

What you can now do: solve the heat equation on a rod with Dirichlet or Neumann ends for any initial profile, and estimate mode lifetimes and truncation error.

Forward link: Topic 5 reuses this exact skeleton for the wave equation, where T oscillates instead of decaying; Topic 8 generalises the eigenvalue idea.
