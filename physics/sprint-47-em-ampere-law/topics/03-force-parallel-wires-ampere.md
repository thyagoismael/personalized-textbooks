# Topic 3 — Force Between Parallel Wires and the Ampere

Run two flexible wires side by side from a battery and they visibly pull together or push apart depending on how you connect them. This is not a laboratory curiosity. In a switchboard, a short circuit can drive tens of kiloamperes through busbars a few centimetres apart, and the resulting force tears supports off their mountings if the bracing was designed by someone who thought magnetic forces were small. The same effect, measured precisely, defined the ampere for most of the twentieth century.

## The force law

Wire 1 carrying I₁ produces, at distance d, the field B₁ = μ₀I₁/(2πd) circling wire 1. Wire 2, parallel to wire 1 and carrying I₂, sits in that field. From PHYS-042, a straight conductor of length L perpendicular to B feels F = I L B. Here the conductor is perpendicular to B₁ (B₁ is tangent to circles around wire 1, and wire 2 runs parallel to wire 1), so the force on a length L of wire 2 is F = I₂ L B₁, giving force per unit length

$$ F/L = μ₀ I₁ I₂/(2π d) = (2.0 × 10⁻⁷) × I₁ I₂/d  (SI units) $$

Direction: currents in the **same** direction attract; currents in **opposite** directions repel. Check it with the right-hand rule rather than memorising blindly: wire 1 current up the page, wire 2 to its right. B₁ at wire 2 points into the page. Force on wire 2 is I₂ **L** × **B**: up cross into-page points left, toward wire 1 — attraction for same-direction currents. Reverse I₂ and the force reverses. The forces on the two wires are equal and opposite, a Newton third-law pair, even though each wire's field is what acts on the other.

Note the scaling: force per length is proportional to the product I₁I₂ and inversely proportional to d. Doubling both currents quadruples the force. That quadratic growth is why fault currents, ten to fifty times normal load, produce forces hundreds to thousands of times larger than normal — mechanical bracing is sized for the fault, not for the load.

> **Misconception:** "Parallel wires with current in the same direction repel, like like charges." Opposite. Like charges repel because the electric field points radially away; the magnetic field circles, and the cross product turns attraction out of same-direction currents. If your intuition says repel, your intuition is importing electrostatics into a geometry where it does not apply. Always run the right-hand rule.

## How big is it, really?

At bench currents the force is tiny: two wires at 10 A each, 2 cm apart, attract with F/L = 2.0 × 10⁻⁷ × 100/0.020 = 1.0 × 10⁻³ N/m, the weight of about 0.1 gram per metre. You need flexible wires and a careful eye to see it. At installation currents it stops being tiny. Busbars carrying 1000 A, 0.10 m apart: F/L = 2.0 × 10⁻⁷ × 10⁶/0.10 = 2.0 N/m. A fault of 20 kA in both conductors 0.08 m apart: F/L = 2.0 × 10⁻⁷ × (2.0 × 10⁴)²/0.08 = 1000 N/m — a tonne-force per metre, roughly, arriving in milliseconds. Supports, spacers, and cable cleats in high-current installations are engineered against exactly this number, and standards specify short-circuit withstand in kiloamperes partly for this mechanical reason, not only for heating.

The same physics works for you in other devices. A railgun is two parallel rails repelling... more precisely, the armature current crossing between rails sits in the rails' field and is driven along them. Electromagnetic forming and magnetic pulse welding use repulsion between a coil current and induced currents in a workpiece. Even the hum of a transformer is partly magnetostriction and partly forces between windings carrying load current, growing with I² — which is why an overloaded transformer gets louder.

## The ampere: old definition, new definition

