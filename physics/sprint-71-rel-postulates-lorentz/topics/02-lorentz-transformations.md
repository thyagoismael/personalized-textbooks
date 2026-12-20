# Topic 2 — Lorentz Transformations

The postulates of Topic 1 are constraints on how coordinates in one inertial frame relate to coordinates in another. This topic derives the unique transformation satisfying them, in the standard configuration: S′ moves at speed v along the +x axis of S, axes are parallel, and the origins coincide at t = t′ = 0. The result, the **Lorentz transformation**, replaces the Galilean rules x′ = x − vt and t′ = t. Everything else in this sprint — simultaneity, time dilation, length contraction, velocity addition, the invariant interval — is read off from these equations.

## Requirements on the transformation

Four requirements fix the transformation. First, it must be **linear**: uniform motion in one frame is uniform motion in the other, and the transformation of coordinate differences must not depend on where or when the events occur, because space and time are homogeneous. Second, the origin of S′, which satisfies x = vt in S, must satisfy x′ = 0. Third, transverse coordinates are unchanged, y′ = y and z′ = z, by symmetry: a rod perpendicular to the motion cannot contract or expand, because the two frames could compare painted marks as they pass and a disagreement about which mark is longer would be an absolute, frame-independent contradiction. Fourth, a light pulse must satisfy x = ct in S exactly when x′ = ct′ in S′, and likewise x = −ct exactly when x′ = −ct′.

Linearity plus the origin condition gives x′ = A(x − vt) for some constant A depending only on v. By the relativity principle, the inverse transformation must have the same form with v replaced by −v: x = A(x′ + vt′), with the same A, since A can depend only on the speed |v|. Now impose the light condition. For a forward pulse, x = ct and x′ = ct′, so ct′ = A(ct − vt) = Act(1 − β), giving t′ = At(1 − β). The inverse relation gives ct = A(ct′ + vt′) = Act′(1 + β), so t = At′(1 + β). Substituting the first into the second: t = A²t(1 − β)(1 + β) = A²t(1 − β²). Hence A² = 1/(1 − β²), and taking the positive root,

$$ A = γ = 1 / √(1 − β²) $$

## The transformation and its inverse

To find t′ in general, use x = γ(x′ + vt′) together with x′ = γ(x − vt). Solving for t′ gives the standard pair:

$$ x′ = γ(x − vt) $$

$$ t′ = γ(t − vx / c²) $$

$$ y′ = y, z′ = z $$

The inverse transformation, expressing S coordinates in terms of S′ coordinates, is obtained by swapping primed and unprimed variables and replacing v with −v:

$$ x = γ(x′ + vt′) $$

$$ t = γ(t′ + vx′ / c²) $$

The same equations hold for differences between two events: Δx′ = γ(Δx − vΔt) and Δt′ = γ(Δt − vΔx/c²). In practice, differences are what matter, because durations and lengths are differences. Note the symmetry: neither frame is privileged. If S′ moves at +v relative to S, then S moves at −v relative to S′, and each frame's formulas are the other's with the sign flipped.

The term vx/c² in the time transformation is the heart of the theory. It mixes space into time: events at different positions that share a t generally do not share a t′. Its size is controlled by v/c², which is tiny at everyday speeds — for v = 30 m/s, v/c² = 3.3 × 10⁻¹⁶ s/m, so even across 1000 km the correction is 3.3 × 10⁻¹⁰ s — but it is exactly the term that makes the speed of light invariant and simultaneity relative.

## Checking the limits

Two checks build confidence. First, the low-speed limit: when v is much smaller than c, γ ≈ 1 and vx/c² is negligible, so x′ ≈ x − vt and t′ ≈ t, recovering Galileo. Newtonian physics is the β → 0 limit, not a rival theory. Second, the light check: if x = ct, then x′ = γ(ct − vt) = γct(1 − β) and t′ = γ(t − vct/c²) = γt(1 − β), so x′/t′ = c exactly. If x = −ct, then x′ = −γct(1 + β) and t′ = γt(1 + β), so x′/t′ = −c. Light speed is preserved in both directions, as required.

A third check is consistency of composition: applying a boost of v and then a boost of u in the same direction gives another Lorentz transformation, with a combined speed given by the velocity-addition rule of Topic 5, never exceeding c. The set of Lorentz transformations forms a group, the mathematical expression of the relativity principle.

## Reading the equations physically

Each equation answers a precise operational question. Given an event recorded by the S lattice at (t, x), x′ and t′ are the readings of the S′ ruler and the S′ clock located at that event. They are not what a single moving person sees through arriving light. Conversely, to find where and when S′ assigns an event, one uses the S′ lattice records and transforms back.

Because the transformation is linear, it maps straight worldlines to straight worldlines: uniform motion stays uniform, with a changed velocity. It also preserves the quantity c²t² − x² − y² − z², as direct substitution shows; Topic 6 develops this invariant interval. For now, notice that preserving the light sphere x² + y² + z² = c²t² is the special case where that quantity equals zero.

It often helps to measure distances in light-seconds and times in seconds, so c = 1 numerically and arithmetic is cleaner; astronomers use light-years the same way.

> **Misconception:** The Lorentz transformation describes how measurements are distorted by motion, like a funhouse mirror, while the "true" coordinates are those of the laboratory. There is no true frame. The transformation is symmetric: S′ coordinates are exactly as valid as S coordinates, and each frame finds the other's clocks and rods affected in the same way. A second error is applying the transformation to a length or duration directly without identifying the two events that define it. Lengths and durations are differences between events, and which events are chosen — in particular, whether they are simultaneous in the measuring frame — is where most mistakes enter.

## Worked examples

