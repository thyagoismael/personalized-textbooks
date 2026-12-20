# Topic 4 — The Relativistic Origin of Magnetism

This topic derives the magnetic force between current-carrying wires from electrostatics plus length contraction, with no magnetic law assumed. It is the cleanest demonstration that magnetism is not an independent ingredient of nature: given Coulomb's law, charge invariance, and special relativity, magnetic forces must exist with exactly the strength observed. The argument also explains the otherwise mysterious factor 1/c² in magnetic force laws.

## Setup: a neutral wire and a moving test charge

Take a long straight wire along x carrying current I in the +x direction. Model it as two overlapping line charges: positive ions at rest in the lab with line density +λ₀, and electrons drifting at velocity −u (so their current is also +x) with line density −λ₀. The wire is neutral in the lab: total λ = 0, so a stationary test charge outside feels no electric force. The current is I = λ₀u.

Now place a positive test charge q at distance r from the wire, moving at velocity v along +x, parallel to the current. Experimentally it is attracted toward the wire with force qvB, where B = μ₀I/(2πr). We now derive that attraction in the test charge's rest frame S′, where the force must be purely electric, and transform back.

In S′, which moves at v along x relative to the lab, the ions move at −v and the electrons move at the relativistic sum of −u and −v. Length contraction changes each line density: a line of charges moving at speed w has its density multiplied by γ(w) relative to its rest density, because the same charges occupy a contracted length. The ions' rest density is +λ₀ (they are at rest in the lab), so in S′ their density is +γ(v)λ₀. The electrons' rest density is smaller: in the lab they already move at u, so their lab density λ₀ equals γ(u) times their rest density, giving rest density λ₀/γ(u). In S′ their speed is (u + v)/(1 + uv/c²), whose γ factor is γ(u)γ(v)(1 + uv/c²). Their density in S′ is therefore −(λ₀/γ(u)) × γ(u)γ(v)(1 + uv/c²) = −λ₀γ(v)(1 + uv/c²).

The net line density in S′ is the sum:

$$ λ′ = γ(v)λ₀ − λ₀γ(v)(1 + uv/c²) = −γ(v)λ₀uv/c² = −γ(v)vI/c² $$

using I = λ₀u. The wire is negatively charged in the test charge's frame, even though it is neutral in the lab. The reason is differential length contraction: the electrons, moving faster in S′ than the ions, are contracted more, so their density wins. Neutrality is frame-dependent because it is a balance between two densities that transform differently.

## The force, and transforming back

In S′ the test charge is at rest, so it feels the electric field of a line charge λ′ at distance r (transverse distances are unchanged by the boost):

$$ E′ = λ′/(2πε₀r) = −γ(v)vI/(2πε₀c²r) $$

directed toward the wire since λ′ is negative. The force in S′ is F′ = qE′. Transverse force transforms back to the lab as F = F′/γ(v): a transverse force is weaker in the frame where the particle moves, by exactly γ. Hence the lab force is

$$ F = −qvI/(2πε₀c²r) $$

Using ε₀c² = 1/μ₀, this is F = −qvμ₀I/(2πr) = −qvB with B = μ₀I/(2πr): exactly the magnetic force law, including the sign (attraction for motion parallel to conventional current) and the 1/c² suppression that makes magnetism weak at low speeds. No magnetic postulate entered; only Coulomb's law, charge invariance, length contraction, velocity addition, and force transformation.

## Reading the result

Several lessons follow. First, the smallness of magnetic forces is the smallness of uv/c²: with drift u ≈ 10⁻⁴ m/s and test speed v = 1 m/s, the fractional density imbalance is uv/c² ≈ 10⁻²¹. The force is nevertheless measurable because λ₀ is huge: for I = 10 A and u = 10⁻⁴ m/s, λ₀ = I/u = 10⁵ C/m. A fractional imbalance of 10⁻²¹ of 10⁵ C/m is 10⁻¹⁶ C/m, and Coulomb's law amplifies even that: E′ = λ′/(2πε₀r) with λ′ = γvI/c² ≈ 10/(9.0×10¹⁶) ≈ 1.1×10⁻¹⁶ C/m at r = 0.010 m gives E′ ≈ 2.0×10⁻⁴ V/m. Small, but the corresponding magnetic force on a second wire's worth of moving charges sums to the 2.0×10⁻³ N/m of Topic 1.

