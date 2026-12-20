# Topic 1 — Potential Energy of Charge Pairs

Push two like magnetic poles together and your hand feels stored work: release them and they fly apart. Push a positive charge toward another positive charge and the same accounting applies, except the force follows Coulomb's law and the stored energy can be calculated exactly. Pull opposite charges apart and you also do work; release them and they rush together. This topic turns that intuition into a number, in joules, with a sign you can defend.

The previous sprint dealt with force and field: what a charge feels at a point. This sprint deals with energy: what it costs to assemble a configuration, and what kinetic energy appears when the configuration is allowed to change. Force answers "which way and how hard now?" Energy answers "how much work over the whole trip?" Both are needed. A spark, a capacitor discharge, and an electron accelerated in a tube are energy events.

## Work, conservative force, and stored energy

**Work** done by a force along a path is the integral of the component of force along the displacement. If the force is constant and parallel to a straight displacement d, work is simply Fd. If it opposes the displacement, work is negative. The unit is the joule: 1 J = 1 N·m.

The electrostatic force is **conservative**: the work it does between two points depends only on the endpoints, not on the path taken. Gravity near Earth is the familiar example. Because of this, we can define **electric potential energy**, symbol U, unit joule, such that the change in U equals minus the work done by the electric field:

$$ ΔU = U_f − U_i = −W_field $$

Equivalently, if an external agent moves a charge slowly, with no change in kinetic energy, the agent's work is W_ext = ΔU. "Slowly" matters: if the charge speeds up, part of your work becomes kinetic energy instead of stored potential energy. The full accounting is always ΔK + ΔU = W_ext, where K is kinetic energy and W_ext is work by non-electric agents such as your hand.

Think of lifting a mass. Gravity does negative work while you lift; U = mgh increases. Let it fall and gravity does positive work; U decreases and K increases. Charges behave the same way, with one complication gravity lacks: charge comes in two signs, so U can be negative relative to a chosen reference, and "downhill" depends on the sign of the moving charge.

## Potential energy of two point charges

For two point charges q₁ and q₂ separated by distance r, with U defined as zero when they are infinitely far apart, the potential energy is

$$ U = k q₁ q₂ / r,   k = 8.99 × 10⁹ N·m²/C² $$

Read the formula slowly. It is a property of the pair, not of either charge alone. It falls as 1/r, not 1/r²: force falls as 1/r², and integrating force over distance softens the power by one. It carries the product of the signs. Like charges: q₁q₂ positive, U positive. You had to do positive work to push them together from infinity, and that work is stored. Opposite charges: q₁q₂ negative, U negative. They attracted each other on the way in; the field did positive work, so an external agent moving them slowly together would have to hold them back, doing negative work. To separate opposite charges to infinity you must pay back |U|.

The reference point is a choice. Setting U = 0 at infinity is standard because isolated charges are a clean starting state. Only changes ΔU have physical consequences: kinetic energy gained, work required, heat produced. If someone adds a constant to every U, no prediction changes. But once the reference is chosen, signs are not optional. A negative U for an opposite-sign pair is a real statement: the bound pair has less energy than the separated charges, which is why atoms hold together and why separating them costs energy.

> **Misconception:** "Potential energy belongs to one charge, like its mass." No. U = kq₁q₂/r belongs to the configuration. Remove either charge and the energy is gone. Asking "where is the energy stored?" is answered at field level later: in the electric field filling space. For problem solving, treat U as bookkeeping for the whole arrangement.

> **Misconception:** "Negative potential energy is impossible, so I must have dropped a sign." Negative U is normal for attractive pairs with the infinity reference. What would be suspicious is negative kinetic energy, or a total energy change that does not match the work done.

## Assembling many charges: sum over pairs

For three or more charges, total U is the sum over every distinct pair, each pair counted once:

$$ U_total = Σ_pairs k q_i q_j / r_ij $$

Imagine assembling the system charge by charge from infinity. The first charge costs nothing: no field yet to fight. The second costs kq₁q₂/r₁₂. The third must be brought into the field of both earlier charges, costing kq₃q₁/r₁₃ + kq₃q₂/r₂₃. Adding the steps gives the pair sum. Counting each pair twice is the classic error; if your assembly calculation counts q₁q₂ and q₂q₁ separately, halve it.

This assembly picture is not a metaphor. It is how energy is stored in a charged capacitor, in a thundercloud, and in an atomic nucleus, where protons repel each other and the strong nuclear force must pay the Coulomb bill. The Coulomb energy of two protons 1 fm apart is about 1.44 MeV, a number Topic 8 will make readable. Nuclear binding energies are tens to hundreds of MeV precisely because many proton pairs each contribute a repulsive term.

## From potential energy to motion

If charges are released from rest and only electric forces act, total mechanical energy is conserved:

$$ K_i + U_i = K_f + U_f $$

A positive charge released near another positive charge converts U into K as r grows. An electron released near a proton converts increasingly negative U into K as it falls inward; in classical physics it would spiral into the nucleus, which is one reason classical physics cannot describe atoms. The energy equation still holds in quantum mechanics, with U = −ke²/r as the potential term in the hydrogen atom.

Practical check on magnitudes: microcoulombs at centimetre distances give tenths of a joule, enormous for static electricity and enough for a painful shock and a visible spark. Nanocoulombs at metre distances give nanojoules. Elementary charges at atomic distances give electron-volts, about 10⁻¹⁹ J. Always estimate before calculating: k ≈ 9 × 10⁹, so U ≈ 9 × 10⁹ × q₁q₂/r. If q₁ = q₂ = 1 μC and r = 0.1 m, U ≈ 9 × 10⁹ × 10⁻¹²/0.1 = 0.09 J. That mental anchor catches most power-of-ten errors.

## Worked checks

