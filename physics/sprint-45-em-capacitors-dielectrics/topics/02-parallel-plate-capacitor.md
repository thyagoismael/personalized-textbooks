# Topic 2 — The Parallel-Plate Capacitor

Open a film capacitor and unroll it: two long strips of metal foil (or metal sprayed on plastic film), separated by a thin insulating film, wound into a cylinder. Unrolled, it is two flat sheets facing each other across a uniform gap. That is the **parallel-plate capacitor**, and nearly every real capacitor is this geometry folded, rolled, or stacked to fit a large facing area into a small can. A multilayer ceramic capacitor stacks dozens of plate pairs. An electrolytic capacitor etches its foil to multiply area and uses an oxide layer nanometres thick as the gap. Same formula, extreme parameters.

## Derivation from Gauss's law and potential

Take two large parallel conducting plates, each of area A, separated by distance d, with charges +Q and −Q. Assume d is small compared with the plate size, so edge effects (**fringing**) can be ignored in a first model. The surface charge density on each inner face is σ = Q/A. From Gauss's law (sprint on Gauss's law), the field between the plates is uniform, points from positive to negative, and has magnitude

$$ E = \sigma/\varepsilon_0 = Q/(\varepsilon_0 A) $$

while the field outside the pair is approximately zero: the two plates' fields cancel there and reinforce between. This factor deserves attention. A single isolated charged sheet gives σ/(2ε₀) on each side. Two opposite sheets give σ/ε₀ between them. Confusing these is a standard factor-of-two error.

Potential difference is field times distance for a uniform field: V = E d = Q d/(ε₀ A). Therefore

$$ C = Q/V = \varepsilon_0 A/d $$

for vacuum (or air, nearly identical) between the plates. Read the formula as engineering instructions. Capacitance grows with facing area A. It grows as separation d shrinks. It is proportional to ε₀, a small number, which is why ordinary plate pairs give picofarads to nanofarads unless A is large or d is microscopic. Nothing in the formula involves the plate material, thickness, or the charge: geometry and gap material only.

Numbers make the point. Plates 10 cm by 10 cm (A = 0.010 m²) separated by 1.0 mm of air: C = 8.85 × 10⁻¹² × 0.010/0.0010 ≈ 8.9 × 10⁻¹¹ F = 89 pF. To reach 1.0 μF with a 10 μm gap (thin film), the required area is A = C d/ε₀ = 10⁻⁶ × 10⁻⁵/(8.85 × 10⁻¹²) ≈ 1.1 m². Over a square metre of facing foil, rolled up. That is exactly what manufacturers do, and adding a dielectric (Topics 6–7) divides the required area by the dielectric constant κ.

> **Misconception:** "Capacitance increases if I use thicker, heavier plates, or a better metal." Plate thickness and metal choice do not enter C = ε₀A/d. They matter for resistance, current handling, and mechanical strength. What matters is facing area, separation, and the material in the gap. A capacitor is mostly a measurement of its empty (or filled) space, not of its metal.

## Field, voltage, and limits of the model

Between the plates, E = V/d. This simple relation is a design constraint: for a given voltage, halving d doubles E. Air breaks down near E ≈ 3 × 10⁶ V/m at ordinary pressure (Topic 7), so a 1.0 mm air gap holds at most about 3000 V, and a 10 μm air gap only about 30 V. Thin gaps give large C but low voltage rating unless the gap material withstands high field. Every capacitor design is this trade-off.

The ideal model fails at the edges. Real field lines bulge outward near plate rims, adding extra capacitance beyond ε₀A/d and concentrating field at sharp corners, where breakdown and corona start. The correction is small when d is much smaller than the plate dimensions, and large when they are comparable. A **guard ring** — an extra electrode surrounding the measuring plate at the same potential — is used in precision capacitance standards to force a uniform field over a defined area and push fringing elsewhere. When you use C = ε₀A/d, state the assumption: large plates, small gap, fringing ignored.

Also note what happens outside: ideal plates confine the field between them, so a charged parallel-plate capacitor has almost no external field. That confinement is why capacitors can sit in dense circuits without spraying field everywhere, and why the energy can be pictured as living in the gap volume (Topic 5).

## Changing geometry: variable capacitors

If one plate moves, C changes. Old radio tuners rotated interleaved semicircular plates to vary overlap area A. Capacitive position sensors vary d or A and measure C to infer displacement, pressure, or liquid level: a diaphragm flexes, d changes by micrometres, and electronics detect picofarad changes. A condenser microphone is a parallel-plate capacitor whose one plate is a diaphragm moved by sound; at fixed charge, V = Q/C converts motion into signal. The formula is not only for components; it is a measurement principle.

At fixed charge (isolated plates), pulling plates apart increases d, decreases C, and therefore increases V = Q/C. You do mechanical work against the attraction between plates, and that work becomes electrical energy. At fixed voltage (battery connected), pulling plates apart decreases C and charge flows back into the battery. Same motion, opposite bookkeeping, depending on what is held fixed. Keep asking, in every problem in this sprint: is Q fixed, or is V fixed? Most errors in Topics 5 and 7 are failures to ask that question.

## Worked checks

