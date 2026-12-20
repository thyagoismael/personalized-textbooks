# 3. The Effective Potential

A marble rolls in a curved bowl. Give it a sideways push and it will not reach the centre; it circles, spiralling in and out between two radii, as if an invisible wall pushed it away from the middle. No wall exists. Angular momentum conservation creates the wall: as r shrinks, transverse speed h/r must grow, and transverse kinetic energy grows as 1/r², eating the energy budget. The effective potential is the accounting trick that folds that cost into a single one-dimensional potential curve. Read the curve, and you can see allowed regions, turning points, circular orbits, and stability without solving any differential equation. This is the most practical tool in the sprint.

Setup: one particle (or the reduced-mass relative particle of Topic 2), central potential U(r), conserved L and E. Work per unit mass where convenient: specific energy epsilon = E/m, specific angular momentum h = L/m, specific potential u(r) = U(r)/m. For gravity u(r) = −mu/r with mu = GM (or G(m₁+m₂) for relative motion).

## Derivation in four lines

Total specific energy in polar coordinates:

$$epsilon = (1/2) r-dot² + (1/2) r² θ-dot² + u(r)$$

Replace θ-dot using h = r² θ-dot, so θ-dot = h/r² and the transverse kinetic term becomes (1/2) r² (h²/r⁴) = h²/(2r²). Then

$$epsilon = (1/2) r-dot² + u_eff(r), \quad u_eff(r) = u(r) + h²/(2r²)$$

The **effective potential** u_eff is the true potential plus the **centrifugal barrier** term h²/(2r²). The radial motion now looks exactly like a one-dimensional particle of unit mass moving in potential u_eff(r) with energy epsilon. Radial equation: r-double-dot = −du_eff/dr. Everything from one-dimensional potential analysis (PHYS-015) applies: allowed where epsilon is at least u_eff, turning points where epsilon = u_eff (there r-dot = 0), equilibrium (circular orbit) where du_eff/dr = 0, stable if that point is a minimum.

For gravity: u_eff(r) = −mu/r + h²/(2r²). As r → 0, the 1/r² barrier wins and u_eff → +infinity: a particle with any nonzero h can never reach the centre, no matter its energy. As r → infinity, u_eff → 0 from below (the −mu/r term dominates at large r). In between, u_eff dips to a single minimum. That shape — wall at small r, well, flattening to zero — is the entire story of Kepler orbits in one curve. Topic 4 reads orbit types off it; Topic 7 tests the minimum's stability.

The minimum: du_eff/dr = mu/r² − h²/r³ = 0 gives r_circ = h²/mu. There u_eff,min = −mu²/(2h²). A particle with epsilon exactly equal to that minimum sits at r_circ forever: circular orbit. Check with Topic 1 numbers: satellite h = 5.28×10¹⁰ m²/s, mu_E = 3.984×10¹⁴. r_circ = h²/mu = (5.28×10¹⁰)²/3.984×10¹⁴ = 2.79×10²¹/3.984×10¹⁴ ≈ 7.00×10⁶ m = 7000 km. Correct by construction, and epsilon_min = −mu/(2r_circ) ≈ −2.85×10⁷ J/kg. Note the virial pattern: kinetic energy per unit mass (1/2)v² = mu/(2r), potential −mu/r, total −mu/(2r). Total is minus the kinetic, half the potential. Memorise that ratio; it recurs.

## Worked check 1: turning points of an elliptical orbit

