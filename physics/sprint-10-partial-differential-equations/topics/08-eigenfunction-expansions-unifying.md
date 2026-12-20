# 8. Eigenfunction Expansions: The Unifying Picture

One rod, one string, one plate — you have solved seven problems that looked different and were secretly one problem. In each, boundary conditions selected a discrete set of spatial shapes (eigenfunctions), the PDE acted on each shape by simple multiplication or a simple ODE, and superposition rebuilt the general solution. This topic names the machine, states when it works, and shows where it leads: quantum mechanics, structural vibration, signal processing, and every numerical method that truncates a series. Recognising the machine is worth more than any single solution formula.

## The pattern, tabulated

Spatial operator: L = −d²/dx² on [0, L] (or −∇² on a domain), with BCs. Eigenvalue problem L X = λX. Then:

| Problem | Mode time/space factor | Mode fate |
|---|---|---|
| Heat uₜ = −α²Lu | e^(−α²λₙt) | decays, rate ∝ λₙ |
| Wave uₜₜ = −c²Lu | cos(c√λₙt), sin(c√λₙt) | oscillates, frequency ∝ √λₙ |
| Laplace Lu = 0 | — | only λ = 0 mode survives (if BCs allow) |
| Poisson Lu = −f | coefficient −fₙ/λₙ | damped by 1/λₙ |

Same eigenfunctions, same eigenvalues; the PDE decides what each mode does. Dirichlet ends: sin(nπx/L), λₙ = (nπ/L)². Neumann ends: cos(nπx/L), n = 0, 1, …, including λ₀ = 0. Rectangle: products of sines, λ_nm = (nπ/a)² + (mπ/b)². Disk: Bessel functions (not derived here) with eigenvalues from Bessel zeros. Sphere: spherical harmonics, the shapes of atomic orbitals and Earth's gravity field. Domain and BCs choose the function family; the logic never changes.

## Why eigenfunctions work: orthogonality and completeness

Eigenfunctions of L with these BCs are **orthogonal**: ∫₀^L XₙX_m dx = 0 for n ≠ m. Proof sketch: integrate by parts twice, ∫Xₙ(−X_m″) = ∫Xₙ′X_m′ (boundary terms vanish by BCs) = ∫(−Xₙ″)X_m, so λ_m∫XₙX_m = λₙ∫XₙX_m, and λₙ ≠ λ_m forces the integral to zero. Orthogonality is what makes coefficient extraction a single integral instead of solving infinitely many coupled equations. **Completeness** — any reasonable f expands in the eigenfunctions — is Fourier's theorem in 1D and its generalisation (Sturm-Liouville theory) for other operators and domains. Eigenvalues are real and, for −d²/dx² with Dirichlet/Neumann BCs, nonnegative: λ = ∫(X′)²/∫X² ≥ 0 by the same integration by parts. That is why heat decays (e^(−α²λt), λ ≥ 0) and wave frequencies are real (√λ). Sign of λ is stability.

This is linear algebra in infinite dimensions. A symmetric matrix has orthogonal eigenvectors and real eigenvalues; L is a symmetric operator, eigenfunctions are its eigenvectors, expansion in eigenfunctions is change to the basis where L is diagonal. PHYS-004's diagonalisation, with functions instead of vectors. Quantum mechanics is literally this: Hamiltonian operator, eigenfunctions = stationary states, eigenvalues = energies, superposition = general state, time factor e^(−iEₙt/ℏ) per mode — the wave/heat pattern with imaginary exponent. A particle in a box has sin(nπx/L) states and energies ∝ n², your rod modes wearing different clothes.

## Worked example 1: one expansion, three answers

Rod/string/plate strip, L = π for clean numbers, initial/source profile f(x) = sin x + (1/4)sin 3x. Eigenvalues λ₁ = 1, λ₃ = 9.

Heat (α² = 1): u = e^(−t)sin x + (1/4)e^(−9t)sin 3x. At t = 1: amplitudes 0.368 and 0.25 × 1.23×10⁻⁴ ≈ 3×10⁻⁵. Fine mode gone.

Wave (c = 1, g = 0): u = cos t sin x + (1/4)cos 3t sin 3x. Amplitudes never decay; shape repeats at t = 2π.

Poisson (−u″ = f, i.e. u″ = −f): u = sin x + (1/4)(1/9)sin 3x = sin x + (1/36)sin 3x. Fine mode damped by 9.

Same input, three fates, each verified by substitution using L sin(nx) = n² sin(nx). If you can run this example from memory, you understand the sprint.

## Worked example 2: truncation and error

Approximating f by N modes: error energy is sum of discarded coefficients squared (Parseval). For the plucked string (Topic 5), Aₙ ~ 1/n², so energy per mode ~1/n⁴ and a few modes capture nearly everything. For constant f with Dirichlet ends (Topic 3), bₙ ~ 1/n, energy ~1/n², convergence slower, Gibbs overshoot near the discontinuity at the ends. Practical rule: smoothness of f controls coefficient decay, which controls how many modes you need — in analysis, in audio compression, in finite-element meshes. Discontinuities are expensive everywhere in applied mathematics.

> **Misconception:** "Eigenfunction expansion is a trick for rectangles and rods." It is the spectral theorem for symmetric operators. Rectangles merely give sines you can write down. Irregular domains still have eigenfunctions — you compute them numerically (finite elements) instead of by formula. Vibration modes of a car body, acoustic modes of a room, and quantum states of a molecule are all this machine with numerically found eigenfunctions.

## Where the machine stops

