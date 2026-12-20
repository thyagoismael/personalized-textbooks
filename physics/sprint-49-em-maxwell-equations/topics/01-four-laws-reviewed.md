# Topic 1 — The Four Laws Reviewed

A phone charger, a compass needle near a wire, a generator, and a radio antenna look like four different machines. They are not. Each one is electric and magnetic fields obeying the same small set of rules, with different geometry and different time scales. In the last seven sprints you met those rules one at a time: charge makes an electric field, currents make a magnetic field, and a changing magnetic field makes an electric field. This sprint assembles them, finds the one missing piece, and shows that the completed set predicts light. Nothing here replaces what you learned. It organises it, and the organisation is the discovery.

Work in SI units throughout. The constants are the permittivity of free space, ε₀ = 8.854 × 10⁻¹² C²/(N·m²), and the permeability of free space, μ₀ = 4π × 10⁻⁷ N/A² (to the accuracy needed here). Every equation in this sprint is written first for vacuum, where charges and currents are the only sources. Matter — dielectrics and magnetic materials — is handled in Topic 3 with two auxiliary fields, D and H, which package the response of the material. If you understand the vacuum version, the matter version is bookkeeping, not new physics.

## Law 1: Gauss's law for E

**Electric flux** Φ_E through a surface is the surface integral of E dotted with the outward area vector: Φ_E = ∫ E · dA over the surface. For a closed surface, Gauss's law says the total outward flux equals the enclosed charge divided by ε₀:

$$ ∫ E · dA = Q_enc / ε₀ $$

Read it as a counting rule. Field lines begin on positive charge and end on negative charge, and the flux through any closed surface counts the net charge inside, no matter the shape of the surface or where the charge sits inside it. A charge outside contributes flux in through one part and out through another, net zero. This is the law behind every symmetric-field calculation you did in PHYS-043: sphere, cylinder, sheet. It is also a statement about sources: electric field lines have beginnings and endings, and those are charges.

## Law 2: Gauss's law for B

The same integral for the magnetic field gives a strikingly different answer:

$$ ∫ B · dA = 0 $$

for every closed surface, always. **Magnetic flux** Φ_B = ∫ B · dA through an open surface is useful — Faraday's law uses it — but through a closed surface it is exactly zero. In words: there are no magnetic charges, no **magnetic monopoles**, in any experiment ever done. Cut a bar magnet in half and you get two smaller magnets, each with both poles, never an isolated north pole. Magnetic field lines have no beginnings or endings; they form closed loops, or run off to infinity and return. This asymmetry between E and B is real, not a gap in the theory. If a monopole were ever found, this law would gain a source term like Law 1. Until then, zero is the measured fact.

> **Misconception:** "Gauss's law for B says magnetic flux is always zero, so flux through a coil is zero too." No. The law is about *closed* surfaces. A coil loop bounds an open surface, and flux through that open surface is generally not zero — that changing flux is what drives a generator. Closing the surface, for example by adding the rest of a bag around the coil, makes the total zero because what enters must leave.

## Law 3: Faraday's law

A changing magnetic flux through a loop creates an electric field around that loop. The **electromotive force**, or EMF, around a closed path C is the line integral of E along the path, and Faraday's law states:

$$ ∫_C E · dl = − dΦ_B/dt $$

where Φ_B is the flux through any surface bounded by C, and the sign follows the right-hand rule: curl your fingers along C, your thumb gives the positive direction for flux. The minus sign is Lenz's law: the induced effect opposes the change. Two things deserve emphasis. First, the electric field here is not conservative: going around a closed loop can gain net energy, unlike an electrostatic field where the loop integral is zero. There is no single-valued electric potential for this induced field, a point Topic 7 returns to. Second, no wire is required. The wire in a generator only reveals the field by letting charges move in it. A changing B in empty space produces a circulating E whether or not anything is there to feel it. That is the first hint that fields are physical things in their own right, not just bookkeeping for forces between charges.

## Law 4: Ampère's law, as far as it goes

A current through a loop creates a magnetic field around that loop:

$$ ∫_C B · dl = μ₀ I_enc $$

where I_enc is the current passing through any surface bounded by C. This is the law you used for wires, solenoids, and toroids in PHYS-046 and PHYS-047. For steady currents it is exact and powerful. But notice the asymmetry with Faraday's law. Faraday says a changing B makes a circulating E. Ampère, as written, says only current makes a circulating B — a changing E does nothing. Nature is rarely that lopsided, and Topic 2 shows this form is not merely inelegant but actually inconsistent: it gives two different answers for the same magnetic field around a charging capacitor. Maxwell's fix, adding the displacement current, completes the set.

## The pattern, and what is missing

Lay the four laws side by side and read them as answers to four questions. Where does E begin and end? On charges (Law 1). Where does B begin and end? Nowhere (Law 2). What makes E circulate? A changing B (Law 3). What makes B circulate? Current — and, we will add, a changing E (Law 4). Two laws are about flux through closed surfaces, two about circulation around closed loops. That structure is not decoration. In Topic 4 each integral law becomes a differential statement about divergence or curl at a point, and the four questions become four local rules that fields obey everywhere, at every instant.

## Worked checks

**Check 1 — flux from charge.** A closed surface encloses Q_enc = +2.0 μC. Flux = Q/ε₀ = 2.0 × 10⁻⁶ / 8.854 × 10⁻¹² ≈ 2.3 × 10⁵ N·m²/C, outward. Units: C divided by C²/(N·m²) gives N·m²/C, correct for flux. If the same charge were outside the surface, net flux would be zero, however strong E is on the surface.

