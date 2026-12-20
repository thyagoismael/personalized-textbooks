# Topic 1 — Electric Flux: Counting Field Through a Surface

Hold a hoop in wind: face-on, much air passes; edge-on, almost none; tilted, in between, though the wind is unchanged. Electric flux is that bookkeeping for an electric field and imaginary surface: how much field passes through, with sign, allowing for strength and orientation. Nothing material crosses the surface. For a closed surface, flux counts enclosed charge exactly: Gauss's law, Topic 2.

## Area as a vector, and the definition of flux

**Electric flux**, symbol Φ_E, through a surface is defined by dividing the surface into small patches, multiplying the field component perpendicular to each patch by the patch area, and adding the results. For one small flat patch of area ΔA in a field **E**, we need the direction perpendicular to the patch. That direction is the **normal vector**, written **n̂** (read "n-hat"), a unit vector. The patch is represented by an **area vector** Δ**A** = **n̂** ΔA: magnitude equal to the area, direction along the normal. The flux through the patch is the dot product

$$ ΔΦ_E = E · ΔA = E ΔA cos θ $$

where θ is the angle between **E** and the normal **n̂**, not the angle between **E** and the surface itself. This distinction causes half of all flux errors. If the field is perpendicular to the surface, it is parallel to the normal, θ = 0, cos θ = 1, and flux is maximum: Φ_E = EA. If the field skims along the surface, it is perpendicular to the normal, θ = 90 degrees, cos θ = 0, and flux is zero. If the field points opposite the chosen normal, θ = 180 degrees and flux is negative. The sign records direction relative to a choice you made. For an open surface, like a hoop or a disk, you must state which side you call positive. For a **closed surface**, one that completely encloses a volume like a sphere, a box, or a bag, the convention removes the ambiguity: the normal always points **outward**, away from the enclosed volume. Outward flux is then positive, inward flux negative, and the net flux is a physical statement about what is inside.

For a whole surface S, possibly curved, with field varying from place to place, the sum over patches becomes an integral:

$$ Φ_E = ∫_S E · dA $$

Notation: ∫_S means integrate over surface S. Many textbooks use a circled integral for closed surfaces; this sprint writes ∫_S and states in words whether S is closed, because the circled sign does not print reliably here. d**A** is a tiny area vector **n̂** dA, outward for closed S; **E** · d**A** keeps only the perpendicular component, E cos θ, times area. Unit: N·m²/C, exactly the unit of Q/ε₀.

Three cases cover most hand calculations: uniform **E**, flat surface, Φ_E = EA cos θ; **E** perpendicular and constant over a closed surface, Φ_E = EA; **E** parallel to a surface, or zero on it, contributes nothing. Real problems assemble these pieces: a cylinder around a line charge has flux through its curved side, none through caps; a pillbox on a sheet has flux through two faces, none through its side. Choosing a surface whose pieces are all simple is the art of this sprint.

## Sign, net flux, and what flux does not tell you

Flux is one number for a whole surface; it does not give **E** at any point. A closed surface can have zero net flux with strong field everywhere on it: equal positive and negative charge inside, or charge outside whose lines enter and leave. Nonzero net flux through a closed surface means net enclosed charge, positive if outward. Open-surface flux depends on placement and chosen normal.

In field-line pictures, flux is roughly net lines crossing, outward minus inward. Lines starting on positive charge inside must cross outward; lines from outside charge that enter must leave, net zero. This predicts Gauss's law and checks signs.

> **Misconception:** "Flux measures how much field there is inside the surface." No. Flux is computed from the field **on** the surface, at the boundary, patch by patch. The interior field never enters the integral. Gauss's law then relates that boundary integral to enclosed charge. Confusing "on" with "inside" leads to claims like "the field inside a conductor is zero, so flux through a surface inside it must be computed from interior charge density" — the correct statement is simpler: if **E** = 0 everywhere on your chosen surface, flux is zero, whatever is happening elsewhere.

Second error: using angle with the surface instead of with the normal, swapping sine and cosine. "30 degrees with the surface" means θ = 60 degrees. Draw the normal first. Third: dropping inward signs; inward patches subtract, and net flux is often a small difference of large parts.

## Worked checks

**Check 1 — tilted flat surface.** A uniform field E = 500 N/C passes through a flat area A = 0.020 m². The normal makes θ = 60 degrees with **E**. Φ_E = EA cos θ = 500 × 0.020 × cos 60° = 500 × 0.020 × 0.50 = 5.0 N·m²/C. Check the limits: θ = 0 would give 10 N·m²/C, θ = 90 degrees would give 0. The tilted value sits between, as it must. If instead the field made 60 degrees with the surface itself, θ would be 30 degrees and Φ_E = 10 × cos 30° ≈ 8.7 N·m²/C. Same numbers, different angle definition, different answer: state which angle you used.

**Check 2 — cube in a uniform field.** A cube of side 0.10 m sits in uniform **E** = 300 N/C pointing in the +x direction. Each face has area 0.010 m². The right face has outward normal +x, θ = 0, flux = +300 × 0.010 = +3.0 N·m²/C. The left face has outward normal −x, θ = 180 degrees, flux = −3.0 N·m²/C. The other four faces have normals perpendicular to **E**, flux 0. Net flux = 0. This must be so: no charge is inside the cube, and every line entering leaves. Note the field on the surface is nowhere zero, yet net flux is zero. Flux is not field strength.