From 1948 until 2019, the ampere was **defined** by this force: one ampere is the constant current which, maintained in two straight parallel conductors of infinite length, of negligible circular cross-section, placed 1 metre apart in vacuum, produces between them a force of exactly 2 × 10⁻⁷ newtons per metre of length. Insert I₁ = I₂ = 1 A and d = 1 m into F/L = μ₀I₁I₂/(2πd) and the definition is equivalent to fixing μ₀ = 4π × 10⁻⁷ T·m/A exactly. The definition was elegant — it tied the electrical units to mechanical force — but impractical to realise directly (infinite wires do not exist), so laboratories realised the ampere through calculable coils and, later, through quantum electrical standards.

Since 20 May 2019, the SI defines the ampere by fixing the elementary charge: e = 1.602176634 × 10⁻¹⁹ C exactly, with the second defined by the caesium clock. One ampere is then one coulomb per second, a definite number of elementary charges per second (about 6.24 × 10¹⁸). The consequence for this sprint: μ₀ is no longer exact. It is now a measured quantity, μ₀ ≈ 1.25663706 × 10⁻⁶ T·m/A, extremely close to 4π × 10⁻⁷ (relative difference of order 10⁻¹⁰) because the old value was built into the measurements. For every calculation here, μ₀ = 4π × 10⁻⁷ T·m/A and μ₀/2π = 2.0 × 10⁻⁷ are exact enough; no engineering or examination answer in this sprint changes. But state it correctly if asked: the force law is physics, the exactness of μ₀ was convention, and the convention changed.

> **Misconception:** "The 2019 redefinition changed the force between wires." It changed nothing physical. Two wires at 1 A, 1 m apart still attract with 2 × 10⁻⁷ N/m to within parts in 10¹⁰. What changed is which quantity is defined exactly (e, hence the coulomb) and which is measured (μ₀). Definitions are bookkeeping; nature did not attend the meeting.

## Non-parallel and finite wires

The clean F/L formula assumes long parallel wires. For finite or angled conductors, go back to elements: the force on each element I d**s** in the other's field, integrated. Two perpendicular wires exert forces and torques that tend to rotate them toward parallel same-direction alignment — a useful picture: currents "want" to flow side by side in the same direction, which is one way to remember attraction. A rectangular loop near a long wire is pulled toward the wire if the near side's current is parallel to the wire's, because the near side feels a stronger field than the far side. That gradient argument — nearer conductor, stronger B — resolves most qualitative questions without integration.

## Worked checks

**Check 1 — the old definition.** I₁ = I₂ = 1 A, d = 1 m: F/L = 2.0 × 10⁻⁷ × 1/1 = 2.0 × 10⁻⁷ N/m, by construction. Units: (T·m/A)(A²)/(m) = T·A = (N/(A·m))·A = N/m. Correct.

**Check 2 — busbar fault.** I₁ = I₂ = 50 kA, d = 0.050 m. F/L = 2.0 × 10⁻⁷ × (5.0 × 10⁴)²/0.050 = 2.0 × 10⁻⁷ × 2.5 × 10⁹/0.050 = 10,000 N/m. Over a 0.50 m span between supports that is 5000 N, the weight of about 500 kg, applied sideways in a few milliseconds. Magnitude check passed: this is why fault bracing exists.

**Check 3 — solving for current.** Two wires 0.050 m apart attract with F/L = 0.010 N/m, currents equal. I = √( (F/L) d/(2.0 × 10⁻⁷) ) = √(0.010 × 0.050/2.0 × 10⁻⁷) = √(2500) = 50 A. A current balance — weighing this force — was historically how amperes were realised in the laboratory.

## Calculation exercises

