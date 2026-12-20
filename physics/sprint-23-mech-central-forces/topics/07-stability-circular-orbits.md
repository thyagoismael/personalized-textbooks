# 7. Stability of Circular Orbits

Balance a ball at the bottom of a bowl: nudge it, it oscillates and settles (with friction) or keeps oscillating (without). Balance it on top of an upside-down bowl: nudge it, it falls away. A circular orbit is an equilibrium of the effective potential, and the same question applies: minimum or maximum of u_eff? For gravity the answer is minimum — circular orbits are stable, small radial perturbations produce small radial oscillations, slightly elliptical orbits. That is why the Solar System persists and why a satellite with a small deployment error does not spiral into Earth or escape. But stability is not automatic for every central force. Some force laws give unstable circles, and the boundary between the two behaviours is a clean calculation with a famous name attached: Bertrand's theorem.

Definitions first. **Stable** here means: a small radial perturbation (small change in r-dot or r, h held fixed) produces bounded small oscillation about r_circ, not growth away from it. This is radial stability at fixed h. Tangential perturbations change h and epsilon and move the particle to a nearby orbit — also bounded for gravity, but a different question. Keep the two apart.

## The criterion

Circular orbit at r₀ where du_eff/dr = 0. Perturb r = r₀ + x, small x. Radial equation r-double-dot = −du_eff/dr linearises to

$$x-double-dot = −(d²u_eff/dr² at r₀) x$$

If d²u_eff/dr² at r₀ is positive (minimum), x oscillates with **epicyclic frequency** kappa (radial oscillation frequency), kappa² = d²u_eff/dr² at r₀. If negative (maximum), x grows exponentially: unstable. If zero, higher-order terms decide; marginal.

For gravity u_eff = −mu/r + h²/(2r²). First derivative zero at r₀ = h²/mu. Second derivative: d²u_eff/dr² = −2mu/r³ + 3h²/r⁴. At r₀, h² = mu r₀, so kappa² = −2mu/r₀³ + 3mu/r₀³ = mu/r₀³. Thus kappa = √(mu/r₀³) = orbital angular frequency Omega = θ-dot = h/r₀² = √(mu/r₀³). Radial oscillation frequency equals orbital frequency exactly. Consequence: one radial oscillation per revolution, periapsis returns to the same direction each orbit, ellipse closes. That equality is special to inverse-square (and Hooke) force; in general kappa differs from Omega and periapsis precesses by angle 2π(Omega/kappa − 1) per radial cycle, giving rosette orbits.

General power-law potential u(r) = −C/r^n (C, n positive; gravity n = 1). u_eff = −C/r^n + h²/(2r²). Circular condition: nC/r₀^(n+1) = h²/r₀³, i.e. h² = nC/r₀^(n−2), requiring... a solution r₀ exists for any h when n is not 2. Second derivative at r₀ works out to kappa² = (2−n) h²/r₀⁴... verify sign: d²u_eff/dr² = −n(n+1)C/r^(n+2) + 3h²/r⁴; substitute C from circular condition, nC/r^(n+2) = h²/r⁴, giving kappa² = −(n+1)h²/r₀⁴ + 3h²/r₀⁴ = (2−n)h²/r₀⁴. So stable if n < 2, unstable if n > 2, marginal at n = 2. In force terms F proportional to 1/r^(n+1): stable circles need force falling off slower than 1/r³. Gravity (1/r²) and Hooke (proportional to r, n = −2 in this notation) are safely stable. A 1/r⁴ force (n = 3, Topic 3 Exercise 6) gives unstable circles: the particle either falls in or escapes after any nudge.

**Bertrand's theorem** (1873): the only central potentials for which all bound orbits are closed are u proportional to −1/r (Kepler) and u proportional to r² (Hooke). Stability (n < 2) is weaker than closure; many stable potentials give precessing rosettes. Nature chose 1/r² for gravity and electrostatics, so closed ellipses and atomic... careful: atoms are quantum, but the classical Coulomb problem shares the same mathematics, and its hidden symmetry (Runge–Lenz vector) explains both closure and hydrogen's degeneracy. That vector is beyond this sprint; knowing it exists is enough.

