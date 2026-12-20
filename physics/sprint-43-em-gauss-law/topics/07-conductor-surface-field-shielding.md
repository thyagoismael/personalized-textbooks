# Topic 7 — Field at a Conductor Surface, Pressure, and Shielding

Stand near a charged metal sphere and your hair lifts toward it; touch a sharp point on a charged conductor and charge leaks away as a faint corona hiss. Both effects are governed by one local rule: just outside a conductor, the field is perpendicular to the surface with magnitude σ/ε₀, where σ is the local surface charge density there. Where σ is large, at sharp curvature, field is large, and air breaks down first. The same rule, run in reverse, is shielding: induced σ on an enclosure arranges itself to cancel field inside. This topic derives the surface rule with a pillbox, computes the mechanical pressure the field exerts on the surface, and states honestly what a Faraday cage does and does not do.

## The pillbox at a surface: E = σ/ε₀, and the jump condition

Take a small patch of conductor surface with local density σ, small enough that the surface is effectively flat across it and σ effectively constant. Straddle the patch with a thin pillbox: one face of area A just outside the conductor, one face just inside the metal, side wall negligible as the pillbox is made thin. Flux through the inside face is zero because **E** = 0 in the metal. Flux through the side wall vanishes with its area. Flux through the outside face is EA, with **E** perpendicular to the surface by Topic 6. Enclosed charge is σA. Gauss's law: EA = σA/ε₀, so

$$ E = σ / ε₀ \text{ just outside a conductor} $$

directed outward if σ is positive, inward if σ is negative. Compare the single non-conducting sheet, σ/(2ε₀) each side: there flux escaped through both pillbox faces; here one face is in field-free metal, so all flux exits one side and E doubles for the same σ. That is the whole factor-of-two mystery, resolved by geometry, not by memorising cases.

More generally, across any surface charge layer σ, the perpendicular component of **E** jumps by σ/ε₀: E_out,perp − E_in,perp = σ/ε₀, with signs by the outward normal. Conductor surface is the special case E_in = 0. A non-conducting sheet is the case E_out = +σ/(2ε₀), E_in = −σ/(2ε₀) relative to one normal, jump σ/ε₀. A volume charge distribution has no surface layer, σ = 0, and E is continuous across its boundary, as the solid sphere and slab showed. Tangential component of **E**, by contrast, is continuous across a surface charge in electrostatics; for a conductor it is zero outside because it is zero inside. These jump conditions are how boundary conditions are written in engineering field solvers: they are Gauss's law applied to a pillbox and a loop, compressed.

Numbers: σ = 3.0 μC/m² on a conductor gives E = 3.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 3.4 × 10⁵ N/C just outside. Air breakdown near 3.0 × 10⁶ N/C corresponds to σ_max ≈ ε₀ × 3.0 × 10⁶ ≈ 2.7 × 10⁻⁵ C/m² on a smooth surface in air. That is a hard ceiling on static surface charge in air, whatever the power supply: exceed it and corona or spark removes charge until E falls back. Humidity, dust, and sharp points lower the practical ceiling.

## Electrostatic pressure and sharp points

The surface charge sits in a field, but which field acts on it? The patch's own charge contributes σ/(2ε₀) on each side, like a sheet; the rest of the conductor's charge contributes the other σ/(2ε₀) outside and cancels inside. The force on the patch is due to the field of all other charge, σ/(2ε₀), so force per area, **electrostatic pressure**, is

$$ P = σ² / (2 ε₀) = ε₀ E² / 2 $$

directed outward, pulling the surface outward as if field lines were elastic bands under tension. At E = 1.0 × 10⁶ N/C, P = 8.85 × 10⁻¹² × 10¹²/2 ≈ 4.4 Pa, small but measurable; at E = 1.0 × 10⁷ N/C, P ≈ 440 Pa, enough to hold film and powder firmly, the basis of electrostatic chucks and powder coating. The same ε₀E²/2 is the energy density stored in the field, a quantity that returns with capacitors. Pressure explains why charged liquid droplets deform and eventually fission, why a charged soap bubble expands, and why electrostatic attraction can clamp a wafer with no mechanical contact.