Second, the derivation shows why charge invariance matters. If charge depended on speed, the densities would transform differently and the cancellation in the lab would not imply the observed force. Experiments confirm charge invariance to extreme precision: atoms are neutral although their electrons move at about c/137, which would unbalance proton and electron charges if charge varied with speed.

Third, the argument generalizes. Any magnetic field can be understood as the electric field of sources seen from a frame where their charge densities no longer cancel, and Topic 2's transformation rules are the general statement of which this wire is a special case. The converse also holds: starting from magnetism plus relativity one could derive electrostatics. Neither is more fundamental; the field tensor is.

A numerical sanity check on the whole story: the magnetic force between wires is weaker than the electric force between comparably charged wires by roughly (u/c)², with u the drift speed. That is why electrical engineering needed relativity to explain a force it had used for decades without noticing anything relativistic: the effect is real, compulsory, and quantitatively exact, while wearing the disguise of a small correction.

> **Misconception:** The wire derivation is a trick that only works for this artificial two-fluid model, or it secretly assumes magnetism. It assumes only electrostatics in one frame, charge invariance, and Lorentz transformation of lengths, velocities, and forces — all independently established. The two-fluid model is a simplification of a real metal, but the conclusion λ′ = −γvI/c² depends only on neutrality and current in the lab, not on microscopic details: it is exactly the transformation law for charge-current density, (cλ, I) transforming as a four-vector, which Topic 6 formalizes. Any neutral current-carrying system acquires this charge density in a moving frame.

## Worked examples

**Example 1 — Numbers for a real wire.** I = 10 A, r = 1.0 cm, test charge q = 1.0×10⁻⁶ C moving at v = 1.0×10⁵ m/s parallel to the current. Lab account: B = μ₀I/(2πr) = 2.0×10⁻⁴ T, F = qvB = 1.0×10⁻⁶ × 1.0×10⁵ × 2.0×10⁻⁴ = 2.0×10⁻⁵ N toward the wire. Rest-frame account: λ′ = −γvI/c² ≈ −(1.0×10⁵ × 10)/(9.0×10¹⁶) = −1.11×10⁻¹¹ C/m (γ ≈ 1 at this speed). E′ = λ′/(2πε₀r) = 1.11×10⁻¹¹/(2π × 8.854×10⁻¹² × 0.010) = 1.11×10⁻¹¹/(5.56×10⁻¹³) = 20 V/m toward the wire. F′ = qE′ = 2.0×10⁻⁵ N, matching the lab force since γ ≈ 1. Two accounts, one force.

**Example 2 — Relativistic test charge.** Same wire, but the test charge moves at β = 0.60 (γ = 1.25). Lab: F = qvB = 1.0×10⁻⁶ × 0.60 × 3.00×10⁸ × 2.0×10⁻⁴ = 3.6×10⁻² N. Rest frame: λ′ = −γvI/c² = −1.25 × 0.60 × 10/(3.00×10⁸) = −2.5×10⁻⁸ C/m. E′ = 2.5×10⁻⁸/(5.56×10⁻¹³) = 4.5×10⁴ V/m, so F′ = qE′ = 4.5×10⁻² N. The rest-frame force is larger by γ = 1.25, exactly the transverse force transformation: F′ = γF = 1.25 × 3.6×10⁻² = 4.5×10⁻² N. Forgetting this factor is the standard error in this derivation.