**Example 1 — Transforming one event.** Frame S′ moves at v = 0.60c, so γ = 1.25. An event occurs at t = 5.0 s, x = 9.0 × 10⁸ m in S; note x/c = 3.0 s, so x = 3.0 light-seconds. Then x′ = γ(x − vt) = 1.25(9.0 × 10⁸ − 0.60 × 3.00 × 10⁸ × 5.0) = 1.25(9.0 × 10⁸ − 9.0 × 10⁸) = 0. The event lies on the worldline of the S′ origin, as it must: the origin travels 0.60c × 5.0 s = 9.0 × 10⁸ m. And t′ = γ(t − vx/c²) = 1.25(5.0 − 0.60 × 3.0) = 1.25 × 3.2 = 4.0 s. A clock carried at the S′ origin reads 4.0 s at an event that S assigns t = 5.0 s. This is time dilation in embryo.

**Example 2 — Transforming differences.** Two events are separated in S by Δt = 10 s and Δx = 1.8 × 10⁹ m (6.0 light-seconds). With v = 0.60c and γ = 1.25: Δx′ = γ(Δx − vΔt) = 1.25(1.8 × 10⁹ − 0.60 × 3.00 × 10⁸ × 10) = 1.25(1.8 × 10⁹ − 1.8 × 10⁹) = 0, and Δt′ = γ(Δt − vΔx/c²) = 1.25(10 − 0.60 × 6.0) = 1.25 × 6.4 = 8.0 s. In S′ the events happen at the same place, 8.0 s apart: a single S′ clock measures the interval directly. Whenever Δx = vΔt, the events lie on one S′ worldline and this simplification occurs.

**Example 3 — Inverse transformation check.** Take the result of Example 1: t′ = 4.0 s, x′ = 0, v = 0.60c, γ = 1.25. Transform back: x = γ(x′ + vt′) = 1.25(0 + 0.60 × 3.00 × 10⁸ × 4.0) = 1.25 × 7.2 × 10⁸ = 9.0 × 10⁸ m, and t = γ(t′ + vx′/c²) = 1.25 × 4.0 = 5.0 s. The original coordinates are recovered exactly, confirming that the inverse is the same formula with v negated.

## Exercises

1. Frame S′ moves at 0.80c (γ = 1.667). An event has t = 5.0 s and x = 1.2 × 10⁹ m in S. Find t′ and x′.
2. Two events are simultaneous in S (Δt = 0) and separated by Δx = 3.0 × 10⁸ m. For v = 0.60c, find Δt′ and Δx′. Which event happens first in S′?
3. Show algebraically that if x = ct then x′ = ct′, using the transformation equations.
4. A clock at rest in S′ ticks at t′ = 0 and t′ = 3.0 s, both at x′ = 0. With v = 0.80c, find the S coordinates of both ticks and the S duration between them.
5. For v = 0.10c, compute γ and the correction term vx/c² for x = 3.0 × 10⁸ m. Compare with t = 1.0 s.
6. Events A and B have S coordinates (t, x) = (0, 0) and (4.0 s, 6.0 × 10⁸ m). Find their separation in S′ moving at 0.50c (γ = 1.155): Δt′ and Δx′.

### Solutions

1. x/c = 4.0 s. x′ = γ(x − vt) = 1.667(1.2 × 10⁹ − 0.80 × 3.00 × 10⁸ × 5.0) = 1.667(1.2 × 10⁹ − 1.2 × 10⁹) = 0. t′ = γ(t − vx/c²) = 1.667(5.0 − 0.80 × 4.0) = 1.667 × 1.8 = 3.0 s. The event is on the S′ origin worldline.
2. Δt′ = γ(0 − vΔx/c²) = 1.25 × (−0.60 × 1.0 s) = −0.75 s, since Δx/c = 1.0 s. Δx′ = γ(Δx − 0) = 1.25 × 3.0 × 10⁸ = 3.75 × 10⁸ m. The event at larger x happens first in S′ (Δt′ negative means the second event precedes the first). Simultaneity in S is not simultaneity in S′.
3. x′ = γ(ct − vt) = γct(1 − β). t′ = γ(t − vct/c²) = γt(1 − β). Hence x′ = c t′, so the pulse also moves at c in S′.
4. First tick: (0, 0). Second tick: x = γ(x′ + vt′) = 1.667 × 0.80 × 3.00 × 10⁸ × 3.0 = 1.667 × 7.2 × 10⁸ = 1.2 × 10⁹ m; t = γ(t′ + 0) = 1.667 × 3.0 = 5.0 s. S assigns 5.0 s between ticks of the moving clock, which itself records 3.0 s.
5. γ = 1/√(1 − 0.01) = 1.005. vx/c² = βx/c = 0.10 × 1.0 s = 0.10 s. So t′ = 1.005(1.0 − 0.10) = 0.905 s for an event at that position; the space-into-time term is a 10 percent effect here, not negligible, because x is a full light-second.
6. Δt = 4.0 s, Δx/c = 2.0 s. Δx′ = γ(Δx − vΔt) = 1.155(6.0 × 10⁸ − 0.50 × 3.00 × 10⁸ × 4.0) = 1.155 × 0 = 0. Δt′ = γ(Δt − vΔx/c²) = 1.155(4.0 − 0.50 × 2.0) = 1.155 × 3.0 = 3.46 s. The events occur at the same place in S′.

## Essay prompts

1. Derive the Lorentz transformation from the requirements of linearity, the origin condition, transverse symmetry, and invariance of the light sphere. Explain the physical meaning of each requirement and why the inverse transformation must have the same form with v replaced by −v.
2. The term vx/c² mixes space into time. Explain, with a numerical example at everyday speeds and one at relativistic speeds, why this term was undiscoverable before precise clocks and fast particles, and why it is nevertheless the most important term in the transformation.