**Check 1 — rolled film estimate.** A film capacitor has effective facing area A = 0.20 m², film thickness d = 5.0 μm, and (preview of Topic 7) dielectric constant κ = 2.2. C = κ ε₀ A/d = 2.2 × 8.85 × 10⁻¹² × 0.20/(5.0 × 10⁻⁶) ≈ 7.8 × 10⁻⁷ F ≈ 0.78 μF. Units: (C²/(N·m²)) × m²/m = C²/(N·m) = C/V = F, correct. Without the dielectric factor it would be 0.35 μF; the film material more than doubles it.

**Check 2 — field and surface density.** Plates with A = 0.020 m², d = 0.50 mm carry Q = 35 nC. First C = ε₀A/d = 8.85 × 10⁻¹² × 0.020/(5.0 × 10⁻⁴) ≈ 3.5 × 10⁻¹⁰ F = 350 pF. Voltage V = Q/C = 35 × 10⁻⁹/(3.5 × 10⁻¹⁰) = 100 V. Field E = V/d = 100/(5.0 × 10⁻⁴) = 2.0 × 10⁵ V/m. Cross-check with σ: σ = Q/A = 1.75 × 10⁻⁶ C/m², E = σ/ε₀ = 1.75 × 10⁻⁶/(8.85 × 10⁻¹²) ≈ 2.0 × 10⁵ V/m. Two routes, same answer; that agreement is the check.

**Check 3 — scaling.** Double A and halve d: C multiplies by 2/(1/2) = 4. If instead both A and d double, C is unchanged, but at fixed V the field E = V/d halves, so the larger device is safer at the same voltage. Scaling arguments like this answer design questions faster than full substitution.

## Calculation exercises

1. Plates of area 0.050 m² are separated by 2.0 mm of air. Find C.
2. A parallel-plate capacitor has A = 1.0 × 10⁻² m² and C = 100 pF in vacuum. Find d.
3. Using C = ε₀A/d, find the area needed for C = 10 nF with d = 0.10 mm in vacuum.
4. A capacitor with A = 0.030 m², d = 1.0 mm is charged to 200 V. Find C, Q, σ, and E between plates.
5. An air-gap capacitor has d = 0.20 mm. Using breakdown field 3.0 × 10⁶ V/m, estimate the maximum voltage. What if d = 2.0 mm?
6. Isolated plates carry fixed Q. Separation increases from d to 3d. State the factors by which C, V, and E change.
7. Plates connected to a fixed 12 V battery: separation decreases from 1.0 mm to 0.25 mm. State factors for C, Q, and E. Where does the extra charge come from?
8. A capacitive sensor has A = 1.0 cm², d = 0.50 mm in air. Find C. If pressure reduces d by 1.0%, by approximately what percentage does C change, and what is the new C?

## Essay prompts

1. A manufacturer wants ten times the capacitance in the same can size. List three distinct physical changes that could achieve it, and name the cost or risk of each.
2. Explain why the field between opposite plates is σ/ε₀ while a single sheet gives σ/(2ε₀), using superposition. What goes wrong if you use the wrong one in C = ε₀A/d's derivation?
3. "Fringing is a small correction, so ignore it always." Give one application where fringing is the whole point or the main failure mode, and explain.

## Solutions

1. C = 8.85 × 10⁻¹² × 0.050/0.0020 ≈ 2.2 × 10⁻¹⁰ F = 220 pF.
2. d = ε₀A/C = 8.85 × 10⁻¹² × 0.010/(100 × 10⁻¹²) = 8.85 × 10⁻⁴ m ≈ 0.89 mm.
3. A = C d/ε₀ = 10 × 10⁻⁹ × 1.0 × 10⁻⁴/(8.85 × 10⁻¹²) ≈ 0.11 m².
4. C = 8.85 × 10⁻¹² × 0.030/0.0010 ≈ 2.7 × 10⁻¹⁰ F = 270 pF. Q = CV ≈ 5.3 × 10⁻⁸ C = 53 nC. σ = Q/A ≈ 1.8 × 10⁻⁶ C/m². E = V/d = 2.0 × 10⁵ V/m (also σ/ε₀).
5. V_max = E_max d = 3.0 × 10⁶ × 2.0 × 10⁻⁴ = 600 V. For 2.0 mm, 6000 V. Voltage rating scales with gap; capacitance scales inversely. The trade-off is unavoidable in a given material.
6. C falls to 1/3. V = Q/C rises by factor 3. E = σ/ε₀ is unchanged (σ fixed), and indeed E = V/d: V triples while d triples. Field depends on charge density, not separation, at fixed Q.
7. C rises by factor 4 (d quartered). Q = CV rises by factor 4; extra charge flows from the battery. E = V/d rises by factor 4. Check breakdown before celebrating.
8. A = 1.0 × 10⁻⁴ m². C = 8.85 × 10⁻¹² × 1.0 × 10⁻⁴/(5.0 × 10⁻⁴) ≈ 1.8 × 10⁻¹² F = 1.8 pF. C ∝ 1/d, so d down 1.0% gives C up about 1.0%, to about 1.8 pF × 1.010 ≈ 1.79 pF. Small signals; electronics must resolve hundredths of a picofarad.

## Summary

For large plates with small separation, E = σ/ε₀ between plates, V = Ed, and C = ε₀A/d. Area up, separation down, capacitance up; plate metal and thickness do not matter. E = V/d ties geometry to breakdown limits, and fringing marks where the ideal model ends. You can now design-estimate a plate capacitor, scale it, and state correctly what changes at fixed Q versus fixed V. Forward: Topic 3 treats cylindrical and spherical geometry, where the field is not uniform and the integral for V must actually be done.