Sharp points concentrate σ and therefore E. Topic 6's connected spheres gave surface field inversely proportional to radius at fixed potential: a tip of radius 1 mm on a conductor otherwise of size 10 cm can have field of order a hundred times the smooth-surface value, reaching corona onset at modest voltage. Lightning rods exploit this to launch an upward leader and intercept a strike, or bleed charge by corona; high-voltage terminals avoid it with smooth toroids and large-radius spheres. Same physics, opposite design goals. The estimate E_tip/E_smooth ≈ R_smooth/R_tip is rough for real shapes, but it correctly predicts where breakdown starts and why polishing and rounding matter in high-voltage work.

> **Misconception:** "A Faraday cage blocks fields because the metal is thick or because fields cannot pass through metal." Thickness is almost irrelevant; a thin foil or a mesh with holes small compared with the scale of interest shields electrostatically, because induced surface charge rearranges to cancel interior field. What matters is a continuous conducting path around the volume and no unshielded openings or cables carrying charge in. A thick but open box shields worse than thin closed foil.

Shielding limits deserve precision. A closed conductor shields its empty cavity from external electrostatic fields completely, and shields the exterior from cavity charge if grounded, Topic 6. It does not shield against a charge placed inside the cavity from affecting the cavity interior, obviously. For time-varying fields, shielding is partial and frequency-dependent: mesh that blocks static field may leak radio waves if holes are comparable to wavelength, and magnetic fields at low frequency penetrate ordinary conductors, needing high-permeability material or superconductors. Real enclosures leak at seams, doors, and cable penetrations; EMC engineering is mostly managing those discontinuities. Electrostatic perfection is the starting point, not the whole story.

## Worked checks

**Check 1 — surface field and σ.** A conductor surface has σ = 3.0 μC/m². E just outside = σ/ε₀ ≈ 3.4 × 10⁵ N/C, perpendicular, outward. Inverse: measured E = 2.0 × 10⁶ N/C just outside a conductor implies σ = ε₀E = 8.85 × 10⁻¹² × 2.0 × 10⁶ ≈ 1.77 × 10⁻⁵ C/m². This inversion is how field mills and electrostatic voltmeters infer surface charge without touching it.

**Check 2 — pressure.** At E = 1.0 × 10⁶ N/C, P = ε₀E²/2 ≈ 4.4 Pa. Over area 0.010 m², force ≈ 0.044 N, about the weight of 4.5 g. Small. At breakdown field in air, 3.0 × 10⁶ N/C, P ≈ 40 Pa. Electrostatic forces at air-breakdown fields are thus modest per area; devices needing large force use thin dielectrics to sustain far larger E, or enormous area, as supercapacitors do.

**Check 3 — pillbox flux.** Patch area A = 1.0 × 10⁻³ m², σ = 2.0 μC/m². Enclosed charge σA = 2.0 × 10⁻⁹ C. Flux through pillbox = σA/ε₀ ≈ 226 N·m²/C, all exiting the outer face. E = flux/A ≈ 2.26 × 10⁵ N/C, matching σ/ε₀ = 2.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 2.26 × 10⁵ N/C. The pillbox arithmetic and the surface rule agree, as they must.

## Calculation exercises

1. A conductor surface has σ = 3.0 μC/m². Find E just outside and just inside the metal.
2. Just outside a conductor, E = 2.0 × 10⁶ N/C. Find σ. Is this sustainable in air, breakdown 3.0 × 10⁶ N/C?
3. Find electrostatic pressure at E = 1.0 × 10⁶ N/C and at E = 3.0 × 10⁶ N/C. Force on 0.010 m² at the higher field?
4. A conductor surface has σ = 5.0 μC/m². Find E outside and pressure P = σ²/(2ε₀).
5. A spherical conductor radius 0.050 m in air, breakdown 3.0 × 10⁶ N/C. Find maximum σ and maximum total charge.
6. A pillbox face area 1.0 × 10⁻³ m² straddles a conductor surface with σ = 2.0 μC/m². Find enclosed charge, flux, and E outside.
7. A charged conductor has smooth region radius of curvature 0.10 m and a tip radius 0.0010 m at the same potential. Estimate ratio of tip field to smooth field. If smooth field is 2.0 × 10⁴ N/C, estimate tip field and comment on corona.
8. An external field of 1000 N/C acts on a closed hollow conductor with empty cavity. State E in cavity and in metal. A charge +1.0 μC is then placed in the cavity, conductor neutral and isolated: state inner-wall charge, outer charge, and whether exterior field now exists.

