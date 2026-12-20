# Topic 5 — Superconductivity: Zero Resistance and Critical Parameters

Cool mercury below 4.2 K and its electrical resistance does not merely become small; it vanishes, abruptly, to a value no experiment has ever distinguished from zero. Currents set flowing in a superconducting ring persist for years with no measurable decay, implying resistivities below 10^-25 Ω·m, at least sixteen orders of magnitude under copper. Discovered in 1911, superconductivity is a distinct phase of matter, not an extrapolation of ordinary conduction, and like ferromagnetism it is bounded by a critical temperature, a critical magnetic field, and a critical current density. Stay inside all three limits and the material is a perfect conductor and a perfect diamagnet; exceed any one and it snaps back to ordinary, resistive behaviour.

## The transition and the critical surface

Each superconductor has a critical temperature T_c: aluminium 1.2 K, lead 7.2 K, niobium 9.3 K, the alloy NbTi about 9.5 K, the compound Nb_3Sn about 18 K, and the ceramic cuprates up to about 92 K for YBa_2Cu_3O_7 and higher under pressure in some compounds. Below T_c the transition in zero field is sharp, often within a fraction of a kelvin in pure materials. The state is destroyed not only by warming but also by magnetic field and by current. The three limits form a **critical surface** in the space of temperature, field, and current density: superconductivity exists only inside it, and the limits trade against each other, so a magnet operating at high field must run colder and carry less current density than its zero-field ratings suggest.

For a type-I superconductor, mostly pure metals, there is a single critical field H_c(T), roughly parabolic in temperature, H_c(T) = H_c(0)[1 − (T/T_c)^2]. Lead has H_c(0) corresponding to about 0.08 T. Exceed it and the material goes normal everywhere at once. The condensation energy, the free-energy advantage of the superconducting state, is B_c^2/(2μ_0) per unit volume; for lead that is (0.08)^2/(2 × 4π×10^-7) ≈ 2500 J/m^3, a small energy density that already hints the phenomenon is a subtle reorganization of electrons near the Fermi surface, not a wholesale change of the solid.

## Type-II superconductors and vortices

Most useful superconductors are **type-II**: they admit magnetic field in a structured way between a lower critical field H_c1 and an upper critical field H_c2, which can be enormous — about 14 T for NbTi at low temperature, over 25 T for Nb_3Sn, and of order 100 T or more for cuprates, far beyond what steady laboratory magnets reach. In this mixed state the field penetrates as an array of **vortices**, each a thread of circulating supercurrent surrounding a tiny normal core, carrying exactly one quantum of magnetic flux, Φ_0 = h/(2e) ≈ 2.07×10^-15 Wb. At an applied field of 5 T the vortex spacing is of order √(Φ_0/B) ≈ 20 nm, a dense lattice of flux lines threading the material.

Vortices are both the salvation and the problem of type-II materials. They let the material remain superconducting in high fields, which is what makes superconducting magnets possible. But a transport current exerts a Lorentz force on vortices, and if vortices move, their motion generates an electric field: resistance reappears even though the material is still nominally superconducting. The cure is **flux pinning**: defects, grain boundaries, and precipitates are engineered into the material to trap vortex cores, so that large currents can flow without vortex motion. The critical current density J_c is, in practice, the depinning current density. Good NbTi wire reaches J_c of order 10^9 to 10^10 A/m^2 at a few tesla, so a wire of cross-section 1 mm^2 can carry thousands of amperes. Cuprate tapes reach comparable or higher J_c at low temperature and remain useful in fields where NbTi has given up, which is why they are used for the highest-field magnet inserts.

## Quench: when the limits are crossed

If any part of a superconducting magnet crosses the critical surface — a mechanical disturbance, a cooling failure, too much current — that spot goes normal, current heating follows, and the normal zone can spread in a runaway called a **quench**. A large magnet stores megajoules in its field; a quench converts that energy to heat inside the winding in seconds. Protection systems detect the resistive voltage, dump the current into an external resistor, and spread the heating so no single spot melts. Quench physics is why superconducting magnets are engineered with copper stabilizer alongside the superconductor: the copper carries current briefly and conducts heat away while protection acts. The same critical-surface thinking governs power cables, fault-current limiters, and levitation bearings.

## A brief map of materials

The search for higher critical temperatures reshaped the field twice. For decades the record crept from mercury at 4.2 K through niobium alloys to Nb_3Sn at about 18 K, and theory suggested phonon-mediated pairing would struggle much beyond about 30 K. The cuprates shattered that expectation in 1986, reaching liquid-nitrogen temperatures within a year, and iron-based superconductors followed in 2008 with critical temperatures up to about 55 K. Yet the workhorse of magnets remains NbTi, discovered in the 1960s, because a useful material needs ductility to be drawn into wire, high J_c in field, mechanical strength, and manageable cost, not merely a high T_c. Cuprate conductors are brittle ceramics that must be grown as textured tapes on metal substrates, and their J_c depends strongly on field direction relative to the crystal planes. The critical surface, not the headline T_c, decides where each material earns its place: NbTi for MRI and most accelerator magnets, Nb_3Sn where higher field justifies brittle windings, cuprates for the highest-field inserts and for cables where liquid-nitrogen cooling is an advantage.

