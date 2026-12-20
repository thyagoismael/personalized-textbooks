# Topic 5 — The Energy-Momentum Four-Vector

Newtonian physics has two separate conserved quantities, energy and momentum, and relativity's dynamics sprint showed both need modification at high speed: momentum becomes γmv and kinetic energy becomes (γ − 1)mc². Four-vector geometry explains why those particular modifications, and no others, are correct. Multiply four-velocity by the invariant rest mass and a new four-vector appears whose time component is energy and whose spatial part is momentum. Energy and momentum are one object, mixed by boosts exactly as ct and x are mixed, and its invariant norm is the rest mass. The famous E = mc² is one line of this structure — the value of the time component in the rest frame.

## Definition and components

For a particle of rest mass m (an invariant, the same in all frames), define

$$ p^{μ} = m u^{μ} = (γmc, γm v_x, γm v_y, γm v_z) $$

The spatial part is the relativistic momentum **p** = γm**v**. The time component, multiplied by c to give it units of energy, is

$$ E = γmc² $$

the total energy, including rest energy. So p^{μ} = (E/c, p_x, p_y, p_z): energy over c sits where ct sat, momentum where position sat. Because p^{μ} is a four-vector, boosts mix E/c and p_x exactly as they mix ct and x:

$$ E′/c = γ(E/c − βp_x),    p′_x = γ(p_x − βE/c),    p′_y = p_y,    p′_z = p_z $$

An observer moving toward a particle measures both more energy and more momentum; neither is separately invariant, and neither needs to be. Conservation laws also unify: in an isolated process the total p^{μ} (summed over particles) is conserved, which is energy conservation and momentum conservation stated as one four-vector equation, hence true in all frames if true in one.

## The invariant: rest mass

The norm of p^{μ} follows from u·u = c²:

$$ p·p = m²u·u = m²c²,    that is,    E² − (pc)² = (mc²)² $$

where p is the magnitude of the three-momentum. This is the **energy-momentum relation**, and geometrically it says p^{μ} lies on a hyperboloid (the mass shell) fixed by m. Every observer measures different E and p, but all compute the same E² − (pc)². Rest mass is to energy-momentum what proper time is to displacement: the invariant length of the four-vector, divided by the appropriate power of c.

Several standard results are immediate. At rest, p = 0 and E = mc², the rest energy. Kinetic energy is K = E − mc² = (γ − 1)mc². Expanding γ for small β, γ ≈ 1 + β²/2 + 3β⁴/8, gives K ≈ (1/2)mv² + (3/8)mv⁴/c²: Newtonian kinetic energy plus a small correction, with rest energy as an additive constant Newtonian physics never noticed because it never changes in chemical or mechanical processes. The velocity can be recovered from E and p by β = pc/E, since pc/E = γmvc/(γmc²) = v/c. And the relation can be solved for momentum given energy, or energy given momentum, without ever finding γ separately — the working method of particle physics.

## Units: MeV, and mass as energy

Because E, pc, and mc² enter symmetrically, particle physicists quote all three in the same unit, usually MeV (mega-electronvolts; 1 eV = 1.602 × 10⁻¹⁹ J). Masses are then quoted as mc² in MeV, or m in MeV/c²: electron 0.511 MeV/c², proton 938 MeV/c², neutron 940 MeV/c², muon 106 MeV/c². With c set to 1 in formulas, E² = p² + m², and a "momentum of 300 MeV/c" and an "energy of 300 MeV" are the same kind of number. This sprint keeps c explicit, but the MeV arithmetic below uses the symmetric form: if E and pc are in MeV, then mc² comes out in MeV.

## Photons: the null case

A photon has m = 0, so the invariant gives E = pc, that is p = E/c, and p^{μ} is a null four-vector, tangent to its lightlike worldline. It has energy and momentum but no rest frame and no proper time, consistent with Topic 4. The four-momentum of a photon of frequency f is p^{μ} = (hf/c, (hf/c) n̂) where n̂ is the direction of propagation and h is Planck's constant. Radiation pressure, Compton scattering, and pair production are all bookkeeping with this null four-vector added to massive ones. Note that "massless" does not mean "no momentum" or "no gravity": p^{μ} is nonzero and gravitates; only its norm vanishes.

## What mass means now

