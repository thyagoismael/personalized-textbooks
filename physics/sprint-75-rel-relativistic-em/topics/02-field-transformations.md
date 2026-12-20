# Topic 2 — Transformation of Electric and Magnetic Fields

Topic 1 argued that E and B must mix between frames. This topic gives the exact mixing rules for a boost at velocity v along x, shows how to remember and check them, and applies them to the standard cases: a pure magnetic field seen from a moving frame, a pure electric field seen from a moving frame, and the fields inside moving matter. Every formula here follows from demanding that Maxwell's equations, or equivalently the Lorentz force law plus four-momentum transformation, hold in both frames. We state the results and verify them by their limits and invariants rather than re-deriving them from scratch.

## The transformation rules

With S′ moving at v along +x relative to S, the field components transform as

$$ E′x = Ex, B′x = Bx $$

$$ E′y = γ(Ey − vBz), E′z = γ(Ez + vBy) $$

$$ B′y = γ(By + vEz/c²), B′z = γ(Bz − vEy/c²) $$

In vector form, splitting each field into parts parallel and perpendicular to v:

$$ E′(parallel) = E(parallel), B′(parallel) = B(parallel) $$

$$ E′⊥ = γ(E⊥ + v × B), B′⊥ = γ(B⊥ − (v × E)/c²) $$

Three structural facts are worth memorizing. First, parallel components never change: a boost along x cannot create or destroy Ex or Bx. Second, the mixing is between perpendicular components, and it is crosswise: Ey mixes with Bz, Ez with By. Third, the factors are asymmetric in appearance only because of SI units: E mixes with vB (units V/m), while B mixes with vE/c² (units T). If you define the field pair (E, cB), both measured in V/m, the rules become symmetric: E′⊥ = γ(E⊥ + β × cB) with the appropriate cross product, and cB′⊥ = γ(cB⊥ − β × E). The pair (E, cB) rotates into itself much as (ct, x) does, with γ playing the role of cosh of the rapidity.

Signs are the main source of error. Anchor them with a physical case. Let S contain a pure magnetic field B along +z, and let S′ move along +x. A charge at rest in S′ moves at +v along x in S, so in S it feels F = qv × B = qvB (x̂ × ẑ) = −qvB ŷ. In S′ the charge is stationary, so this force must be qE′y, giving E′y negative. The formula E′y = γ(Ey − vBz) = −γvB agrees in sign, and the γ factor is the transverse force transformation: transverse forces grow by γ when transforming to the particle's rest frame, a fact from relativistic dynamics. Similarly, a pure Ey in S gives B′z = −γvEy/c²: check with a charge moving in S′... the pattern to retain is that each new field is perpendicular to both v and the old field, oriented by the cross products above.

## The inverse transformation and low-speed limit

To transform back from S′ to S, replace v by −v and swap primed and unprimed: E⊥ = γ(E′⊥ − v × B′), B⊥ = γ(B′⊥ + (v × E′)/c²). Applying forward then inverse must return the original fields; this is a strong algebraic check on any calculation. At low speed, γ ≈ 1 and the rules reduce to E′ ≈ E + v × B and B′ ≈ B − (v × E)/c². The first is familiar: it is the field in the rest frame of a conductor moving through a magnetic field, the basis of motional EMF. The second is usually negligible because vE/c² is tiny unless E is enormous — which is precisely why nineteenth-century physics could treat B as frame-independent in practice while E was not.

## Pure fields seen from moving frames

If S has only B (a magnet at rest), then S′ sees E′⊥ = γv × B and B′⊥ = γB⊥. The moving observer finds an electric field strong enough to do real work on charges — this is how a moving magnet induces currents, and Faraday's law and motional EMF are the same phenomenon described from two frames, Einstein's opening example in 1905. Note that B′ is larger than B by γ: the magnetic field does not convert into electric field and disappear; both grow, keeping the invariant of Topic 3 fixed.

