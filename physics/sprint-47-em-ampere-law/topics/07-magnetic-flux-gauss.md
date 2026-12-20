# Topic 7 — Magnetic Flux and Gauss's Law for Magnetism

Hold a loop of wire near a magnet and move the magnet: a current flows, as Faraday will formalise in the next sprint (em-faraday-induction). The quantity that organises that phenomenon — and generators, transformers, and inductors — is magnetic flux: how much magnetic field passes through a surface. This topic defines flux, states Gauss's law for magnetism (net flux through any closed surface is zero), and draws the conclusion that shapes all of magnetostatics: there are no magnetic monopoles in the theory, and field lines never begin or end.

## Magnetic flux

The **magnetic flux** Φ_B through a surface S is

$$ Φ_B = ∫_S B · dA $$

where d**A** is the area element vector, perpendicular to the surface, with direction chosen by convention (for an open surface, tied to a chosen circulation direction by the right-hand rule; for a closed surface, outward). For a flat surface of area A in a uniform field B, with θ the angle between **B** and the surface normal,

$$ Φ_B = B A cos θ $$

Maximum when the field is perpendicular to the surface (θ = 0, field threading straight through), zero when the field lies in the plane of the surface (θ = 90 degrees, field skimming across, threading nothing). The unit is the weber: 1 Wb = 1 T·m². Flux is a scalar, but a signed one: flip the chosen normal and the sign flips. In circuit problems the sign convention must be stated and kept; most flux sign errors are convention changes mid-calculation.

For non-uniform fields or curved surfaces, integrate: divide the surface into patches small enough that B is nearly constant on each, sum B·dA. When the same flux threads N turns of a coil, engineers speak of **flux linkage**, NΦ_B, which is what inductance and Faraday's law actually use. A solenoid's flux through its own cross-section, Φ_B = B × A with B = μ₀nI, is the seed of its inductance calculation in a later sprint.

> **Misconception:** "Flux is the field strength at the surface." No: flux is field times area (with the cosine), integrated. A weak field through a large area and a strong field through a small area can give the same flux, and for induction it is the flux — and its rate of change — that matters, not B alone. Keep T and Wb separate in your head and in your units checks.

## Gauss's law for magnetism

For any closed surface, the net magnetic flux out of it is exactly zero:

$$ ∫_closed B · dA = 0 $$

Compare Gauss's law for electricity: net electric flux out of a closed surface equals enclosed charge divided by ε₀. The magnetic version has zero on the right because there is no enclosed "magnetic charge" — no **magnetic monopole** has ever been observed, despite serious searches, and classical electromagnetism is built without one. Every field line that enters a closed surface leaves it. Field lines therefore have no beginnings or endings: they form closed loops, or extend to infinity in idealised problems. Around a bar magnet, lines exit the north end, curve through the surrounding space, enter the south end, and continue through the magnet's interior back to the north — one continuous loop, as Topic 4 described. Inside the magnet the field is not zero; it is often the strongest part of the circuit, which is why a closed iron core (Topic 8) guides flux so effectively.

In differential form, Gauss's law for magnetism is div **B** = 0 everywhere: the field has no sources or sinks at any point. Together with curl **B** = μ₀**J** (steady currents, Topic 5), this pair determines **B** given the currents and boundary conditions. Maxwell's equations (em-maxwell-equations) will present all four laws in this differential language; you now own two of the four in integral form, plus Gauss's law for **E** from earlier.

> **Misconception:** "Cut a bar magnet and you get a north piece and a south piece." You get two complete magnets, each with both poles, because the magnetisation is a property of the material throughout its volume (aligned atomic dipoles, Topic 8), not a coating of pole-stuff at the ends. Gauss's law forbids the isolated pole that cutting would need to produce; every piece still has zero net flux out of any surface enclosing it.

## Flux conservation along a tube

A useful consequence: consider a tube formed by field lines (a flux tube), like the interior of a solenoid or an iron core. No flux crosses the tube's walls (field is tangent there by construction), and net flux out of any closed section is zero, so the flux entering one cross-section equals the flux leaving any other: Φ_B is constant along the tube. If the tube narrows, B must increase in inverse proportion to area. This is flux conservation, and it is how tapered pole pieces concentrate field into a small gap, how a transformer's core carries the same flux through every leg (with areas chosen so B stays below saturation), and why the field inside a solenoid's bore, squeezed through the coil's cross-section, returns spread out over a much larger external area at correspondingly weaker strength.

It also gives a clean way to estimate return fields: flux through a solenoid of radius 2 cm at B = 3.8 mT is Φ = 3.8 × 10⁻³ × π × (0.020)² ≈ 4.8 × 10⁻⁶ Wb. That flux returns outside; spread over, say, a disc of radius 20 cm (area 0.126 m²), the average return field is about 38 μT — Earth-strength, which is why a "field-free" exterior is only approximately so, and why sensitive measurements near coils need care.

## Worked checks

**Check 1 — flat loop in uniform field.** B = 0.50 T, A = 0.020 m², θ = 0: Φ = 0.50 × 0.020 = 0.010 Wb. Tilt to θ = 60 degrees: Φ = 0.010 × cos 60 degrees = 0.0050 Wb. At θ = 90 degrees: zero. Units: T·m² = Wb.

