# 4. Second-order homogeneous ODEs and the characteristic equation

Pull a mass on a spring sideways and let go. It oscillates. Newton's second law: mass times acceleration equals spring force, m d²x/dt² = −kx, where x is displacement from equilibrium and k is the spring stiffness. Rearranged: d²x/dt² + (k/m)x = 0. Second order, because acceleration is a second derivative. To predict the motion you need two facts at the start: where it is, x(0), and how fast it is moving, x'(0). One initial condition per order, as promised in Topic 1.

This topic solves second-order linear homogeneous equations with constant coefficients:

a y'' + b y' + c y = 0, with a, b, c constants, a ≠ 0.

Springs, pendulums (small angles), LC circuits, and beam deflections in simplified form all live here. Topic 5 adds damping and driving; the machinery starts now.

## 4.1 Try an exponential

Guess y = e^(rt) for some constant r to be found. Exponentials are the functions whose derivatives are multiples of themselves: y' = re^(rt), y'' = r²e^(rt). Substitute:

a r²e^(rt) + b re^(rt) + c e^(rt) = e^(rt)(ar² + br + c) = 0.

Since e^(rt) is never zero, need ar² + br + c = 0. This quadratic is the **characteristic equation** (or auxiliary equation). Its roots r₁, r₂ decide everything. The guess was not luck: differentiation turns exponentials into algebra, so the ODE becomes a polynomial problem you already know how to solve.

Because the equation is linear and homogeneous, sums of solutions are solutions (**superposition**). With two distinct roots, the general solution is y = Ae^(r₁t) + Be^(r₂t), with A, B fixed by the two initial conditions. Are there solutions beyond these combinations? For constant-coefficient linear equations, no: two independent solutions span all of them. That is a theorem; use it.

> **Misconception:** "Guessing e^(rt) is a trick that might miss solutions." For this class of equations it provably finds all of them. The risk is not the guess; it is applying the method where coefficients are not constant. y'' + xy = 0 has no such exponential solutions, and needs other tools.

## 4.2 Case 1: distinct real roots

Worked example 1. Solve y'' − 3y' + 2y = 0, y(0) = 1, y'(0) = 0. Characteristic: r² − 3r + 2 = (r − 1)(r − 2) = 0, roots 1 and 2. General: y = Ae^t + Be^(2t). y(0) = A + B = 1. y' = Ae^t + 2Be^(2t), y'(0) = A + 2B = 0. Subtract: B = −1, A = 2. So y = 2e^t − e^(2t). Check: y' = 2e^t − 2e^(2t), y'' = 2e^t − 4e^(2t). Then y'' − 3y' + 2y = (2 − 6 + 4)e^t + (−4 + 6 − 2)e^(2t) = 0. Correct. Behaviour: both roots positive, so solutions grow; the e^(2t) term eventually dominates and y → −∞. Positive roots mean instability, as in Topic 2. Both roots negative would mean decay to zero: stable, no oscillation.

## 4.3 Case 2: repeated root

If the discriminant b² − 4ac = 0, the characteristic equation has one repeated root r. Then e^(rt) is only one solution; a second, independent one is t·e^(rt). General solution: y = (A + Bt)e^(rt). Where does the t come from? One honest route: solve with roots r and r + ε, subtract, divide by ε, let ε → 0; the limit produces t e^(rt). Another: substitute y = v(t)e^(rt) into the ODE and watch it reduce to v'' = 0, so v = A + Bt. Either way, verify by substitution, which is decisive.