Satellite with perigee r_p = 6870 km, apogee r_a = 7870 km (Topic 5's example, previewed). Semi-major axis a = 7370 km. Specific energy epsilon = −mu/(2a) = −3.984×10¹⁴/(2 × 7.37×10⁶) ≈ −2.70×10⁷ J/kg. Perigee speed from vis-viva (derived in Topic 4): v_p = √(mu(2/r_p − 1/a)) ≈ 7869 m/s, so h = r_p v_p ≈ 5.41×10¹⁰ m²/s. Now read the effective potential: epsilon = −2.70×10⁷ lies above the minimum for this h, u_eff,min = −mu²/(2h²) ≈ −2.71×10⁷ J/kg, slightly below epsilon. The horizontal line epsilon cuts u_eff at exactly two radii: 6870 and 7870 km. Between them r-dot is nonzero; at them r-dot = 0 and the radial motion reverses. Those are the apsides. The orbit oscillates radially between turning points while θ advances — an ellipse, though proving the shape is Topic 5's job. Note how close epsilon is to the minimum: this orbit is nearly circular (e = 0.068), so the allowed radial band is narrow relative to r.

## Worked check 2: a non-gravity example, anchored spring

Potential u(r) = (1/2) k' r² per unit mass (k' = k/m, units 1/s²), say k' = 4.0 s⁻², and h = 2.0 m²/s. Then u_eff = 2.0 r² + 2.0/r² (J/kg, r in metres). Minimum where du_eff/dr = 4.0 r − 4.0/r³ = 0, so r⁴ = 1, r_circ = 1.0 m, u_eff,min = 2.0 + 2.0 = 4.0 J/kg. If epsilon = 5.0 J/kg, turning points solve 2r² + 2/r² = 5; multiply by r²: 2r⁴ − 5r² + 2 = 0, so r² = (5 ± √(25−16))/4 = (5 ± 3)/4, giving r² = 2.0 or 0.50, r = 1.41 m or 0.71 m. The particle oscillates between those radii. Same machine, different force law, no new ideas needed. That generality is the point: effective potential works for any central u(r), including ones with no closed-form orbit.

> **Misconception:** "The centrifugal barrier is a real outward force pushing the particle away, and u_eff is a real potential energy stored somewhere." No. In an inertial frame there is no outward force; there is only the central force and the kinematic cost of angular momentum. u_eff is bookkeeping: h²/(2r²) is transverse kinetic energy rewritten as a function of r. Treating it as stored potential leads to double-counting energy. The safe statement: radial motion obeys a one-dimensional equation with u_eff; total energy is still (1/2)v² + u(r). In a rotating frame a centrifugal pseudo-force does appear, but that is a different description, not needed here.

Edge cases. h = 0: no barrier, u_eff = u(r), motion is a straight line through the centre — radial infall, a degenerate ellipse. Large h: minimum moves out (r_circ = h²/mu) and shallows (u_eff,min = −mu²/(2h²)); fast-spinning particles cannot bind deeply. Repulsive potential (like charges, u = +k'/r): u_eff decreases monotonically, no minimum, no bound orbits, only scattering — Topic 8.

Reading a u_eff curve is a skill: sketch u(r), add h²/(2r²), draw the epsilon line, mark allowed region, turning points, minima. Do that before any algebra on an unfamiliar central force.

## Exercises

1. For gravity with mu = 3.984×10¹⁴ m³/s² and h = 6.00×10¹⁰ m²/s, find r_circ and u_eff,min. What circular speed does this imply?
2. A particle has epsilon = 0 and h nonzero in a gravitational field. Describe its radial motion from the u_eff curve: how many turning points, and what happens as r grows?
3. Sketch in words u_eff for u(r) = −mu/r with h = 0, and state the motion for epsilon negative.
4. Anchored spring, k' = 9.0 s⁻², h = 3.0 m²/s. Find r_circ and u_eff,min. (u_eff = (1/2)k'r² + h²/(2r²).)
5. Satellite at r = 7000 km, circular, epsilon = −2.85×10⁷ J/kg. A small radial impulse adds radial kinetic energy but does not change h. Using u_eff, explain why r will oscillate about 7000 km rather than drift away, provided epsilon stays negative.
6. For u(r) = −C/r⁴ (C positive, per unit mass), u_eff = −C/r⁴ + h²/(2r²). Show u_eff has a maximum, not a minimum, and state what that implies for circular orbits. (Topic 7 develops this.)
7. Compute h for a circular Earth orbit at r = 42,164 km (geostationary radius). Then verify r_circ = h²/mu returns the same radius.
8. A particle in gravity has epsilon = −1.00×10⁷ J/kg. Find a from epsilon = −mu/(2a) for Earth. If also h = 7.00×10¹⁰ m²/s, find r_circ for that h and compare u_eff,min with epsilon. Is the stated (epsilon, h) pair physically possible?

## Solutions

