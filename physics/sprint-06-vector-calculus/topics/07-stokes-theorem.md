# 7. Stokes' theorem

Green's theorem handled flat regions. Real boundaries are not flat: the rim of a bowl, the edge of a wing, a loop of wire bent in space. Stokes' theorem is Green's theorem promoted to curved surfaces in three dimensions. Circulation around the boundary curve equals the flux of curl through any surface spanning that curve. The word "any" is the working power of the theorem: choose the easiest surface with the given boundary, often a flat disk, even if the physical surface is a hemisphere. Nature computes with the real surface; you compute with the convenient one; the theorem guarantees the same answer.

## 7.1 Statement and orientation

Let S be an oriented surface with boundary curve C. Orientation means a chosen unit normal n on S, and C traversed in the direction given by the right-hand rule: fingers curl along C, thumb points along n. Equivalently, walk along C with your head pointing along n; the surface is on your left. Then

$$ ∫_C F·dr = ∫∫_S (∇×F)·n dS $$

Circulation around the edge equals flux of curl through the surface. If S is flat in the xy-plane with n = (0, 0, 1), then (∇×F) · n is the z-component ∂Q/∂x − ∂P/∂y, C is counterclockwise, and this is exactly Green's theorem. Green is not a separate theorem to remember; it is Stokes with the surface flat.

Why true: same cancellation as Green. Chop S into tiny patches. Each patch's boundary circulation is approximately (curl · n) × patch area, by Topic 3. Sum over patches: interior edges are traversed twice in opposite directions and cancel; only the outer boundary C survives. Curvature of S does not disturb the argument, because each patch is nearly flat and the cancellation is about shared edges, not shape.

## 7.2 Worked examples

Worked example 1. F = (−y, x, 0), C the circle of radius 2 in the plane z = 3, counterclockwise viewed from above. Direct: by Topic 4's pattern, circulation = 2πR² = 8π. By Stokes with S the flat disk z = 3, n = (0, 0, 1): ∇×F = (0, 0, 2), flux = 2 × area 4π = 8π. Agreement. Note z = 3 never mattered; the field does not depend on z.

Worked example 2, surface choice. Same C, but now let S be a hemisphere bulging upward from the circle, or a cone, or a crumpled sheet with the same rim. Stokes says flux of curl through each is 8π. Verify the plausibility for the hemisphere: curl is vertical, (0, 0, 2); flux through a surface of a constant vertical field depends only on projected area (Topic 5), and the projection is the disk of area 4π, giving 8π. The general reason two spanning surfaces give equal curl flux: together they form a closed surface, flux of curl through a closed surface is zero because ∇·(∇×F) = 0 (Topic 3), so the two fluxes, with consistent orientations, are equal. Surface independence is the divergence-of-curl identity in disguise.

Worked example 3. F = (y, z, x). Topic 3 found ∇×F = (−1, −1, −1), constant. Let C be the unit circle in the xy-plane, counterclockwise. Stokes with the flat disk: flux = (∇×F) · (0, 0, 1) × area = −1 × π = −π. So circulation is −π: net push against the direction of travel. Check directly, roughly: on the circle, F = (y, 0, x) since z = 0; r(t) = (cos t, sin t, 0), r′ = (−sin t, cos t, 0); F · r′ = −y sin t = −sin²t. Integral 0 to 2π is −π. Agreement. Two routes, same answer; pick the cheaper, keep the other as audit.

> **Misconception:** "Stokes' theorem needs the surface that physically exists, like the actual wing or the actual membrane." No. Any smooth surface with the same boundary and consistent orientation gives the same curl flux. Physicists exploit this constantly, replacing awkward surfaces with flat ones. The constraint is the boundary and orientation, not physical reality. What you may not do is choose a surface that passes through a singularity of F; the field must be smooth on the surface you choose.

## 7.3 Consequences: conservative fields, again

If ∇×F = 0 in a region, Stokes gives zero circulation around every loop that bounds a surface inside the region. If the region is simply connected — every loop bounds some surface within it, no holes, no excluded wires — then circulation is always zero, work is path-independent, and F is a gradient. This closes the loop opened in Topic 3: curl zero plus no holes equals potential. The hole obstruction is now visible geometrically: a loop around a current-carrying wire bounds no surface that avoids the wire, so Stokes cannot be applied with a surface in the field's domain, and circulation need not vanish. It does not: it equals μ₀ times the current, which is Ampère's law.

A closed surface has no boundary. Stokes then says flux of curl through any closed surface is zero, matching Section 7.2's argument. If a computation gives nonzero curl flux through a closed surface, the computation is wrong, full stop. Free error checks of this kind are half the value of the theory.

## 7.4 Faraday's law: Stokes in the laboratory

A changing magnetic field creates a circulating electric field. The quantitative statement: circulation of E around a loop equals minus the rate of change of magnetic flux through any surface spanning the loop:

