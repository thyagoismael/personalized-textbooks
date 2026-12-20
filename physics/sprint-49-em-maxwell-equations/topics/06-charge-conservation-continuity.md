# Topic 6 — Conservation of Charge and the Continuity Equation

Kirchhoff's current law says currents at a circuit node sum to zero: what flows in flows out. That is charge conservation wearing overalls, valid when the node stores no charge. But a capacitor plate does store charge, and current flows in without flowing out. The general law must allow accumulation: inflow minus outflow equals the rate of increase of stored charge. That statement, written for fields, is the **continuity equation**, and it is not an extra assumption bolted onto Maxwell's equations. It follows from them — but only because Maxwell added the displacement current. Without that term, Ampère's law and charge conservation contradict each other. This topic proves the connection and uses it.

## Current density and flux of charge

**Current density** J, in A/m², is charge flow per unit area: J = ρv for charge density ρ moving at velocity v, summed over charge species. Current through a surface is the flux of J: I = ∫ J · dA. For a wire of cross-section A carrying uniform J, I = JA. In a conductor, Ohm's law in local form is J = σE, where σ here is **conductivity** in S/m (not surface charge density; context decides, and this topic flags it each time). Copper has σ ≈ 5.8 × 10⁷ S/m; glass, around 10⁻¹² S/m. Eighteen orders of magnitude separate a wire from an insulator, which is why the same equations describe both with only a material parameter changed.

## The continuity equation

Take any fixed volume V with closed surface S. Charge inside, Q = ∫ρ dV, changes only by flowing across S: current outward through S is ∫ J · dA, so dQ/dt = −∫ J · dA. The minus sign says outward flow decreases stored charge. Apply the divergence theorem to both sides and shrink V to a point:

$$ ∂ρ/∂t + ∇·J = 0 $$

This is the continuity equation. Read it locally: where J diverges (net outflow per volume, ∇·J positive), charge density decreases at exactly that rate. Charge is never created or destroyed; it moves, and the equation is the accounting. The integral version, dQ/dt = −∫ J · dA over a closed surface, is the form to use for nodes, plates, and volumes with known currents. Kirchhoff's law is the special case dQ/dt = 0.

## Derivation from Maxwell's equations

Now take the divergence of the Ampère–Maxwell law, ∇×B = μ₀J + μ₀ε₀∂E/∂t. The left side gives ∇·(∇×B) = 0 identically (Topic 4). So

$$ 0 = μ₀∇·J + μ₀ε₀ ∂(∇·E)/∂t $$

Gauss's law says ∇·E = ρ/ε₀, so ε₀∂(∇·E)/∂t = ∂ρ/∂t, and the equation becomes ∇·J + ∂ρ/∂t = 0. Charge conservation is a theorem of Maxwell's equations. Run the argument backwards and it is even more instructive: if charge is conserved and Gauss's law holds, then ∇·J = −∂ρ/∂t = −ε₀∂(∇·E)/∂t, so the combination J + ε₀∂E/∂t has zero divergence — it flows like an incompressible fluid, with no sources or sinks anywhere. A field with zero divergence can be a curl, and indeed μ₀(J + ε₀∂E/∂t) = ∇×B. The displacement term is precisely the piece that makes total current divergence-free. Maxwell could have found it from conservation alone; the capacitor paradox was the same fact seen from another angle.

Define **total current density** J_total = J + ε₀∂E/∂t in vacuum, or J_free + ∂D/∂t in matter. Its flux through any closed surface is zero, and through any two surfaces sharing a boundary loop it is equal — which is why Ampère–Maxwell never suffers surface ambiguity. Conduction current stops at a capacitor plate; total current does not stop anywhere. Circuit theory's habit of drawing current through a capacitor is total-current thinking, and it is exactly right.

> **Misconception:** "Charge conservation means charge density at each point is constant." No. ρ at a point changes whenever current diverges there — that is a charging plate. Conservation means total charge is constant and local changes are accounted by flow. The continuity equation says precisely how ρ may change: only by ∇·J, never by spontaneous appearance.