> **Misconception:** A superconductor is just a metal whose resistance has become extremely small, so a sufficiently good ordinary conductor would behave the same way. Zero resistance is only half the phenomenon, and the other half, expulsion of magnetic field, shows the superconducting state is a thermodynamic phase with its own free energy, not a limit of normal conduction. A second error is that exceeding the critical current merely adds a little resistance. In a magnet winding it can trigger a quench that dumps the stored field energy as heat, which is a protection problem, not a small inefficiency.

## Worked examples

**Example 1 — Critical field of lead at 4.2 K.** Lead has T_c = 7.2 K and B_c(0) ≈ 0.08 T. At T = 4.2 K, B_c = 0.08 × [1 − (4.2/7.2)^2] = 0.08 × (1 − 0.34) ≈ 0.053 T. A lead sample in liquid helium therefore superconducts only in fields below about 53 mT, useless for magnets, which is why type-II materials with H_c2 of many tesla are required.

**Example 2 — Vortex density.** At B = 1 T, each vortex carries Φ_0 = 2.07×10^-15 Wb, so the number per unit area is B/Φ_0 ≈ 4.8×10^14 m^-2, and the mean spacing is about √(Φ_0/B) ≈ 4.5×10^-8 m = 45 nm. Pinning centres must be spaced comparably to hold this lattice still, which is why defect engineering is done at the nanometre scale.

**Example 3 — Current capacity of a wire.** A NbTi wire has superconducting cross-section 0.5 mm^2 = 5×10^-7 m^2 and J_c = 3×10^9 A/m^2 at its operating field and temperature. Its critical current is I_c = J_cA = 3×10^9 × 5×10^-7 = 1500 A. Operating at 1000 A leaves a margin of one third against disturbances; operating at 1490 A would invite a quench from the slightest mechanical movement.

## Exercises

1. Niobium has T_c = 9.3 K. A magnet winding operates at 4.2 K. What fraction of T_c is the operating temperature, and why is operating well below T_c necessary even though the material is superconducting at, say, 9 K?
2. A type-I material has B_c(0) = 0.10 T and T_c = 6.0 K. Find B_c at 3.0 K and at 5.0 K using B_c(T) = B_c(0)[1 − (T/T_c)^2]. Find its condensation energy density at zero temperature.
3. At an applied field of 8 T, estimate the vortex spacing in a type-II superconductor. How many vortices thread a sample face of area 1 cm^2?
4. A cuprate tape 4 mm wide and 0.1 mm thick has an effective superconducting layer carrying J_c = 10^10 A/m^2 over a cross-section of 0.02 mm^2. Find its critical current. If the tape must carry 200 A, is it adequate?
5. A superconducting ring has inductance 10^-6 H and a persistent current that decays with a time constant measured to exceed 10^8 s. Bound the ring's resistance using τ = L/R, and comment on the claim that the resistance is exactly zero.
6. Explain why flux pinning, rather than H_c2 alone, determines the useful current of a type-II magnet winding, and describe what happens microscopically when the current exceeds the depinning threshold.

### Solutions

1. 4.2/9.3 ≈ 0.45, so the winding runs at 45 percent of T_c. Near T_c the critical field and critical current density both collapse toward zero, so at 9 K the material could carry almost no current in almost no field. Useful operation requires margin on the whole critical surface, not merely T below T_c.
2. At 3.0 K: B_c = 0.10 × [1 − 0.25] = 0.075 T. At 5.0 K: B_c = 0.10 × [1 − (5/6)^2] = 0.10 × 0.306 ≈ 0.031 T. Condensation energy density = B_c(0)^2/(2μ_0) = 0.010/(2.51×10^-6) ≈ 4000 J/m^3.
3. Spacing ≈ √(Φ_0/B) = √(2.07×10^-15/8) ≈ 1.6×10^-8 m = 16 nm. Number per unit area = B/Φ_0 ≈ 3.9×10^15 m^-2, so on 10^-4 m^2 there are about 3.9×10^11 vortices.
4. Cross-section 0.02 mm^2 = 2×10^-8 m^2. I_c = 10^10 × 2×10^-8 = 200 A. It just meets the requirement with no margin, so in practice it is inadequate: temperature, field angle, and disturbances all erode J_c, and a design margin is essential.
5. R = L/τ < 10^-6/10^8 = 10^-14 Ω for the whole ring. Experiments bound resistance to extraordinarily small values but cannot prove mathematical zero; the statement that resistance is exactly zero is a theoretical conclusion supported by the phase-transition picture and by every measurement to date.
6. H_c2 marks where superconductivity itself is destroyed, but resistance appears earlier if vortices move under the Lorentz force from the transport current. Pinning holds vortices still, so dissipationless current flows up to the depinning J_c. Above it, vortices slide across the material, each moving flux line inducing an electric field along the current, which appears as resistance and heating that can trigger a quench.

## Essay prompts

1. Superconductivity is bounded by a critical surface in temperature, field, and current density. Explain each limit, how they trade against one another, and how a magnet designer uses the surface to choose an operating point with margin.
2. Type-II superconductors admit field as vortices. Explain why this is necessary for high-field magnets, why vortex motion causes dissipation, and how flux pinning turns a fragile phenomenon into an engineering material.
