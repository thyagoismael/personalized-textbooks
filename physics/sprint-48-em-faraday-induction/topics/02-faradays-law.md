# 2. Faraday's Law: Changing Flux Makes EMF

Push a magnet into a coil connected to a voltmeter. The needle kicks while the magnet moves and returns to zero when it stops, however strong the magnet and however deep inside the coil it sits. Pull the magnet out and the needle kicks the other way. Push faster and the kick is bigger. Faraday's law compresses all of this into one equation: the induced EMF around a loop equals minus the rate of change of magnetic flux through it. This is the operating principle of generators, transformers, induction motors, wireless charging, and every power station on Earth.

## 2.1 EMF defined

**Electromotive force**, EMF, written ε (script E in many texts), is work done per unit charge by a non-electrostatic agent moving charge around a circuit: ε = W/q, in volts. The name is historical and misleading; EMF is not a force. A battery's EMF is the chemical work per coulomb. An induced EMF is the work per coulomb done by the induced electric field (topic 5) or by magnetic forces on moving charges (topic 4). Around a closed loop, ε = ∫ **E**·d**l** taken around the loop, where d**l** is a small step along the wire. For a loop of resistance R, the induced current is I = ε/R, in the direction the EMF drives it.

## 2.2 The law

$$ ε = − dΦ_B/dt $$

For a coil of N turns, ε = −N dΦ_B/dt = −d(NΦ_B)/dt, the rate of change of flux linkage. The minus sign is Lenz's law (next topic); for magnitudes, |ε| = N|dΦ_B/dt|. Three facts are packed into this short equation.

First, only the **rate of change** matters. A huge steady flux induces nothing. A tiny flux changing very fast can induce a large EMF — this is why switching circuits and lightning produce destructive voltage spikes from modest currents.

Second, the cause of the change does not matter. Moving magnet, changing current nearby, expanding loop, rotating loop: same dΦ_B/dt, same EMF. Faraday verified this equivalence; it later forced Maxwell to conclude that a changing **B** creates a real electric field in empty space, whether or not a wire is present to detect it.

Third, the units check: weber per second = (T·m²)/s = V. One weber per second of flux change is exactly one volt. This is not a coincidence or a proportionality with a fudge constant; in SI the constant is 1, because the volt and weber are defined consistently through this law.

**Worked check.** A 200-turn coil, area 3.0 × 10⁻⁴ m², face-on in a field that rises from 0 to 1.2 T in 0.10 s. ΔΦ per turn = 3.6 × 10⁻⁴ Wb (topic 1, exercise 3). Average EMF magnitude = N ΔΦ/Δt = 200 × 3.6 × 10⁻⁴/0.10 = 0.72 V. If the same rise happens in 1.0 ms, EMF = 72 V. Same magnet, same coil; speed is everything. Check magnitude: 0.72 V from a hand-scale coil in a strong field changing in a tenth of a second is plausible — small generator territory.

## 2.3 Average versus instantaneous EMF

For a change over a finite interval, average EMF is −N ΔΦ/Δt. Instantaneous EMF needs the derivative. If Φ_B(t) is given as a function, differentiate. Example: Φ_B = Φ₀ cos(ωt) gives ε = NΦ₀ω sin(ωt) — sinusoidal EMF, the generator case (topic 6). If Φ_B grows quadratically, Φ_B = at², then ε = −2Nat, growing linearly; a constant EMF requires flux changing at a constant rate, i.e. Φ linear in t.

Graphs: EMF is minus the slope of the Φ-versus-t graph. Where flux peaks and turns around, slope is zero and EMF is zero — even though flux is maximal. Where flux crosses zero steeply, EMF is maximal. Students who equate "big flux" with "big EMF" get every graph question wrong; the derivative relationship is the whole point.

> **Misconception:** "A stronger magnet held inside the coil induces a bigger steady current." No. Steady flux, however large, induces zero EMF. The needle kicks only during change. If a steady current flowed, you would get free energy forever from a stationary magnet, violating energy conservation — which is exactly what Lenz's law forbids (topic 3).

## 2.4 Open circuit versus closed circuit

EMF exists whether or not current flows. An open coil in changing flux develops the full EMF as a voltage between its ends; no current, no power, but the voltage is real and measurable. Close the circuit through resistance R and current I = ε/R flows, dissipating power ε²/R. That energy comes from whatever agent changes the flux — your hand pushing the magnet works harder when the coil is closed and carrying current, because the induced current's own field opposes the change. You can feel this: pushing a magnet into a shorted coil is noticeably harder than into an open one. Induction is an energy conversion mechanism, never an energy source.

## 2.5 Induced charge: a useful integral

Integrate current over time. With I = ε/R = −(N/R) dΦ_B/dt, the total charge that flows during a flux change ΔΦ is

$$ Δq = −N ΔΦ_B / R $$

independent of how fast the change happens. Push the magnet in slowly or slam it: same total charge, different current profile. This is the principle of the fluxmeter and of ballistic galvanometers, and a favourite examination trap because intuition says faster must mean more charge. Faster means more current for less time; the product is fixed.

