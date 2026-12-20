# Topic 5 — Boundary Conditions at Interfaces

A cable's insulation meets copper. A capacitor's dielectric meets its plate. An iron core meets air across a thin gap, and most of the magnetic energy sits in that gap. Fields do not cross interfaces arbitrarily; Maxwell's integral laws, applied to a tiny pillbox or a tiny loop straddling the boundary, dictate exactly which components jump and which continue smoothly. These **boundary conditions** are where theory meets construction: they decide how field lines bend at a dielectric surface, why a perfect conductor expels tangential E, and why surface currents in a motor or a shield matter. This topic derives all four conditions and uses them.

## Setup: normal and tangential components

At a flat interface between medium 1 and medium 2, define the **normal direction** n-hat pointing from medium 1 into medium 2, perpendicular to the surface. Any field splits into a **normal component**, along n-hat, and a **tangential component**, parallel to the surface. Subscripts n and t mark these parts: E_n, E_t, and so on. Two kinds of surface source can live exactly at the interface: **free surface charge density** σ_free, in C/m², and **free surface current density** K_free, in A/m — current per unit width flowing along the surface, as in a thin conducting sheet or an idealised winding. Bound charge and bound current are already packaged inside D and H, which is why the cleanest conditions use those fields.

## Normal components: the pillbox argument

Straddle the interface with a flat pillbox: a short cylinder whose flat faces, area A, lie just inside each medium, height shrunk toward zero. Apply Gauss's law for D: flux out through the two faces is (D_2n − D_1n)A, side flux vanishes as height shrinks, and enclosed free charge is σ_free A. Cancelling A:

$$ D_2n − D_1n = σ_free $$

The normal component of D jumps by the free surface charge density. With no free surface charge, D_n is continuous across the interface — this is why D lines pass through a dielectric boundary unbroken while E lines bend. The same pillbox with Gauss's law for B gives

$$ B_2n − B_1n = 0 $$

The normal component of B is always continuous. No surface source exists that could make it jump, because there are no magnetic charges, surface or otherwise. Magnetic flux entering an iron core across a face must leave the iron somewhere; it cannot terminate at the surface.

## Tangential components: the loop argument

Straddle the interface with a thin rectangular loop: long sides of length L parallel to the surface, one in each medium, short sides crossing the interface, height shrunk toward zero. Apply Faraday's law: circulation is (E_1t − E_2t)L for a suitable orientation, and the magnetic flux through the loop vanishes as its area shrinks, provided ∂B/∂t stays finite. Hence

$$ E_2t − E_1t = 0 $$

The tangential component of E is continuous across any interface (with finite fields). This is why the potential is continuous across boundaries and why E lines refract rather than break. Apply Ampère–Maxwell to the same loop using H: circulation (H_1t − H_2t)L equals free current through the loop, which is K_free L if a surface current flows perpendicular to the loop's long direction, plus a displacement term that vanishes with loop area. In vector form:

$$ n-hat × (H_2 − H_1) = K_free $$

The tangential component of H jumps by the free surface current density. With no surface current, H_t is continuous. Note the pattern: normal D and tangential H jump when surface sources exist; normal B and tangential E never jump. That asymmetry traces back to the absence of magnetic charge and magnetic current. If monopoles existed, the other two conditions would acquire jump terms too.

> **Misconception:** "E is continuous across a boundary" or "B is continuous across a boundary", said without specifying components. Each field has one continuous component and one that may jump. E_t and B_n are continuous; E_n jumps when σ_free or a dielectric change is present (since D_n = εE_n), and B_t jumps when K_free or a permeability change is present (since B_t = μH_t). Always split into components before applying a condition.

## Refraction of field lines

At a charge-free dielectric interface, D_n continuous and E_t continuous together bend E lines. Let θ be the angle between E and the normal. E_t = E sinθ is the same on both sides; D_n = εE cosθ is the same on both sides. Dividing gives

$$ tanθ_2 / tanθ_1 = ε_2 / ε_1 $$

Entering a higher-ε material, E lines bend away from the normal, because E_n drops by the ε ratio while E_t holds. The magnetic analogue at a current-free interface, B_n continuous and H_t continuous, gives tanθ_2/tanθ_1 = μ_2/μ_1 for B lines: entering high-μ iron, B lines bend strongly away from the normal, which is the same as saying flux prefers to run along the iron rather than cross out of it. That is why transformer cores guide flux and why a small air gap dominates a magnetic circuit: in the gap, H must be large to carry the same B_n, and H is what the winding pays for in ampere-turns.

## Perfect conductors and shields

Inside an ideal **perfect conductor** in electrostatic equilibrium, E = 0. Tangential continuity then forces E_t = 0 just outside the surface: field lines meet a conductor at right angles. Normal D outside equals σ_free on the surface, the familiar result that surface charge accounts for the external field. For time-varying fields, a good conductor confines currents to a surface layer (skin effect, a later sprint); idealised as a surface current K, it makes H_t jump to zero inside, shielding the interior from magnetic fields at high frequency. Every metal enclosure shielding electronics, and every coaxial cable shield carrying return current on its inner surface, is boundary conditions doing practical work.

## Worked checks

**Check 1 — D jump from surface charge.** An interface carries σ_free = 3.0 × 10⁻⁶ C/m². Below it D_1n = 1.0 × 10⁻⁶ C/m². Then D_2n = D_1n + σ_free = 4.0 × 10⁻⁶ C/m². Units C/m² on both sides, consistent. If medium 2 is vacuum, E_2n = D_2n/ε₀ ≈ 4.5 × 10⁵ V/m just above the surface.