1. Two long wires 0.020 m apart carry 10 A each in the same direction. Find F/L and the force on a 2.0 m length. Attract or repel?
2. Wires carry 5.0 A and 8.0 A in opposite directions, 0.040 m apart. Find F/L and state attract or repel.
3. Equal currents in wires 0.050 m apart produce F/L = 0.010 N/m. Find the current. (This is Check 3; do it without looking, then compare.)
4. Busbars 0.10 m apart carry 1000 A each. Find F/L. If a fault raises both to 10 kA, what is F/L now, and by what factor did it grow?
5. A 0.50 m span of busbar pair, d = 0.080 m, fault current 20 kA in each. Find the total force on the span and express it as the weight of an equivalent mass (g = 9.8 m/s²).
6. Three long parallel wires in a line, equally spaced, all carrying 10 A in the same direction. What is the net force per length on the middle wire? On an outer wire, in terms of the pair force F₀ between neighbours?
7. Using the old definition, show that fixing F/L = 2 × 10⁻⁷ N/m at I = 1 A, d = 1 m is the same statement as μ₀ = 4π × 10⁻⁷ T·m/A exactly.
8. A rectangular loop sits beside a long wire; the near side (0.020 m from the wire) carries current parallel to the wire's 100 A, the far side (0.060 m away) antiparallel, loop side length 0.10 m, loop current 5.0 A. Find the net force on the loop and its direction.

## Essay prompts

1. Explain to a shopkeeper, without equations first and then with one equation, why two cables carrying current the same way pull together, and why a short circuit can rip cables off a wall even though normal operation does not.
2. The ampere was redefined in 2019 in terms of e. What problem with the old force definition motivated the change, and why did the numerical value of μ₀ barely move?
3. "Force between wires violates Newton's third law because each wire's field acts on the other wire, not on itself." Refute this, and discuss where the momentum resides in more complicated, time-varying situations (one sentence of honesty about fields carrying momentum is enough).

## Solutions

1. F/L = 2.0 × 10⁻⁷ × 100/0.020 = 1.0 × 10⁻³ N/m, attractive. On 2.0 m: F = 2.0 × 10⁻³ N.
2. F/L = 2.0 × 10⁻⁷ × 40/0.040 = 2.0 × 10⁻⁴ N/m, repulsive (opposite currents).
3. I = √((0.010)(0.050)/(2.0 × 10⁻⁷)) = √2500 = 50 A.
4. Normal: F/L = 2.0 × 10⁻⁷ × 10⁶/0.10 = 2.0 N/m. Fault: currents ×10 each, product ×100, F/L = 200 N/m. The I² scaling is the point.
5. F/L = 2.0 × 10⁻⁷ × (2.0 × 10⁴)²/0.080 = 1000 N/m. On 0.50 m: 500 N, equivalent to the weight of 500/9.8 ≈ 51 kg.
6. Middle wire: attractions to left and right neighbours are equal and opposite; net zero. Outer wire: attracted toward the middle wire with F₀ and toward the far wire (twice the distance) with F₀/2, same direction, total 1.5 F₀ toward the other two.
7. F/L = μ₀ I₁I₂/(2π d). With I₁ = I₂ = 1 A, d = 1 m, F/L = μ₀/(2π). Setting this equal to 2 × 10⁻⁷ N/m gives μ₀ = 4π × 10⁻⁷ T·m/A. The force definition and the exact μ₀ were one and the same convention.
8. Near side: B = 2.0 × 10⁻⁷ × 100/0.020 = 1.0 × 10⁻³ T; F_near = I L B = 5.0 × 0.10 × 1.0 × 10⁻³ = 5.0 × 10⁻⁴ N toward the wire (parallel currents attract). Far side: B = 2.0 × 10⁻⁷ × 100/0.060 ≈ 3.3 × 10⁻⁴ T; F_far ≈ 1.7 × 10⁻⁴ N away from the wire (antiparallel repels). Net ≈ 3.3 × 10⁻⁴ N toward the wire. The gradient of B does it.

## Summary

Parallel wires exert F/L = μ₀I₁I₂/(2πd), attracting for same-direction currents and repelling for opposite, scaling as the product of currents — negligible at bench currents, destructive at fault currents. The ampere was defined by this force until 2019, when fixing e exactly made μ₀ a measured quantity that still equals 4π × 10⁻⁷ to ten significant figures. You can now compute conductor forces, size the problem a fault creates, and state the definition history correctly. Forward: Topic 4 bends the wire into a loop — the geometry of coils, motors, and magnetic dipoles.