## Worked check 1: radial oscillation of a perturbed satellite

Circular orbit r₀ = 7000 km, Omega = v/r = 7544/7.00×10⁶ ≈ 1.078×10⁻³ rad/s, period 97.2 min. Give a small radial impulse delta-v_r = 10 m/s, h unchanged. Radial oscillation amplitude A = delta-v_r/kappa = 10/1.078×10⁻³ ≈ 9280 m, about 9.3 km. Radius oscillates between roughly 6991 and 7009 km, once per orbit, indefinitely in the ideal model. Energy added: (1/2)(10)² = 50 J/kg against |epsilon| = 2.85×10⁷ J/kg — a part in 570,000. Small cause, small bounded effect: stability quantified. Deployment errors of metres per second make kilometre-scale orbit variations, which station-keeping budgets handle. Contrast an unstable potential, where the same 10 m/s grows e-fold on timescale 1/|kappa| and the orbit is lost.

## Worked check 2: precession when kappa differs from Omega

Suppose a potential gives kappa = 0.90 Omega at some r₀ (a perturbed gravity-like law). Radial period T_r = 2π/kappa; angle swept in one radial cycle = Omega T_r = 2π/0.90 ≈ 400 degrees. Periapsis advances by about 40 degrees per radial oscillation: a rosette filling an annulus between r_p and r_a. Mercury's real precession is the tiny version: 43 arcseconds per century beyond Newtonian planetary effects, corresponding to kappa differing from Omega by about one part in ten million. Same mathematics, vastly different scale. Satellite J2 precession (Earth oblateness) is the engineered version, degrees per day, exploited for Sun-synchronous orbits (Appendix A.7).

Practical stability beyond the ideal model: real circular orbits face drag (energy loss, slow spiral in — not instability of the u_eff minimum, but epsilon changing), third-body perturbations (Moon destabilises some high Earth orbits over years), radiation pressure, and for Lagrange points a different stability analysis entirely (not central-force; restricted three-body). Do not confuse "circular orbit stable" with "satellite stays forever". Stability says perturbations do not grow by themselves; external agents still act.

> **Misconception:** "Stable circular orbit means the satellite returns to exactly the same circle after a perturbation." No — without dissipation nothing returns; the perturbed orbit is a slightly elliptical orbit oscillating about r₀ forever (ideal model). Stability means bounded and small, not self-healing. Returning to the original circle needs thrust or drag management. Likewise, "unstable" does not mean instant destruction; growth rate is set by |kappa|, and near-marginal cases drift slowly.

## Exercises

1. Circular orbit r₀ = 10,000 km around Earth. Compute Omega, kappa, orbital period, and radial oscillation amplitude from a 5.0 m/s radial impulse.
2. For u = −C/r^n, state stability for n = 0.5, 1, 1.5, 2, 3. Give corresponding force power laws.
3. Hooke potential u = (1/2)k'r². Find r₀ for given h, compute kappa² = d²u_eff/dr² at r₀, and compare kappa with Omega = h/r₀². What orbit shape and closure property result?
4. A potential gives kappa = 1.05 Omega. Compute periapsis shift per radial cycle in degrees and its direction (advance or regress).
5. Show kappa² = mu/r₀³ for gravity by computing d²u_eff/dr² and using h² = mu r₀. Then show Omega = kappa.
6. Satellite at r₀ = 7000 km gets tangential impulse +10 m/s instead of radial. Explain qualitatively and semi-quantitatively what orbit results and why it is still bounded. (Use epsilon and a.)
7. For n = 2 potential u = −C/r², u_eff = (h²/2 − C)/r². Analyse: for which h is there a barrier, a well, or neither? Why is there no stable circular orbit?
8. Estimate e-folding time for unstable circular orbit with |kappa| = 1.0×10⁻³ s⁻¹. A 1 m perturbation grows to 1 km in how long?

## Solutions

