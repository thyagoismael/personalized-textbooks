# 5. Three or More Oscillators: Counting and Picturing Modes

Stretch a line of identical masses joined by springs between two walls — an air-track demonstration, a guitar string's atoms, a row of coupled pendulums on a museum wall. Pluck the middle mass and the motion looks chaotic for a while, energy sloshing along the line. Yet the system is exactly solvable in the same way as two masses: it has as many normal modes as masses, each a standing-wave pattern with a definite number of humps, each at its own frequency. This topic counts and pictures those modes, because the pattern you see here — more humps, higher frequency, shapes like sampled sine waves — is the bridge from oscillators to waves, strings, and quantum particles in boxes.

## The chain and its equations

Take N identical masses m in a line, connected by springs of stiffness k to their neighbours and to fixed walls at both ends. (Note the model change: here the springs between masses are the only springs; there is no separate wall spring per mass as in the bench system. This is the string-like chain.) Displacement of mass n is x_n. Its equation involves both neighbours:

$$m x_n'' = k(x_{n-1} - x_n) + k(x_{n+1} - x_n) = k(x_{n+1} - 2x_n + x_{n-1})$$

with x₀ = x_{N+1} = 0 at the walls. The combination x_{n+1} − 2x_n + x_{n-1} is a discrete second derivative: it measures curvature of the displacement pattern. A straight-line pattern has zero curvature and no restoring force; a sharply zigzag pattern has large curvature and strong restoring force. That one observation predicts the whole mode ordering.

## Modes of the chain

Guess a mode shape sampled from a sine: A_n = sin(nθ) for some θ, all masses oscillating at frequency ω. Substituting, using sin((n+1)θ) + sin((n−1)θ) = 2 sin(nθ) cos θ, the equation reduces to

$$\omega^2 = (2k/m)(1 - \cos\theta) = (4k/m)\sin^2(\theta/2)$$

The wall condition A_{N+1} = sin((N+1)θ) = 0 forces (N+1)θ = jπ for integer j, so θ_j = jπ/(N+1), j = 1, 2, ..., N. Exactly N modes, as degree-of-freedom counting demands. Mode j has shape A_n = sin(n j π/(N+1)) and frequency

$$\omega_j = 2\sqrt{k/m}\ \sin\left(\frac{j\pi}{2(N+1)}\right)$$

Definitions: j is the **mode index**; mode 1, the **fundamental**, is a single hump, all masses moving the same way, lowest frequency. Higher j means more sign changes along the chain — more curvature — and higher frequency, up to mode N, the near-zigzag, masses alternating direction, highest frequency approaching 2√(k/m) for large N. A **node** is a point that stays still in a mode; mode j of a string-like chain has j − 1 interior nodes (between masses, approximately). Mode shapes for different j are orthogonal (sum over n of A_n B_n = 0), so any initial displacement decomposes uniquely into modes, exactly as q_s and q_a did for N = 2.

Check against N = 2 with this chain model (springs k to walls and between): ω₁ = 2√(k/m) sin(π/6) = √(k/m); ω₂ = 2√(k/m) sin(π/3) = √(3k/m). Shapes: j=1: sin(π/3), sin(2π/3) = (0.87, 0.87), symmetric. j=2: sin(2π/3), sin(4π/3) = (0.87, −0.87), antisymmetric. Same patterns as before; frequencies differ from the bench system because the spring layout differs (there, wall springs k and coupling k_c gave ω₀ and √(ω₀² + 2κ)). Models differ in detail; mode logic does not.

## Worked check 1: three masses

N = 3, m = 0.50 kg, k = 50 N/m, so √(k/m) = 10 rad/s. Frequencies: ω_j = 20 sin(jπ/8): j=1: 20 sin(22.5°) = 7.65 rad/s; j=2: 20 sin(45°) = 14.14 rad/s; j=3: 20 sin(67.5°) = 18.48 rad/s. Shapes (n = 1, 2, 3): j=1: sin(π/4), sin(π/2), sin(3π/4) = (0.71, 1, 0.71), one hump, centre largest. j=2: sin(π/2), sin(π), sin(3π/2) = (1, 0, −1): centre mass is a node, ends opposite. j=3: sin(3π/4), sin(3π/2), sin(9π/4) = (0.71, −1, 0.71): centre opposite to ends, near-zigzag. Sanity check j=2 by hand: centre still, each end mass has springs to wall and to stationary centre, total stiffness 2k, so ω = √(2k/m) = √200 = 14.14 rad/s. Matches. Always hand-check one mode this way when you can; it catches index errors.

## Worked check 2: plucking the centre

Displace only the centre mass of the three-mass chain by d, release from rest. Which modes appear? Mode 2 has a node at the centre, so it cannot be excited by a centre displacement (orthogonality: (0, d, 0)·(1, 0, −1) = 0). Modes 1 and 3 share the job: (0, 1, 0) = a(0.71, 1, 0.71) + b(0.71, −1, 0.71) requires a = −b from the end components and a − b = 1 from the centre, so a = 0.5, b = −0.5. Centre motion: x₂ = (d/2)[cos(7.65t) + cos(18.48t)], a two-frequency beat-like motion, while ends move oppositely in the two modes and partially cancel. General rule: excitation at a mode's node does not excite that mode — the same selection rule as Topic 2, now with spatial pattern. Guitarists use it: plucking at the midpoint suppresses even harmonics, giving a mellower tone; plucking near the bridge excites many modes, brighter.