**Check 2 — refraction.** E in medium 1, ε_r1 = 1, makes θ_1 = 30 degrees with the normal at a charge-free interface with ε_r2 = 4. tanθ_2 = (ε_2/ε_1)tanθ_1 = 4 × 0.577 = 2.31, so θ_2 ≈ 67 degrees. The field bends away from the normal in the dielectric, mostly because E_n falls by a factor of four while E_t is unchanged. Limiting case: θ_1 = 0 gives θ_2 = 0; a purely normal field does not bend, it only shrinks.

**Check 3 — H jump from surface current.** A conducting sheet carries K_free = 100 A/m. Below the sheet H_1t = 20 A/m in the relevant direction; the jump condition gives H_2t differing by 100 A/m, so H_2t = 120 A/m or −80 A/m depending on the direction of K relative to the tangential axis — sign from n-hat × (H_2 − H_1) = K_free. Magnitude check: a surface current of 100 A/m is like a solenoid winding of 100 turns per metre at 1 A, and the H jump across such a winding is indeed nI = 100 A/m. Consistent with PHYS-047.

## Calculation exercises

1. At a charge-free interface, D_1n = 2.5 × 10⁻⁶ C/m² in a dielectric ε_r1 = 5. Find D_2n and E_2n if medium 2 is vacuum, and E_1n.
2. An interface carries σ_free = −1.5 × 10⁻⁶ C/m², with D_1n = 4.0 × 10⁻⁶ C/m² below. Find D_2n above.
3. B in iron (μ_r = 1000) meets an air gap; B_n in the iron at the face is 0.80 T. Find B_n in the gap and H_n in the gap. Why does the gap need so much H?
4. E_t just inside a dielectric surface is 500 V/m. What is E_t just outside? If E_n inside is 2000 V/m with ε_r = 3 and no free surface charge, find E_n outside in vacuum.
5. A surface current K_free = 250 A/m flows on a sheet; H_t below is zero. Find H_t above (magnitude) and B_t above in air.
6. E lines cross from ε_r1 = 2 to ε_r2 = 8 with θ_1 = 45 degrees. Find θ_2.
7. B lines cross from air into iron, μ_r = 500, with θ_1 = 10 degrees from the normal in air, no surface current. Find θ_2 in the iron. Comment on flux guidance.
8. A perfect conductor surface in vacuum has E_n = 3.0 × 10⁵ V/m just outside, pointing away. Find σ_free on the surface and E_t just outside.

## Essay prompts

1. Derive, in words, why E_t and B_n are continuous while D_n and H_t can jump. What hypothetical discovery would add jump terms to the continuous pair, and what would those terms look like?
2. A transformer core has a deliberate small air gap in some designs and an unwanted one in others. Using boundary conditions, explain why a millimetre of air can dominate the magnetic circuit, and why that is sometimes useful.
3. "Field lines bend at a dielectric interface like light refracting." Compare the two bendings: which components are continuous in each case, and does E bend toward or away from the normal entering higher ε? Where does the analogy mislead?

## Solutions

1. D_n continuous (no free charge): D_2n = 2.5 × 10⁻⁶ C/m². E_2n = D/ε₀ ≈ 2.8 × 10⁵ V/m. E_1n = D/(5ε₀) ≈ 5.6 × 10⁴ V/m. Same D, E five times smaller in the dielectric.
2. D_2n = D_1n + σ_free = 4.0 × 10⁻⁶ − 1.5 × 10⁻⁶ = 2.5 × 10⁻⁶ C/m².
3. B_n continuous: B_n in gap = 0.80 T. H_n in gap = B/μ₀ = 0.80/(4π × 10⁻⁷) ≈ 6.4 × 10⁵ A/m. In iron H_n = B/(1000μ₀) ≈ 640 A/m. The gap needs a thousand times the H for the same B, so ampere-turns are spent mostly across the gap.
4. E_t continuous: 500 V/m outside. D_n continuous: ε_rε₀E_n,inside = ε₀E_n,outside, so E_n outside = 3 × 2000 = 6000 V/m.
5. H_t jumps by K: H_t above = 250 A/m. B_t = μ₀H_t = 4π × 10⁻⁷ × 250 ≈ 3.1 × 10⁻⁴ T in air.
6. tanθ_2 = (8/2)tan45° = 4, so θ_2 ≈ 76 degrees. Strong bending away from the normal.
7. tanθ_2 = (μ_2/μ_1)tanθ_1 = 500 × tan10° = 500 × 0.176 = 88, so θ_2 ≈ 89.3 degrees. B in iron runs almost parallel to the surface: flux is guided along the iron and resists crossing out, which is exactly how cores confine flux.
8. σ_free = D_n = ε₀E_n = 8.854 × 10⁻¹² × 3.0 × 10⁵ ≈ 2.7 × 10⁻⁶ C/m². E_t = 0 just outside, since E = 0 inside the perfect conductor and E_t is continuous; lines meet the surface perpendicularly.

## Summary

Boundary conditions: D_n jumps by σ_free, B_n is continuous, E_t is continuous, H_t jumps by K_free. Field lines refract at dielectric and magnetic interfaces by tanθ ratios set by ε or μ ratios, and perfect conductors force E perpendicular to their surface. You can now split fields into normal and tangential parts, apply the correct condition to each, and explain air gaps, shielding, and flux guidance. Forward: Topic 6 derives charge conservation from Maxwell's equations and shows the displacement term is exactly what makes conservation and Ampère's law compatible.
