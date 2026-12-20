# Evaluation — PHYS-020 Hamiltonian Mechanics and Phase Space

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show your steps, state units, and state constants used. Partial answers with correct setup are worth more than a bare final number.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

Constants you may use: g = 9.81 m/s²; h = 6.626×10⁻³⁴ J·s; ħ = 1.055×10⁻³⁴ J·s; k_B = 1.381×10⁻²³ J/K; 1 eV = 1.602×10⁻¹⁹ J.

## Calculation questions

1. Oscillator L = (1/2)m ẋ² − (1/2)k x², m = 2.0 kg, k = 50 N/m. Find p, H(x, p), Hamilton's equations, ω, period. At x = 0.30 m, ẋ = −1.0 m/s: find p, H, x_max, p_max, phase area enclosed, and action J.
2. Pendulum m = 0.80 kg, rod length a = 0.60 m. Write L, p_θ, H(θ, p_θ), and Hamilton's equations. Find separatrix energy, minimum θ̇ at the bottom for continuous rotation, and classify motion released from rest at θ = 150°.
3. Particle in polar coordinates, V(r) = −α/r, α = 10 J·m, m = 1.0 kg. Write H, identify cyclic coordinate and conserved quantity, write all Hamilton equations, and for p_θ = 2.0 kg·m²/s find circular-orbit radius and energy using effective potential.
4. Compute by rules (show steps): {x², p²}, {x p, p}, {sin x, p}, and {x p, H} for H = p²/(2m) + (1/2)k x². Evaluate the last at m = 0.50 kg, k = 200 N/m, x = 0.06 m, p = 0.80 kg·m/s, and interpret its sign.
5. Anisotropic oscillator H = (pₓ² + p_y²)/(2m) + (1/2)(kₓ x² + k_y y²), kₓ = 300 N/m, k_y = 100 N/m. Compute {L_z, H} in general, evaluate dL_z/dt at x = 0.10 m, y = 0.05 m, and state which quantities are conserved (H, Eₓ, E_y, L_z, pₓ) with one-line reasons.
6. Test canonicality by Poisson bracket: (a) Q = 3q, P = p/3; (b) Q = p, P = −q; (c) Q = q, P = 2p. For (a), write K(Q, P) when H = p²/(2m) + (1/2)k q². For oscillator m = 0.50 kg, k = 200 N/m, E = 1.0 J: find J = E/ω and phase area.
7. Liouville: (a) damped flow ẋ = p/m, ṗ = −k x − γ p/m with γ/m = 0.20 s⁻¹: divergence and area factor after 10 s. (b) Free particle m = 2.0 kg, initial phase rectangle Δx = 0.05 m, Δp = 0.40 kg·m/s: area, x-extent after 10 s, Δp after 10 s.
8. Coupled velocities: T = (1/2)m(q̇₁² + q̇₂²) + c q̇₁ q̇₂, m = 2.0 kg, c = 0.50 kg, V = 0. Find p₁, p₂ in terms of q̇; invert; write H(p₁, p₂). Evaluate p₁, p₂ at q̇₁ = 3.0 m/s, q̇₂ = −1.0 m/s and H there; check H equals T there.
9. Driven oscillator H = p²/(2m) + (1/2)k x² − F₀ x cos(Ωt), F₀ = 5.0 N, Ω = 40 rad/s. Write Hamilton's equations, compute dH/dt formula, evaluate at x = −0.02 m, sin(Ωt) = −1, and state whether H is conserved and whether energy flows in or out at that instant.
10. Double well V(x) = −(1/2)a x² + (1/4)b x⁴, a = 4.0, b = 1.0 (SI-consistent units), H = p²/(2m) + V(x), m = 1.0 kg. Find fixed points, classify centre/saddle, V at minima, separatrix energy, and classify motion with E = −2.0 J and E = +1.0 J.
11. Quantum/statistical regime: oscillator ω = 1.0×10¹⁴ rad/s at T = 300 K. Compute ħω in J and eV, k_B T in J and eV, ratio ħω/(k_B T), ground energy E₀, and Boltzmann factor ratio for ΔE = ħω. Classical or quantum? Justify.
12. Thermal oscillator k = 200 N/m, m = 0.50 kg, T = 300 K: equipartition mean total energy, rms x, rms p. Compare with E = 1.0 J workshop motion (x_max, p_max) and with phase area/h state count at E = 1.0 J, ω = 20 rad/s.

## Essay questions

1. Explain the full route L → pᵢ → H → Hamilton's equations to someone who knows Lagrangian mechanics, including Legendre transform idea, why q̇ must be eliminated from H, sign pattern, and when H equals / is conserved as energy. Use oscillator and one counterexample.
2. Phase portrait as diagnosis: pendulum loops, separatrix, rotation; fixed points centre/saddle; trajectories never cross (autonomous). Explain to a shopkeeper with numbers, and state where portrait reading fails or needs care (n > 1, friction, driving).
3. Poisson brackets as the algebra of mechanics: fundamentals, dF/dt = {F, H}, generators (p, L_z, H), conservation {F, H} = 0, canonical transformations preserving brackets. Connect at least three of these with explicit bracket calculations.
4. Bridges: brackets to commutators [q̂, p̂] = iħ, action/phase area to quantum grain h, ensembles ρ(H) and Boltzmann factor to statistical mechanics, Liouville underneath both. What survives each crossing, what breaks, and which dimensionless ratio decides the regime? Give numbers.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: canonical momenta/Legendre; Hamilton's equations; phase portraits/separatrix; Poisson brackets; conservation tests; canonical transformations/action-angle; Liouville; quantum/statistical bridge.
4. Did any explanation rely on a prerequisite you did not actually have (Lagrangian mechanics, partial derivatives, angular momentum, Gaussian/equipartition ideas)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