## Free ends, rings, and other boundaries

Boundary conditions change the menu, not the method. A chain with free ends (no wall springs) has a zero-frequency mode: all masses translate together, no spring stretched — rigid-body motion, ω = 0. A molecule in space has such modes (translation and rotation, Topic 8). A ring of N masses (periodic boundary) has travelling-wave modes and degenerate pairs, the seed of Topic 7's dispersion relation. A building fixed at the base and free at the top has modes like a cantilever: fundamental sway, then higher shapes with nodes up the height. In every case: count degrees of freedom, expect that many modes, lowest mode smoothest, highest most zigzag.

> **Misconception:** "With many oscillators the motion is basically chaos, so modes stop being useful." For linear systems, no: N modes exactly describe everything, however messy the sum looks. Chaos needs nonlinearity (Topic: mech-chaos). The practical difficulty is different — real structures have thousands of modes, but usually only the lowest few, or those near a driving frequency, carry significant energy, so engineers truncate. Truncation is a controlled approximation, not surrender.

## Exercises

Calculation (solutions at the end):

1. N = 3 chain, m = 0.50 kg, k = 50 N/m: list ω_j and f_j for j = 1, 2, 3.
2. N = 5, √(k/m) = 10 rad/s. Find ω₁ and ω₅. Ratio?
3. N = 4: write the mode-2 shape values sin(n·2π/5), n = 1..4, and identify nodes/signs.
4. Large N: what is the maximum possible mode frequency in terms of k, m? For k = 50, m = 0.50?
5. N = 3 chain: initial displacement (d, 0, 0). Which modes are excited? (Use dot products with shapes, unnormalised is fine for zero/non-zero.)
6. A string-like chain N = 9, √(k/m) = 100 rad/s. Estimate ω₁ using sin(x) ≈ x, and compare with exact.
7. Free-ended chain of 3 masses, springs k between them only. One mode has ω = 0; give its shape and explain. Guess the highest mode shape.
8. Mode j = 3 of N = 7: how many interior nodes, and at which mass positions is displacement zero (if any)?

Essay:

1. Explain why higher modes have higher frequencies using curvature, without formulas, then connect to why a short string sounds higher than a long one.
2. A row of 20 coupled pendulums is started with only the end pendulum displaced. Describe qualitatively what happens and explain it with modes rather than with energy "hopping" from pendulum to pendulum. When is the hopping picture actually useful?
3. Why does plucking a guitar string at its midpoint suppress even harmonics, and how would you excite mainly the third harmonic?

### Solutions

1. ω = 7.65, 14.14, 18.48 rad/s; f = 1.22, 2.25, 2.94 Hz.
2. ω₁ = 20 sin(π/12) = 20 × 0.259 = 5.18 rad/s. ω₅ = 20 sin(5π/12) = 20 × 0.966 = 19.3 rad/s. Ratio 3.73, not 5 — frequencies crowd near the top, unlike a continuous string's exact harmonics.
3. sin(72°) = 0.95, sin(144°) = 0.59, sin(216°) = −0.59, sin(288°) = −0.95. Shape (0.95, 0.59, −0.59, −0.95): one sign change between masses 2 and 3, node there.
4. ω_max → 2√(k/m) = 20 rad/s. No mode exceeds it; the chain is a low-pass system.
5. Dot with (0.71,1,0.71): 0.71d, non-zero. With (1,0,−1): d, non-zero. With (0.71,−1,0.71): 0.71d, non-zero. All three modes excited; end excitation is broadband in mode space.
6. ω₁ = 200 sin(π/20) ≈ 200 × 0.156 = 31.3 rad/s exact-ish; approximation 200 × π/20 = 31.4 rad/s. Excellent, because mode 1 is smooth.
7. Shape (1, 1, 1): rigid translation, springs unstretched, no restoring force. Highest mode near-zigzag, roughly (1, −2, 1)-like (exact: (1, −2, 1)/norm, ω = √(3k/m)).
8. j − 1 = 2 interior nodes. Shape sin(3nπ/8): zeros need 3n/8 integer: n = 8 only, which is the wall; so no mass sits exactly at a node; nodes fall between masses.

## Summary

N coupled oscillators have N normal modes; for a fixed-end chain, shapes are sampled sines sin(njπ/(N+1)) and frequencies ω_j = 2√(k/m) sin(jπ/(2(N+1))), rising with mode index and crowding near 2√(k/m). Excitation at a node misses that mode. You can now count, sketch, and compute modes for chains and recognise fundamental versus higher shapes. Forward: Topic 6 drives coupled systems externally, where each mode resonates separately; Topic 7 lets N grow into a continuous string.