## Charge relaxation in a conductor

Combine continuity with Ohm's law and Gauss's law inside a uniform conductor. J = σ_cond E, so ∇·J = σ_cond∇·E = σ_condρ/ε, where ε is the material permittivity. Continuity gives ∂ρ/∂t = −(σ_cond/ε)ρ, so any excess charge density inside decays exponentially:

$$ ρ(t) = ρ(0) exp(−t/τ), τ = ε/σ_cond $$

The **relaxation time** τ is how fast a conductor expels interior charge to its surface. For copper, τ = ε₀/σ ≈ 8.85 × 10⁻¹²/5.8 × 10⁷ ≈ 1.5 × 10⁻¹⁹ s — effectively instant; excess charge lives on surfaces, as electrostatics assumed. For glass, ε ≈ 5ε₀ and σ_cond ≈ 10⁻¹² S/m gives τ ≈ 44 s: charge deposited inside glass lingers, which is why insulators hold static charge and why high-voltage insulation design cares about slow charge accumulation. Same equation, wildly different times, set by one material ratio. Note the idealisation: Ohm's law with constant σ_cond fails at the absurdly short copper timescale, where electron inertia matters; the conclusion that interior charge vanishes essentially instantly survives in better models.

## Worked checks

**Check 1 — node with storage.** Currents into a node: 3.0 A and 1.0 A in, 3.5 A out. Net inflow 0.50 A, so node charge grows at dQ/dt = +0.50 C/s. After 2.0 s, ΔQ = +1.0 C — an enormous stored charge for a small node, which in reality would raise its voltage and change the currents long before. The check is the point: Kirchhoff's law holds in practice because nodes cannot store coulombs; stray capacitance forces currents to balance almost exactly.

**Check 2 — divergence from changing density.** In a region, ρ decreases at ∂ρ/∂t = −4.0 × 10⁻⁶ C/(m³·s). Continuity: ∇·J = +4.0 × 10⁻⁶ A/m³. Over a volume of 1.0 × 10⁻³ m³ with uniform divergence, net outward current is ∇·J × V = 4.0 × 10⁻⁹ A. Tiny, because charge densities in bulk matter are tiny; large currents have ∇·J ≈ 0 almost everywhere, with action concentrated at surfaces and interfaces.

**Check 3 — relaxation in a poor conductor.** A material with ε_r = 10 and σ_cond = 1.0 × 10⁻¹⁰ S/m: τ = 10 × 8.854 × 10⁻¹²/1.0 × 10⁻¹⁰ ≈ 0.89 s. Charge buried in it mostly reaches the surface within a few seconds. Compare copper's 10⁻¹⁹ s and glass's tens of seconds: τ orders materials by how long they remember deposited charge.

## Calculation exercises

1. Currents at a node: 5.0 A in, 2.0 A in, 6.8 A out. Find dQ/dt for the node and the charge accumulated in 0.10 s if currents stayed fixed.
2. A sphere of radius 0.050 m is being charged by a wire carrying 2.0 mA into it, no other connection. Find dQ/dt and, after 3.0 s from neutral, Q and the surface potential V = Q/(4πε₀r).
3. In a region ∇·J = −1.0 × 10⁻⁵ A/m³. Find ∂ρ/∂t and state whether charge density is rising or falling.
4. A wire of cross-section 1.0 mm² carries 10 A uniformly. Find J. If the same current spreads over 4.0 mm², find the new J.
5. Copper wire, J = 1.0 × 10⁶ A/m². Using J = σ_condE with σ_cond = 5.8 × 10⁷ S/m, find E inside the wire and the voltage drop per metre.
6. Compute τ = ε/σ_cond for seawater, ε_r ≈ 80, σ_cond ≈ 4.0 S/m, and for a good insulator, ε_r = 3, σ_cond = 1.0 × 10⁻¹⁴ S/m. Comment on static charge in each.
7. A capacitor plate receives conduction current 0.30 A and its charge grows at 0.30 C/s. State the displacement current in the gap and ∇·J_total integrated over a closed surface around the plate.
8. Show from the continuity equation that in a steady current (∂ρ/∂t = 0 everywhere), the current through every cross-section of a single unbranched wire is the same, even if the wire's thickness varies.

