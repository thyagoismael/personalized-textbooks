# Topic 2 — Gauss's Law: Flux Counts Enclosed Charge

Imagine sealing a charged metal sphere inside a cardboard box, then inside a bigger irregular crate, then inside a room. In the previous sprint you could compute the field at one point outside the sphere, but the total field passing through the whole crate would have meant integrating over every crooked patch. Gauss's law says that total is the same for the box, the crate, and the room, and depends only on the charge sealed inside. Shape does not matter. Size does not matter. Charges outside the container do not matter for the total, although they change the field at each patch. One number, enclosed charge, fixes the whole-surface integral. This is the most economical statement in electrostatics, and, with symmetry, it becomes a machine for finding fields.

## The statement

**Gauss's law**: the net electric flux through any closed surface S equals the total charge enclosed by S divided by ε₀, the permittivity of free space:

$$ ∫_S E · dA = Q_enc / ε₀ $$

Here ∫_S means integrate over the closed surface S, d**A** points along the outward normal, **E** is the total field on the surface from all charges everywhere, inside and outside, and Q_enc is the algebraic sum of charge inside S only. The constant ε₀ = 8.85 × 10⁻¹² C²/(N·m²), so 1/ε₀ ≈ 1.13 × 10¹¹ N·m²/C². One microcoulomb enclosed therefore gives flux Φ_E = 10⁻⁶/8.85 × 10⁻¹² ≈ 1.13 × 10⁵ N·m²/C. Remember that scale: microcoulombs make fluxes of order 10⁵ in these units. If your answer for a microcoulomb problem is 10⁻⁵, you have divided the wrong way.

Why is it true? Take a point charge Q at the centre of a sphere radius r. The field on the sphere is E = kQ/r², radial, so flux = E × 4πr² = 4πkQ. Since k = 1/(4π ε₀), flux = Q/ε₀, independent of r. Move the charge off-centre, or deform the sphere into a crate: patches nearer the charge get stronger field but are tilted or smaller in the relevant projection, and the total is unchanged, because flux through a patch depends only on the solid angle the patch subtends at the charge. Add more charges and superposition adds their fluxes; charges outside contribute field lines that enter and leave, net zero. That sketch is the proof idea. The law is exactly equivalent to Coulomb's law plus superposition for static charges, not an extra assumption, but it is far more useful when symmetry is present. It is also one of Maxwell's equations, so it survives into full electrodynamics with **E** the total field at that instant.

The same law has a local, differential form. Shrinking the closed surface to a tiny volume around a point gives ∇·**E** = ρ/ε₀, where ρ is volume charge density at that point and ∇·**E**, the divergence of **E**, measures net outward flux per unit volume. You do not need to compute with this form in this sprint. Know what it says: field lines begin and end only on charge, in proportion to ρ. Where ρ = 0, lines pass through without net creation. This local form is how engineers state boundary conditions in field-solving software, and it returns in the Maxwell equations node (em-maxwell-equations).

## What Gauss's law does and does not give you

Gauss's law always gives the total flux. It gives the field **E** at a point only when symmetry lets you argue that E has constant magnitude, and known direction, over the chosen surface or over each piece of it. Then E comes out of the integral: E × (area) = Q_enc/ε₀, one equation, one unknown. Spherical, cylindrical, and planar symmetry, Topics 3 to 5, are the three cases where this works cleanly. Without symmetry, Gauss's law is still true and still useful for totals, induced charge, and proofs, Topic 6, but it will not hand you **E** point by point. Topic 8 is devoted to telling these situations apart before you waste time.

Two bookkeeping rules prevent most errors. First, Q_enc includes only charge inside S, with sign. A dipole inside contributes +q − q = 0. Charge sitting exactly on the surface is an idealisation to avoid; move S slightly in or out and say which you did. Second, **E** in the integral is the total field, including contributions from outside charges. Outside charges change **E** on S, sometimes drastically, but their net flux contribution is zero. So "flux is zero" never implies "field is zero", and "field is strong here" never implies "net flux is large".

> **Misconception:** "Gauss's law says the field on the surface is Q_enc/(ε₀A)." That is true only when symmetry makes E constant and perpendicular over the whole area A. For a charge near one wall of a large box, E is huge on that wall and tiny opposite, while total flux is still Q/ε₀. Dividing flux by area gives an average of the perpendicular component, not the field at a point. Students who skip the symmetry argument get right answers in symmetric problems for wrong reasons, then fail on the first irregular one.

A related misconception: "If I choose a bigger Gaussian surface, flux grows because area grows." For fixed enclosed charge, flux is fixed. Bigger area means smaller average perpendicular field. Around a point charge this is the inverse-square law exactly compensating area growth, as Check 3 of Topic 1 showed.

## Worked checks

**Check 1 — flux from enclosed charge.** A closed surface encloses Q_enc = +5.0 μC. Φ_E = Q_enc/ε₀ = 5.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 5.6 × 10⁵ N·m²/C, net outward. Units: C divided by C²/(N·m²) gives N·m²/C, correct. Magnitude check: 1 μC gives about 1.13 × 10⁵, so 5 μC giving 5.6 × 10⁵ is consistent.

