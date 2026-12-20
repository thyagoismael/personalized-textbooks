# Topic 5 — Fields of a Moving Point Charge

A charge at rest produces a spherically symmetric Coulomb field. A charge in uniform motion produces a field that is still directed radially from the charge's present position, but with strength depending on angle: weakened along the line of motion, strengthened transverse to it, compressed into a pancake perpendicular to the velocity. This topic derives that pattern from field transformation, adds the accompanying magnetic field, and explains the apparent paradox that the field points from the present position although influences travel at c.

## Transforming the Coulomb field

Let a charge q rest at the origin of S′. There E′ is the Coulomb field and B′ = 0. In the lab S, where the charge moves at v along x, use the inverse transformation of Topic 2: parallel components unchanged, E⊥ = γE′⊥, and B⊥ = γ(v × E′)/c², which for this configuration equals (v × E)/c². Consider a field point at transverse distance r⊥ and longitudinal distance x from the charge's present position. In S′ the corresponding point is at longitudinal distance γx (length contraction in reverse: simultaneous positions in S are spread out in S′), so the Coulomb field there points from the origin toward (γx, r⊥) with magnitude set by the distance √((γx)² + r⊥²).

Transforming components back, the γ factors conspire so that E in S points exactly along the vector (x, r⊥) from the charge's present position, with magnitude

$$ E = (q/(4πε₀)) × (1 − β²) / (r² (1 − β²sin²θ)√(1 − β²sin²θ)) $$

where r is the present distance and θ the angle between v and the line to the field point. This is the Heaviside field, found in 1888, before relativity, from electromagnetic theory alone. Two limits carry the physics. Along the motion (θ = 0): E = (q/(4πε₀r²))(1 − β²) = E(Coulomb)/γ², weakened. Transverse (θ = 90°): E = (q/(4πε₀r²))γ, strengthened by γ. At β = 0.80 (γ = 1.667), the transverse field is 1.667 times Coulomb while the longitudinal field is 0.36 times Coulomb: the field lines bunch into the transverse plane, and as β approaches 1 the field becomes a thin sheet of transverse electric and azimuthal magnetic field, resembling a pulse of radiation — which, in the limit, is the right picture for how ultra-relativistic charges interact.

The magnetic field circles the velocity axis with magnitude B = vE(sinθ)/c², equivalently B = (v × E)/c² in vector form. It vanishes on the axis and is strongest in the transverse plane, where cB = βE. The invariants check out: E·B = 0 since B is azimuthal and E lies in the plane of v and r; E² − c²B² is positive, as it must be since a rest frame with B′ = 0 exists.

## Present position versus retarded position

The field points from where the charge is now, not from where it was when the influence left it. This looks like action at a distance, but it is a conspiracy of uniform motion: the retarded position, extrapolated forward at constant velocity for the light-travel time, is exactly the present position. The field of a uniformly moving charge is what retarded influences produce when the motion has been uniform forever. If the charge accelerates, the field far away still points from the extrapolated position, while the news of the acceleration propagates outward at c as a kink in the field lines — that kink is radiation, Topic 8. Nothing travels faster than c; the pattern merely encodes the predictable motion.

This distinction matters for intuition about forces between moving charges. Two charges moving side by side at the same velocity repel electrically with the enhanced transverse E, but attract magnetically; the net force is the rest-frame Coulomb force divided by γ, as transverse force transformation requires. The magnetic attraction cancels a fraction β² of the electric repulsion. In a particle beam, this partial cancellation is the beam's self-force: at β = 0.99 the net repulsion is only 1/γ² = 2 percent of the naive electric value, which is why high-energy beams can be dense. Conversely, opposite charges moving together (an electron beam's neutralization by ions) attract with the same reduced net force.

## Energy and momentum in the field

The moving charge's field carries energy density u = ε₀E²/2 + B²/(2μ₀) and momentum density ε₀E × B. Integrated over all space, the field energy and momentum of a slowly moving charge reproduce the electromagnetic mass problem of classical physics: a charged sphere of radius a has field energy q²/(8πε₀a), and identifying this with mc² gives the classical electron radius rₑ = e²/(4πε₀mₑc²) = 2.82×10⁻¹⁵ m. The numbers are instructive even though the classical model fails: most of a real electron's mass is not classical field energy, and quantum electrodynamics replaces this picture. But the field momentum is real and measurable in radiation pressure and in the momentum balance of charges interacting through fields: whenever mechanical momentum seems not to conserve, field momentum makes up the difference.

For an ultra-relativistic charge the transverse field pulse has energy concentrated near the plane, and a stationary observer experiences it as a brief electromagnetic pulse of duration roughly r/(γv) as the charge passes at impact parameter r. This is the basis of the equivalent-photon method: a fast charge's field acts like a pulse of real photons, used to compute ionization and photonuclear reactions induced by passing ions.

> **Misconception:** The field of a moving charge points from its retarded position, so forces between moving charges must be computed with delay. For uniform motion the exact field points from the present position; the delay is already accounted for and cancels against the velocity-dependent terms. Delay becomes visible only when the motion changes: then field lines kink at the light cone of the acceleration event. Using retarded positions with a Coulomb formula is wrong twice over — it misses both the γ enhancement transverse and the exact present-position direction.

## Worked examples

