# 3. Lenz's Law and Energy Conservation

Drop a strong magnet down a vertical copper pipe. It falls in slow motion, taking seconds to traverse a pipe it would fall through in a fraction of a second if the pipe were plastic. No battery, no motor — the falling magnet induces currents in the pipe wall, and those currents push back. Lenz's law states the direction of every induced effect: **the induced current flows so that its own magnetic field opposes the change in flux that produced it.** Note the wording. It opposes the *change*, not the field. That distinction, plus energy conservation, is this topic.

## 3.1 The minus sign made physical

Faraday's law ε = −dΦ_B/dt contains the minus sign relative to your chosen normal and its right-hand-rule positive circulation. Lenz's law is the same content in words, usable without sign bookkeeping. Procedure:

1. Determine the direction of the existing flux through the loop and whether its magnitude is increasing or decreasing.
2. The induced current creates its own field through the loop opposing the change: if flux in direction X is increasing, induced field points opposite X; if flux in direction X is decreasing, induced field points along X, trying to maintain it.
3. Use the right-hand rule: thumb along induced field through the loop, fingers curl in the induced current direction.

**Worked check.** A magnet's north pole approaches a loop from above, moving down. Field through loop points down and grows. Induced field must point up to oppose the increase. Thumb up, fingers curl counterclockwise as seen from above. The loop's top face becomes a north pole, repelling the approaching magnet. Now pull the magnet away: downward flux decreases, induced field points down to sustain it, current clockwise from above, top face becomes south pole, attracting the retreating magnet. Either way the force on the magnet opposes its motion. That is not an accident; it is energy conservation wearing a direction rule.

## 3.2 Why it must be so: energy

Suppose the sign were reversed — induced current aided the change. Push a north pole toward a loop; induced field would attract it in, accelerating it, increasing flux faster, inducing more current, attracting harder. Runaway: kinetic energy and electrical heating from nothing. The actual sign makes induction a brake and a converter: mechanical work you do against the repulsive force becomes electrical energy, then heat in resistance. Every generator is hard to turn precisely because Lenz's law makes the load push back; connect a bigger electrical load and the shaft torque rises. There is no free lunch and no perpetual motion; Lenz's law is the first law of thermodynamics applied to induction.

Quantitatively, power balance holds at every instant: mechanical power in = electrical power out plus rate of change of stored magnetic energy. In simple resistive cases, F·v = ε²/R. Topic 4 verifies this explicitly for a sliding bar; the equality is a powerful check on any induction calculation. If your numbers violate it, you have made an error, full stop.

## 3.3 Eddy currents: Lenz in bulk metal

A solid conductor in changing flux develops circulating **eddy currents** throughout its volume, not just in a wire loop. The falling magnet in a copper pipe induces ring currents in the pipe wall above and below it; their fields repel below and attract above, net drag proportional to speed, so the magnet reaches a slow terminal velocity where drag balances weight. Eddy currents heat the metal — this is induction heating, used to melt steel, harden surfaces, and cook food on induction hobs, where a coil under glass drives eddy currents directly in the pan base.

Eddy currents are also a loss mechanism. Transformer and motor cores (topic 7) are laminated: built from thin insulated steel sheets so eddy loops are broken into narrow paths with high resistance, cutting heating dramatically. A solid core would waste a large fraction of throughput as heat. Conversely, eddy-current brakes on trains and roller coasters exploit the drag deliberately: smooth, contactless, wear-free braking, weakening as speed falls and vanishing at standstill — which is why they supplement, never replace, friction brakes for holding a stopped vehicle.

> **Misconception:** "Lenz's law says the induced field opposes the applied field." Wrong half the time. When flux is decreasing, the induced field points *with* the applied field, trying to keep it. Opposing the change is the correct statement; opposing the field would give wrong current directions in every withdrawal, switch-off, and falling-flux case.

## 3.4 Direction drills with changing currents

A primary coil's current increases; flux through a nearby secondary loop increases in the primary's field direction; secondary current flows opposite to primary's circulation sense, making opposing flux. Switch the primary off: flux collapses, secondary current reverses, flowing in the same sense as the primary had, trying to maintain flux. This switch-off reversal is why inductors kick voltage spikes when circuits open (topic 8): the collapsing flux drives EMF in the direction that keeps current flowing.

Similarly, a loop moving toward a region of stronger field, a loop expanding in a field, a loop rotating away from face-on: in each case identify flux direction, decide increase or decrease, then apply the three-step procedure. Do not memorise cases; run the procedure.

**Worked check.** A rectangular loop lies in the plane of the page, field pointing into the page, strength increasing. Flux into page increasing; induced field out of page; thumb out, current counterclockwise. If field into page is decreasing, current clockwise. If field points out of page and increases, current clockwise — same current as previous case, because change direction, not field direction, decides.

