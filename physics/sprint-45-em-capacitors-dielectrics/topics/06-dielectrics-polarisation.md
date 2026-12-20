# Topic 6 — Dielectrics and Polarisation

Every real capacitor has something between its plates: plastic film, ceramic, paper soaked in oil, aluminium oxide, or at minimum air. That material is a **dielectric**: an insulator whose internal charges shift slightly in an electric field but do not flow across. The shift is small — atomic-scale displacements, molecular rotations — yet it changes capacitance by factors from 2 to thousands, sets the voltage rating, and decides losses and temperature behaviour. Understanding dielectrics means understanding what bound charge does to the field. This topic builds the microscopic picture and the macroscopic quantities κ, χ, and P. Topic 7 then puts the dielectric in a capacitor and does the bookkeeping.

## Two kinds of molecule

In a **nonpolar** molecule (hydrogen, methane, polyethylene chains), positive and negative charge centres coincide when no field is applied. An external field pulls them apart slightly, inducing a dipole moment proportional to the field. Remove the field and the dipole vanishes. In a **polar** molecule (water, HCl), charge centres are permanently separated; each molecule is a dipole even with no field, but thermal motion points them randomly, so net polarisation is zero. An applied field exerts torque τ = p × E (dipole topic, earlier sprint) biasing orientations toward the field, against thermal disorder measured by k_B T. Alignment is partial at ordinary fields and temperatures; saturation requires enormous fields or low temperature.

Both mechanisms produce the same macroscopic result: the material acquires a net dipole moment per unit volume, called **polarisation**, symbol **P**, units C/m². Note the units: dipole moment (C·m) per volume (m³) gives C/m², the same as surface charge density. That is not a coincidence.

## Bound charge

Polarised material shows **bound charge** on its surfaces. Picture rows of aligned dipoles: interior positive and negative ends cancel, but at the surface facing the negative plate, positive ends remain exposed, and vice versa. The bound surface charge density is

$$ \sigma_b = P $$

in magnitude, for a surface perpendicular to P (more generally σ_b = P · n̂, with n̂ the outward normal). Bound charge is real charge — electrons and nuclei — but it is bound to molecules; it cannot flow through a wire or leave the surface. Its field opposes the field of the free charge on the plates. That opposition is the entire mechanism by which dielectrics raise capacitance, as Topic 7 quantifies.

Distinguish three charge types and never merge them: **free charge** on conductors, which moves through circuits and is what Q in Q = CV counts; **bound charge** from polarisation, fixed to the dielectric; and net charge, usually zero for the dielectric slab as a whole. Gauss's law for E counts all charge, free plus bound. The D-field formulation in Topic 8 exists to count only free charge.

> **Misconception:** "A dielectric works by conducting a little, letting charge leak across and pile up." No. An ideal dielectric conducts nothing. Capacitance rises because bound surface charge partially cancels the plate field, so more free charge must be supplied to reach the same voltage. Real dielectrics do have small leakage and losses, but those are imperfections, not the mechanism.

A related error: "High dielectric constant means good capacitor material." Water has κ ≈ 80, yet water capacitors are useless for most purposes: water conducts (ions), electrolyses, and has huge dielectric loss. κ is one specification among breakdown strength, loss, leakage, temperature stability, and ageing. Topic 7 and the appendix return to this.

## Linear dielectrics: κ, χ, and permittivity

For many materials at moderate fields, polarisation is proportional to the total field E inside the material:

$$ P = \chi_e \varepsilon_0 E $$

where χ_e (chi) is the dimensionless **electric susceptibility**. The **dielectric constant** (relative permittivity) is

$$ \kappa = 1 + \chi_e, \qquad \varepsilon = \kappa \varepsilon_0 $$