1. r_circ = h²/mu = 3.60×10²¹/3.984×10¹⁴ ≈ 9.04×10⁶ m = 9040 km. u_eff,min = −mu/(2r_circ) ≈ −2.20×10⁷ J/kg. Circular speed v = h/r_circ = 6.00×10¹⁰/9.04×10⁶ ≈ 6640 m/s; check √(mu/r) = √(4.41×10⁷) ≈ 6640 m/s. Consistent.
2. One turning point at small r where the barrier rises to epsilon = 0 line... precisely, u_eff = 0 at r = h²/(2mu), and u_eff is positive inside that radius, negative outside. Allowed region r at least h²/(2mu). Particle comes in from infinity, reaches minimum r = h²/(2mu) with r-dot = 0, returns to infinity. Parabolic trajectory (Topic 4).
3. u_eff = −mu/r, monotone increasing toward 0, no barrier, no minimum at finite r. With epsilon negative, allowed r up to r_max = mu/|epsilon|; particle falls to centre and (in the ideal point-mass model) passes through or collides. Straight-line oscillation if it could pass through; in reality, impact.
4. du_eff/dr = k'r − h²/r³ = 0 gives r⁴ = h²/k' = 9.0/9.0 = 1, r_circ = 1.0 m. u_eff,min = (1/2)(9.0)(1) + 9.0/2 = 4.5 + 4.5 = 9.0 J/kg. Note the two terms are equal at the minimum for the spring; for gravity the barrier term is half the magnitude of the potential term. Different force, different virial ratio.
5. The impulse raises epsilon above u_eff,min but h, hence the whole u_eff curve and its minimum at 7000 km, is unchanged. The epsilon line now cuts u_eff at two radii bracketing 7000 km; r oscillates between them. Escape would need epsilon at least 0. Small radial kicks make slightly elliptical orbits, not departures — stability, Topic 7.
6. du_eff/dr = 4C/r⁵ − h²/r³ = 0 gives r² = 4C/h². Second derivative there: d²u_eff/dr² = −20C/r⁶ + 3h²/r⁴; substituting h² = 4C/r² gives −20C/r⁶ + 12C/r⁶ = −8C/r⁶, negative: a maximum. Circular orbit exists at that r but is unstable; small radial displacement grows, particle falls in or escapes.
7. v = √(mu/r) = √(3.984×10¹⁴/4.2164×10⁷) = √(9.449×10⁶) ≈ 3074 m/s. h = r v ≈ 1.296×10¹¹ m²/s. h²/mu = 1.680×10²²/3.984×10¹⁴ ≈ 4.216×10⁷ m. Returns 42,164 km, as it must.
8. a = mu/(2|epsilon|) = 3.984×10¹⁴/2.00×10⁷ = 1.992×10⁷ m = 19,920 km. r_circ = h²/mu = 4.90×10²¹/3.984×10¹⁴ ≈ 1.230×10⁷ m. u_eff,min = −mu/(2r_circ) ≈ −1.62×10⁷ J/kg, below epsilon = −1.00×10⁷. Possible: epsilon above the minimum, so a non-circular bound orbit with that h exists. If epsilon were below u_eff,min, no orbit with that h could have so little energy — the pair would be impossible.

## Essay prompts

1. Explain the centrifugal barrier to someone who insists a real outward force must exist, using the marble-in-a-bowl or stone-on-string. What would a rotating-frame description say, and why do both descriptions agree on observable motion?
2. Why is reducing a two-dimensional orbit problem to a one-dimensional potential curve such a powerful move? Name two questions u_eff answers by inspection and one it cannot answer (think about the shape r(θ) or the time dependence).
3. A potential u(r) = −C/r² (C positive). Analyse u_eff for various h relative to C: when is there a barrier, when does the particle spiral into the centre? Connect to the idea that inverse-square force is a borderline case.

## Summary

With h conserved, radial motion is one-dimensional motion in u_eff(r) = u(r) + h²/(2r²) at energy epsilon. For gravity u_eff has a wall at small r, one minimum at r_circ = h²/mu with value −mu²/(2h²), and tends to 0 at infinity. Turning points, allowed regions, and circular orbits are read off the curve. The barrier term is transverse kinetic energy in disguise, not stored potential.

What you can now do: construct and read u_eff for any central potential, find circular-orbit radius and energy from h, and locate turning points.

Forward link: Topic 4 classifies orbits by epsilon sign; Topic 5 extracts the orbit shape r(θ); Topic 7 examines the minimum's stability in general.