## 3.5 Lenz and stability: diamagnetism preview

A superconductor expels magnetic flux entirely (Meissner effect): induced surface currents cancel the interior field exactly, with zero resistance so they persist. A magnet floats above a superconductor because any approach induces stronger opposing currents. Ordinary diamagnetic materials do a feeble version. These are Lenz's law with different resistance values: zero resistance, perfect opposition; copper, strong but lossy opposition; insulator, no currents, no opposition.

## Exercises

### Calculation

1. A loop of area 0.020 m², resistance 4.0 Ω, sits face-on in B increasing at 0.50 T/s into the page. Find EMF, current, and state current direction viewed from front. Power dissipated?
2. Same loop, B into page decreasing at 0.50 T/s. EMF magnitude, current, direction?
3. A magnet falls in a copper pipe at terminal speed 0.050 m/s, mass 0.020 kg. At what rate is gravitational potential energy converted to heat? What drag force acts?
4. A coil (N = 100, R = 10 Ω) has flux per turn falling from 3.0 × 10⁻⁴ Wb to zero in 0.010 s. Average EMF, current, energy dissipated in that interval (assume constant rate)?
5. An induction hob delivers 1500 W into a pan. If pan base resistance effectively seen by eddy currents is such that average eddy EMF around a representative loop is 3.0 V, estimate representative current and resistance. Comment on why low resistance matters.
6. A generator shaft requires extra torque 2.0 N·m at angular speed 100 rad/s when a load is connected. Electrical power delivered (ideal)? If load voltage is 200 V, load current?
7. Flux through a loop: Φ = 0.040 − 0.010t Wb. At t = 2.0 s, EMF? Direction of induced field relative to original flux direction?
8. A loop moves into a field region; flux rises 0 to 0.012 Wb in 0.060 s; R = 3.0 Ω. Average current and charge passed. If the loop is then held still inside the field, current?

### Solutions

1. |ε| = A dB/dt = 0.020 × 0.50 = 0.010 V. I = 0.010/4.0 = 2.5 × 10⁻³ A, counterclockwise (induced field out of page). P = ε²/R = 2.5 × 10⁻⁵ W.
2. Same magnitudes: 0.010 V, 2.5 mA, but clockwise (induced field into page, sustaining falling flux).
3. Power = mgv = 0.020 × 9.8 × 0.050 = 9.8 × 10⁻³ W into heat. Drag = mg = 0.196 N at terminal speed.
4. |ε| = NΔΦ/Δt = 100 × 3.0 × 10⁻⁴/0.010 = 3.0 V. I = 0.30 A. Energy = PΔt = (ε²/R)Δt = (9.0/10) × 0.010 = 9.0 × 10⁻³ J. Check via charge: Δq = NΔΦ/R = 3.0 × 10⁻³ C; energy ≈ εΔq = 9.0 × 10⁻³ J.
5. P = εI gives I = 1500/3.0 = 500 A representative eddy current; R = ε/I = 6.0 × 10⁻³ Ω. Eddy currents are huge, voltages tiny; thick, low-resistance metal is essential, and heating P = I²R is the product.
6. P = τω = 2.0 × 100 = 200 W. I = P/V = 1.0 A. Extra torque is Lenz back-action; no load, no extra torque (ideal).
7. ε = −dΦ/dt = +0.010 V relative to chosen normal: induced field along original flux direction, because flux is decreasing (Φ at t = 2 is 0.020 Wb, still positive but falling).
8. |ε| = 0.012/0.060 = 0.20 V; I = 0.067 A; Δq = ΔΦ/R = 0.0040 C. Held still: flux constant, I = 0 despite being inside strong field.

### Essay prompts

1. Prove from energy conservation that Lenz's law cannot have the opposite sign. Construct the runaway scenario explicitly and identify where energy would come from.
2. Explain the falling magnet in a copper pipe to someone who thinks copper is not magnetic. Why does a slit cut lengthwise in the pipe destroy the effect?
3. Eddy currents are a feature in induction hobs and brakes but a bug in transformer cores. Explain the physics common to all three and the design choices that amplify or suppress them.

## Summary

Induced current opposes the change in flux, not necessarily the field. Three-step procedure: flux direction, increase or decrease, right-hand rule. The sign enforces energy conservation: induction converts work to electrical energy, never creates it. Eddy currents in bulk metal give drag, heating, and core losses; lamination suppresses them.

**What you can now do:** get current directions right in approach, withdrawal, switch-on, switch-off cases, and audit induction problems with power balance.

**Forward:** topic 4 makes the energy accounting exact for motional EMF; topic 8 applies Lenz to inductor switch-off spikes.
