# Topic 6 — Conductors in Electrostatic Equilibrium: Where Charge Must Sit

Put excess charge on a metal ball: it migrates to the outer surface, not through the volume. Put charge inside a hollow metal container without touching walls: equal opposite charge appears on the inner wall, the original amount on the outer wall. Both follow from free charge moving until the driving field vanishes, plus Gauss's law. This topic proves the conductor results and sets up shielding, Topic 7.

## Equilibrium means E = 0 inside the metal

A **conductor** contains charges free to move through the material, electrons in a metal. **Electrostatic equilibrium** is the state after all motion has stopped: no currents, charge distribution static. If **E** were nonzero at any point inside the conducting material, free charges there would feel force q**E** and move, contradicting equilibrium. Therefore, in equilibrium,

$$ E = 0 \text{ everywhere inside the conducting material} $$

This is the master fact. Everything else follows. Note the scope: inside the material, not inside a hollow cavity in the conductor, and not outside near the surface. Also note it is an equilibrium statement. While charge is still redistributing, or while a current flows in a wire, **E** inside the metal is small but nonzero; that is how circuits work. Electrostatics is the settled state.

First consequence: net charge resides on the surface. A Gaussian surface inside the metal, just below the outer surface, has **E** = 0 on it, flux zero, so Q_enc = 0: the interior contains no net charge. Net charge Q must lie between that surface and the boundary, on the surface. Locally ρ = 0 inside, consistent with ∇·**E** = ρ/ε₀. Surface density σ may vary on an irregular conductor, larger at sharper curvature, Topic 7.

Second consequence: the field just outside a conductor is perpendicular to the surface. If **E** outside had a component parallel to the surface, free surface charge would move along the surface under that component, contradicting equilibrium. So tangential E at the surface is zero, **E** meets the surface at right angles, and field lines strike conductor surfaces perpendicularly. Topic 7 finds the magnitude, E = σ/ε₀ just outside.

## Cavities and induced charge

Now hollow out a cavity inside the conductor. Two cases matter. **Empty cavity:** no charge inside the hollow. A Gaussian surface in the metal surrounding the cavity has **E** = 0 on it, flux zero, so total charge enclosed is zero. The cavity is empty, so net charge on the cavity wall is zero. Stronger: **E** = 0 everywhere in the empty cavity too, whatever charges sit outside the conductor or on its outer surface. Proof sketch: a field line in the cavity would have to start and end on the cavity wall, since no charge is inside; but the wall is one conductor, and moving along the field line from start to end would change potential, while the wall endpoints are at the same potential, contradiction. Potential is next sprint's language; the conclusion stands now: an empty cavity in a conductor is field-free. This is electrostatic shielding, the Faraday cage principle.

**Cavity containing charge q:** place charge q inside the hollow, not touching walls. Gaussian surface in the metal around the cavity: **E** = 0 on it, flux zero, so enclosed charge totals zero. Enclosed charge is q plus charge on the inner cavity wall, so inner wall carries exactly −q, induced, spread over the wall in whatever pattern makes **E** = 0 in the metal. If the conductor itself had net charge Q, conservation puts the rest on the outer surface: outer charge = Q + q. Outside the conductor, the field is then exactly as if total charge Q + q sat on the outer surface distribution; details of q's position inside the cavity do not affect the exterior field at all. Inside the cavity, **E** is generally nonzero, determined by q and the induced −q on the wall. Ground the conductor and outer charge drains away if no external fields act: inner wall −q, outer surface neutral, exterior field zero. Cavity charge is hidden from outside, the principle of shielded electrometers and Faraday-cup charge measurement.

> **Misconception:** "Charge on a conductor spreads evenly over the surface." Only on a sphere, or by symmetry. On an irregular conductor σ varies, concentrating at sharp points and edges, thinning in flat or concave regions. What is uniform is not σ but the condition **E** = 0 inside and field perpendicular outside. Assuming uniform σ on a pointed conductor underestimates tip field badly, which is where corona and breakdown start.

Another misconception: "E = 0 inside a conductor means a cavity inside it also has E = 0, always." Only if the cavity is empty. Put charge in the cavity and its field fills the cavity, terminating on induced −q on the wall, while the metal itself remains field-free. The Gaussian surface argument distinguishes metal from cavity precisely; do not blur them.

## Worked checks

**Check 1 — solid conducting sphere.** Radius 0.10 m, Q = +5.0 μC on its surface. Inside metal, r < 0.10 m: E = 0. Just outside surface: E = kQ/R² = 8.99 × 10⁹ × 5.0 × 10⁻⁶/0.010 ≈ 4.5 × 10⁶ N/C radially outward, perpendicular to surface as required. At r = 0.20 m: ≈ 1.1 × 10⁶ N/C. The jump at the surface, from 0 to 4.5 × 10⁶, is σ/ε₀ with σ = Q/(4πR²) ≈ 4.0 × 10⁻⁵ C/m²: σ/ε₀ ≈ 4.5 × 10⁶ N/C. Consistent, and above air breakdown, so in air this charge would leak away by corona; in vacuum or oil it could stand.

**Check 2 — cavity charge, neutral conductor.** Charge q = +2.0 μC inside a cavity in an initially neutral conductor, Q = 0. Inner wall: −2.0 μC. Outer surface: Q + q = +2.0 μC. Field in metal: 0. Field outside: as from total +2.0 μC on outer surface; if outer surface is a sphere radius 0.15 m, E just outside = k(2.0 × 10⁻⁶)/(0.15)² ≈ 8.0 × 10⁵ N/C. Move q around inside the cavity: inner-wall pattern changes, cavity field changes, exterior field unchanged. That independence is testable and is the basis of the ice-pail experiment.