## Essay prompts

1. Kirchhoff's current law is taught as exact, yet capacitor plates accumulate charge. Reconcile the two using the continuity equation, and state the condition under which Kirchhoff's version holds at a node.
2. The displacement current can be derived by demanding charge conservation plus Gauss's law. Reconstruct that argument in words: what goes wrong with ∇·J if the term is absent, and why must J + ε₀∂E/∂t be the curl of something?
3. Relaxation time τ = ε/σ_cond spans from 10⁻¹⁹ s in copper to hours in good insulators. Explain physically what is relaxing and where the charge goes. Why does this justify treating conductors as equipotential with surface charge, but not insulators?

## Solutions

1. Net inflow = 5.0 + 2.0 − 6.8 = +0.20 A, so dQ/dt = +0.20 C/s. In 0.10 s, ΔQ = +0.020 C if currents could stay fixed — in practice voltage would shift to rebalance them.
2. dQ/dt = 2.0 × 10⁻³ C/s. After 3.0 s, Q = 6.0 × 10⁻³ C. V = Q/(4πε₀r) = (8.99 × 10⁹ × 6.0 × 10⁻³)/0.050 ≈ 1.1 × 10⁹ V. Absurdly large: real charging stops far earlier through breakdown or the source's voltage limit. The continuity accounting is right; the assumed constant current cannot persist.
3. ∂ρ/∂t = −∇·J = +1.0 × 10⁻⁵ C/(m³·s). Charge density is rising: J converges into the region.
4. J = I/A = 10/(1.0 × 10⁻⁶) = 1.0 × 10⁷ A/m². Over 4.0 mm²: J = 10/(4.0 × 10⁻⁶) = 2.5 × 10⁶ A/m².
5. E = J/σ_cond = 1.0 × 10⁶/5.8 × 10⁷ ≈ 0.017 V/m. Voltage drop per metre is 0.017 V/m — small, which is why copper wiring wastes little voltage at moderate current density.
6. Seawater: τ = 80 × 8.854 × 10⁻¹²/4.0 ≈ 1.8 × 10⁻¹⁰ s. Insulator: τ = 3 × 8.854 × 10⁻¹²/1.0 × 10⁻¹⁴ ≈ 2.7 × 10³ s, about 45 minutes. Seawater cannot hold interior static charge; the insulator holds it for the better part of an hour.
7. Displacement current in the gap is 0.30 A, matching conduction current into the plate. Total current flux through any closed surface is zero: ∇·J_total = 0, so integrated divergence over the enclosed volume vanishes. Conduction current enters; displacement current leaves through the gap side; total is continuous.
8. Steady current: ∇·J = 0 everywhere. Integrate over the wire segment between two cross-sections: flux of J out through the whole closed surface is zero. No current crosses the wire's side wall, so flux out of one cross-section equals flux into the other: I is the same at both, whatever the local thickness. J adjusts inversely with area; I does not change.

## Summary

The continuity equation ∂ρ/∂t + ∇·J = 0 states charge conservation locally: density changes only by flow. It follows from Ampère–Maxwell plus Gauss's law, and the displacement term is exactly what makes total current J + ε₀∂E/∂t divergence-free and continuous through capacitor gaps. Relaxation time τ = ε/σ_cond sets how fast conductors expel interior charge. You can now apply continuity to nodes and volumes, derive it from Maxwell's equations, and estimate relaxation times. Forward: Topic 7 introduces potentials φ and A, a compact rewriting of the field equations that exposes gauge freedom.