Worked example 2. Solve y'' + 4y' + 4y = 0, y(0) = 1, y'(0) = 0. Characteristic r² + 4r + 4 = (r + 2)², root r = −2 repeated. y = (A + Bt)e^(−2t). y(0) = A = 1. y' = Be^(−2t) − 2(A + Bt)e^(−2t), y'(0) = B − 2A = 0, so B = 2. y = (1 + 2t)e^(−2t). Check: y' = 2e^(−2t) − 2(1 + 2t)e^(−2t) = −4te^(−2t). y'' = −4e^(−2t) + 8te^(−2t). Then y'' + 4y' + 4y = e^(−2t)[(−4 + 8t) − 16t + 4(1 + 2t)] = e^(−2t)(0) = 0. Correct. Behaviour: rises slightly? No: y' = −4te^(−2t) ≤ 0 for t ≥ 0, so y decays monotonically from 1 to 0, faster than a plain e^(−2t) tail would suggest at first, with the polynomial factor losing to the exponential eventually. This is **critical damping**, the boundary case of Topic 5: fastest return to equilibrium without oscillation. Door closers and instrument needles are tuned near it.

## 4.4 Case 3: complex roots and oscillation

If b² − 4ac < 0, roots are complex: r = α ± iβ, where i² = −1. Euler's formula e^(iθ) = cos θ + i sin θ turns e^((α + iβ)t) into e^(αt)(cos βt + i sin βt). Real and imaginary parts are each real solutions, so the general real solution is

y = e^(αt)(A cos βt + B sin βt).

Read it: e^(αt) is the envelope (decay if α < 0, growth if α > 0), cos and sin oscillate with angular frequency β (radians per second if t is in seconds), period 2π/β.

Worked example 3, the spring. x'' + 9x = 0, x(0) = 0.10 m, x'(0) = 0. Characteristic r² + 9 = 0, r = ±3i, so α = 0, β = 3. x = A cos 3t + B sin 3t. x(0) = A = 0.10. x' = −3A sin 3t + 3B cos 3t, x'(0) = 3B = 0, B = 0. x = 0.10 cos 3t metres. Check: x'' = −0.90 cos 3t = −9x. Correct. Period 2π/3 ≈ 2.09 s, frequency 3/(2π) ≈ 0.48 Hz. Units: 9 here is k/m with units 1/s², so β = √(k/m) has units 1/s. If k = 90 N/m and m = 10 kg, k/m = 9 /s². Consistent. No damping, so amplitude stays 0.10 m forever — the model's idealisation, removed in Topic 5.

Worked example 4. Solve y'' + 2y' + 5y = 0, y(0) = 1, y'(0) = 0. Characteristic r² + 2r + 5 = 0, r = [−2 ± √(4 − 20)]/2 = −1 ± 2i. α = −1, β = 2. y = e^(−t)(A cos 2t + B sin 2t). y(0) = A = 1. Differentiate: y' = −e^(−t)(A cos 2t + B sin 2t) + e^(−t)(−2A sin 2t + 2B cos 2t). y'(0) = −A + 2B = 0, so B = 1/2. y = e^(−t)(cos 2t + (1/2) sin 2t). Check at t = 0: y = 1, y' = 0 as required; full substitution follows the same algebra as the root derivation, and the envelope e^(−t) guarantees decay. Oscillation period π ≈ 3.14 s inside a decaying envelope with time constant 1 s: only a couple of visible swings. That ratio — oscillation speed versus decay speed — is the design variable of Topic 5.

> **Misconception:** "Complex roots mean the solution is imaginary and unphysical." The complex exponentials come in conjugate pairs and combine into real cosines and sines. Complex numbers here are bookkeeping for oscillation. The measured displacement is real at every instant.

## 4.5 Reading the roots

Before solving fully, read the roots for behaviour. Real part α: sign decides growth or decay, size decides speed. Imaginary part β: oscillation frequency. Two negative real roots: overdamped decay, no oscillation. Repeated negative root: critical damping. Complex with negative α: damped oscillation. Pure imaginary: undamped oscillation. Any positive real part: instability. This table is the whole of Topic 5 in embryo, and later it becomes poles in control theory and eigenvalues in Topic 7. Same objects, new names.

## Exercises