If S has only E (a charged capacitor at rest), then S′ sees E′⊥ = γE⊥ and B′⊥ = −γ(v × E)/c². A moving capacitor is a magnet. For E = 1.0×10⁶ V/m and β = 0.60 (γ = 1.25), the moving frame finds E′ = 1.25×10⁶ V/m and B′ = 1.25 × 0.60 × 1.0×10⁶/(3.00×10⁸) = 2.5×10⁻³ T — a field comparable to a fridge magnet, conjured purely by motion past a capacitor. Conversely the pure-B case at β = 0.80 with B = 1.0 T gives E′ = γvB = 1.667 × 0.80 × 3.00×10⁸ × 1.0 = 4.0×10⁸ V/m, far beyond any static breakdown limit, which is why relativistic beams interacting with magnets experience violent electric fields in their rest frames.

## Fields in moving media and the velocity selector

The transformation rules also govern devices. A velocity selector passes charges undeflected when E = vB with E, B, and v mutually perpendicular: in the selected particles' rest frame the transverse electric field vanishes, E′⊥ = γ(E − vB) = 0. Only the matching speed sees no transverse E′; slower and faster particles are deflected oppositely. The same cancellation, E = vB, is the drift condition in crossed fields: a charged particle in perpendicular E and B drifts at v = E/B regardless of charge and mass, as long as E < cB so that the drift speed is below c. Topic 3 explains why E < cB is exactly the condition for a frame with E′ = 0 to exist.

Transformations also explain why a current-carrying wire, neutral in the lab, is charged in a moving frame (Topic 4), and why the field of a moving point charge is compressed into a transverse pancake (Topic 5). Both are the same formulas applied to sources instead of test charges.

> **Misconception:** Boosting converts magnetic field into electric field, so B should shrink as E′ appears. The formulas say the opposite: for a pure B, B′⊥ = γB⊥ grows while E′⊥ = γvB appears alongside. What is conserved is not E² + c²B² but the invariant E² − c²B² (Topic 3): here E′² − c²B′² = γ²v²B² − γ²c²B² = −c²B², unchanged. Energy density, proportional to E² + c²B², genuinely increases in the moving frame — the moving observer measures more field energy, supplied by the work needed to maintain the motion. Nothing is converted; components are re-projected.

## Worked examples

**Example 1 — Mixed fields.** In S, Ey = 3.0×10⁵ V/m and Bz = 2.0×10⁻³ T, all other components zero. S′ moves at β = 0.60 along x, so γ = 1.25. Then E′y = γ(Ey − vBz) = 1.25 × (3.0×10⁵ − 0.60 × 3.00×10⁸ × 2.0×10⁻³) = 1.25 × (3.0×10⁵ − 3.6×10⁵) = −7.5×10⁴ V/m. And B′z = γ(Bz − vEy/c²) = 1.25 × (2.0×10⁻³ − 0.60 × 3.0×10⁵/(3.00×10⁸)) = 1.25 × (2.0×10⁻³ − 6.0×10⁻⁴) = 1.75×10⁻³ T. The electric field reversed sign because vB exceeded Ey: the magnetic part dominated. Check the invariant: E² − c²B² = 9.0×10¹⁰ − (3.00×10⁸ × 2.0×10⁻³)² = 9.0×10¹⁰ − 3.6×10¹¹ = −2.7×10¹¹. In S′: (7.5×10⁴)² − (3.00×10⁸ × 1.75×10⁻³)² = 5.6×10⁹ − 2.76×10¹¹ ≈ −2.7×10¹¹. Agreement confirms the arithmetic.

**Example 2 — Rest frame of a beam particle in a magnet.** A proton beam at β = 0.99 (γ = 7.09) passes through a dipole magnet with B = 1.0 T perpendicular to the beam. In the proton rest frame, E′ = γvB = 7.09 × 0.99 × 3.00×10⁸ × 1.0 ≈ 2.1×10⁹ V/m and B′ = γB = 7.09 T. Atomic fields are of order 5×10¹¹ V/m (the field at the Bohr radius), so 2.1×10⁹ V/m is about 0.4 percent of an atomic field — small for a proton, but for a loosely bound ion or a Rydberg atom in such a beam, the motional electric field can strip electrons. Accelerator physicists call this Lorentz stripping and must design around it.