Rest mass m is invariant, but it is not "amount of stuff" in the Newtonian sense, nor is it additive. A bound system — a hydrogen atom, a nucleus, a hot gas in a box — has rest mass equal to its total energy in its rest frame divided by c², including internal kinetic and potential energies. A deuteron (proton plus neutron bound) has mc² = 1876 MeV, less than 938 + 940 = 1878 MeV, by the 2.2 MeV binding energy. Conversely, heating a sealed box increases its rest mass by ΔE/c², unmeasurably small for everyday energies but conceptually exact. The old phrase "relativistic mass" γm is just E/c² under another name; it adds no information beyond energy, behaves badly as a measure of inertia (Topic 4's γ³ versus γ²), and is avoided in modern usage. Mass is the invariant; energy is a component.

> **Misconception:** E = mc² means mass is converted into energy, as if two substances transformed into each other. The four-vector view is cleaner: energy and momentum are components, rest mass is the invariant norm, and in any process total p^{μ} is conserved. In electron-positron annihilation at rest, two four-vectors (0.511 MeV/c, 0) each become two photon four-vectors of 0.511 MeV/c in opposite directions; total energy and momentum never changed, only their distribution among particles. Nothing was "converted"; the invariant of the whole system stayed fixed while the invariants of the parts changed, because particle identity changed. A second error: using K = p²/2m at relativistic energies. The correct relation is E² = (pc)² + (mc²)², with K = E − mc².

## Worked examples

**Example 1 — Electron with kinetic energy equal to its rest energy.** An electron (mc² = 0.511 MeV) has K = 0.511 MeV, so E = 1.022 MeV and γ = E/mc² = 2.00. Then β = √(1 − 1/γ²) = √(1 − 0.25) = 0.866. Momentum: pc = √(E² − (mc²)²) = √(1.022² − 0.511²) = √(1.044 − 0.261) = √0.783 = 0.885 MeV, so p = 0.885 MeV/c. Check β = pc/E = 0.885/1.022 = 0.866. Newtonian mechanics would give K = (1/2)mv² with v = c√(2K/mc²) = c√2, an impossible speed — a clean sign the Newtonian formula has failed.

**Example 2 — A 7 TeV proton.** A proton (mc² = 0.938 GeV) with total energy E = 7.00 TeV = 7000 GeV has γ = 7000/0.938 ≈ 7460. Its speed: β = √(1 − 1/γ²) ≈ 1 − 1/(2γ²) = 1 − 9.0 × 10⁻⁹, so it travels only about 2.7 m/s slower than light (c × 9.0 × 10⁻⁹ ≈ 2.7 m/s). Its momentum is pc = √(E² − (mc²)²) ≈ E(1 − (mc²)²/(2E²)), indistinguishable from 7000 GeV at any practical precision. At such energies the proton's four-momentum is nearly null, like a photon's, but its invariant remains exactly (0.938 GeV/c)² — the small difference between E and pc is where the mass hides.

**Example 3 — Boosting energy and momentum.** In the lab a particle has E = 1250 MeV and p_x c = 750 MeV (so mc² = √(1250² − 750²) = √1,000,000 = 1000 MeV, β = 750/1250 = 0.60). Transform to a frame moving at β = 0.60 along x (γ = 1.25): E′ = γ(E − βp_x c) = 1.25(1250 − 450) = 1000 MeV, and p′_x c = γ(p_x c − βE) = 1.25(750 − 750) = 0. The new frame is the rest frame, E′ = mc², as it must be. The numbers (1250, 750, 1000) are the 3-4-5 triangle scaled by 250 — worth recognising, since β = 0.60, γ = 1.25 problems recur constantly.

## Exercises

1. A muon (mc² = 106 MeV) moves at β = 0.80. Find γ, E, K, and pc.
2. A particle has E = 500 MeV and pc = 400 MeV. Find mc², β, and γ. What frame makes p′ = 0, and what is E′ there?
3. A photon has energy 2.0 eV. Find its momentum in kg·m/s and its wavelength. (h = 6.626 × 10⁻³⁴ J·s; 1 eV = 1.602 × 10⁻¹⁹ J.)
4. An electron and positron, each with K = 0.511 MeV, collide head-on and annihilate into two photons. Find each photon's energy and explain using four-momentum conservation.
5. A proton has momentum p = 2.00 GeV/c. Find E, K, β, and γ. Compare K with the Newtonian p²/2m.
6. Show that β = pc/E and γ = E/mc² together imply E² − (pc)² = (mc²)². Hence explain why measuring E and p of a particle determines its mass, the basis of particle identification.

### Solutions

1. γ = 1/√(1 − 0.64) = 1.667. E = γmc² = 1.667 × 106 = 177 MeV. K = E − mc² = 71 MeV. pc = γβmc² = 1.667 × 0.80 × 106 = 141 MeV. Check: √(177² − 141²) = √(31,329 − 19,881) = √11,448 ≈ 107 MeV, close to 106 given rounding.
2. mc² = √(500² − 400²) = √90,000 = 300 MeV. β = pc/E = 0.80, γ = E/mc² = 1.667. Boosting at β = 0.80 along the motion gives the rest frame, where p′ = 0 and E′ = mc² = 300 MeV.
3. E = 2.0 × 1.602 × 10⁻¹⁹ = 3.204 × 10⁻¹⁹ J. p = E/c = 3.204 × 10⁻¹⁹/(3.00 × 10⁸) = 1.07 × 10⁻²⁷ kg·m/s. Wavelength λ = h/p = 6.626 × 10⁻³⁴/1.07 × 10⁻²⁷ = 6.2 × 10⁻⁷ m = 620 nm, red light.
4. Each particle has E = 1.022 MeV and momenta equal and opposite, so total p^{μ} = (2.044 MeV/c, 0). Two photons conserving this must have total energy 2.044 MeV and opposite momenta; by symmetry each carries 1.022 MeV, emitted back to back (in this frame). The invariant of the system, (2.044 MeV/c)², equals that of the photon pair; individual rest masses changed, total four-momentum did not.
5. E = √((pc)² + (mc²)²) = √(2.00² + 0.938²) = √(4.000 + 0.880) = √4.880 = 2.209 GeV. K = 2.209 − 0.938 = 1.271 GeV. β = pc/E = 2.00/2.209 = 0.905, γ = E/mc² = 2.355. Newtonian K = p²/2m = (2.00 GeV/c)²/(2 × 0.938 GeV/c²) = 2.13 GeV, a large overestimate.
6. (pc)² = β²E², so E² − (pc)² = E²(1 − β²) = E²/γ² = (mc²)² using γ = E/mc². Measuring E (calorimeter) and p (track curvature in a magnetic field) therefore yields m for each particle, distinguishing electrons, muons, pions, and protons of the same momentum.

## Essay prompts

1. Explain in what sense energy and momentum are "the same kind of thing" as time and space, and why conservation of four-momentum is stronger than the two Newtonian conservation laws stated separately.
2. "Mass is converted to energy in nuclear reactions." Criticise this statement using four-momentum, and give a precise replacement that works for annihilation, fission, and heating a sealed box.