$$ ∫_C E·dr = −d/dt ∫∫_S B·n dS $$

The left side is the induced voltage around the loop, what a voltmeter connected in a ring would read. This is how generators, transformers, and induction cooktops work: change B, get circulating E, drive current. Surface independence is experimentally essential: the induced voltage depends on the loop, not on which spanning surface you imagined. A transformer core guides B so that the flux through each turn is the same; voltage per turn is then equal, and turns ratio becomes voltage ratio. The whole power grid rests on this theorem plus engineering.

Numbers: a coil of 100 turns, area 0.01 m² per turn, in a field oscillating with amplitude 1 T at 50 Hz. Flux amplitude per turn: 0.01 Wb. Rate of change amplitude: 2π × 50 × 0.01 ≈ 3.14 Wb/s, so voltage amplitude per turn ≈ 3.14 V, and 100 turns in series give ≈ 314 V amplitude. That is the right size for mains generation, obtained from one line of Stokes.

> **Misconception:** "Induced voltage comes from the magnetic field pushing charges in the wire." In a transformer, the wire may sit where B is nearly zero (outside the core), yet voltage appears. The agent is the circulating E field, which exists in space whether or not a wire is there to reveal it. The wire is a detector and a load, not the cause. Stokes' theorem is about fields in space; circuits are where we cash it in.

## Summary

Stokes' theorem: circulation around a boundary curve equals flux of curl through any spanning surface, with orientations linked by the right-hand rule. Green's theorem is the flat case. Surface independence follows from ∇·(∇×F) = 0. Curl zero on a simply connected region implies a potential. Faraday's law is Stokes applied to E and changing B.

**What you can now do:** compute circulation via a convenient spanning surface, choose orientations correctly, explain surface independence, and estimate induced voltage from changing magnetic flux.

**Used later in:** electromagnetism (Faraday, Ampère), fluid mechanics (circulation and lift), and any problem where a boundary integral is hard but a surface integral is easy, or the reverse.

## Exercises

1. F = (−y, x, 0), C circle radius 5 in plane z = 0, counterclockwise from above. Circulation via Stokes.
2. Same F and C as Exercise 1, but C traversed clockwise. Circulation? What normal on the disk matches this orientation?
3. F = (0, x², 0), C boundary of the unit square in the xy-plane, counterclockwise. Circulation via Stokes (equivalently Green).
4. ∇×F = (2, 0, 0) constant. C is a circle of radius 1 in the plane x = 4, oriented so its normal is +x. Circulation?
5. A loop bounds two surfaces: a flat disk and a deep bowl. Curl flux through the disk is 12. Curl flux through the bowl, same orientation convention? Justify in one sentence.
6. Magnetic flux through a single-turn loop changes from 0.02 Wb to −0.02 Wb in 0.01 s, roughly linearly. Average induced voltage magnitude?
7. F = (z, 0, x). Compute ∇×F. Then circulation around the unit circle in the xz-plane (y = 0), oriented with normal +y, via Stokes.
8. A student computes flux of ∇×F through a closed sphere and gets 5. Without seeing the work, state the verdict and the reason.

## Solutions

1. ∇×F = (0, 0, 2), disk area 25π, circulation = **50π ≈ 157**.
2. **−50π**. Reversing C reverses circulation; matching normal is **(0, 0, −1)**, downward, by the right-hand rule.
3. ∇×F = (0, 0, 2x). Flux through unit square: ∫₀¹∫₀¹ 2x dx dy = **1**. Circulation is 1.
4. Flux = (∇×F) · n × area = 2 × π = **2π**. The plane's position x = 4 is irrelevant since curl is constant.
5. **12**, equal. The two surfaces together form a closed surface, through which curl flux is zero because ∇·(∇×F) = 0, so the two fluxes with consistent orientation must match.
6. Change in flux = 0.04 Wb in 0.01 s, rate 4 Wb/s, average voltage magnitude **4 V**. Sign depends on orientation; magnitude is what was asked.
7. ∇×F = (∂x/∂y − ∂0/∂z, ∂z/∂z − ∂x/∂x, ∂0/∂x − ∂z/∂y) = (0, 1 − 1, 0) = **(0, 0, 0)**. F is irrotational (potential f = xz). Circulation around any loop: **0**, including this one.
8. The result is **wrong**. Flux of a curl through a closed surface is always zero, since ∇·(∇×F) = 0. The error is in the computation, not the theorem.

## Essay prompts

1. Why can you replace a hemispherical surface with a flat disk in Stokes' theorem? Give both the closed-surface argument and the physical meaning for induced voltage.
2. Explain to a shopkeeper how a transformer changes voltage without any electrical connection between its two coils, using changing magnetic flux and circulation. Why does the turns ratio set the voltage ratio?
3. What would break if circulation around a loop depended on which spanning surface you chose? Consider two voltmeters connected between the same two points by different paths in a changing magnetic field.
