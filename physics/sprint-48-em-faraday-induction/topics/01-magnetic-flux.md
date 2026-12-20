# 1. Magnetic Flux: Counting Field Through a Loop

Hold a loop of wire near a magnet. Nothing happens while everything is still. Move the magnet, rotate the loop, or squeeze the loop smaller, and a current appears briefly. Faraday's discovery is that the controlling quantity is not the magnetic field alone, not the area alone, and not motion alone. It is a single bookkeeping quantity: **magnetic flux**, the amount of magnetic field passing through a surface. This topic defines flux precisely, because every later result in this sprint is a statement about how flux changes.

## 1.1 Flux through a flat surface in a uniform field

Start with the simplest case. A flat loop of area A sits in a uniform magnetic field **B**. Let θ be the angle between **B** and the **normal** to the loop. The normal, written n-hat, is a unit vector perpendicular to the plane of the loop. A flat loop has two normals, opposite each other; you must choose one and stay consistent. The magnetic flux through the loop is

$$ Φ_B = B A cos θ $$

Read it physically. B A is the maximum possible flux, reached when the field is perpendicular to the loop plane (θ = 0, field parallel to the normal, threading straight through). When the loop is edge-on to the field (θ = 90 degrees), the field slides along the plane and threads nothing: flux is zero, however strong B is. The cos θ factor is the projection: only the component of **B** along the normal, B cos θ, counts. Equivalently, A cos θ is the area the loop presents to the field, its shadow area perpendicular to **B**.

The unit of flux is the **weber**: 1 Wb = 1 T·m². Since 1 T = 1 N/(A·m), a weber is also 1 V·s, a hint that flux and voltage are tied together. That is Faraday's law, next topic.

**Worked check.** A rectangular loop 0.20 m by 0.30 m (A = 0.060 m²) sits in B = 0.50 T. Face-on: Φ = 0.50 × 0.060 = 0.030 Wb. Tilted so θ = 60 degrees: Φ = 0.030 × cos 60° = 0.015 Wb. Edge-on: zero. Units: T·m² = Wb, correct. Magnitude: Earth's field is about 5 × 10⁻⁵ T, so the same loop in Earth's field face-on carries only 3 × 10⁻⁶ Wb. Laboratory magnets and motor cores, with fields near 1 T, carry roughly ten thousand times more. Keep that scale in mind; it explains why induction from Earth's field needs fast rotation or many turns.

## 1.2 Sign convention: flux is signed

Flux can be negative. If **B** points opposite to your chosen normal, θ > 90 degrees, cos θ < 0, and Φ_B < 0. This is not a physical negative amount of anything; it records direction relative to your choice. Flip the normal and every flux sign flips. What matters physically is consistency: once the normal is chosen, the positive circulation direction around the loop is fixed by the right-hand rule — curl your fingers in the positive current direction, your thumb points along the normal. Faraday's law and Lenz's law both use this pairing, and most sign errors in induction come from choosing a normal, then forgetting which way around the loop is positive.

> **Misconception:** "Flux is the number of field lines through the loop, so it cannot be negative and does not depend on me." Field lines are a drawing convention; you can draw ten lines or a thousand for the same field. Flux is a defined integral with a sign set by your chosen normal. The line picture is useful only if line density is drawn proportional to B, and even then the sign is yours to fix.

## 1.3 Flux through a general surface

Real fields are not uniform and real surfaces are not flat. Divide the surface into small patches dA, each with its own normal n-hat. On each patch **B** is nearly constant. Add the contributions:

$$ Φ_B = ∫_S B · n-hat dA $$

This is a surface integral, the same construction as electric flux in Gauss's law (PHYS-043), with one crucial difference. Electric flux through a closed surface equals enclosed charge divided by ε₀, so it can be nonzero. Magnetic flux through any **closed** surface is always exactly zero:

$$ ∫_closed B · n-hat dA = 0 $$

This is Gauss's law for magnetism. It says there are no magnetic monopoles: field lines never begin or end, so every line entering a closed box leaves it. A bar magnet's north pole is not a source of lines; lines pass through the magnet's interior from south to north and continue outside. Practical consequence: flux through a loop depends only on the loop's boundary, not on which surface you span across it — a flat disk or a bulging balloon surface bounded by the same wire give the same flux, because the difference is a closed surface with zero total flux. Engineers use this freedom constantly, choosing whichever surface makes the integral easy.

**Worked check.** A long straight wire carries current I. A rectangular loop of length L (along the wire) extends from radius a to radius b from the wire, in the plane containing the wire. The field circles the wire with magnitude μ₀I/(2πr), perpendicular to the loop's plane. Flux: integrate strips of width dr and area L dr:

$$ Φ_B = ∫_a^b (μ₀I/(2πr)) L dr = (μ₀IL/(2π)) ln(b/a) $$

Check limits: if b = a, ln 1 = 0, no area, no flux. If the loop is narrow, b = a + w with w small compared with a, ln(b/a) ≈ w/a, giving Φ ≈ (μ₀I/(2πa)) L w = B(a) × area, the uniform-field result. The integral formula contains the simple formula as a limiting case, as it must.

## 1.4 Flux linkage: many turns

A coil of N turns wound tightly has each turn threaded by nearly the same flux Φ_B. The quantity that will drive EMF is the **flux linkage**, NΦ_B, measured in weber-turns. A 500-turn coil with 2.0 × 10⁻⁴ Wb per turn has linkage 0.10 Wb-turns. This is why induction devices use many turns of thin wire: linkage scales with N while the field and area stay fixed. The cost is resistance and inductance, topics 7 and 8.

