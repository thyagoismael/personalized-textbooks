# Topic 8 — Causality, Doppler Shift, and the Classic Paradoxes

Three classic puzzles — twins, ladder and barn, faster-than-light signalling — dissolve when stated with worldlines, intervals, and simultaneity slices. The Doppler shift, from a new four-vector for waves, shows the formalism still generating results. Lesson: relativity paradoxes are usually category errors, comparing quantities geometry keeps distinct.

## The twin effect as worldline length

Two twins separate at event A and reunite at event B. One stays inertial; the other travels out and back. Each twin's age is the proper time along their worldline — its spacetime length. The straight worldline between two timelike events has the *greatest* proper time (Topic 2), so the travelling twin, whose worldline is bent, ages less. No symmetry is broken: different paths through spacetime between the same events have different lengths, oppositely to Euclidean intuition. Acceleration merely bends the worldline; the "three-twin" version, with an instantaneous hand-off and no acceleration at all, gives the same result.

The travelling twin's own accounting also works, via simultaneity. Outbound, the traveller's simultaneity slices assign the stay-at-home twin a slowly advancing age; inbound, the slices tilt the other way and assign a much later age; at the turnaround the assigned "now" at home jumps forward. The jump is not anything happening at home — it is the traveller changing which distant events they call simultaneous. All accountings agree at reunion, the only place comparison is direct.

## Ladder and barn

A ladder of rest length 10 m moves at β = 0.80 toward a barn of rest length 8 m with doors at both ends. In the barn frame the ladder contracts to 6.0 m and fits inside at one instant; both doors can close simultaneously with it inside. In the ladder frame the barn contracts to 4.8 m and the ladder never fits. No contradiction: the two door-closings are simultaneous in the barn frame and spacelike separated, so in the ladder frame they are not simultaneous — the front door closes and reopens before the back door closes. Both frames agree on every event; they disagree only on simultaneity of spacelike-separated events, which relativity permits.

## Causality and the speed limit

A worldline tilted more than 45 degrees from vertical is spacelike, and for spacelike-separated events time order is frame-dependent. A superluminal signal from A to B would, in some frame, arrive before it was sent; two such signals relayed between moving observers can return to the sender before the original sending — a message to one's own past. Cause must precede effect in all frames, so signals are confined to the light cone. The speed limit is the causal structure of spacetime, not a property of matter. Massive particles approach c only with infinite energy; photons travel at c; hypothetical tachyons (spacelike four-momentum, imaginary rest mass) have no supporting evidence.

Note the precise statement: information and causal influence cannot exceed c. Patterns can: the spot of a sweeping laser beam, the intersection point of closing scissor blades, or a phase velocity in a medium can all move faster than c, because no event in the pattern causes the next. The interval test distinguishes them: successive spot positions are spacelike separated, so nothing travels between them.

## The wave four-vector and Doppler shift

A plane wave has phase φ = ωt − **k**·**x**, where ω is angular frequency and **k** the wave vector. The phase at an event — whether a crest is there — is a physical fact all observers agree on, so φ is a scalar. Writing φ = k·x with the metric signs identifies

$$ k^{μ} = (ω/c, k_x, k_y, k_z) $$

as a four-vector, the **wave four-vector**, since its dot product with the four-position x^{μ} is invariant. For light in vacuum |**k**| = ω/c, so k·k = 0: the wave four-vector is null, like a photon's four-momentum (indeed p^{μ} = (h/(2π))k^{μ}). Boosting k^{μ} gives the relativistic Doppler shift and aberration in one step. For a source receding at β along the line of sight, the observed frequency is

$$ f_observed = f_emitted √((1 − β)/(1 + β)) $$

combining the classical Doppler effect with time dilation of the source clock; there is also a transverse shift (pure time dilation) for motion perpendicular to the line of sight, with no classical counterpart. Aberration — the apparent tilting of incoming light for a moving observer — is the spatial part of the same boost.

> **Misconception:** The travelling twin ages less "because of acceleration", so a sufficiently gentle turnaround would remove the effect. The proper-time integral depends on the speed history, not on acceleration as such; a gentle, long turnaround at high speed accumulates nearly the same difference, and the three-twin version with no acceleration at all gives the full effect. Acceleration's role is only to bend the worldline. A second misconception: the ladder paradox shows length contraction is an illusion or a measurement artefact. Both frames agree on all events and on the invariant intervals between them; length is a slice-dependent quantity, and different slices of one worldsheet genuinely have different lengths.

## Worked examples

**Example 1 — Twin accounting.** A star is 4.00 light-years away in the Earth frame. A traveller goes at β = 0.80 (γ = 1.667), turns around immediately, and returns at 0.80c. Earth frame: each leg takes 4.00/0.80 = 5.00 years, total 10.0 years. Traveller proper time: each leg Δτ = Δt/γ = 5.00/1.667 = 3.00 years, total 6.00 years. The traveller returns 4 years younger. Traveller's simultaneity accounting: at the turnaround event (Earth coordinates t = 5.00 yr, x = 4.00 ly), the outbound frame calls simultaneous the Earth event at t = 5.00 − βx/c = 5.00 − 3.20 = 1.80 yr; the inbound frame calls simultaneous the Earth event at t = 5.00 + 3.20 = 8.20 yr. So during the outbound leg the traveller reckons Earth aged 1.80 years, at turnaround the reckoned "now" jumps by 6.40 years, and during the inbound leg Earth ages another 1.80 years: 1.80 + 6.40 + 1.80 = 10.0 years. Both accountings agree.