**Example 1 — Transverse versus longitudinal.** A charge q = 1.0×10⁻⁹ C moves at β = 0.80 (γ = 1.667). At r = 0.10 m, the Coulomb value would be E = (9.0×10⁹ × 1.0×10⁻⁹)/(0.010) = 900 V/m. Transverse to the motion: E = γ × 900 = 1500 V/m, and B = vE/c² = βE/c = 0.80 × 1500/(3.00×10⁸) = 4.0×10⁻⁶ T. Along the motion, ahead of the charge: E = 900/γ² = 900/2.78 = 324 V/m, B = 0. The same charge, same distance, field differing by a factor 4.6 depending on direction.

**Example 2 — Force between beam particles.** Two protons move side by side at β = 0.99 (γ = 7.09), separated transversely by d = 1.0 mm. In their rest frame the repulsion is Coulomb: F′ = (9.0×10⁹ × (1.602×10⁻¹⁹)²)/(1.0×10⁻⁶) = 9.0×10⁹ × 2.57×10⁻³⁸/1.0×10⁻⁶ = 2.3×10⁻²² N. In the lab, transverse force is F = F′/γ = 3.3×10⁻²³ N. Decomposed in the lab: electric repulsion is γF′ = 1.6×10⁻²¹ N, magnetic attraction is β² times that, 0.980 × 1.6×10⁻²¹ ≈ 1.6×10⁻²¹ N, leaving the small residue (1 − β²)γF′ = F′/γ. The near-cancellation is why space-charge forces fade at high energy.

**Example 3 — Pulse duration.** A proton at γ = 100 passes a stationary atom at impact parameter r = 1.0×10⁻¹⁰ m (atomic scale). The transverse field pulse lasts roughly Δt ≈ r/(γv) ≈ 1.0×10⁻¹⁰/(100 × 3.00×10⁸) = 3.3×10⁻²¹ s. The corresponding photon energies, ħ/Δt with ħ = 1.055×10⁻³⁴ J·s, reach about 3.2×10⁻¹⁴ J = 2.0×10⁵ eV. So a γ = 100 proton's field pulse contains equivalent photons up to hundreds of keV — enough to ionize or excite the atom electromagnetically without any nuclear contact. At γ = 7000, as in a large collider, the same estimate gives photon energies near 14 MeV at atomic impact parameters.

## Exercises

1. A charge q = 5.0×10⁻⁹ C moves at β = 0.60. Find E at r = 0.20 m transverse and longitudinal, and B at the transverse point.
2. At what β is the transverse field exactly twice the Coulomb value at the same distance? What is the longitudinal field then, as a fraction of Coulomb?
3. Two electrons move side by side at β = 0.50, separation 1.0 μm. Find the net repulsive force, and the separate electric and magnetic contributions in the lab.
4. Show from B = (v × E)/c² that E·B = 0 and compute E² − c²B² at a transverse point in terms of E and β. Confirm the sign.
5. A charge moves at γ = 10. Estimate the field-pulse duration at impact parameter 1.0 mm and the equivalent photon energy ħ/Δt in eV.
6. The classical electron radius is rₑ = e²/(4πε₀mₑc²). Compute it and compare with the proton radius, about 0.84×10⁻¹⁵ m. State one reason the classical picture fails.

### Solutions

1. Coulomb value: (9.0×10⁹ × 5.0×10⁻⁹)/(0.040) = 1125 V/m. γ = 1.25. Transverse E = 1.25 × 1125 ≈ 1406 V/m. Longitudinal E = 1125/1.5625 = 720 V/m. B = βE/c = 0.60 × 1406/(3.00×10⁸) = 2.8×10⁻⁶ T.
2. γ = 2 gives β = √(1 − 1/4) = 0.866. Longitudinal field = Coulomb/γ² = 0.25 of Coulomb.
3. Rest-frame (Coulomb) force: F′ = 9.0×10⁹ × (1.602×10⁻¹⁹)²/(1.0×10⁻⁶)² = 9.0×10⁹ × 2.57×10⁻³⁸/1.0×10⁻¹² = 2.3×10⁻¹⁶ N. γ = 1.155. Lab electric part γF′ = 2.7×10⁻¹⁶ N repulsive; magnetic part β²γF′ = 0.25 × 2.7×10⁻¹⁶ = 6.7×10⁻¹⁷ N attractive; net F′/γ = 2.0×10⁻¹⁶ N repulsive.
4. B is perpendicular to E by the cross product, so E·B = 0. At a transverse point B = vE/c², so E² − c²B² = E²(1 − β²) = E²/γ², positive: electrically dominated, consistent with the existence of the charge's rest frame.
5. Δt ≈ r/(γv) = 1.0×10⁻³/(10 × 3.00×10⁸) = 3.3×10⁻¹³ s. ħ/Δt = 1.055×10⁻³⁴/3.3×10⁻¹³ = 3.2×10⁻²² J = 2.0×10⁻³ eV. At millimetre impact parameters the pulse is soft; atomic distances give hard photons.
6. rₑ = (9.0×10⁹ × 2.57×10⁻³⁸)/(9.11×10⁻³¹ × 9.0×10¹⁶) = 2.31×10⁻²⁸/(8.20×10⁻¹⁴) = 2.8×10⁻¹⁵ m, about 3.3 times the proton radius. It fails because the electron shows no structure down to far smaller scales, and quantum mechanics forbids localizing it classically; its mass is not classical field energy.

## Essay prompts

1. The field of a uniformly moving charge points from its present position. Explain why this does not violate the finite speed of light, what happens to the field pattern when the charge suddenly stops, and how that picture leads to radiation.
2. As β approaches 1, a charge's field becomes a transverse pancake resembling a light pulse. Discuss the equivalent-photon idea: in what sense is the field of a fast charge a beam of photons, and what are the limits of that description?