with ε the **permittivity** of the material. Vacuum: κ = 1, χ_e = 0. Air: κ ≈ 1.0006, nearly vacuum. Typical values: PTFE (Teflon) 2.1, polypropylene 2.2, paper 3–4, glass 5–10, mica 5–7, common ceramics 10–100, ferroelectric ceramics such as barium titanate hundreds to thousands but strongly nonlinear and temperature-sensitive. Water 80 at low frequency, falling at high frequency when molecules cannot rotate fast enough — κ depends on frequency and temperature, a fact datasheets state and beginners ignore.

Combining definitions, bound charge for a linear dielectric in a plate geometry can be expressed through free charge. The field inside is reduced from the vacuum value E₀ = σ_free/ε₀ to E = E₀/κ (derived properly in Topic 7), and σ_b = σ_free(1 − 1/κ). For κ = 4, bound charge is 75% of free charge density; only 25% of the field survives. Large κ means near-cancellation, which is why ferroelectrics give huge capacitance in tiny volume — and why their nonlinearity, hysteresis, and ageing are the price.

## Polarisation mechanisms and timescales

Different mechanisms respond at different speeds. Electronic polarisation (electron cloud shift) follows fields up to optical frequencies. Ionic polarisation (ions shifting in a crystal) works to infrared. Orientational polarisation (polar molecules rotating) fails at microwave frequencies. Interfacial polarisation (charge piling at internal boundaries in inhomogeneous material) is slow, milliseconds to hours, and causes **dielectric absorption**: a capacitor discharged briefly, then left open, regains voltage as slow polarisation relaxes and re-separates free charge. Precision integrators and sample-and-hold circuits fight this effect; safety procedure respects it (Topic 5). When κ is quoted without frequency and temperature, the number is incomplete.

Loss accompanies polarisation that lags the field. In AC use, part of the energy per cycle becomes heat, measured by loss tangent. A capacitor that is excellent at DC can overheat in a high-frequency, high-current application. Material choice is application choice.

## Worked checks

**Check 1 — polarisation and bound charge.** A linear dielectric κ = 4.0 sits in field E = 1.0 × 10⁵ V/m inside the material. χ_e = 3.0. P = χ_e ε₀E = 3.0 × 8.85 × 10⁻¹² × 1.0 × 10⁵ ≈ 2.7 × 10⁻⁶ C/m². Bound surface density σ_b = P ≈ 2.7 μC/m². Units C/m², correct. If this is a plate capacitor, free density σ_free = κ ε₀E = 4.0 × 8.85 × 10⁻¹² × 10⁵ ≈ 3.5 μC/m², and indeed σ_b/σ_free = 0.75 = 1 − 1/κ.

