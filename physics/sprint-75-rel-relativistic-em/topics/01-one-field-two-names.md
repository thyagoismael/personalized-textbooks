# Topic 1 — One Field, Two Names

A charged particle sits at rest next to a bar magnet. Nothing happens: a stationary charge feels no magnetic force. Now let the same particle move past the same magnet. It deflects sideways. A physicist riding with the particle sees something different again: in that frame the particle is at rest, so a magnetic force on it is impossible, yet the deflection is a physical fact that every frame must agree on. The rider's explanation must therefore involve an electric field that the laboratory observer says is not there. One of them is not wrong. The split of electromagnetism into an electric part and a magnetic part depends on the frame, exactly as the split of spacetime into space and time does. This sprint makes that statement quantitative.

## The Lorentz force as a definition

Electric and magnetic fields are defined operationally by the force on a test charge q moving with velocity u:

$$ F = q(E + u × B) $$

The electric field E is the force per unit charge on a stationary test charge. The magnetic field B is whatever additional, velocity-dependent, sideways force remains. This definition already contains the seed of relativity: "stationary" is frame-dependent, so the division between the two terms must be frame-dependent too. If a charge is at rest in frame S′ but moving in frame S, then S attributes its force partly or wholly to B, while S′ must attribute the same physical acceleration entirely to E′. For both accounts to give the same worldline, E′ cannot equal E in general. Fields transform.

Maxwell's equations sharpen the point. They predict electromagnetic waves travelling at

$$ c = 1/√(ε₀μ₀) ≈ 3.00×10⁸ m/s $$

with ε₀ = 8.854×10⁻¹² C²/(N·m²) and μ₀ = 4π×10⁻⁷ N/A². The constant c is built from laboratory measurements of static forces; nothing in the equations refers to a preferred frame. Einstein's move in 1905 was to take this seriously: Maxwell's equations hold in every inertial frame with the same c, and the price is that lengths, times, and field components all transform. Historically this was the original motivation for special relativity — the paper is titled "On the Electrodynamics of Moving Bodies," not "On Clocks and Rulers."

## What must transform, and what must not

Some quantities are frame-independent facts: the charge q of a particle, the speed c, and whether two events coincide. Others are components of a larger object and change when axes change. A vector's x-component changes under rotation, but its length does not. The four-momentum (E/c, p) behaves the same way under boosts: energy and momentum mix, while the invariant E² − p²c² = m²c⁴ does not. The claim of this sprint is that (E, B) together form a single object of this kind — the electromagnetic field tensor of Topic 6 — whose six components mix under boosts, while two combinations of them stay invariant (Topic 3).

Notice the counting. A four-vector has four components; E and B have six. So the field is not a four-vector but something with more structure: an antisymmetric rank-2 tensor, which in four dimensions has exactly six independent components. That the counts match is a first hint that the tensor description is the natural one, not a mathematical decoration.

## Why magnetism is a relativistic effect

Consider the everyday size of magnetic forces. Two parallel wires carrying 10 A, separated by 1.0 cm, attract with force per unit length μ₀I²/(2πr) = (4π×10⁻⁷ × 100)/(2π × 0.010) = 2.0×10⁻³ N/m. That is small but easily measurable, and it is a purely magnetic force between electrically neutral wires. The puzzle: the drift speed of electrons in a copper wire is of order 10⁻⁴ m/s, so β ≈ 3×10⁻¹³ and γ − 1 ≈ 5×10⁻²⁶. How can an effect requiring relativity be visible at such absurdly small speeds?

The answer is cancellation. The electric forces between the wires' charges are enormous but cancel almost exactly, because each wire is neutral to extraordinary precision: positive ions and negative electrons balance. The magnetic force is the tiny relativistic residue left after that cancellation, and "tiny fraction of enormous" can still be measurable. Topic 4 derives the wire's magnetic field from Coulomb's law plus length contraction alone, with no magnetic postulate. Magnetism is what electrostatics looks like from a moving frame; at everyday speeds it is weak only because the electric part has cancelled, not because relativity is absent.

The same reasoning sets the natural scale comparison between E and B. In a light wave, E = cB exactly: an electric field of 300 V/m accompanies B = 1.0×10⁻⁶ T. Whenever cB is comparable to E, the magnetic part matters as much as the electric part; whenever cB is far smaller than E, a frame exists where the field is nearly purely electric, and vice versa. Comparing E with cB, rather than comparing E with B directly, is the relativistically meaningful habit, and it will recur in every topic of this sprint.

## Frames, boosts, and notation

Throughout, S′ moves at velocity v along the +x axis of S, β = v/c, and γ = 1/√(1 − β²). A prime always denotes the moving frame. Components parallel to the boost are labelled with the word parallel or simply x; perpendicular components are y and z. We use c = 3.00×10⁸ m/s in calculations, which is accurate to 0.07 percent and keeps arithmetic clean; constants ε₀, μ₀, e = 1.602×10⁻¹⁹ C, and mₑ = 9.11×10⁻³¹ kg are used at three significant figures. SI units are used throughout, so E is in V/m, B in tesla, and cB has units of V/m, directly comparable to E.

One warning about intuition. It is tempting to ask which field is "really there." Relativity's answer is that the question is malformed, like asking whether a rotated vector "really" points in x or in y. The field tensor is what is there; E and B are its frame-dependent projections. A purely magnetic field in one frame is a mixture in another, and neither description is more fundamental — although Topic 3 shows that the invariants do decide whether a frame with E = 0, or one with B = 0, exists at all.