**Worked check.** N = 500, R = 20 Ω, flux per turn changes by 4.0 × 10⁻⁴ Wb. Δq = 500 × 4.0 × 10⁻⁴/20 = 1.0 × 10⁻² C. If the change takes 0.050 s, average current = 0.20 A, average EMF = IR = 4.0 V. Cross-check with Faraday: NΔΦ/Δt = 500 × 4.0 × 10⁻⁴/0.050 = 4.0 V. Consistent.

## 2.6 What Faraday's law does not say

It does not say where around the loop the EMF is located. For a changing **B** through a stationary loop, the induced electric field exists all around the loop (topic 5); asking which segment "has the voltage" can be meaningless, and voltmeters attached at different points of the same loop can read different values. It also does not require a conductor: the law in field form, curl of **E** equals −∂**B**/∂t, holds in vacuum. The wire is a detector, not a participant in creating the field.

## Exercises

### Calculation

1. Flux through a single loop rises from 0.020 Wb to 0.050 Wb in 0.15 s. Find average EMF magnitude.
2. A 100-turn coil has flux per turn Φ = (2.0 × 10⁻⁴)cos(120πt) Wb. Find EMF as a function of t and its maximum. What frequency is this?
3. A loop of area 0.040 m², N = 1, face-on in B(t) = 0.30 + 0.50t tesla (t in seconds). Find ε. What is ε if B instead is constant 10 T?
4. Flux through a 50-turn coil changes by 0.0020 Wb per turn in 4.0 ms. The coil resistance is 5.0 Ω. Find average EMF, average current, and total charge.
5. Φ_B(t) = 0.010 t² Wb through a single loop (t in s). Find ε at t = 0, 1.0, 3.0 s.
6. A magnet is pushed into a 1000-turn coil, changing flux per turn from 0 to 1.0 × 10⁻⁴ Wb. Coil plus meter resistance 100 Ω. How much charge flows? If insertion takes 0.20 s, average current?
7. To induce 12 V in a 300-turn coil, how fast must flux per turn change, in Wb/s? If area is 2.0 × 10⁻⁴ m² face-on, how fast must B change?
8. A loop's flux graph: Φ rises linearly 0 to 0.060 Wb in 0.30 s, stays constant 0.20 s, falls linearly to zero in 0.10 s. Sketch or describe ε(t) with values in each interval (N = 1).

### Solutions

1. |ε| = ΔΦ/Δt = 0.030/0.15 = 0.20 V.
2. ε = −N dΦ/dt = −100 × (−2.0 × 10⁻⁴ × 120π sin(120πt)) = 7.5 sin(120πt) V. Maximum 7.5 V. ω = 120π rad/s, f = ω/(2π) = 60 Hz.
3. dΦ/dt = A dB/dt = 0.040 × 0.50 = 0.020 Wb/s, ε magnitude 0.020 V. Constant 10 T: dΦ/dt = 0, ε = 0. Field strength alone is irrelevant.
4. |ε| = 50 × 0.0020/0.0040 = 25 V. I = 25/5.0 = 5.0 A. Δq = NΔΦ/R = 50 × 0.0020/5.0 = 0.020 C. Check: I Δt = 5.0 × 0.0040 = 0.020 C.
5. ε = −dΦ/dt = −0.020t V. At 0: 0. At 1.0 s: −0.020 V. At 3.0 s: −0.060 V. Sign relative to chosen normal.
6. Δq = NΔΦ/R = 1000 × 1.0 × 10⁻⁴/100 = 1.0 × 10⁻³ C. Average I = 1.0 × 10⁻³/0.20 = 5.0 × 10⁻³ A.
7. dΦ/dt = ε/N = 12/300 = 0.040 Wb/s per turn. dB/dt = 0.040/(2.0 × 10⁻⁴) = 200 T/s. Large: real devices use rotation or AC drive to achieve such rates.
8. Rising: slope 0.20 Wb/s, ε = −0.20 V. Constant: ε = 0. Falling: slope −0.60 Wb/s, ε = +0.60 V. Faster fall, larger opposite EMF; areas under ε-t graph: −0.060 and +0.060 V·s, equal and opposite as ΔΦ returns to zero.

### Essay prompts

1. "Faraday's law says a changing magnetic field creates voltage, so a sufficiently strong permanent magnet should power a house." Refute precisely, identifying what is missing and what supplies energy in a real generator.
2. Two identical coils, one open, one shorted. A magnet is pushed into each at the same speed by a machine. Compare EMF, current, force required, and energy flows. Why is the shorted case harder to push?
3. Explain why total induced charge depends only on ΔΦ and R, not on speed, and design a measurement of an unknown flux change using this fact. What must you know and what can you ignore?

## Summary

ε = −N dΦ_B/dt. Only rate of change matters; cause of change does not; units Wb/s = V exactly. EMF is slope of flux graph with sign flipped: maximal flux can mean zero EMF. Open coils show voltage without current; closed coils convert mechanical or electrical work into heat. Induced charge Δq = NΔΦ/R is speed-independent.

**What you can now do:** compute average and instantaneous EMF from Φ(t) or B(t), handle N turns, and use induced charge.

**Forward:** the minus sign becomes physics in topic 3; field form returns in em-maxwell-equations.