**Check 2 — charge from flux, with outside charges present.** Measurements over a closed box give net flux Φ_E = −3.0 × 10⁵ N·m²/C. Then Q_enc = ε₀Φ_E = 8.85 × 10⁻¹² × (−3.0 × 10⁵) ≈ −2.7 × 10⁻⁶ C = −2.7 μC. The negative sign means net negative charge inside, or equivalently more field lines end inside than begin there. A +10 μC charge sitting outside the box, however close, does not change this conclusion; it changes where flux crosses the walls, not the net.

**Check 3 — flux per face of a cube.** A point charge Q = +1.2 μC sits at the centre of a cube. Total flux = 1.2 × 10⁻⁶/8.85 × 10⁻¹² ≈ 1.36 × 10⁵ N·m²/C. By the cube's symmetry each of the six faces carries the same flux, so each face has Φ_E ≈ 2.3 × 10⁴ N·m²/C. But **E** is not constant over a face: it is strongest at the face centre, nearest the charge, and weaker and tilted near edges. Gauss plus symmetry gave flux per face, not E at a point. Move the charge off-centre and even the equal split fails, while the total stays 1.36 × 10⁵.

## Calculation exercises

1. A closed surface encloses +5.0 μC. Find the net flux. Repeat for −5.0 μC and for zero net charge with +5.0 μC and −5.0 μC both inside.
2. Net flux through a closed surface is +8.0 × 10⁴ N·m²/C. Find Q_enc in coulombs and microcoulombs.
3. Charges inside a box are +2.0 μC, −5.0 μC, and +1.0 μC. A charge of +10 μC sits outside. Find net flux through the box.
4. A point charge Q = +3.0 μC is inside a sphere of radius 0.10 m, then the sphere is replaced by one of radius 0.40 m with Q still inside. Find flux in each case, and the field magnitude at the surface if Q is centred in each case.
5. A dipole, charges ±4.0 nC, is inside a closed surface. Find net flux. Is **E** on the surface zero? Explain in one sentence.
6. A point charge +1.2 μC is at the centre of a cube. Find total flux and flux through one face. The charge moves toward one face, staying inside; what happens to total flux and to that face's flux?
7. Net flux through a closed surface is zero. List three different charge arrangements, inside and outside, consistent with this.
8. A closed surface encloses Q_enc = +0.50 μC, but the surface is very irregular, area 2.0 m². Find total flux, and the average outward perpendicular field component. Explain why the field at a chosen point need not equal that average.

## Essay prompts

1. Gauss's law is equivalent to Coulomb's law plus superposition, yet engineers reach for Gauss first when symmetry exists. Explain what symmetry buys, using the centred sphere, and what is lost without it.
2. "Outside charges do not affect Gauss's law." Correct this statement: what exactly do outside charges affect, and what do they not affect? Use a charge outside a box as your example.
3. Explain to a shopkeeper why sealing a charged object in a bigger crate does not change total flux through the crate, using field lines. Where does the field get weaker as the crate grows, and what compensates?

## Solutions

1. Φ_E = 5.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 5.6 × 10⁵ N·m²/C outward. For −5.0 μC: −5.6 × 10⁵ N·m²/C, net inward. For +5.0 and −5.0 μC inside: Q_enc = 0, flux 0, though **E** on the surface is generally nonzero.
2. Q_enc = ε₀Φ_E = 8.85 × 10⁻¹² × 8.0 × 10⁴ ≈ 7.1 × 10⁻⁷ C = 0.71 μC, positive.
3. Q_enc = 2.0 − 5.0 + 1.0 = −2.0 μC. The outside +10 μC does not count. Φ_E = −2.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ −2.3 × 10⁵ N·m²/C.
4. Flux both times: 3.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 3.4 × 10⁵ N·m²/C. Centred field at r = 0.10 m: E = kQ/r² = 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.010 ≈ 2.7 × 10⁶ N/C. At r = 0.40 m: E ≈ 1.7 × 10⁵ N/C, sixteen times smaller, area sixteen times larger, flux unchanged.
5. Q_enc = 0, so net flux is 0. **E** on the surface is not zero; dipole field lines leave the positive charge, cross the surface, and re-enter to reach the negative charge, or close inside, giving local flux that cancels in total.
6. Total Φ_E ≈ 1.36 × 10⁵ N·m²/C; one face, by symmetry, ≈ 2.3 × 10⁴ N·m²/C. Moving the charge inside keeps total flux the same, but the nearer face intercepts more lines and its flux increases, while farther faces lose flux.
7. Examples: no charge anywhere near; equal positive and negative charges inside; net charge only outside the surface; any combination with algebraic enclosed sum zero. Zero net flux constrains only Q_enc.
8. Φ_E = 0.50 × 10⁻⁶/8.85 × 10⁻¹² ≈ 5.6 × 10⁴ N·m²/C. Average perpendicular component = Φ_E/A ≈ 2.8 × 10⁴ N/C. Local **E** varies with distance and orientation relative to the enclosed charge and any outside charges; the average hides that variation, and tangential components contribute no flux at all.

## Summary

Gauss's law, ∫_S **E** · d**A** = Q_enc/ε₀ for a closed surface S, fixes total flux from enclosed charge alone, independent of shape, size, and outside charges, while **E** in the integral is the total field. It yields **E** itself only under symmetry strong enough to make E constant over the surface pieces. You can now convert between flux and enclosed charge, handle signs and outside charges, and state what the law cannot do. Forward: Topic 3 applies it to spherical symmetry, recovering point-charge, shell, and solid-sphere fields in a few lines each.
