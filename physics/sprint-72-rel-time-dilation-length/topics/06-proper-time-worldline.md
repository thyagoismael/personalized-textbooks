# Topic 6 — Proper Time Along a Worldline

The twin paradox showed that elapsed time between two meetings depends on the path taken through spacetime. This topic turns that observation into a calculational tool: given any trajectory, however it accelerates, the time accumulated by a clock carried along it is an integral over the speed at each instant. This **proper time** is the relativistic analogue of distance travelled along a road, with one sign difference that reverses our Euclidean intuition — the straight path is the longest, not the shortest.

## The proper-time integral

Slice a journey into short intervals. During a brief interval dt (in some inertial frame, say Earth's), the travelling clock moves at speed v(t), nearly constant over the slice, so it accumulates proper time dτ = dt/γ(v) = dt√(1 − v(t)²/c²), by Topic 1 applied in the clock's instantaneous rest frame. Summing the slices:

$$ Δτ = ∫ √(1 − v(t)²/c²) dt $$

where the integral runs over the journey in the chosen inertial frame. The result is frame-independent: compute it in any inertial frame and you get the same Δτ, because each slice's contribution is a proper time, a local clock reading. The assumption that an accelerating clock ticks at the rate of the inertial frame it momentarily matches — that acceleration itself adds no extra effect — is called the **clock hypothesis**. It is not an extra postulate so much as part of what "ideal clock" means, and it is tested spectacularly by muons in storage rings (Topic 4): centripetal accelerations around 10¹⁸ g produce no deviation from the speed-only formula. Real clocks have mechanical limits, but the physics of time depends on velocity history alone.

Equivalently, in differential form, (c dτ)² = (c dt)² − (dx)² − (dy)² − (dz)². The quantity c²dτ² is the **spacetime interval** between neighbouring events on the worldline, and its invariance is why all frames agree on Δτ. A later sprint develops four-vectors from this starting point; here we need only the integral and its consequences.

## The straight path ages most

Since √(1 − v²/c²) ≤ 1, with equality only at v = 0, any motion relative to the chosen frame reduces accumulated proper time below the coordinate time. Between two events — departure and reunion — the inertial path (constant velocity, in the reunion frame simply staying put) maximizes Δτ. Every detour, every excursion to high speed, reduces the traveller's aging. This is the precise content of the twin paradox: not a paradox but a variational fact about spacetime geometry. The minus sign in the interval is responsible. In Euclidean geometry, detours add length; in Minkowski geometry, spatial detours subtract from the timelike length. A traveller who goes far and fast returns young; there is no path that returns older than the stay-at-home twin. Time travel to one's own future is therefore possible in the limited sense of arriving having aged less than those who stayed — the traveller of Topic 5 effectively skipped 4 years of Earth history — but no path overshoots in the other direction, and none returns to the past.

A useful check on intuition: proper time is what the traveller's body experiences, including heartbeat count and cell divisions. Nothing feels strange en route; each instant is locally normal. The difference accumulates silently in the comparison of paths, exactly as two odometers on different roads between the same towns disagree without either malfunctioning — except that here the "shorter" reading belongs to the path that went farther in space.

## Piecewise journeys

Most calculations are piecewise: constant-speed legs, summed. A traveller who spends 5 Earth-years at 0.6c and then 5 Earth-years at 0.8c (in whatever directions, ending wherever) accumulates Δτ = 5/1.25 + 5/1.667 = 4 + 3 = 7 years. Direction does not enter; only speed history does. A clock carried in a circle at constant speed accumulates the same as one going straight at that speed for the same coordinate time — which is why storage-ring muons, circling furiously, dilate exactly by γ. For smoothly varying speed, integrate: if v(t) is known, Δτ follows. For example, a clock whose speed grows linearly from 0 to 0.8c over 10 years of Earth time accumulates noticeably more than 10/1.667 = 6 years, because it spends its early time slow; the integral, not the final speed, decides. Exercises below include such a case, done by substitution or numerical estimate.

## Clocks in the real world: navigation satellites

Proper time is an engineering quantity. Navigation satellites orbit at about 3.87 km/s, so β ≈ 1.29 × 10⁻⁵ and γ − 1 ≈ β²/2 ≈ 8.3 × 10⁻¹¹. Over a day, motional dilation makes satellite clocks lose about 86400 × 8.3 × 10⁻¹¹ s ≈ 7.2 μs relative to ground clocks. General relativity adds an opposing effect: clocks higher in Earth's gravitational potential tick faster, by about 45.7 μs per day at satellite altitude. The net, about +38.5 μs per day, is corrected by offsetting the satellite clock frequency before launch and by continuous monitoring; uncorrected, 38.5 μs of timing error times c is about 11.5 km of ranging error accumulating per day, and the system would be useless within hours. Every position fix from a satellite constellation is, among other things, an applied proper-time calculation. The Hafele–Keating flights and modern optical-clock comparisons — which now detect dilation from height differences of centimetres and speed differences of metres per second — confirm the integral formula at ever finer scales.

Note the division of labour: this sprint's integral handles motion in flat spacetime. Gravity's effect on clock rates belongs to general relativity, later in the course. In weak fields the two corrections simply add, which is why satellite engineers can budget them separately.

> **Misconception:** Acceleration is what makes the travelling twin younger, so a sufficiently gentle turnaround would avoid the effect. The integral shows otherwise: Δτ depends on the speed history, and a gentle turnaround at high speed still spends time at high speed, accumulating little proper time. Two travellers who never accelerate at all (Topic 5, Example 2) exhibit the full effect. A second misconception: proper time is a subjective or biological notion. It is an invariant geometric quantity, measurable by any clock, atomic or biological, and all co-moving clocks agree on it.

## Worked examples

**Example 1 — A three-leg journey.** A probe travels (Earth frame) 6 years at 0.8c outward, then 6 years at 0.6c on a new heading, then drifts 4 years at 0.28c (γ ≈ 1.042) before a flyby comparison with an Earth clock signal. Proper time: 6/1.667 + 6/1.25 + 4/1.042 = 3.6 + 4.8 + 3.84 ≈ 12.24 years, against 16 Earth-years. The probe's electronics, batteries, and any crew have aged 12.24 years. Headings never entered the calculation.

**Example 2 — Linearly increasing speed.** A clock accelerates so that β grows linearly from 0 to 0.8 over T = 10 years (Earth time), β(t) = 0.08 t with t in years. Then Δτ = ∫₀¹⁰ √(1 − (0.08t)²) dt. Substituting u = 0.08t gives (1/0.08)∫₀⁰·⁸ √(1 − u²) du = 12.5 × [ (u/2)√(1 − u²) + (1/2) arcsin u ]₀⁰·⁸ = 12.5 × [0.4 × 0.6 + 0.5 × 0.9273] = 12.5 × [0.24 + 0.4637] = 12.5 × 0.7037 ≈ 8.80 years. Compare: had it travelled at 0.8c the whole time, Δτ would be 6 years; at rest, 10 years. The gradual acceleration keeps it closer to the stay-at-home value, as intuition suggests once the integral is understood.

**Example 3 — Satellite clock budget.** A satellite clock must stay synchronized with ground time to within 10 ns over one day between corrections. Motional dilation alone drifts it by 7.2 μs per day, 720 times the budget; gravity drifts it +45.7 μs. The engineers therefore pre-offset the satellite oscillator frequency by the net fractional rate, 38.5 μs/86400 s ≈ 4.46 × 10⁻¹⁰, so that in orbit it ticks at the ground rate on average, and ground stations upload residual corrections. The numbers are small; the consequences of ignoring them (kilometres of position error) are not.

## Exercises

1. A clock spends 8 Earth-years at 0.6c, then 8 Earth-years at rest relative to Earth (having stopped somewhere). How much proper time accumulates? How much would a clock that stayed home accumulate?
2. A muon circulates in a ring at γ = 29.3 for 200 μs of laboratory time. How much proper time elapses for the muon, and what fraction of an initial bunch survives?
3. Estimate Δτ for a clock whose β increases linearly from 0 to 0.6 over 10 years, using the method of Example 2. (arcsin 0.6 ≈ 0.6435 rad.)
4. A traveller wants to accumulate exactly half the proper time of a stay-at-home twin over a 20-Earth-year absence, travelling at constant speed out and back. Find γ and β.
5. Two clocks separate and reunite after 10 Earth-years. Clock A went at 0.8c for 5 years then returned at 0.8c for 5 years. Clock B travelled at 0.28c (γ ≈ 1.042) for 10 years in a large circle, returning to the start. Compare Δτ for A and B.
6. Show from the integral that Δτ ≤ Δt always, with equality only if v = 0 throughout, and explain in one or two sentences why this settles the twin paradox.

### Solutions

1. Δτ = 8/1.25 + 8 = 6.4 + 8 = 14.4 years. The stay-at-home clock accumulates 16 years. The travelling clock is 1.6 years younger despite spending half the time at rest.
2. Proper time: 200/29.3 ≈ 6.83 μs. Survival: exp(−6.83/2.197) = exp(−3.11) ≈ 0.045, about 4.5 percent.
3. Δτ = (10/0.6)∫₀⁰·⁶ √(1 − u²) du = 16.67 × [0.3 × 0.8 + 0.5 × 0.6435] = 16.67 × [0.24 + 0.3218] = 16.67 × 0.5618 ≈ 9.36 years.
4. Δτ = 20/γ = 10 years gives γ = 2, β = √(1 − 1/4) ≈ 0.866. The traveller covers 0.866 × 10 = 8.66 light-years each way in Earth frame.
5. A: Δτ = 10/1.667 = 6.0 years. B: Δτ = 10/1.042 ≈ 9.60 years. A, who went faster, aged less, even though B travelled a circular path and A a straight out-and-back; only speed history matters.
6. The integrand √(1 − v(t)²/c²) is at most 1, so Δτ ≤ Δt, with equality only when v = 0 at all times. Between departure and reunion, the stay-at-home twin follows the unique path with v = 0 in Earth's frame and therefore accumulates the maximum proper time; any travelling twin accumulates less. No symmetry remains to break.

## Essay prompts

1. Proper time is path-dependent and maximized by the inertial path. Explain the sign difference from Euclidean distance, and how this single fact contains the twin paradox resolution.
2. Satellite navigation depends on proper-time corrections of microseconds per day. Explain the motional contribution quantitatively, why gravity must also be included, and what this says about relativity as engineering rather than philosophy.
