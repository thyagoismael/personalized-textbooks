# Topic 3 — Reciprocity and the Relativity of Simultaneity

Each of two observers in relative motion measures the other's clocks running slow and the other's rods contracted. Stated baldly, this sounds like a contradiction: how can each clock be slower than the other? The resolution is that the two measurements are not mirror images of a single comparison. Each observer compares **one** moving clock against **two** of their own synchronized clocks at different places — and what counts as synchronized, hence which readings are compared, depends on the frame. The hinge of the whole theory is the relativity of simultaneity: events simultaneous in one inertial frame are not simultaneous in another.

## Simultaneity is frame-dependent

From the Lorentz transformation, two events separated by Δx and Δt in frame S are separated in frame S′, moving at v along x, by:

$$ Δt′ = γ(Δt − vΔx/c²), \qquad Δx′ = γ(Δx − vΔt) $$

If the events are simultaneous in S (Δt = 0) but at different places (Δx ≠ 0), then Δt′ = −γvΔx/c² ≠ 0: they are not simultaneous in S′. The event at larger x happens earlier in S′ (for v > 0). The offset grows with separation: for events 4 light-years apart, simultaneous in S, an observer moving at 0.6c (γ = 1.25) assigns them times differing by γβ × 4 years = 3.0 years. Simultaneity across interstellar distances is not approximately absolute; it is wildly frame-dependent. For laboratory scales the offset is tiny: events at the two ends of a 300 m train, simultaneous in the ground frame, differ in the frame of an observer moving at 0.6c by γvΔx/c² = 1.25 × 0.6 × 300/(3.00 × 10⁸) s = 7.5 × 10⁻⁷ s, under a microsecond — but conceptually decisive.

The physical picture: S′ synchronizes its clocks by light signals, assuming light takes equal time in both directions in S′ — which it does, by the second postulate. But S, watching that synchronization procedure, sees the forward-going signal chase a receding clock and the backward-going signal meet an approaching one, so S judges the S′ clocks to have been set with a systematic offset, the leading clock set behind. Each frame judges the other's synchronized clocks to be out of sync, by exactly the amount needed to make the other's single clock appear slow. There is no contradiction because "the reading of the distant clock right now" is not a frame-independent fact.

## Why reciprocity is consistent

Make the comparison concrete. Ship passes Earth at 0.6c. Earth uses two clocks, A at the passing point and B down the line, synchronized in Earth's frame. Ship clock reads 0 passing A (A reads 0) and 8 years passing B (B reads 10 years). Earth: ship clock slow by γ = 1.25. Now the ship's account: in the ship frame, Earth clocks A and B are not synchronized; B, the leading clock in the direction of Earth's motion relative to the ship... let us set coordinates carefully. The ship moves at +0.6c in Earth's frame, so in the ship frame Earth and its clocks move at −0.6c, and B (ahead in +x) is the trailing clock. The ship judges B to be set **ahead** of A by vL/c² where L is their separation in Earth's frame — here L = 0.6c × 10 years = 6 light-years, so the offset is 0.6 × 6 = 3.6 years. So when the ship clock reads 0 at A, B already reads 3.6 years by ship simultaneity. During the 8 ship-years until the ship meets B, B ticks slowly (Earth clocks move in the ship frame) advancing 8/1.25 = 6.4 years, from 3.6 to 10.0. Every local reading agrees: A and ship both 0 at first meeting; B reads 10, ship reads 8 at second. Earth says "ship clock advanced 8 while ours advanced 10." Ship says "B was preset 3.6 years ahead and advanced only 6.4 while ours advanced 8; Earth clocks run slow." Both are correct descriptions of the same events. The apparent paradox was an artifact of comparing a single clock with a pair and pretending the pair's synchronization was absolute.

The same logic resolves reciprocal length contraction: each frame locates the ends of the other's rod simultaneously by its own clocks, and the two simultaneity slices cut the rod's history differently. No local measurement ever disagrees; disagreements concern only distant simultaneity, which is convention-laden in a way Newton never suspected.

## Seeing versus measuring: the relativistic Doppler effect

What an observer literally **sees** through a telescope combines time dilation with changing light travel time. For a source receding at speed v, successive wave crests are emitted Δτ apart (proper time of the source), but each crest has farther to travel. The received period is stretched to Δτ√((1 + β)/(1 − β)), so the received frequency is:

$$ f_received = f_emitted √((1 − β)/(1 + β)) \quad (receding) $$

with β → −β for approach. At β = 0.6 the receding factor is √(0.4/1.6) = 0.5: the light is redshifted to half its emitted frequency, its wavelength doubled. Approaching at 0.6c, the factor is 2.0, a blueshift to twice the frequency. Note the elegant factorization: √((1 − β)/(1 + β)) = γ(1 − β), the product of a classical travel-time factor (1 − β) and the time-dilation factor γ... with a sign check: γ(1 − β) at β = 0.6 is 1.25 × 0.4 = 0.5. Yes. For motion purely transverse to the line of sight, there is no first-order travel-time effect, yet the frequency still shifts by 1/γ — the **transverse Doppler effect**, pure time dilation made visible. At β = 0.6 the transverse redshift factor is 0.8. Its experimental confirmation (Ives and Stilwell, 1938, with fast ions) was among the first direct tests of time dilation, precisely because no classical theory predicts any transverse shift.

The formula inverts cleanly: a wavelength doubled by recession (redshift z = 1) means β = ((1 + z)² − 1)/((1 + z)² + 1) = 3/5 = 0.6. (Cosmological redshift is mostly expansion of space, a later sprint; for genuine relative motion the formula is exact.)