**Check 3 — connected spheres, unequal radii.** Two conducting spheres, radii 0.020 m and 0.060 m, far apart, connected by a thin wire, total charge 8.0 μC. Connected conductors in equilibrium share the same potential; for spheres potential scales as Q/R (next sprint makes this precise), so charge divides in proportion to radius: small sphere 2.0 μC, large 6.0 μC. Surface densities: σ ∝ Q/R², so σ_small/σ_large = (2.0/0.00040)/(6.0/0.0036) = 3.0. Surface field likewise three times larger on the small sphere. Smaller radius, same potential, stronger surface field: the seed of the lightning-rod and corona-point behaviour in Topic 7.

## Calculation exercises

1. A solid conducting sphere radius 0.10 m carries Q = +5.0 μC. Find E at r = 0.050 m, just outside the surface, and r = 0.20 m.
2. Charge q = +2.0 μC sits in a cavity inside a neutral conductor. Find inner-wall charge, outer-surface charge, and E in the metal.
3. A conductor with net charge Q = −3.0 μC has a cavity containing q = +1.0 μC. Find inner-wall and outer-surface charges.
4. Charge q = +4.0 μC sits in a cavity inside a grounded conductor, no external fields. Find inner-wall charge, outer-surface charge, and exterior field. Where did the balancing charge come from?
5. Two conducting spheres radii 0.020 m and 0.060 m, far apart and connected by a wire, share total charge 8.0 μC. Find charge on each, and ratio of surface fields, small to large.
6. A conducting sphere radius 0.050 m carries Q = +1.0 μC. Find σ, E just inside the surface, and E just outside. Verify the jump equals σ/ε₀.
7. An empty cavity inside a conductor sits in an external field from nearby charges. State E in the cavity, E in the metal, and net charge on the cavity wall, with reasons.
8. A neutral hollow conductor has charge q = −6.0 μC placed in its cavity. Find induced inner and outer charges, and total flux through a closed surface enclosing the whole conductor.

## Essay prompts

1. Prove from **E** = 0 in the metal plus Gauss's law that excess charge lives on the surface and that a cavity charge q induces −q on the inner wall. State exactly where equilibrium is assumed.
2. "A Faraday cage blocks electric fields because metal absorbs them." Replace this with a correct mechanism: induced surface charge, cancellation, and the empty-cavity result. What does the cage not block, electrostatically?
3. Why does charge concentrate at sharp points on a conductor? Argue from connected-sphere scaling or field-line crowding, and give one device that exploits it and one design rule that avoids it.

## Solutions

1. Inside metal r = 0.050 m: E = 0. Just outside: E = kQ/R² ≈ 4.5 × 10⁶ N/C outward. At r = 0.20 m: kQ/r² ≈ 1.1 × 10⁶ N/C outward.
2. Inner wall −2.0 μC, outer surface +2.0 μC, E in metal = 0. Exterior field corresponds to +2.0 μC on outer surface.
3. Inner wall −q = −1.0 μC. Outer surface Q + q = −3.0 + 1.0 = −2.0 μC. Total conductor charge: −1.0 + (−2.0) = −3.0 μC, conserved.
4. Inner wall −4.0 μC. Grounded outer surface: 0 charge and exterior E = 0, assuming no external fields. Electrons flowed from ground onto the conductor to supply the −4.0 μC inner charge while outer surface stays neutral; ground is a charge reservoir.
5. Charge divides as radius: small sphere gets 8.0 × 0.020/0.080 = 2.0 μC, large gets 6.0 μC. Surface E ∝ Q/R²: small ∝ 2.0/0.00040 = 5000, large ∝ 6.0/0.0036 ≈ 1667, ratio 3.0. Small sphere surface field is three times larger.
6. σ = Q/(4πR²) = 1.0 × 10⁻⁶/(4π × 0.0025) ≈ 3.18 × 10⁻⁵ C/m². Just inside: E = 0. Just outside: E = kQ/R² = 8.99 × 10⁹ × 1.0 × 10⁻⁶/0.0025 ≈ 3.6 × 10⁶ N/C. Jump = 3.6 × 10⁶ N/C; σ/ε₀ = 3.18 × 10⁻⁵/8.85 × 10⁻¹² ≈ 3.6 × 10⁶ N/C. Matches.
7. E in cavity = 0, E in metal = 0, net cavity-wall charge = 0. External charges induce charge on the outer surface only; Gaussian surface in metal around cavity encloses zero net charge, and field lines cannot start and end on the same equipotential wall.
8. Inner wall +6.0 μC (that is, −q with q = −6.0 μC), outer surface −6.0 μC. Total enclosed by outer surface: conductor net 0 plus cavity charge −6.0 μC, so flux = −6.0 × 10⁻⁶/ε₀ ≈ −6.8 × 10⁵ N·m²/C. Exterior field matches −6.0 μC on outer surface.

## Summary

In electrostatic equilibrium **E** = 0 inside conducting material, so net charge resides on surfaces, field just outside is perpendicular to the surface, empty cavities are field-free, and a cavity charge q induces −q on the inner wall with Q + q appearing outside. Grounding lets outer charge drain, hiding cavity charge from the exterior. You can now account for induced charge in any hollow-conductor arrangement and state where E is zero and where it is not. Forward: Topic 7 quantifies the surface field E = σ/ε₀, electrostatic pressure, and shielding in practice.