> **Misconception:** Magnetism is a separate force that relativity merely corrects at high speed. The correction picture is backwards. A magnetic field in one frame is partly an electric field in another, at any speed; the transformation is exact, not a high-speed patch. At low speeds the mixing term vB or vE/c² is small compared with the original field, which is why the separation looked fundamental for two centuries. The wire example shows the trap: small mixing of a huge cancelled quantity is still a measurable force, so "small β" never by itself means "relativity is irrelevant."

## Worked examples

**Example 1 — Comparing E with cB.** A laboratory magnet produces B = 1.5 T with negligible E. An electron moves through it at β = 0.80, perpendicular to B. The magnetic force magnitude is qvB; an electric field producing the same force on a stationary electron would need E = vB = 0.80 × 3.00×10⁸ × 1.5 = 3.6×10⁸ V/m. Compare cB = 4.5×10⁸ V/m: the equivalent electric field is β times cB. Fields of 10⁸ V/m cannot be sustained in ordinary apparatus (air breaks down near 3×10⁶ V/m), which is why magnets, not electrodes, steer high-energy beams: a modest 1.5 T does the work of an impossible electric field.

**Example 2 — A light wave's fields.** Sunlight at the top of the atmosphere carries about 1360 W/m². For a plane wave the intensity is I = ε₀cE²(rms), so E(rms) = √(1360/(8.854×10⁻¹² × 3.00×10⁸)) = √(5.12×10⁵) ≈ 716 V/m, and B(rms) = E/c ≈ 2.39×10⁻⁶ T. That magnetic field is about twenty times weaker than Earth's field of roughly 5×10⁻⁵ T, yet the wave's E and cB are exactly equal: neither part dominates, in any frame, as Topic 3 will prove from the invariants.

**Example 3 — How neutral is a wire?** Suppose a wire carrying 10 A were charged to a net line density λ. At r = 1.0 cm its electric field would be λ/(2πε₀r). For this to equal the magnetic effect on a charge moving at drift speed — equivalently, for the electric force to rival the magnetic force between two such wires — set λ/(2πε₀r) = v(drift) × B with v(drift) = 10⁻⁴ m/s and B = 2.0×10⁻⁴ T, giving E = 2.0×10⁻⁸ V/m and λ = 2π × 8.854×10⁻¹² × 0.010 × 2.0×10⁻⁸ ≈ 1.1×10⁻²⁰ C/m. The total mobile charge per metre of copper wire is of order 10⁴ C/m, so neutrality holds to about one part in 10²⁴. That precision of cancellation is why the relativistic residue is the whole observed force.

## Exercises

1. A proton moves at β = 0.50 perpendicular to B = 0.80 T. What electric field would exert the same force on a stationary proton? Compare with cB.
2. A plane wave has E = 60 V/m (amplitude). Find B, the time-averaged intensity using I = (1/2)ε₀cE², and the ratio cB/E.
3. Two wires carry 5.0 A in the same direction, 2.0 cm apart. Find the force per unit length and state whether it is attractive or repulsive.
4. An electron drifts at 2.0×10⁻⁴ m/s in a wire. Compute β and γ − 1, and explain in one sentence why magnetic forces between wires are nevertheless measurable.
5. A region has E = 1.0×10⁵ V/m and B = 1.0×10⁻² T, perpendicular. Compute cB and state which field dominates relativistically. At what β would a moving charge feel equal electric and magnetic force magnitudes?
6. Verify c = 1/√(ε₀μ₀) numerically from ε₀ = 8.854×10⁻¹² and μ₀ = 4π×10⁻⁷, to three significant figures.

### Solutions

1. E = vB = 0.50 × 3.00×10⁸ × 0.80 = 1.2×10⁸ V/m. cB = 2.4×10⁸ V/m, so E = βcB = half of cB.
2. B = E/c = 60/(3.00×10⁸) = 2.0×10⁻⁷ T. I = 0.5 × 8.854×10⁻¹² × 3.00×10⁸ × 3600 ≈ 4.8 W/m². cB/E = 1 exactly, as for every plane wave in vacuum.
3. F/L = μ₀I²/(2πr) = (4π×10⁻⁷ × 25)/(2π × 0.020) = 2.5×10⁻⁴ N/m, attractive for currents in the same direction.
4. β = 2.0×10⁻⁴/(3.00×10⁸) ≈ 6.7×10⁻¹³; γ − 1 ≈ β²/2 ≈ 2.2×10⁻²⁵. The electric forces cancel by neutrality to extreme precision, leaving the tiny relativistic term as the entire net force.
5. cB = 3.00×10⁸ × 0.010 = 3.0×10⁶ V/m, thirty times E: magnetically dominated. Equal forces need vB = E, so v = 10⁵/0.010 = 10⁷ m/s, β ≈ 0.033.
6. ε₀μ₀ = 8.854×10⁻¹² × 1.2566×10⁻⁶ = 1.1126×10⁻¹⁷; √(that) = 3.336×10⁻⁹; reciprocal = 2.998×10⁸ m/s. Correct.

## Essay prompts

1. "Electric and magnetic fields are projections of one object, as space and time are." Develop this analogy precisely: what mixes, what is invariant, where does the analogy fail (component counting, tensor versus vector), and what experiment forces the conclusion?
2. Magnetism is visible between wires whose electrons drift at 10⁻⁴ m/s. Explain quantitatively how a relativistic effect with γ − 1 ≈ 10⁻²⁵ produces a measurable force, and what this teaches about judging relativistic importance by speed alone.