## 1.5 Three ways flux can change

Memorise this list; it organises the whole sprint. Φ_B = ∫ **B**·n-hat dA can change because (1) **B** changes in strength or direction — a magnet moves, a neighbouring current changes; (2) the area changes — a loop expands, a sliding bar moves on rails; (3) the orientation changes — a loop rotates, θ varies with time. Every induction phenomenon is one of these, or a combination. When you meet a new device, ask first: which of the three is changing, and how fast?

## Exercises

### Calculation

1. A circular loop of radius 5.0 cm sits face-on in B = 0.80 T. Find the flux. Then find it when the loop is tilted 30 degrees from face-on.
2. A square loop 10 cm on a side has normal at 120 degrees to a uniform 0.40 T field. Find the flux, including sign, and state what flipping the chosen normal does.
3. A coil of 200 turns, each of area 3.0 × 10⁻⁴ m², is face-on in 1.2 T. Find flux per turn and flux linkage.
4. Earth's field at a location is 5.0 × 10⁻⁵ T pointing 60 degrees below horizontal. A horizontal loop of area 1.0 m²: what flux passes through it? (Normal vertical.)
5. The rectangular loop of section 1.3 has L = 0.25 m, a = 0.020 m, b = 0.10 m, I = 10 A. Find the flux. Compare with B at the loop centre times area.
6. A loop's flux changes from +0.030 Wb to −0.010 Wb. What is ΔΦ? If instead the normal had been chosen oppositely from the start, what are the two fluxes and ΔΦ?
7. A solenoid core carries B = 1.5 T over cross-section 4.0 cm². Find the flux. If the same flux spreads over an air gap region of area 6.0 cm², what is the average B there, assuming no leakage?
8. A flat loop of area 0.050 m² rotates in B = 0.20 T. At what angle θ is the flux half its maximum? At what θ is flux zero but changing fastest if θ increases at constant rate? (Just name the angle; rates come next topic.)

### Solutions

1. A = π(0.050)² = 7.85 × 10⁻³ m². Φ = 0.80 × 7.85 × 10⁻³ = 6.3 × 10⁻³ Wb. Tilted 30°: × cos 30° = 5.4 × 10⁻³ Wb.
2. A = 0.010 m². Φ = 0.40 × 0.010 × cos 120° = 0.0040 × (−0.50) = −2.0 × 10⁻³ Wb. Flipping normal: +2.0 × 10⁻³ Wb; physics unchanged.
3. Per turn: 1.2 × 3.0 × 10⁻⁴ = 3.6 × 10⁻⁴ Wb. Linkage: 200 × that = 7.2 × 10⁻² Wb-turns.
4. Angle between **B** and vertical normal: 90° − 60° = 30° from vertical? **B** points 60° below horizontal, so 30° from straight down; normal up gives θ = 150°, cos = −0.866. Φ = 5.0 × 10⁻⁵ × 1.0 × (−0.866) = −4.3 × 10⁻⁵ Wb. Magnitude 4.3 × 10⁻⁵ Wb downward.
5. Φ = (μ₀ × 10 × 0.25/(2π)) ln(0.10/0.020) = (5.0 × 10⁻⁷) × ln 5 = 5.0 × 10⁻⁷ × 1.609 = 8.0 × 10⁻⁷ Wb. Centre r = 0.060 m: B = μ₀I/(2πr) = 3.3 × 10⁻⁵ T; area = 0.25 × 0.080 = 0.020 m²; product = 6.7 × 10⁻⁷ Wb, about 17% low because B falls as 1/r and the near edge contributes disproportionately.
6. ΔΦ = −0.010 − 0.030 = −0.040 Wb. Opposite normal: fluxes −0.030 and +0.010, ΔΦ = +0.040 Wb. Sign flips, magnitude does not.
7. Φ = 1.5 × 4.0 × 10⁻⁴ = 6.0 × 10⁻⁴ Wb. In gap: B = Φ/A = 6.0 × 10⁻⁴/6.0 × 10⁻⁴ = 1.0 T. Flux is conserved along a flux tube; B drops where area grows.
8. cos θ = 0.5 gives θ = 60°. Flux zero at θ = 90°, where |d(cos θ)/dθ| = sin θ is maximal, so flux changes fastest there. Remember this: zero flux, maximum rate.

### Essay prompts

1. Explain to a shopkeeper, without equations, what magnetic flux is and why tilting a loop reduces it even though the magnet is unchanged. Use a concrete analogy and state where the analogy breaks.
2. Gauss's law for magnetism says closed-surface flux is zero, yet a magnet clearly has strong field near its north pole. Reconcile these. What would the world look like if magnetic monopoles existed?
3. A student says: "To maximise induction I just need the strongest possible magnet; area and turns are secondary." Attack or defend with the flux formula and one numerical comparison.

## Summary

Flux Φ_B = ∫ **B**·n-hat dA measures field threading a surface, signed by your chosen normal, in webers. Uniform flat case: BA cos θ. Closed-surface flux is always zero — no monopoles — so flux depends only on the boundary loop. Coils multiply flux by turns into linkage NΦ_B. Flux changes via B, area, or orientation.

**What you can now do:** compute flux for flat loops at any angle, integrate flux for a 1/r field, use flux conservation in a core, and keep signs consistent.

**Forward:** next topic turns changing flux into voltage (em-faraday-induction); Maxwell's equations (em-maxwell-equations) will promote this to a field law.