**Check 1 — like charges.** q₁ = +2.0 μC, q₂ = +3.0 μC, r = 0.10 m. U = 8.99 × 10⁹ × (2.0 × 10⁻⁶)(3.0 × 10⁻⁶)/0.10 = 8.99 × 10⁹ × 6.0 × 10⁻¹²/0.10 ≈ 0.54 J. Units: (N·m²/C²)(C²)/m = N·m = J. Positive, as required for repulsion assembled from infinity. Check by force scale: F = kq₁q₂/r² ≈ 5.4 N at this separation, and U = Fr for a 1/r potential, 5.4 × 0.10 = 0.54 J. Consistent.

**Check 2 — opposite charges, separating.** q₁ = +2.0 μC, q₂ = −3.0 μC at r = 0.050 m: U = 8.99 × 10⁹ × (−6.0 × 10⁻¹²)/0.050 ≈ −1.08 J. Separating them to infinity slowly requires W_ext = ΔU = 0 − (−1.08) = +1.08 J. The sign is the physics: attraction must be paid to undo.

**Check 3 — moving one charge.** Charges +1.0 μC and +4.0 μC move from r = 0.10 m to r = 0.20 m. ΔU = kq₁q₂(1/0.20 − 1/0.10) = 8.99 × 10⁹ × 4.0 × 10⁻¹² × (−5.0) ≈ −0.18 J. The field does +0.18 J of work. If released from rest with no other forces, the pair gains 0.18 J of total kinetic energy, shared according to their masses.

## Calculation exercises

1. Find U for +2.0 μC and +3.0 μC at r = 0.10 m, then at r = 0.20 m. How much work must an external agent do to move them from 0.20 m to 0.10 m slowly?
2. Find U for +2.0 μC and −3.0 μC at r = 0.050 m. How much work separates them to infinity?
3. Charges +1.0 μC and +4.0 μC start 0.10 m apart at rest. One is fixed; the other, mass 2.0 g, is released. Find its speed when the separation reaches 0.20 m, and its speed at infinity.
4. Three charges +2.0 μC, +2.0 μC, −2.0 μC sit at the corners of an equilateral triangle of side 0.10 m. Find total U by summing pairs.
5. In a hydrogen atom, treat the electron as a point charge at r = 5.29 × 10⁻¹¹ m from the proton. Find U in joules and in electron-volts (1 eV = 1.602 × 10⁻¹⁹ J).
6. A particle of charge +5.0 nC and mass 2.0 × 10⁻³ kg moves in a fixed charge arrangement; its potential energy drops by 1.0 × 10⁻³ J. Starting from rest, find its final speed.
7. Two charges +2.0 μC and +3.0 μC have U = 0.090 J. Find their separation.
8. Four charges, each +1.0 μC, sit at the corners of a square of side 0.10 m. Find total U. Count the pairs first: how many side pairs and how many diagonal pairs?

## Essay prompts

1. "Potential energy is stored in the charge." Attack or defend this sentence using the pair formula and the assembly argument. Where does the energy go when opposite charges snap together and stick?
2. Explain to a shopkeeper why a charged capacitor can deliver a shock after being disconnected, using stored work rather than "electricity inside". Why does doubling the charge on each plate more than double the stored energy?
3. Gravity potential energy near Earth, mgh, is usually positive and grows with height, while electric U for opposite charges is negative and grows toward zero with separation. Reconcile the sign conventions: what is the reference in each case, and what quantity is actually measurable?

## Solutions

1. U(0.10) ≈ 0.54 J; U(0.20) ≈ 0.27 J. Moving closer slowly: W_ext = ΔU = 0.54 − 0.27 = +0.27 J.
2. U ≈ −1.08 J. Separation work W_ext = +1.08 J.
3. ΔU from 0.10 to 0.20 m is −0.18 J (Check 3), so K = 0.18 J. v = √(2K/m) = √(0.36/0.0020) = √180 ≈ 13 m/s. At infinity K = U_initial = 0.36 J, v = √(0.72/0.0020) ≈ 19 m/s.
4. Pairs: (+2)(+2): +k(4.0 × 10⁻¹²)/0.10 = +0.36 J. Two pairs (+2)(−2): each −0.36 J. Total U = 0.36 − 0.36 − 0.36 = −0.36 J. Net bound, despite one repulsive pair.
5. U = −ke²/r = −8.99 × 10⁹ × (1.602 × 10⁻¹⁹)²/(5.29 × 10⁻¹¹) ≈ −4.36 × 10⁻¹⁸ J ≈ −27 eV. (The hydrogen ground-state total energy is −13.6 eV; kinetic energy contributes +13.6 eV.)
6. K = 1.0 × 10⁻³ J. v = √(2 × 1.0 × 10⁻³/2.0 × 10⁻³) = 1.0 m/s.
7. r = kq₁q₂/U = 8.99 × 10⁹ × 6.0 × 10⁻¹²/0.090 ≈ 0.60 m.
8. Pairs: 4 sides at 0.10 m, 2 diagonals at 0.141 m. Each side pair: k × 10⁻¹²/0.10 = 0.0899 J. Each diagonal: 0.0899/√2 ≈ 0.0636 J. Total U = 4(0.0899) + 2(0.0636) ≈ 0.49 J.

## Summary

Electric potential energy U = kq₁q₂/r is the work needed to assemble a pair from infinity; sign follows the product of charges, and many-charge systems sum over distinct pairs. ΔU = −W_field, and with no external work K + U is constant. You can now compute assembly work, separation work, and speeds from energy conservation, and sanity-check magnitudes with k ≈ 9 × 10⁹. Forward: Topic 2 divides U by the test charge to get electric potential, the quantity voltmeters actually measure, and the bridge to circuits (node em-electric-potential).