## Essay prompts

1. Derive E = σ/ε₀ for a conductor and σ/(2ε₀) for a single sheet from the same pillbox, explaining exactly which flux term differs and why.
2. Explain electrostatic pressure physically: why is the force on surface charge computed with σ/(2ε₀) and not σ/ε₀? Where does the factor of two go?
3. A client wants a cage to protect electronics from static fields, radio interference, and a strong low-frequency magnetic field. State what a closed metal enclosure does for each, and what extra measures the harder cases need.

## Solutions

1. Outside: E = σ/ε₀ ≈ 3.4 × 10⁵ N/C perpendicular, outward. Inside metal: E = 0. Jump across surface: σ/ε₀, as required.
2. σ = ε₀E ≈ 1.77 × 10⁻⁵ C/m². E = 2.0 × 10⁶ N/C is below nominal air breakdown 3.0 × 10⁶ N/C, so sustainable on a smooth clean surface, with margin reduced by points, dust, and humidity.
3. P = ε₀E²/2. At 1.0 × 10⁶ N/C: ≈ 4.4 Pa. At 3.0 × 10⁶ N/C: nine times, ≈ 40 Pa. Force on 0.010 m² at higher field: 40 × 0.010 = 0.40 N.
4. E = σ/ε₀ = 5.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 5.6 × 10⁵ N/C. P = σ²/(2ε₀) = 25 × 10⁻¹²/(1.77 × 10⁻¹¹) ≈ 1.4 Pa. Check ε₀E²/2: 8.85 × 10⁻¹² × 3.2 × 10¹¹/2 ≈ 1.4 Pa. Consistent.
5. σ_max = ε₀E_break ≈ 2.7 × 10⁻⁵ C/m². Q_max = σ_max × 4πR² = 2.7 × 10⁻⁵ × 0.0314 ≈ 8.3 × 10⁻⁷ C. Equivalently Q = E_break R²/k, same result.
6. Enclosed charge = σA = 2.0 × 10⁻⁹ C. Flux = Q/ε₀ ≈ 226 N·m²/C, all through outer face. E = σ/ε₀ ≈ 2.26 × 10⁵ N/C outside, 0 inside metal.
7. Field at fixed potential scales roughly as 1/radius of curvature: ratio ≈ 0.10/0.0010 = 100. Tip field ≈ 100 × 2.0 × 10⁴ = 2.0 × 10⁶ N/C, near corona onset in air, while smooth region is far below breakdown. Corona starts at the tip, as observed.
8. Empty cavity: E = 0 in cavity and in metal; induced charge resides on outer surface. With +1.0 μC in cavity, neutral isolated conductor: inner wall −1.0 μC, outer surface +1.0 μC, exterior field exists, corresponding to +1.0 μC on outer surface, in addition to effects of external field. Grounding would remove outer charge and exterior field from the cavity charge.

## Summary

Just outside a conductor **E** is perpendicular with E = σ/ε₀, the perpendicular component jumps by σ/ε₀ across any surface charge, and the surface feels outward pressure P = σ²/(2ε₀) = ε₀E²/2. Sharp curvature concentrates σ and E, starting corona; smooth large-radius shapes suppress it. Closed conductors shield empty cavities electrostatically by induced charge, with real limits at openings, cables, and time-varying or magnetic fields. You can now convert between σ, surface E, pressure, and breakdown limits. Forward: Topic 8 decides when Gauss's law yields **E**, when it only yields flux, and what to do instead.