**Example 3 — Two wires from one wire.** A second wire parallel to the first, carrying I₂ = 10 A at r = 1.0 cm, experiences force per unit length F/L = I₂B = 10 × 2.0×10⁻⁴ = 2.0×10⁻³ N/m. In the rest frame of the second wire's electrons (drifting at u = 10⁻⁴ m/s), the first wire has λ′ = −γuI/c² ≈ −(10⁻⁴ × 10)/(9.0×10¹⁶) = −1.1×10⁻²⁰ C/m, producing E′ = 1.1×10⁻²⁰/(5.56×10⁻¹³) = 2.0×10⁻⁸ V/m. The electrons' total charge per metre is λ₀ = I/u = 10⁵ C/m, so the electric force per metre on them is 10⁵ × 2.0×10⁻⁸ = 2.0×10⁻³ N/m. The ions, at rest in the lab, feel no magnetic force there; in the electron frame they move and the accounting redistributes, but the total agrees.

## Exercises

1. A wire carries I = 20 A. A charge q = 2.0×10⁻⁶ C at r = 2.0 cm moves at v = 3.0×10⁶ m/s parallel to the current. Find the lab force via B, and λ′ and E′ in the charge's rest frame (γ ≈ 1). Verify consistency.
2. Repeat the density derivation for a test charge moving antiparallel to the current at speed v. What is the sign of λ′ and of the force?
3. A neutral wire carries current I. In a frame moving at β = 0.80 along the current, what is λ′ in terms of I and c? Evaluate for I = 10 A.
4. Electrons in a wire drift at u = 5.0×10⁻⁵ m/s carrying I = 5.0 A. Find λ₀, and the fractional density imbalance uv/c² seen by a test charge moving at v = 1.0 m/s.
5. An atom's electron moves at about c/137. If charge varied as q(1 + kβ²), neutrality of hydrogen would fail by a fraction k/137². Experiments limit atomic charge imbalance to below 10⁻²¹ of e. Bound k.
6. A stationary test charge near a neutral current-carrying wire feels no force in the lab. In a frame moving along the wire, the wire is charged and the test charge moves. Explain why the net force in that frame is still zero, naming the two contributions.

### Solutions

1. B = μ₀ × 20/(2π × 0.020) = 2.0×10⁻⁴ T. F = qvB = 2.0×10⁻⁶ × 3.0×10⁶ × 2.0×10⁻⁴ = 1.2×10⁻³ N toward the wire. λ′ = −vI/c² = −(3.0×10⁶ × 20)/(9.0×10¹⁶) = −6.7×10⁻¹⁰ C/m. E′ = λ′/(2πε₀r) = 6.7×10⁻¹⁰/(2π × 8.854×10⁻¹² × 0.020) = 6.7×10⁻¹⁰/(1.11×10⁻¹²) = 600 V/m. F′ = qE′ = 1.2×10⁻³ N. Consistent.
2. Replacing v by −v: λ′ = +γvI/c², positive. The wire appears positively charged, repelling the positive test charge: force away from wire, matching qv × B with v antiparallel to I.
3. λ′ = −γβI/c = −(1.667 × 0.80 × 10)/(3.00×10⁸) = −4.4×10⁻⁸ C/m.
4. λ₀ = I/u = 5.0/(5.0×10⁻⁵) = 1.0×10⁵ C/m. uv/c² = (5.0×10⁻⁵ × 1.0)/(9.0×10¹⁶) ≈ 5.6×10⁻²².
5. k/137² below 10⁻²¹ gives k below 10⁻²¹ × 18769 ≈ 1.9×10⁻¹⁷. Charge is speed-independent to extraordinary precision.
6. In the moving frame the wire has λ′ = −γvI/c², so there is an electric force qE′ toward or away from the wire; but the test charge now moves at −v through the magnetic field B′ ≈ γB, feeling a magnetic force q(−v) × B′ that exactly cancels qE′. Zero net force is frame-independent here because the charge's worldline is straight in the lab.

## Essay prompts

1. "Given Coulomb's law and relativity, magnetism is compulsory." Reconstruct the wire argument in words, identifying every assumption, and discuss what would break if charge depended on speed.
2. Magnetic forces carry a factor 1/c² yet run electric motors. Explain quantitatively how a 1/c²-suppressed force becomes technologically dominant, using charge densities and neutrality cancellation in your estimate.