1. Omega = √(mu/r₀³) = √(3.984×10¹⁴/1.00×10²¹) = √(3.984×10⁻⁷) ≈ 6.31×10⁻⁴ rad/s. kappa = Omega (gravity). Period = 2π/Omega ≈ 9950 s ≈ 2.76 h. Amplitude = 5.0/6.31×10⁻⁴ ≈ 7920 m ≈ 7.9 km.
2. Stable for n < 2: n = 0.5 (force 1/r^1.5), n = 1 (gravity, 1/r²), n = 1.5 (force 1/r^2.5) stable. n = 2 (force 1/r³) marginal, no stable circle (Exercise 7). n = 3 (force 1/r⁴) unstable.
3. u_eff = (1/2)k'r² + h²/(2r²). Minimum: k'r₀ − h²/r₀³ = 0, r₀⁴ = h²/k'. kappa² = k' + 3h²/r₀⁴ = k' + 3k' = 4k', kappa = 2√k'. Omega = h/r₀² = √(k') (since r₀² = h/√k'). So kappa = 2 Omega: two radial oscillations per revolution. Orbit is an ellipse centred on the force centre (not focus), closed — Bertrand's second case.
4. Angle per radial cycle = 2π Omega/kappa = 360/1.05 ≈ 342.9 degrees. Periapsis shift = 342.9 − 360 = −17.1 degrees per cycle: regression (backward precession), since radial oscillation finishes before a full revolution.
5. d²u_eff/dr² = −2mu/r³ + 3h²/r⁴. At r₀ with h² = mu r₀: = −2mu/r₀³ + 3mu/r₀³ = mu/r₀³ = kappa². Omega = h/r₀² = √(mu r₀)/r₀² = √(mu/r₀³) = kappa. Equal, hence closed ellipse.
6. Tangential boost raises h and epsilon: new v = 7554 m/s at r = 7000 km. epsilon = (1/2)(7554)² − mu/r ≈ 2.853×10⁷ − 5.691×10⁷ = −2.838×10⁷ J/kg, still negative, bound. a = mu/(2|epsilon|) ≈ 7020 km. Boost point becomes periapsis, apoapsis about 7040 km. Bounded small ellipse; stability in the broader sense.
7. u_eff = (h²/2 − C)/r², monotone in r (no extremum at finite r unless coefficient zero). If h²/2 > C, u_eff positive, decreasing to 0: barrier, particle reflects, no circle. If h²/2 < C, u_eff negative, falling to −infinity as r → 0: particle spirals into centre. If equal, u_eff = 0, radial drift at constant r-dot. No minimum, no stable circular orbit. n = 2 is the cliff edge.
8. Growth x proportional to exp(|kappa| t). Factor 1000 needs ln(1000) ≈ 6.91 e-folds, t ≈ 6.91/1.0×10⁻³ = 6910 s ≈ 1.92 h. Unstable does not mean instant, but hours is fast on mission timescales.

## Essay prompts

1. Bertrand's theorem says only Kepler and Hooke potentials close all bound orbits. Explain why closure is a much stronger demand than stability, using kappa versus Omega and rosette orbits.
2. A mission planner says "circular orbits are stable, so our satellite needs no station-keeping." Correct the statement: separate u_eff stability from drag, J2, and third-body effects, with rough timescales for low Earth orbit.
3. Why does the equality kappa = Omega for gravity imply the Runge–Lenz vector / hidden symmetry idea, at least qualitatively? What observable would a small kappa−Omega difference produce, and where is it measured?

## Summary

Circular orbit = extremum of u_eff; stable iff minimum, kappa² = d²u_eff/dr² at r₀ positive, radial oscillations at epicyclic frequency kappa. Gravity: kappa = Omega = √(mu/r₀³), closed ellipses. Power law u = −C/r^n stable iff n < 2. Hooke: kappa = 2 Omega, centred ellipses. Bertrand: only Kepler and Hooke close all bound orbits. Stability means bounded small oscillation, not return to the original circle.

What you can now do: test circular-orbit stability for a given potential, compute kappa and perturbation amplitude, and predict precession from kappa/Omega.

Forward link: Topic 8 turns to unbound motion as a measurement tool — scattering — where hyperbola geometry from Topic 5 becomes cross-sections.
