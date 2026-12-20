# Topic 7 — Covariant Maxwell Equations

Maxwell's four equations, written in 1865, were already relativistic twenty years before Einstein — they simply had not been read that way. This topic writes them as two tensor equations, shows where each classical equation sits inside them, and draws the consequences: waves at c in every frame, no magnetic monopoles as a structural statement, field energy and momentum as a tensor, and the Lorentz force as the coupling between field and matter. It is an introduction: the goal is reading fluency, not full tensor calculus.

## The two tensor equations

With F(μν) from Topic 6 and its dual tensor, written here as G(μν), obtained by swapping the roles of E/c and B with signs (G has electric-type entries from B and magnetic-type entries from E/c), Maxwell's equations are

$$ ∂(μ)F(μν) = μ₀J(ν) $$

$$ ∂(μ)G(μν) = 0 $$

The first is the inhomogeneous pair: its time component (ν = 0) is Gauss's law, ∇·E = ρ/ε₀; its space components are the Ampère-Maxwell law, ∇×B = μ₀J + μ₀ε₀∂E/∂t, including Maxwell's displacement current term. The second is the homogeneous pair: its time component is ∇·B = 0, no magnetic monopoles; its space components are Faraday's law, ∇×E = −∂B/∂t. Four equations, eight component statements counting vector parts, compressed into two lines that manifestly hold in every inertial frame.

The compression is not cosmetic. Because J(ν) is a four-vector and F(μν) a tensor, the first equation, if true in one frame, is true in all: Gauss's law in one frame is partly Ampère's law in another, exactly as E and B mix. Taking the four-divergence of both sides gives ∂(ν)J(ν) = 0 automatically, since the double divergence of an antisymmetric tensor vanishes: charge conservation is a consequence of Maxwell's equations, not an extra postulate. And the homogeneous pair is automatically satisfied by any field derived from a potential, F(μν) = ∂(μ)A(ν) − ∂(ν)A(μ), which is why introducing A(μ) solved half of Maxwell's equations at a stroke in Topic 6.

## Waves, and why c is frame-independent

In empty space, J(ν) = 0, and combining the two tensor equations (or the wave equation □A(μ) = 0 in Lorenz gauge) gives wave equations for E and B with speed 1/√(ε₀μ₀) = c. Because the equations are tensor equations, this derivation works identically in every frame: every inertial observer measures light in vacuum at c, with E perpendicular to B, E = cB, and both perpendicular to propagation — the null field of Topic 3. The constancy of c is not an additional assumption pasted onto electrodynamics; it is electrodynamics, read covariantly. Einstein's two postulates can be seen as promoting this property of Maxwell's equations to a principle for all physics.

Plane waves also show the field carrying energy and momentum. The energy density u = ε₀E²/2 + B²/(2μ₀), the Poynting vector S = E × B/μ₀ (energy flux), and the momentum density S/c² assemble into the stress-energy tensor T(μν) of the field: its time-time component is u, time-space components are S/c, and space-space components are the Maxwell stresses, the tension along field lines and pressure perpendicular to them. Conservation of total energy-momentum, field plus matter, is the statement that the four-divergence of the total T(μν) vanishes. Radiation pressure is the momentum flux of this tensor: sunlight at 1360 W/m² pressing on a perfect absorber exerts 1360/c = 4.5×10⁻⁶ Pa, doubling on reflection. Small, but it drives solar sails and perturbs spacecraft trajectories measurably.

## Sources, boundary conditions, and what covariance forbids

Covariance constrains possible laws. A magnetic monopole density would appear as a source in the homogeneous equation, ∂(μ)G(μν) = μ₀J(magnetic)(ν); its absence is an empirical fact, not a theorem, and searches for monopoles test exactly this term. Similarly, a photon mass would add a term proportional to A(μ) to the inhomogeneous equation, breaking gauge invariance and making c frequency-dependent; experiments bound the photon mass below about 10⁻¹⁸ eV/c². The covariant form makes clear which modifications are even grammatically possible: only tensor equations with matching indices can hold in all frames.

Boundary conditions at material surfaces also unify: the jumps in perpendicular E and parallel B across a surface charge and current are components of one tensor statement. In moving media the constitutive relations D = εE and B = μH, simple in the medium's rest frame, mix in other frames — a moving dielectric acquires magnetization from polarization and vice versa, the Minkowski relations. This is the macroscopic echo of field transformation and matters in moving-magnet generators and relativistic plasma physics.

> **Misconception:** Covariant notation adds new physics beyond Maxwell's equations. It adds no new predictions for classical electrodynamics; what it adds is proof structure — which statements are frame-independent, which modifications are grammatically possible, and why conservation laws follow. The physics was relativistic since 1865. The tensor form is how we know, and knowing why a law holds in all frames is what allowed Einstein to generalize the principle beyond electromagnetism.

## Reading the equations as one object

A useful discipline is to ask, for any electromagnetic statement, whether it is a tensor statement or a frame-bound one. "The field at this event is null" is tensorial and final. "The field here is purely magnetic" is frame-bound and incomplete until the frame is named. "Charge is conserved" is tensorial. "The current through this surface is 10 A" is frame-bound, since a boost mixes current with charge density, as the wire showed. Much confusion in electrodynamics is a category error between these two kinds of statement, and the covariant form is the bookkeeping that prevents it. It also tells you what a genuinely new electromagnetic law would have to look like: an equation between tensors of the same rank, built from F, its dual, J, and derivatives, reducing to Maxwell in the tested regime. Proposals that cannot be written this way are not relativistic laws at all, whatever their intuitive appeal. That grammatical filter, applied to gravity, led Einstein from special to general relativity: the stress-energy tensor T(μν) of this topic became the source of spacetime curvature. Electrodynamics was the training ground where the tensor language proved itself.