**Check 3 — sphere with radial field.** On a sphere of radius 0.10 m, suppose **E** points radially outward everywhere with magnitude 500 N/C, as it would around a centred positive charge. Then **E** is parallel to **n̂** everywhere, θ = 0 on every patch, and Φ_E = E × 4πr² = 500 × 4π × 0.010 = 500 × 0.126 ≈ 62.8 N·m²/C. Units: (N/C)·m², correct. If the radius doubled while E at the surface fell to one quarter, as a point-charge field does, area would grow by four and flux would stay 62.8. That cancellation is the inverse-square law wearing a geometric costume, and Topic 2 turns it into a law.

## Calculation exercises

1. A uniform field E = 800 N/C crosses a flat area A = 0.025 m². Find Φ_E for θ = 0, 60, and 90 degrees between **E** and the normal.
2. A square plate 0.40 m by 0.40 m sits in uniform E = 1200 N/C. The field makes 30 degrees with the normal. Find the flux. What if it makes 30 degrees with the plate instead?
3. A cube of side 0.20 m sits in uniform **E** = 450 N/C in the +y direction. Find the flux through each face and the net flux.
4. On a sphere of radius 0.050 m the field is radially outward with magnitude 2000 N/C everywhere. Find the flux. The radius is doubled and the surface field becomes 500 N/C; find the new flux and comment.
5. A closed surface has outward flux contributions totalling +40 N·m²/C from some patches and inward contributions totalling −15 N·m²/C from others. Find the net flux, and the sign of the enclosed charge.
6. A flat disk of radius 0.10 m is tilted so its normal is 45 degrees from a uniform field E = 600 N/C. Find the flux through the disk. State your sign convention.
7. A hemispherical bowl of radius 0.10 m sits in uniform E = 300 N/C pointing along its axis, entering the open side. Find the flux through the curved surface, using the fact that flux through the flat circular opening is easy and net flux through the closed surface formed by bowl plus opening is zero.
8. A rectangular surface 0.30 m by 0.20 m lies in a field that is perpendicular to it but varies: E = 100 N/C over one half of the area and E = 300 N/C over the other half. Find the total flux, and the average E that a uniform field would need for the same flux.

## Essay prompts

1. Explain electric flux to a shopkeeper using the hoop-in-wind picture, then state precisely where the analogy breaks: what is not actually flowing, and why can flux be negative while rainfall through a hoop cannot?
2. A closed surface has zero net flux but a strong field everywhere on it. Give two physically different arrangements that do this, and explain with field lines why the net is zero in each.
3. Why must the normal convention for closed surfaces be fixed as outward before flux signs mean anything? What would go wrong in comparing two people's calculations if each chose normals freely?

## Solutions

1. EA = 800 × 0.025 = 20 N·m²/C. θ = 0: 20. θ = 60°: 20 × 0.50 = 10. θ = 90°: 0. All in N·m²/C.
2. A = 0.16 m². Φ_E = 1200 × 0.16 × cos 30° = 192 × 0.866 ≈ 166 N·m²/C. If 30 degrees is with the plate, θ = 60° with the normal: 192 × 0.50 = 96 N·m²/C.
3. Face area 0.040 m². Top face (normal +y): +450 × 0.040 = +18 N·m²/C. Bottom face: −18 N·m²/C. Four side faces: 0. Net: 0, as required with no enclosed charge.
4. Φ_E = 2000 × 4π(0.050)² = 2000 × 0.0314 ≈ 62.8 N·m²/C. Doubled radius: area ×4 = 0.126 m², E = 500, flux = 62.8 N·m²/C, unchanged. Area growth cancels inverse-square falloff.
5. Net flux = +40 − 15 = +25 N·m²/C, outward, so enclosed net charge is positive. Topic 2 will quantify it: Q = ε₀Φ_E ≈ 2.2 × 10⁻¹⁰ C.
6. A = π(0.10)² = 0.0314 m². Φ_E = 600 × 0.0314 × cos 45° ≈ 18.8 × 0.707 ≈ 13.3 N·m²/C, positive for the normal chosen on the side toward which **E** has a component; flipping the normal flips the sign.
7. Flux through the flat opening: E × πr² = 300 × 0.0314 ≈ 9.42 N·m²/C, entering the closed volume, so −9.42 with outward normals. Net closed flux is 0 (no charge inside), so flux through the curved bowl is +9.42 N·m²/C. The bowl's shape did not matter, only its rim.
8. Each half has area 0.030 m². Φ_E = 100 × 0.030 + 300 × 0.030 = 3.0 + 9.0 = 12 N·m²/C. Equivalent uniform E = Φ_E/A = 12/0.060 = 200 N/C, the area-weighted average.

## Summary

Electric flux Φ_E = ∫_S **E** · d**A** adds up the perpendicular component of field over a surface, with sign set by the normal; for closed surfaces the normal points outward by convention. Uniform field and flat area give Φ_E = EA cos θ, with θ measured from the normal. Net flux through a closed surface can be zero with strong field on it, and its sign already hints at enclosed charge. You can now compute flux for flat, tilted, and symmetric curved surfaces and keep signs straight. Forward: Topic 2 states Gauss's law, Φ_E = Q_enc/ε₀, which makes this bookkeeping exact and powerful.