**Check 2 — solenoid flux.** B = 0.020 T inside a solenoid of radius 0.030 m. Φ through one turn's cross-section = 0.020 × π × (0.030)² ≈ 5.7 × 10⁻⁵ Wb. With N = 500 turns, flux linkage NΦ ≈ 0.028 Wb-turns. This number, divided by the current that produced it, is the inductance — preview only; the definition arrives with Faraday.

**Check 3 — closed surface around a magnet.** Any closed surface enclosing a whole bar magnet: flux out through the north half is positive, in through the south half negative, total exactly zero, however strong the magnet. A surface enclosing only the north end of the magnet (cutting through its interior) still totals zero: flux leaving through the part outside the magnet is balanced by flux entering through the cut face inside the material, where B is large. There is no surface you can draw that nets nonzero flux. That is the experimental content of "no monopoles".

## Calculation exercises

1. A flat loop area 0.030 m² sits in uniform B = 0.40 T. Find Φ for θ = 0, 30 degrees, and 90 degrees between B and the normal.
2. A circular loop radius 0.050 m in B = 0.20 T perpendicular to its plane. Find Φ. The loop is rotated until Φ halves; find θ.
3. A solenoid B = 3.8 mT, radius 0.020 m, N = 450 turns. Find flux through one turn and flux linkage.
4. A flux tube carries Φ = 2.0 × 10⁻⁴ Wb. Find average B where its cross-section is 4.0 × 10⁻⁴ m², and where it widens to 2.0 × 10⁻³ m².
5. A closed surface encloses a bar magnet. Flux out through the northern part of the surface is measured as +3.0 × 10⁻⁵ Wb. What is the flux through the rest of the surface, with sign?
6. Earth's field 50 μT passes through a horizontal loop of area 1.0 m², field direction 60 degrees from vertical (the normal). Find Φ. Compare with Check 2's solenoid flux.
7. A transformer core leg has cross-section 10 cm² and carries Φ = 1.2 × 10⁻³ Wb. Find B in the leg. If B must stay below 1.5 T, is this design inside the limit, and what margin remains?
8. A loop of area 0.010 m² is in a non-uniform field: B = 0.30 T perpendicular over half the area, B = 0.10 T perpendicular over the other half. Find Φ, and the average B over the loop.

## Essay prompts

1. Gauss's law for E has charge on the right; for B it has zero. Explain what physical discovery would force the magnetic law to change, what a magnetic monopole would do to field-line pictures, and why the absence of monopoles is an experimental fact, not a logical necessity.
2. Explain flux conservation along a tube to someone designing tapered pole pieces for a loudspeaker magnet, including why narrowing the gap raises B and what eventually limits the gain.
3. "Field lines start at north poles and end at south poles, so inside a magnet there is no field." Refute both halves, using Gauss's law and the behaviour of a compass in a slot cut across a magnet (or a closed iron core) as evidence.

## Solutions

1. Φ = BA cos θ = 0.40 × 0.030 × cos θ = 0.012 cos θ Wb. θ = 0: 0.012 Wb. θ = 30 degrees: 0.012 × 0.866 ≈ 0.010 Wb. θ = 90 degrees: 0.
2. A = π(0.050)² ≈ 7.85 × 10⁻³ m². Φ = 0.20 × 7.85 × 10⁻³ ≈ 1.57 × 10⁻³ Wb. Halving needs cos θ = 0.50, θ = 60 degrees.
3. Φ_one = 3.8 × 10⁻³ × π × (0.020)² ≈ 4.8 × 10⁻⁶ Wb. Linkage NΦ = 450 × 4.8 × 10⁻⁶ ≈ 2.2 × 10⁻³ Wb-turns.
4. B = Φ/A. Narrow: 2.0 × 10⁻⁴/4.0 × 10⁻⁴ = 0.50 T. Wide: 2.0 × 10⁻⁴/2.0 × 10⁻³ = 0.10 T. Same flux, area ratio five, field ratio five, inversely.
5. Net flux zero, so the rest contributes −3.0 × 10⁻⁵ Wb (net inward). No exceptions, whatever the magnet.
6. Φ = 50 × 10⁻⁶ × 1.0 × cos 60 degrees = 2.5 × 10⁻⁵ Wb. This is the same order as the small solenoid's one-turn flux in Check 2 (5.7 × 10⁻⁵ Wb): a square metre of Earth's weak field threads as much flux as a few square centimetres of a coil's strong field. Area compensates field.
7. A = 10 cm² = 1.0 × 10⁻³ m². B = 1.2 × 10⁻³/1.0 × 10⁻³ = 1.2 T. Below 1.5 T with 0.3 T margin (20%). Reasonable design point for silicon steel, which saturates around 1.5–2 T (Topic 8).
8. Φ = 0.30 × 0.0050 + 0.10 × 0.0050 = 0.0015 + 0.0005 = 0.0020 Wb. Average B = Φ/A = 0.0020/0.010 = 0.20 T, the area-weighted mean, as expected.

## Summary

Magnetic flux Φ_B = ∫ B·dA (webers), reducing to BA cos θ for a flat surface in uniform field, measures field threading a surface; Gauss's law for magnetism, net flux through any closed surface equals zero, encodes the absence of monopoles and forces field lines into closed loops, with flux conserved along any flux tube. You can now compute fluxes, use flux conservation to relate B and area, and state what a monopole would change. Forward: Topic 8 puts material inside the field — magnetisation, permeability, and why iron multiplies what ampere-turns buy.