Nonlinear PDEs (Topic 1, Burgers) break superposition; modes couple and transfer energy between scales — turbulence is that coupling, which is why it is hard. Variable coefficients (k(x) in Topic 2) keep orthogonality with a weight function but eigenfunctions lose closed form. Unbounded domains give continuous spectrum: Fourier transform instead of series, PHYS-009's other half. Time-dependent BCs or sources are handled by expanding them too and solving a forced ODE per mode (variation of parameters, PHYS-007): each mode is a damped or undriven oscillator responding to its share of the forcing, resonance when forcing frequency hits c√λₙ. Knowing the boundary of a method is part of knowing the method.

## Exercises

1. For L = −d²/dx², Dirichlet on [0, L], verify orthogonality ∫₀^L sin(πx/L)sin(2πx/L)dx = 0 by product-to-sum identity.
2. Show λ ≥ 0 for Neumann BCs using λ∫X² = ∫(X′)². When is λ = 0?
3. f = sin 2x on [0, π]. Give heat solution (α² = 1), wave solution (c = 1, g = 0), Poisson solution (−u″ = f). Verify one by substitution.
4. A mode has λ = 100. Heat α² = 0.01: decay time constant? Wave c = 3: frequency ν? Poisson damping factor?
5. Expand f(x) = x(π − x) on [0, π] in sine series far enough to give b₁ and b₃. (Known integral or integrate by parts twice.) Comment on decay rate vs constant f.
6. Quantum particle in box: energies Eₙ ∝ n². If E₁ = 1 eV, E₃ = ? Wavelength of photon emitted in 3 → 1 transition, using E = hc/λ, hc = 1240 eV·nm.
7. Room acoustics: rectangular room a = 5 m, b = 4 m, height ignored, c = 343. Lowest mode frequency (n=1,m=0 type, cos modes)? Why do small rooms have boomy bass at specific notes?
8. Forced mode: T″ + ω²T = cos(Ωt), T(0) = T′(0) = 0, Ω ≠ ω. State qualitatively what happens as Ω → ω and name the phenomenon.

## Solutions

1. sin A sin B = [cos(A − B) − cos(A + B)]/2 = [cos(πx/L) − cos(3πx/L)]/2. Integral 0 to L: each cosine integrates over whole half-periods to 0. Orthogonal, as claimed.
2. Multiply −X″ = λX by X, integrate: −∫XX″ = λ∫X². Integration by parts: −[XX′]₀^L + ∫(X′)² = λ∫X². Neumann X′ = 0 at ends kills boundary term. So λ = ∫(X′)²/∫X² ≥ 0. λ = 0 iff X′ ≡ 0, X constant: the conserved-average mode.
3. λ₂ = 4. Heat: u = e^(−4t)sin 2x. Wave: u = cos 2t sin 2x. Poisson: u = (1/4)sin 2x. Verify wave: uₜₜ = −4cos 2t sin 2x; uₓₓ = −4cos 2t sin 2x; equal with c = 1.
4. Heat rate α²λ = 1, time constant 1 s. Wave ω = c√λ = 30 rad/s, ν = 30/(2π) ≈ 4.8 Hz. Poisson factor 1/λ = 0.01.
5. bₙ = (2/π)∫₀^π x(π − x)sin(nx)dx = 4(1 − cos nπ)/(πn³)... evaluating: b₁ = 8/π ≈ 2.55? Check: standard result bₙ = 8/(πn³) for odd n, 0 for even. b₁ = 8/π ≈ 2.546, b₃ = 8/(27π) ≈ 0.094. Decay 1/n³, faster than constant f's 1/n, because f is continuous and vanishes at ends (matches BCs), smoother. Sanity at x = π/2: f = π²/4 ≈ 2.467; series b₁ − b₃ + … ≈ 2.546 − 0.094 = 2.452, close, converging.
6. E₃ = 9 eV. Photon energy 8 eV, λ = 1240/8 = 155 nm, ultraviolet. Same n² law as heat decay rates and string mode energies.
7. Cos modes, λ = (π/a)² + (mπ/b)²; lowest nonzero along longest dimension: ν = c/(2a) = 343/10 = 34.3 Hz. Next modes at c/(2b) = 42.9 Hz, c√((1/a)² + (1/b)²)/2 ≈ 54.9 Hz: sparse, separated resonances in bass range, so notes near them boom and others vanish. Larger rooms: denser modes, smoother response.
8. Particular solution amplitude ∝ 1/(ω² − Ω²) grows without bound as Ω → ω; at Ω = ω, response grows linearly in t (in undamped model). Resonance. Damping caps amplitude; design avoids coincidence or adds damping (Topic 5).

## Essay prompts

1. Explain the unifying picture to someone who has only done linear algebra: operator, eigenvectors, diagonalisation, and why heat/wave/Poisson differ only in what each mode does.
2. Where does eigenfunction expansion fail or need modification: nonlinearity, irregular domain, unbounded domain? For each, say what replaces it.
3. Pick one system you care about (instrument, building, room, atom, circuit) and identify its operator, eigenfunctions, eigenvalues, and what resonance or decay means there.

## Summary

Boundary conditions plus a symmetric spatial operator give orthogonal eigenfunctions and real nonnegative eigenvalues. Heat decays each mode as e^(−α²λₙt), waves oscillate at c√λₙ, Poisson divides by λₙ. Completeness lets arbitrary data expand in modes; smoothness controls coefficient decay and truncation error. This is diagonalisation in infinite dimensions, and it is the skeleton of quantum mechanics and structural dynamics.

What you can now do: recognise the eigenfunction machine in new problems, predict mode fates from λₙ, estimate truncation needs, and state the method's limits.

Forward link: this completes the PDE sprint; eigenfunctions return as quantum states, normal modes of coupled systems, and numerical eigenproblems in later graph nodes.
