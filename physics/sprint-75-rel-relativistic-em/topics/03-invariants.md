# Topic 3 — Invariants: What Every Frame Agrees On

Components change between frames; invariants do not. For the electromagnetic field there are exactly two independent invariants, and they answer the most useful qualitative questions one can ask about a field configuration: Is there a frame where the field is purely electric? Purely magnetic? Neither? This topic derives the invariants from the transformation rules, classifies fields by their signs, and applies the classification to plane waves, crossed fields, and particle motion.

## The two invariants

Direct substitution of the Topic 2 formulas shows that two combinations are unchanged by any boost:

$$ E·B = E′·B′ $$

$$ E² − c²B² = E′² − c²B′² $$

The first says the angle between E and B has frame-independent content: if E is perpendicular to B in one frame, it is perpendicular in every frame. The second compares the sizes: it is positive when the field is electrically dominated, negative when magnetically dominated, and zero when E = cB in magnitude. These are the field analogues of the spacetime interval and of E² − p²c² for a particle. In tensor language (Topic 6) they are the two scalar contractions of the field tensor with itself and with its dual; there are no others.

A quick check with Topic 2, Example 1: E² − c²B² = −2.7×10¹¹ (V/m)² in both frames, and E·B = 0 in both because Ey and Bz are perpendicular. The check is not a coincidence to admire but a tool to use: any field transformation whose invariants fail is arithmetically wrong.

## Classification of fields

Suppose first that E·B = 0, the common case of perpendicular fields. Three sub-cases follow from the sign of E² − c²B².

If E² − c²B² is positive (E exceeds cB), there is a frame where B′ = 0 and the field is purely electric, with E′ = √(E² − c²B²). The required boost is along E × B at speed v = c²B/E, which is below c precisely because E exceeds cB. A charged capacitor viewed from a slowly moving frame is of this type: the induced B′ is small, and boosting back removes it.

If E² − c²B² is negative (cB exceeds E), there is a frame where E′ = 0 and the field is purely magnetic, with B′ = √(B² − E²/c²). The boost is along E × B at speed v = E/B, the drift speed of Topic 2. In that frame a charged particle simply gyrates around B′; transforming back, the gyration centre drifts at E/B perpendicular to both fields. The famous E×B drift, independent of charge and mass, is nothing but the statement that the pure-magnetic frame exists and moves at E/B relative to the lab.

If E² − c²B² = 0 with E·B = 0 and neither field zero, the field is called null. No frame makes either field vanish: if B′ were zero, the invariant would be E′², positive, contradicting zero. Plane electromagnetic waves in vacuum are exactly null fields, with E perpendicular to B and E = cB. This proves, without solving Maxwell's equations again, that no observer can catch up with a light wave and find a static field: the would-be rest frame of light does not exist, and the invariants say why.

If E·B is not zero, neither field can be made to vanish in any frame, since E′ = 0 or B′ = 0 would force the dot product to zero. Instead there is a frame where E′ and B′ are parallel (or antiparallel). A particle in such a field spirals along the common direction while being accelerated along it — the configuration inside some astrophysical jets and in a magnetron-like device with an axial field added.

## Why classification matters for motion

The classification predicts particle behaviour before any differential equation is solved. In a magnetically dominated region (cB exceeding E), particles gyrate and drift; they cannot be accelerated indefinitely because a pure-B frame exists where their energy is constant. In an electrically dominated region, particles run away: in the pure-E frame they accelerate without bound along E′, gaining energy until radiation (Topic 8) or the region's finite size stops them. Electric fields strong enough to dominate a given B are therefore the ones that matter for breakdown and acceleration: with B = 1.0 T, an electric field must exceed cB = 3.0×10⁸ V/m to dominate, which no macroscopic device sustains — hence magnets confine and steer, while electric fields, applied in short gaps, accelerate.

The invariants also constrain what fields sources can produce. A single moving charge (Topic 5) has E·B = 0 everywhere, since B is azimuthal around the velocity while E lies in the plane containing the velocity and the field point; and its E² − c²B² is positive, matching the existence of its rest frame where B vanishes. Radiation fields far from a source approach the null condition. Measuring both invariants at a point thus tells you, frame-independently, what kind of field you are dealing with.

> **Misconception:** Since E and B mix, a strong enough boost can always eliminate one of them. The invariants forbid this in general. If E·B is nonzero, neither field can vanish in any frame. If the field is null, as in a light wave, neither can vanish either, and boosting only Doppler-shifts the wave: at β = 0.60 chasing the wave, E and B both shrink by the factor √((1 − β)/(1 + β)) = 0.50, keeping E = cB exactly. Mixing redistributes components; it cannot change the invariant class of the field.

## Worked examples

**Example 1 — Electrically dominated.** Perpendicular fields E = 4.0×10⁵ V/m, B = 1.0×10⁻³ T. Then cB = 3.0×10⁵ V/m, so E exceeds cB and E² − c²B² = 1.6×10¹¹ − 9.0×10¹⁰ = 7.0×10¹⁰ (V/m)². A pure-electric frame exists with E′ = √(7.0×10¹⁰) ≈ 2.65×10⁵ V/m. The boost speed along E × B is v = c²B/E = (9.0×10¹⁶ × 1.0×10⁻³)/(4.0×10⁵) = 2.25×10⁸ m/s, β = 0.75, γ = 1.51. Check with the transformation: choosing axes so Ey = 4.0×10⁵, Bz = 1.0×10⁻³, boost along x at β = 0.75 gives B′z = γ(Bz − vEy/c²) = 1.51 × (1.0×10⁻³ − 0.75 × 4.0×10⁵/(3.00×10⁸)) = 1.51 × (1.0×10⁻³ − 1.0×10⁻³) = 0, and E′y = γ(Ey − vBz) = 1.51 × (4.0×10⁵ − 2.25×10⁵) = 2.65×10⁵ V/m. Agreement.