**Example 2 — Doppler shift of a receding source.** A source recedes at β = 0.60 emitting light of wavelength 500 nm in its rest frame. Observed frequency factor: √((1 − 0.60)/(1 + 0.60)) = √(0.40/1.60) = √0.25 = 0.500. The observed wavelength is therefore 1000 nm, in the infrared: redshift z = 1.0, where z is defined by λ_observed = (1 + z)λ_emitted. A classical Doppler calculation would give f factor (1 − β) = 0.40, noticeably different; the extra factor is time dilation of the source. For an approaching source at β = 0.60 the factor inverts: frequency doubles, wavelength halves to 250 nm.

**Example 3 — Signal order reversal.** A hypothetical signal travels at 2c in the lab from event A (t = 0, x = 0) to event B (t = 1.00 μs, x = 600 m), since 2c × 1.00 μs = 600 m. The separation is spacelike: Δs² = (300)² − (600)² = −270,000 m². In a frame moving at β = 0.80, Δt′ = γ(Δt − vΔx/c²) = 1.667(1.00 μs − 0.80 × 600/c) = 1.667(1.00 − 1.60) μs = −1.00 μs. In that frame B happens 1.00 μs *before* A. Any relay arrangement returning a similar signal would let an observer receive a reply before sending the message — the causality violation that forbids superluminal signalling.

## Exercises

1. A traveller goes to a star 6.00 ly away (Earth frame) at β = 0.60 and returns at 0.60c. Find Earth time, traveller proper time, and the simultaneity jump at turnaround.
2. A source approaches at β = 0.80 emitting 600 nm light. Find the observed wavelength. What β gives a redshift z = 3 for a receding source?
3. In the ladder-and-barn example (ladder 10 m, barn 8 m, β = 0.80), the barn-frame door closings are simultaneous and 8.00 m apart. Find their time separation in the ladder frame and say which door closes first there.
4. A laser spot sweeps across a distant screen at 3c. Explain why this violates nothing, using intervals between successive spot events.
5. Light arrives perpendicular to an observer's motion in the lab (k along y, observer moving at β = 0.60 along x). Find the direction of the light in the observer's frame (aberration angle from the y′ axis).
6. A clock moves in a circle at β = 0.60 for 10 years of lab time and returns to its starting point. How much proper time does it record, and why is there no paradox in comparing it with a stationary clock at the start point?

### Solutions

1. Earth: each leg 6.00/0.60 = 10.0 years, total 20.0 years. γ = 1.25, traveller each leg 8.00 years, total 16.0 years. At turnaround (t = 10.0 yr, x = 6.00 ly), outbound simultaneity assigns Earth t = 10.0 − 0.60 × 6.00 = 6.40 yr; inbound assigns 10.0 + 3.60 = 13.6 yr; jump = 7.20 years. Check: 6.40 + 7.20 + 6.40 = 20.0.
2. Approaching: frequency factor √((1 + 0.80)/(1 − 0.80)) = √9 = 3.00, so λ_observed = 600/3 = 200 nm. For z = 3, λ ratio is 4, frequency ratio 1/4: √((1 − β)/(1 + β)) = 1/4 gives (1 − β)/(1 + β) = 1/16, so 16 − 16β = 1 + β, β = 15/17 ≈ 0.882.
3. Door events: Δt = 0, Δx = 8.00 m (barn frame). Ladder frame (moving at β = 0.80 relative to barn): Δt′ = γ(Δt − vΔx/c²) = −1.667 × 0.80 × 8.00/c = −10.67/c in metres, i.e. Δt′ = −35.6 ns, where Δx is measured from back door to front door. The front door (positive x) closing happens 35.6 ns earlier in the ladder frame: it closes and can reopen before the back door closes, so the ladder is never trapped.
4. Successive spot positions are spacelike separated (Δx > cΔt), so no signal or influence passes between them; each spot event is caused by different photons from the laser, travelling at c. The pattern moves at 3c; nothing material or informational does. In some frames the spot events even occur in reverse order, which is harmless because they are causally disconnected.
5. Lab wave four-vector: k^{μ} = (ω/c, 0, ω/c, 0). Boost at β = 0.60: k′⁰ = γ(ω/c − 0) = 1.25ω/c; k′¹ = γ(0 − βω/c) = −0.75ω/c; k′² = ω/c. The direction has components (−0.75, 1.00) in units of ω/c, magnitude 1.25 (null check: 1.25² = 0.75² + 1.00²). Angle from y′ axis: tan θ = 0.75/1.00, θ = 36.9°, tilted toward the direction of motion — the observer must look forward to see the light. Frequency is also raised by γ = 1.25 in this frame convention (light perpendicular in lab, not in observer frame).
6. Proper time Δτ = 10/γ = 10/1.25 = 8.00 years. The moving clock's worldline is a helix in spacetime (circle in space, advancing in ct) between the same two events as the stationary clock's straight worldline; bent worldlines have less proper time. Comparison at reunion is direct and unambiguous — no simultaneity convention is involved.

## Essay prompts

1. Resolve the twin effect completely: compute both ages for a concrete trip, explain the traveller's simultaneity accounting including the jump, and state precisely what role acceleration does and does not play.
2. Why does relativity forbid superluminal signalling rather than merely superluminal matter? Construct the causality argument using spacelike intervals and two relays, and distinguish forbidden signalling from allowed faster-than-light patterns.
