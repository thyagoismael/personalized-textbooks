# Topic 3 — Relativity of Simultaneity and Clock Synchronization

Two lightning bolts strike the ends of a moving train. A platform observer, standing midway between the strike marks, receives the two flashes at the same moment and concludes the strikes were simultaneous. A passenger at the midpoint of the train receives the flash from the front of the train first. After correcting for light travel time in the train's own frame, the passenger concludes the front strike happened first. Both are right, in their own frames. Simultaneity of distant events is not absolute; it depends on the frame, and this topic makes that statement quantitative and operational.

## Synchronizing clocks within one frame

Before simultaneity can even be discussed, a frame must define what its clocks read. The standard procedure, due to Einstein, uses light signals. To synchronize a distant clock B with a clock A in the same inertial frame: A sends a flash at A-time t₁; the flash reflects off B and returns to A at A-time t₃. Because light travels at c both ways in this frame, the reflection event at B is assigned the time (t₁ + t₃)/2, and B's clock is set accordingly. Repeating this across the lattice defines a consistent time coordinate for the whole frame. Events assigned the same t are simultaneous in that frame, by construction.

The procedure assumes the one-way speed of light is c in both directions, which is part of how the frame's coordinates are defined; the round-trip speed is the directly measurable quantity. Different frames perform the same procedure with their own clocks and obtain different slicings of spacetime into instants. There is no further fact about which slicing is correct, because each frame's clocks genuinely read what they read at each event, and all frames agree on those local readings. They disagree only on which distant events share a time coordinate.

## The simultaneity formula

From Topic 2, the time difference between two events transforms as

$$ Δt′ = γ(Δt − vΔx / c²) $$

If the events are simultaneous in S, Δt = 0, then Δt′ = −γvΔx/c². Unless Δx = 0 or v = 0, they are not simultaneous in S′. The event at larger x happens earlier in S′ when v is positive: the moving frame's clocks are set so that clocks ahead in the direction of motion read earlier times, by an amount that grows with distance. This is sometimes called the relativity of simultaneity, and it is the largest conceptual break with Newtonian physics, where Δt′ = Δt always.

The magnitude deserves attention. For two events 600 m apart, simultaneous in S, with S′ moving at 0.60c (γ = 1.25): Δt′ = −1.25 × 0.60 × 600/(3.00 × 10⁸) = −1.5 × 10⁻⁶ s. The front event precedes the rear event by 1.5 microseconds in S′. At everyday speeds the effect is minuscule but not always irrelevant: across a 10 km baseline with a relative speed of 300 m/s, Δt′ ≈ −(300 × 10,000)/(9 × 10¹⁶) = −3.3 × 10⁻¹¹ s, about 33 picoseconds, within reach of modern time-transfer systems.

The effect also grows with distance without bound. Two events separated by 2.5 million light-years, simultaneous in one frame, are separated in time by about 4.6 days in a frame moving at a walking speed of 1.5 m/s relative to the first: Δt′ ≈ vΔx/c² = (1.5/c) × (2.5 × 10⁶ years) ≈ 5 × 10⁻⁹ × 2.5 × 10⁶ years ≈ 0.0125 years. Walking toward or away from a distant galaxy changes which of its events count as "now" by days. This is not a physical influence on the galaxy; it is a statement about coordinate slicing, and no signal travels between the events.

## The train and the lightning