1. Solve y'' − 5y' + 6y = 0, general solution. State the long-term behaviour.
2. Solve y'' + 6y' + 9y = 0 with y(0) = 2, y'(0) = 0.
3. Solve y'' + 16y = 0 with y(0) = 0, y'(0) = 8. Give period and amplitude.
4. Solve y'' + 4y' + 13y = 0, general solution. Give envelope time constant and oscillation period.
5. A spring-mass system has m = 2 kg, k = 50 N/m, no damping. Write the ODE, find angular frequency and period.
6. Solve y'' − 4y = 0 with y(0) = 3, y'(0) = 2.
7. Solve y'' + 2y' + y = 0 with y(0) = 0, y'(0) = 1.
8. For y'' + by' + 4y = 0, find the value of b > 0 giving a repeated root, and describe behaviour for smaller and larger b.

## Solutions

1. r² − 5r + 6 = (r − 2)(r − 3), y = Ae^(2t) + Be^(3t). Both roots positive: generic solutions grow without bound. Unstable.
2. (r + 3)² = 0, r = −3. y = (A + Bt)e^(−3t). A = 2. y' = Be^(−3t) − 3(A + Bt)e^(−3t), y'(0) = B − 6 = 0, B = 6. y = (2 + 6t)e^(−3t). Check y'(0) = 6 − 6 = 0. Correct; decays to zero.
3. r = ±4i, y = A cos 4t + B sin 4t. A = 0. y' = 4B cos 4t (with A = 0), y'(0) = 4B = 8, B = 2. y = 2 sin 4t. Amplitude 2, period 2π/4 = π/2 ≈ 1.57. Check: y'' = −32 sin 4t = −16y. Correct.
4. r = [−4 ± √(16 − 52)]/2 = −2 ± 3i. y = e^(−2t)(A cos 3t + B sin 3t). Envelope time constant 1/2 (units of t), period 2π/3 ≈ 2.09.
5. 2x'' + 50x = 0, x'' + 25x = 0. β = 5 rad/s, period 2π/5 ≈ 1.26 s. Check units: k/m = 25 /s², √ = 5 /s. Correct.
6. r² − 4 = 0, r = ±2. y = Ae^(2t) + Be^(−2t). A + B = 3, y' = 2Ae^(2t) − 2Be^(−2t), 2A − 2B = 2, A − B = 1. So A = 2, B = 1. y = 2e^(2t) + e^(−2t). Check y(0) = 3, y'(0) = 4 − 2 = 2. Correct.
7. (r + 1)² = 0, y = (A + Bt)e^(−t). A = 0. y' = Be^(−t) − (A + Bt)e^(−t), y'(0) = B = 1. y = te^(−t). Check: y' = (1 − t)e^(−t), y'' = (t − 2)e^(−t); y'' + 2y' + y = e^(−t)[(t − 2) + 2(1 − t) + t] = 0. Correct. Rises to max 1/e ≈ 0.37 at t = 1, then decays.
8. Discriminant b² − 16 = 0, b = 4. For 0 < b < 4: complex roots, damped oscillation. For b > 4: two negative real roots, overdamped decay without oscillation. b = 4 is critical damping.

## Essay prompts

1. Why does trying y = e^(rt) work, and what property of exponentials is being used? What would you try if the equation were y'' + xy = 0, and why would the same guess fail?
2. The repeated-root case needs t·e^(rt). Explain where the extra t comes from, in words a careful non-specialist could follow.
3. A door closer either slams (oscillates past closed), creeps (slow), or closes fast and stops. Map each behaviour to root types and say which you would tune for and why.

## Summary

For a y'' + b y' + c y = 0, try y = e^(rt); the characteristic equation ar² + br + c = 0 gives the roots. Distinct real roots: Ae^(r₁t) + Be^(r₂t). Repeated root: (A + Bt)e^(rt). Complex α ± iβ: e^(αt)(A cos βt + B sin βt). Real parts govern growth/decay, imaginary parts oscillation. Two initial conditions fix A and B.

**What you can now do:** solve constant-coefficient homogeneous second-order IVPs and predict behaviour from the roots before computing.

**Used later in:** Topic 5 damping and resonance, mechanical vibrations, RLC circuits, and eigenvalue problems in Topic 7 (node math-ordinary-differential-equations).