**Check 2 — dipole density estimate.** Suppose molecules of dipole moment p = 1.0 × 10⁻²⁹ C·m (order of water's 6.2 × 10⁻³⁰ C·m, somewhat larger) number N = 3 × 10²⁸ per m³, and a fraction f = 0.001 are effectively aligned. P = N p f = 3 × 10²⁸ × 10⁻²⁹ × 0.001 = 3 × 10⁻⁴ C/m². Even 0.1% net alignment gives bound densities far above typical plate σ (microcoulombs per m²). The lesson: ordinary capacitor fields align only a tiny fraction of molecular dipoles; saturation is far away, linearity is plausible.

**Check 3 — susceptibility from κ.** Polypropylene κ = 2.2 gives χ_e = 1.2, so P = 1.2 ε₀E, slightly larger than ε₀E itself. Mica κ = 6 gives χ_e = 5. Vacuum χ_e = 0 exactly. χ_e measures material response; κ measures total field reduction factor. Confusing them introduces an off-by-one that matters at small κ.

## Calculation exercises

1. A dielectric has κ = 3.0. State χ_e and ε in C²/(N·m²).
2. Inside a κ = 5.0 dielectric, E = 2.0 × 10⁵ V/m. Find P and σ_b.
3. A plate capacitor has free surface density σ_free = 8.0 μC/m² with dielectric κ = 4.0 filling the gap. Find σ_b and E inside.
4. Repeat exercise 3 with κ = 2.0 and κ = 80. Compare σ_b/σ_free ratios and comment on diminishing returns.
5. Molecules: N = 1.0 × 10²⁸ m⁻³, p = 5.0 × 10⁻³⁰ C·m. What aligned fraction f gives P = 1.0 × 10⁻⁶ C/m²?
6. A dielectric slab area 0.010 m² has σ_b = 4.0 μC/m² on each face. Find bound charge magnitude on one face. What is the slab's net charge?
7. Air κ = 1.0006 between plates. By what percentage does C differ from vacuum? When would that matter?
8. A ferroelectric ceramic κ = 2000 (small-signal). If σ_free = 20 μC/m², estimate σ_b and E. State two reasons this linear estimate fails in a real high-voltage part.

## Essay prompts

1. Explain bound charge to a technician who thinks the dielectric "soaks up charge from the plates." Use the aligned-dipole picture and state where the bound charge was before the field was applied.
2. Water has κ ≈ 80 and PTFE κ ≈ 2.1, yet PTFE is a premium capacitor dielectric and water is not used. List the properties beyond κ that decide this, and explain each briefly.
3. Why does κ depend on frequency? Connect each polarisation mechanism to a timescale and predict what happens to measured capacitance as frequency rises through each mechanism's limit.

## Solutions

1. χ_e = κ − 1 = 2.0. ε = 3.0 × 8.85 × 10⁻¹² ≈ 2.7 × 10⁻¹¹ C²/(N·m²).
2. P = (κ − 1)ε₀E = 4.0 × 8.85 × 10⁻¹² × 2.0 × 10⁵ ≈ 7.1 × 10⁻⁶ C/m². σ_b = P ≈ 7.1 μC/m².
3. σ_b = σ_free(1 − 1/κ) = 8.0 × 0.75 = 6.0 μC/m². E = σ_free/(κ ε₀) = 8.0 × 10⁻⁶/(4.0 × 8.85 × 10⁻¹²) ≈ 2.3 × 10⁵ V/m. (Vacuum value would be 9.0 × 10⁵ V/m.)
4. κ = 2: σ_b = 4.0 μC/m², ratio 0.50. κ = 80: σ_b ≈ 7.9 μC/m², ratio 0.9875. Bound charge saturates near σ_free; going from κ = 4 to 80 changes σ_b little, though E and C change greatly. Ratio and field tell different stories.
5. P = Npf, so f = 10⁻⁶/(10²⁸ × 5.0 × 10⁻³⁰) = 10⁻⁶/(5.0 × 10⁻²) = 2.0 × 10⁻⁵. Two hundred-thousandths aligned: tiny bias, macroscopic effect.
6. Q_b = σ_bA = 4.0 × 10⁻⁶ × 0.010 = 4.0 × 10⁻⁸ C = 40 nC per face, opposite signs. Net slab charge zero.
7. C increases by 0.060%. Irrelevant for ordinary components (tolerances are percent-level); relevant in precision metrology and calculable capacitor standards.
8. σ_b ≈ σ_free(1 − 1/2000) ≈ 20 μC/m². E = σ_free/(κ ε₀) = 20 × 10⁻⁶/(2000 × 8.85 × 10⁻¹²) ≈ 1.1 × 10³ V/m. Failures: κ collapses at high field (saturation, hysteresis), varies strongly with temperature, and the part has loss and ageing. Small-signal κ is not a high-voltage promise.

## Summary

A dielectric polarises: induced or oriented molecular dipoles give polarisation P (C/m²) and bound surface charge σ_b = P, whose field opposes the free-charge field. Linear materials obey P = χ_e ε₀E with κ = 1 + χ_e and ε = κ ε₀. Bound charge is not free charge and does not flow. κ depends on frequency, temperature, and field strength, and high κ alone does not make a good capacitor. You can now compute P, σ_b, and σ_free relations and explain polarisation mechanisms and their timescales. Forward: Topic 7 inserts the dielectric into a capacitor and tracks C, V, Q, E, and U at fixed charge versus fixed voltage, then faces breakdown.