**Check 2 — EMF from changing flux.** A loop of area 0.040 m² sits perpendicular to a uniform B that grows at 0.50 T/s. dΦ_B/dt = A dB/dt = 0.040 × 0.50 = 0.020 Wb/s, so EMF magnitude is 0.020 V. Check by units: tesla is weber per square metre, so T/s times m² is Wb/s, and 1 Wb/s = 1 V. A small voltage, because the area and rate are small; a generator uses many turns and fast rotation to multiply both.

**Check 3 — Ampère around a wire.** A long straight wire carries 5.0 A. At r = 0.020 m, symmetry gives B tangent to a circle, constant on it, so ∫ B · dl = B(2πr) = μ₀I and B = μ₀I/(2πr) = (4π × 10⁻⁷ × 5.0)/(2π × 0.020) = 5.0 × 10⁻⁵ T. That is about the strength of Earth's field, at 2 cm from a modest current. Limiting case: doubling r halves B, as the 1/r form requires.

## Calculation exercises

1. A closed surface encloses charges +3.0 μC, −1.0 μC, and +0.50 μC. Find the net electric flux. What changes if a fourth charge, +10 μC, sits just outside?
2. The electric flux through a closed surface is −4.5 × 10⁵ N·m²/C. Find the enclosed charge, with sign, and state whether field lines net enter or leave.
3. A 200-turn coil of area 0.010 m² is in a field changing at 0.30 T/s, perpendicular to the coil. Find the EMF magnitude. (Flux linkage multiplies by the number of turns.)
4. A circular loop of radius 0.10 m has B perpendicular to it, increasing so that Φ_B grows by 0.0060 Wb in 0.020 s. Find the average EMF and the average tangential E on the loop.
5. Use Ampère's law to find B at r = 0.050 m from a long wire carrying 12 A. Then find the circulation ∫ B · dl around a circle of that radius, and confirm it equals μ₀I.
6. A solenoid has 800 turns per metre and carries 2.0 A. Using the result B = μ₀nI inside, find B. What current gives B = 0.010 T?
7. A closed surface around one end of a bar magnet: a student measures flux out of the part of the surface near the north pole as +3.0 × 10⁻⁵ Wb. What must the flux through the rest of the closed surface be? Explain in one sentence.
8. A loop encloses a changing flux with dΦ_B/dt = −0.15 Wb/s (flux decreasing in the positive direction). Find the EMF with sign, and state whether the induced current flows with or against the positive circulation direction.

## Essay prompts

1. Laws 1 and 2 differ only in their right-hand sides: Q_enc/ε₀ versus zero. Explain what physical fact that difference encodes, and what experiment would force us to change Law 2. Why does cutting a magnet in half not do it?
2. Faraday's law says a changing B creates a circulating E even in empty space, with no wire present. Why does that make it hard to think of fields as mere bookkeeping for forces between charges? What would you measure to detect that E?
3. Ampère's law as written in this topic is asymmetric compared with Faraday's law. State the asymmetry precisely. Why is asymmetry alone not a proof that Ampère's law is wrong — what stronger argument is needed? (Topic 2 supplies it; predict what form it might take.)

## Solutions

1. Q_enc = 3.0 − 1.0 + 0.50 = +2.5 μC. Flux = 2.5 × 10⁻⁶/8.854 × 10⁻¹² ≈ 2.8 × 10⁵ N·m²/C outward. The outside charge changes E on the surface but not the net flux.
2. Q_enc = ε₀Φ = 8.854 × 10⁻¹² × (−4.5 × 10⁵) ≈ −4.0 × 10⁻⁶ C. Negative flux means lines net enter: net negative charge inside.
3. EMF = N A dB/dt = 200 × 0.010 × 0.30 = 0.60 V.
4. Average EMF = ΔΦ/Δt = 0.0060/0.020 = 0.30 V. Tangential E averages EMF/(2πr) = 0.30/(0.628) ≈ 0.48 V/m around the loop.
5. B = μ₀I/(2πr) = (4π × 10⁻⁷ × 12)/(2π × 0.050) = 4.8 × 10⁻⁵ T. Circulation = B × 2πr = 4.8 × 10⁻⁵ × 0.314 ≈ 1.5 × 10⁻⁵ T·m. μ₀I = 4π × 10⁻⁷ × 12 ≈ 1.5 × 10⁻⁵ T·m. They agree.
6. B = 4π × 10⁻⁷ × 800 × 2.0 ≈ 2.0 × 10⁻³ T. For 0.010 T: I = B/(μ₀n) = 0.010/(4π × 10⁻⁷ × 800) ≈ 10 A.
7. −3.0 × 10⁻⁵ Wb. Total flux through any closed surface is zero, so whatever leaves through one part enters through the rest; there is no isolated pole inside.
8. EMF = −dΦ_B/dt = +0.15 V. Positive EMF drives current in the positive circulation direction, acting to replace the decreasing flux — Lenz's law.

## Summary

Four laws: E flux counts enclosed charge; B flux through a closed surface is zero; changing B flux drives a circulating E; current drives a circulating B. Two flux laws, two circulation laws, with one suspicious asymmetry in Ampère's law. You can now state all four laws in integral form, compute flux, EMF, and circulation in symmetric cases, and say what each right-hand side means physically. Forward: Topic 2 breaks Ampère's law with a charging capacitor and introduces Maxwell's displacement current, the term that completes the theory and makes electromagnetic waves possible (em-electromagnetic-waves).