**Example 2 — Magnetically dominated and drift.** Perpendicular fields E = 2.0×10⁵ V/m, B = 1.0×10⁻³ T, so cB = 3.0×10⁵ V/m exceeds E. The pure-magnetic frame moves at v = E/B = 2.0×10⁸ m/s (β = 0.667, γ = 1.34) along E × B, and there B′ = √(B² − E²/c²) = √(1.0×10⁻⁶ − 4.44×10⁻⁷) = √(5.56×10⁻⁷) ≈ 7.45×10⁻⁴ T. A proton in the lab gyrates while its guiding centre drifts at 2.0×10⁸ m/s — relativistically fast, because these crossed fields are extreme; in a typical plasma device with E = 1.0×10³ V/m and B = 0.10 T the drift is a gentle 1.0×10⁴ m/s.

**Example 3 — Boosting a light wave.** A plane wave travels along +x with Ey = 300 V/m, Bz = 1.0×10⁻⁶ T. An observer chases it at β = 0.60 (γ = 1.25). Then E′y = γ(Ey − vBz) = 1.25 × (300 − 0.60 × 3.00×10⁸ × 1.0×10⁻⁶) = 1.25 × (300 − 180) = 150 V/m, and B′z = γ(Bz − vEy/c²) = 1.25 × (1.0×10⁻⁶ − 0.60 × 300/(3.00×10⁸)) = 1.25 × (1.0×10⁻⁶ − 6.0×10⁻⁷) = 5.0×10⁻⁷ T. Still E′ = cB′ = 150 V/m, and both fields halved: the relativistic Doppler factor √((1 − 0.60)/(1 + 0.60)) = √0.25 = 0.50. The intensity, proportional to E², falls to one quarter.

## Exercises

1. Perpendicular fields E = 5.0×10⁵ V/m, B = 2.0×10⁻³ T. Compute E² − c²B², classify the field, and find the pure-field frame's field strength and boost β.
2. Fields E = (3.0×10⁵, 0, 0) V/m and B = (0, 4.0×10⁻³, 0) T. Compute both invariants. Can a frame with B′ = 0 exist? With E′ = 0?
3. E and B are parallel, E = 1.0×10⁵ V/m, B = 1.0×10⁻³ T. Compute E·B and E² − c²B². What can be said about frames where one field vanishes?
4. A plane wave has E = 900 V/m. An observer moves toward the oncoming wave at β = 0.80. Find E′ and B′ using the Doppler factor √((1 + β)/(1 − β)).
5. Crossed fields in a plasma: E = 2.0×10³ V/m, B = 0.50 T. Find the E×B drift speed and B′ in the drift frame.
6. Show that if E·B = 0 and E² − c²B² is positive, the boost v = c²B/E along E × B makes B′ = 0. You may choose axes with Ey and Bz nonzero and use Topic 2 formulas; state why v is below c.

### Solutions

1. cB = 6.0×10⁵ V/m exceeds E: magnetically dominated. E² − c²B² = 2.5×10¹¹ − 3.6×10¹¹ = −1.1×10¹¹ (V/m)². Pure-B frame: B′ = √(B² − E²/c²) = √(4.0×10⁻⁶ − 2.78×10⁻⁶) = √(1.22×10⁻⁶) ≈ 1.11×10⁻³ T. Boost v = E/B = 2.5×10⁸ m/s, β = 0.833.
2. E·B = 0. cB = 1.2×10⁶ V/m, E² − c²B² = 9.0×10¹⁰ − 1.44×10¹² = −1.35×10¹² (V/m)², negative: magnetically dominated. E′ = 0 frame exists; B′ = 0 frame does not.
3. E·B = 1.0×10⁵ × 1.0×10⁻³ = 100 V·T/m, nonzero. E² − c²B² = 1.0×10¹⁰ − 9.0×10¹⁰ = −8.0×10¹⁰ (V/m)². Because E·B is nonzero and invariant, neither E′ = 0 nor B′ = 0 is possible in any frame; a frame with E′ parallel to B′ exists (they already are parallel here).
4. Doppler factor √((1.80)/(0.20)) = √9 = 3. E′ = 2700 V/m, B′ = E′/c = 9.0×10⁻⁶ T.
5. v = E/B = 2.0×10³/0.50 = 4.0×10³ m/s. B′ = √(B² − E²/c²) ≈ B to one part in 10¹⁰, since E/c = 6.7×10⁻⁶ T is negligible beside 0.50 T: B′ ≈ 0.50 T.
6. With Ey, Bz nonzero and boost along x: B′z = γ(Bz − vEy/c²). Setting v = c²Bz/Ey makes the bracket zero. v/c = cB/E, which is below 1 exactly when E exceeds cB, i.e. when the invariant is positive. Then E′y = γ(Ey − vBz) = √(E² − c²B²), as required.

## Essay prompts

1. The invariants classify fields into electrically dominated, magnetically dominated, and null. Explain how this classification predicts qualitatively different particle motion in each case, and why a light wave's null character is equivalent to the non-existence of a rest frame for light.
2. "E×B drift is a frame transformation in disguise." Justify this claim quantitatively, including why the drift is independent of charge sign and mass, and where the picture breaks down when E approaches cB.