> **Misconception:** "Each sees the other's clock slow" is a contradiction that relativity papers over. It is not, because the two statements compare different event pairs using different simultaneity conventions, and every local, photographable fact — clock faces side by side at a meeting — is agreed by all frames. A related misconception: simultaneity is relative, so causality is threatened, and effects might precede causes. For events that could be causally connected (separation less than c times the time gap), all frames agree on the order; only spacelike-separated events, which cannot influence each other, swap order between frames. Relativity of simultaneity and protection of causality come from the same formula.

## Worked examples

**Example 1 — Simultaneity offset.** Two beacons 5 light-years apart flash simultaneously in their rest frame. A ship moves at 0.8c (γ = 1.667) along the line joining them. In the ship frame the flashes are separated in time by Δt′ = γvΔx/c² = 1.667 × 0.8 × 5 years ≈ 6.67 years, the beacon ahead (in the ship's direction of travel) flashing first. Their separation in the ship frame is contracted to 5/1.667 = 3.0 light-years. The ship does not "see" the flashes 6.67 years apart — light travel times must be added for that — it **assigns** them those times after correcting for travel time, which is what a frame's time coordinate means.

**Example 2 — Doppler shift of a spectral line.** A hydrogen line emitted at 656 nm (red) is received from a source receding at 0.6c. Frequency halves, so wavelength doubles: 1312 nm, in the infrared. If the same source approaches at 0.6c, wavelength halves to 328 nm, in the ultraviolet. If it moves transversely at 0.6c at closest approach, wavelength stretches by γ: 656 × 1.25 = 820 nm. Three different shifts at the same speed, depending on geometry — only the transverse one is pure time dilation.

**Example 3 — Reading speed from redshift.** A laboratory ion beam emits light redshifted by 1 percent when viewed transversely (wavelength multiplied by 1.01). Then γ = 1.01, so β = √(1 − 1/1.01²) = √(1 − 0.9803) = √0.0197 ≈ 0.140. The ions move at 0.140c ≈ 42,000 km/s. A 1 percent transverse shift is enormous by spectroscopic standards, which is why the Ives–Stilwell method works: it measures γ directly, with no first-order Doppler contamination if forward and backward views are averaged.

## Exercises

1. Two events are simultaneous in S and 2 light-years apart. An observer moves at 0.5c along the line joining them. What time separation does the observer assign, and which event is earlier in the observer's frame?
2. Events at the ends of a 100 m laboratory are simultaneous in the lab. How large is the simultaneity offset in a frame moving at 0.99c along the lab? At 30 km/s?
3. A source recedes at 0.8c. By what factor is its light redshifted in wavelength? What if it approaches at 0.8c? What is the transverse factor at 0.8c?
4. A spectral line is observed at twice its emitted wavelength from a receding source. Find β using the relativistic Doppler formula. What would the classical formula (wavelength factor 1 + β) give, and why is it impossible?
5. Repeat the reciprocity accounting of the text for a ship at 0.8c: Earth clocks A and B are 8 light-years apart (Earth frame), ship clock reads 0 at A. Find B's reading when the ship arrives, the ship clock's reading then, the synchronization offset the ship attributes to B, and verify the ship's account of B's advance.
6. Two events occur at the same place in S, 10 years apart. A frame moves at 0.6c relative to S. Find Δt′ and Δx′ for the pair, and confirm that (cΔt′)² − (Δx′)² = (cΔt)².

### Solutions

1. γ(0.5) ≈ 1.155. Δt′ magnitude = γβ × 2 years = 1.155 × 0.5 × 2 ≈ 1.15 years. The event ahead in the observer's direction of motion is earlier in the observer's frame.
2. At 0.99c: γ ≈ 7.09, offset = γvΔx/c² = 7.09 × 0.99 × 100/(3.00 × 10⁸) ≈ 2.34 × 10⁻⁶ s. At 30 km/s: offset ≈ vΔx/c² = (3.0 × 10⁴ × 100)/(9.0 × 10¹⁶) ≈ 3.3 × 10⁻¹¹ s, utterly negligible — which is why Newtonian simultaneity survived so long.
3. Receding: wavelength factor √((1 + 0.8)/(1 − 0.8)) = √9 = 3. Approaching: factor 1/3. Transverse: factor γ = 1.667.
4. √((1 + β)/(1 − β)) = 2 gives (1 + β)/(1 − β) = 4, so 1 + β = 4 − 4β, β = 3/5 = 0.6. Classical: 1 + β = 2 gives β = 1, light speed for a massive source — impossible, showing the classical formula fails badly at large shifts.
5. Earth frame: trip time 8/0.8 = 10 years, so B reads 10 at arrival; ship proper time 10/1.667 = 6 years. Ship frame: A–B distance contracted to 8/1.667 = 4.8 light-years; synchronization offset attributed to B is vL/c² = 0.8 × 8 = 6.4 years ahead. During 6 ship-years B advances 6/1.667 = 3.6 years, from 6.4 to 10.0. Consistent: Earth clocks run slow in the ship frame, and B was preset ahead.
6. Δt′ = γ(Δt − 0) = 1.25 × 10 = 12.5 years (the moving frame needs two clocks, so coordinate time exceeds proper time). Δx′ = γ(0 − vΔt) = −1.25 × 0.6 × 10 = −7.5 light-years. Check: (12.5)² − (7.5)² = 156.25 − 56.25 = 100 = (10)². The invariant interval is preserved; it returns in Topic 6.

## Essay prompts

1. Explain, with the two-clock comparison, why reciprocal time dilation is consistent, identifying exactly which assumption of Newtonian physics is surrendered.
2. Distinguish seeing from measuring for a moving clock: what does a telescope show for an approaching, receding, and transverse clock, and which of these isolates time dilation?