Return to the train, now with numbers. In the platform frame S, the train moves at v = 0.60c and its length, measured in S, is 600 m. Bolts strike the front and rear ends simultaneously in S, at positions 600 m apart. In the train frame S′, the formula above gives Δt′ = −1.5 μs: the front strike occurs 1.5 μs before the rear strike. The passenger at the midpoint receives the front flash first for two reinforcing reasons in S′ accounting: it was emitted earlier, and both flashes travel the same distance (half the train's rest length) at speed c. In S accounting, the strikes are simultaneous, but the passenger moves toward the front flash and away from the rear flash, so the front flash arrives first. Both accounts predict the same local facts: the order in which flashes reach the passenger, and the readings of clocks at the strike points. They differ in the inferred emission times, because inference uses frame-dependent synchronization.

Neither observer is fooled; each synchronizes correctly in their own frame. Nature does not make distant simultaneity absolute.

## Causal order is still absolute

If simultaneity is relative, could cause and effect swap order? No, provided the events can be connected by a signal at or below c. Suppose event B is in the future of event A in S, with Δt > 0, and a signal at speed at most c connects them, so |Δx| ≤ cΔt. Then |vΔx/c²| ≤ (v/c)Δt < Δt, so Δt′ = γ(Δt − vΔx/c²) remains positive in every frame. Cause precedes effect for all observers. Only for events too far apart in space to be causally connected — spacelike separated events, in the language of Topic 6 — can the time order depend on the frame, and precisely those events cannot influence each other. Relativity of simultaneity and protection of causality are two sides of the same formula.

A hypothetical signal faster than c would connect events with |Δx| > cΔt, and some frame would assign it negative Δt′: arrival before sending. Chaining such signals could message one's own past. The invariant c is the boundary keeping causal order frame-independent.

> **Misconception:** Relativity of simultaneity is just about light taking time to reach an observer, so a clever observer who corrects for travel time recovers the true simultaneity. The correction is exactly what each frame does, and the disagreement survives it. The platform observer and the passenger both correct for travel time using c in their own frames and still disagree about whether the strikes were simultaneous. The effect is in the synchronization of distant clocks, not in signal delay to one eye. A related error is thinking one frame's "now" is the real present and the other's is a bookkeeping fiction; all frames' clock lattices are equally physical.

## Worked examples

**Example 1 — Simultaneous flashes on a spacecraft.** Two lamps at the ends of a spacecraft flash simultaneously in the spacecraft frame S′, separated by Δx′ = 300 m, Δt′ = 0. The spacecraft moves at 0.80c relative to a station frame S (γ = 1.667). Using the inverse transformation, Δt = γ(Δt′ + vΔx′/c²) = 1.667 × 0.80 × 300/(3.00 × 10⁸) = 1.667 × 8.0 × 10⁻⁷ = 1.33 × 10⁻⁶ s. In the station frame the front lamp flashes 1.33 μs after the rear lamp. The sign flips relative to Example reasoning in the text because here simultaneity holds in the moving frame; always identify which frame has Δt = 0 before applying the formula.

**Example 2 — Synchronization offset.** A frame S′ moves at 0.60c. Two clocks at rest in S′, separated by 1.2 × 10⁹ m (4.0 light-seconds) along the direction of motion, are synchronized in S′. In S, at a single S instant, what do the two clocks read relative to each other? Events at the two clocks simultaneous in S have Δt = 0 and Δx = Δx′/γ = (1.2 × 10⁹)/1.25 = 9.6 × 10⁸ m (the separation measured in S is contracted, Topic 4). Then Δt′ = −γvΔx/c² = −1.25 × 0.60 × 9.6 × 10⁸/(3.00 × 10⁸) = −1.25 × 0.60 × 3.2 = −2.4 s. The front clock reads 2.4 s earlier than the rear clock at any S instant. Equivalently, Δt′ = −vΔx′/c² = −0.60 × 4.0 = −2.4 s, a compact form worth remembering.

**Example 3 — Order reversal only when allowed.** Events A and B have Δt = 2.0 s and Δx = 9.0 × 10⁸ m (3.0 light-seconds) in S, so B is later but too far away for light to connect them (light covers 2.0 light-seconds in 2.0 s). In S′ at v = 0.80c, γ = 1.667: Δt′ = 1.667(2.0 − 0.80 × 3.0) = 1.667 × (−0.4) = −0.67 s. B precedes A in S′. Contrast Δx = 3.0 × 10⁸ m (1.0 light-second) with the same Δt: Δt′ = 1.667(2.0 − 0.80) = 2.0 s, still positive, as causality requires, since a signal at 0.50c could connect these events.

## Exercises

1. Two events are simultaneous in S and separated by Δx = 900 m. Frame S′ moves at 0.60c. Find Δt′ and state which event is earlier in S′.
2. A spacecraft of rest length 200 m moves at 0.50c (γ = 1.155). Its end clocks are synchronized in its rest frame. At one instant in the station frame, by how much do the clock readings differ, and which reads earlier?
3. Events have Δt = 5.0 s and Δx = 6.0 × 10⁸ m in S. For v = 0.80c, find Δt′. Could a signal at or below c connect the events? Is the sign of Δt′ consistent with your answer?
4. Find the speed v at which two events simultaneous in S, separated by 3.0 × 10⁸ m, are separated by Δt′ = −0.50 s in S′. (Solve γβ = 0.50.)
5. A walking speed of 2.0 m/s changes simultaneity across a galaxy 1.0 × 10⁵ light-years away by roughly how many hours? Use Δt′ ≈ vΔx/c².
6. Two clocks synchronized in S′ are 6.0 light-seconds apart in S′. S′ moves at 0.60c. Using Δt′ = −vΔx′/c², find the reading difference at one S instant.

### Solutions

1. Δt′ = −γvΔx/c² = −1.25 × 0.60 × 900/(3.00 × 10⁸) = −2.25 × 10⁻⁶ s. The event at larger x (the front event) is earlier in S′ by 2.25 μs.
2. The reading difference is vL′/c² = 0.50 × 200/(3.00 × 10⁸) = 3.33 × 10⁻⁷ s. The front clock (ahead in the direction of motion) reads earlier by 0.333 μs at any station instant.
3. Δx/c = 2.0 s. Δt′ = 1.667(5.0 − 0.80 × 2.0) = 1.667 × 3.4 = 5.67 s. A signal needs speed Δx/Δt = 0.40c, below c, so connection is possible and the order must be frame-independent; Δt′ positive confirms this.
4. Δt′ = −γβ(Δx/c) = −γβ × 1.0 s = −0.50 s, so γβ = 0.50. Squaring: β²/(1 − β²) = 0.25, so β² = 0.25 − 0.25β², 1.25β² = 0.25, β² = 0.20, β = 0.447. Thus v = 0.447c.
5. Δt′ ≈ (v/c)(Δx/c) = (2.0/3.00 × 10⁸) × 1.0 × 10⁵ years = 6.67 × 10⁻⁹ × 1.0 × 10⁵ years = 6.67 × 10⁻⁴ years. Multiplying by 8760 hours per year gives about 5.8 hours.
6. Δt′ = −0.60 × 6.0 s = −3.6 s. The front clock reads 3.6 s earlier than the rear clock at a single S instant, even though the clocks are synchronized in their own frame.

## Essay prompts

1. Describe Einstein synchronization of distant clocks and explain why two frames, each synchronizing correctly by the same procedure, disagree about simultaneity. Why is there no experiment that reveals which frame's simultaneity is "true"?
2. Prove that if two events can be connected by a signal travelling at or below c, their time order is the same in every inertial frame, and explain why a faster-than-light signal would threaten causality. Use the Δt′ formula explicitly.