**Example 3 — Velocity selector.** Plates produce E = 2.0×10⁴ V/m; a magnet provides B = 0.10 T perpendicular. The transmitted speed is v = E/B = 2.0×10⁵ m/s. An electron at this speed has kinetic energy (1/2)mₑv² = 0.5 × 9.11×10⁻³¹ × 4.0×10¹⁰ = 1.82×10⁻²⁰ J = 0.11 eV — thermal scale. To select 1.0 keV electrons (v = √(2 × 1000 × 1.602×10⁻¹⁹/9.11×10⁻³¹) = 1.87×10⁷ m/s) with the same B requires E = vB = 1.87×10⁶ V/m, near breakdown in air but routine in vacuum. The selector transmits speed, not energy: a proton and electron at the same v both pass.

## Exercises

1. S has Bz = 0.50 T only. S′ moves at β = 0.60 along x. Find E′y and B′z.
2. S has Ey = 6.0×10⁵ V/m only. S′ moves at β = 0.80 along x. Find E′y and B′z, including signs.
3. S has Ex = 1.0×10⁵ V/m and Bx = 0.30 T, plus Ey = 2.0×10⁵ V/m. For β = 0.60 along x, find all primed components.
4. A velocity selector has E = 5.0×10⁴ V/m and B = 0.20 T. What speed is transmitted, and what is the kinetic energy of a transmitted proton in eV?
5. Crossed fields Ey = 9.0×10⁵ V/m, Bz = 0.010 T. Find the drift speed E/B and β. Is a frame with E′ = 0 possible?
6. Starting from E′y = γ(Ey − vBz) and B′z = γ(Bz − vEy/c²), apply the inverse transformation and verify algebraically that Ey is recovered. Use γ²(1 − β²) = 1.

### Solutions

1. γ = 1.25. E′y = −γvBz = −1.25 × 0.60 × 3.00×10⁸ × 0.50 = −1.13×10⁸ V/m. B′z = γBz = 0.625 T.
2. γ = 1.667. E′y = γEy = 1.0×10⁶ V/m. B′z = −γvEy/c² = −1.667 × 0.80 × 6.0×10⁵/(3.00×10⁸) = −2.67×10⁻³ T. (Using v/c² = β/c.)
3. Parallel components unchanged: E′x = 1.0×10⁵ V/m, B′x = 0.30 T. E′y = γEy = 1.25 × 2.0×10⁵ = 2.5×10⁵ V/m (Bz = 0). B′z = −γvEy/c² = −1.25 × 0.60 × 2.0×10⁵/(3.00×10⁸) = −5.0×10⁻⁴ T. E′z = B′y = 0.
4. v = E/B = 5.0×10⁴/0.20 = 2.5×10⁵ m/s. Proton KE = 0.5 × 1.67×10⁻²⁷ × (2.5×10⁵)² = 5.2×10⁻¹⁷ J = 326 eV.
5. v = 9.0×10⁵/0.010 = 9.0×10⁷ m/s, β = 0.30. Yes: E < cB (cB = 3.0×10⁶ V/m), so boosting at the drift speed makes E′⊥ = γ(E − vB) = 0.
6. Inverse: Ey = γ(E′y + vB′z) = γ[γ(Ey − vBz) + vγ(Bz − vEy/c²)] = γ²[Ey − vBz + vBz − β²Ey] = γ²(1 − β²)Ey = Ey. The Bz terms cancel; likewise for Bz.

## Essay prompts

1. Einstein opened his 1905 paper with the magnet-and-conductor asymmetry: a moving magnet and a stationary conductor versus a stationary magnet and a moving conductor give the same current but different textbook explanations. Explain both accounts and how field transformation removes the asymmetry. What does this suggest about which quantities are physically real?
2. The transformation rules treat (E, cB) symmetrically but (E, B) asymmetrically. Discuss whether SI units hide the relativistic structure of electromagnetism, using the transformation formulas and the invariant E² − c²B² as evidence.