## Worked examples

**Example 1 — Displacement current.** A capacitor with plate area 0.010 m² is charging with current 1.0 A, so E between the plates grows at dE/dt = I/(ε₀A) = 1.0/(8.854×10⁻¹² × 0.010) = 1.13×10¹³ V/(m·s). The displacement current density ε₀dE/dt = 100 A/m² equals the conduction current density in the wires spread over the plate area, as Ampère-Maxwell requires: the magnetic field circles the gap as if current flowed through it. At the plate edge, radius r = √(0.010/π) = 0.056 m, B = μ₀I/(2πr) = (4π×10⁻⁷ × 1.0)/(2π × 0.056) = 3.6×10⁻⁶ T, continuous with the field around the wire. Without the displacement term, charge conservation would fail at the plates — covariance forbids omitting it.

**Example 2 — Radiation pressure and momentum.** A laser beam of power 1.0 W, fully absorbed, exerts force P/c = 1.0/(3.00×10⁸) = 3.3×10⁻⁹ N. Reflected, 6.7×10⁻⁹ N. Optical tweezers and laser cooling live on such forces applied to microscopic masses: on a silica bead of mass 1.0×10⁻¹² kg, the reflected-beam force gives acceleration 6.7×10³ m/s², thousands of times gravity. The momentum is carried by the field tensor's flux, not by any material medium.

**Example 3 — Energy density of a magnet versus a capacitor.** A 1.0 T field has energy density u = B²/(2μ₀) = 1.0/(2 × 4π×10⁻⁷) = 4.0×10⁵ J/m³. An electric field with the same energy density needs E = √(2u/ε₀) = √(8.0×10⁵/8.854×10⁻¹²) = √(9.0×10¹⁶) = 3.0×10⁸ V/m = cB, again the null-field comparison. Practical capacitors store far less energy per volume than magnets because achievable E (about 10⁸ V/m in good dielectrics) falls short of c times achievable B (10 T gives cB = 3.0×10⁹ V/m). Pulsed-power engineering therefore favours magnetic storage at large scale, electric at small.

## Exercises

1. Identify which classical Maxwell equation is the ν = 0 component of ∂(μ)F(μν) = μ₀J(ν), and which is the ν = 0 component of ∂(μ)G(μν) = 0. State each in words.
2. A parallel-plate capacitor, area 0.020 m², charges at 0.50 A. Find dE/dt between the plates and the displacement current density.
3. Sunlight of 1360 W/m² reflects from a sail of area 100 m² and mass 10 kg. Find the force and acceleration. How much velocity change accumulates in one year, ignoring gravity and distance falloff?
4. Compute the energy density in Earth's magnetic field, B = 5.0×10⁻⁵ T, and the E field with equal energy density.
5. Show in words why taking ∂(ν) of ∂(μ)F(μν) = μ₀J(ν) yields charge conservation. What property of F is used?
6. A hypothetical monopole current would source the homogeneous equation. State the modified equation and one observable consequence if monopoles existed.

### Solutions

1. ν = 0 of the inhomogeneous equation is Gauss's law, ∇·E = ρ/ε₀: electric flux from charge. ν = 0 of the homogeneous equation is ∇·B = 0: no magnetic charge, field lines never end.
2. dE/dt = I/(ε₀A) = 0.50/(8.854×10⁻¹² × 0.020) = 2.8×10¹² V/(m·s). Displacement current density ε₀dE/dt = I/A = 25 A/m².
3. Pressure on perfect reflector: 2I/c = 2 × 1360/(3.00×10⁸) = 9.1×10⁻⁶ Pa. Force = 9.1×10⁻⁶ × 100 = 9.1×10⁻⁴ N. Acceleration = 9.1×10⁻⁵ m/s². Over one year (3.16×10⁷ s): Δv ≈ 2.9×10³ m/s, about 2.9 km/s per year — the appeal of solar sails for patient missions.
4. u = B²/(2μ₀) = (2.5×10⁻⁹)/(2.51×10⁻⁶) ≈ 1.0×10⁻³ J/m³. Equal-energy E = cB = 1.5×10⁴ V/m, far above fair-weather atmospheric fields of about 100 V/m: near Earth's surface the magnetic energy density dominates.
5. ∂(ν)∂(μ)F(μν) contracts symmetric second derivatives with antisymmetric F, giving zero identically. Hence μ₀∂(ν)J(ν) = 0: charge conservation follows from Maxwell's equations plus antisymmetry.
6. ∂(μ)G(μν) = μ₀J(m)(ν) with magnetic four-current J(m). Consequence: ∇·B = μ₀ρ(m) would be nonzero near a monopole, magnetic field lines would end on it, and a monopole passing through a superconducting loop would leave a quantized persistent-current step — the signature searched for experimentally.

## Essay prompts

1. "Maxwell's equations were relativistic before relativity." Assess this claim: what in the 1865 equations already implied frame-independence and a universal speed, what did Einstein actually add, and why did the ether hypothesis seem necessary to Maxwell's contemporaries?
2. The homogeneous Maxwell equation says monopoles do not exist; the inhomogeneous one says charges do. Discuss this asymmetry: is it a deep fact, an accident of our universe's contents, or a hint of duality? What would change if the monopole term were present?
