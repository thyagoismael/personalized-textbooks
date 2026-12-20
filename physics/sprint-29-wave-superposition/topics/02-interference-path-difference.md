# 2. Interference: constructive, destructive, and path difference

Walk across a room with two loudspeakers playing the same pure tone. The sound swells, fades almost to silence, swells again, in regular bands. Nothing about the speakers changes as you walk. What changes is geometry: your distance to each speaker, and therefore whether the two waves arrive crest-on-crest or crest-on-trough. That spatial pattern is **interference**, and one quantity controls it: the difference in path lengths.

## 2.1 Path difference and phase difference

The **path difference** Δ (capital delta) is the difference in distance travelled by two waves from their sources to the observation point: Δ = |r₁ − r₂|, in metres. A wave repeats every wavelength λ, so travelling one extra wavelength delays it by exactly one full cycle and changes nothing. Only the fraction of a wavelength matters. The **phase difference** at the observation point is

$$ Δφ = 2π Δ / λ $$

plus any phase difference the sources started with. Assume sources in phase unless stated otherwise.

- **Constructive interference:** Δ = mλ for integer m = 0, 1, 2, … Phase difference is a whole number of cycles. Amplitudes add: A = A₁ + A₂.
- **Destructive interference:** Δ = (m + 1/2)λ. Phase difference is half a cycle, 180°. Amplitudes subtract: A = |A₁ − A₂|. Equal amplitudes cancel completely.
- In between, partial reinforcement, given by the phasor formula of Topic 1.

The integer m is called the **order**. m = 0 is the central maximum, where paths are equal. Note the pattern depends on Δ/λ, a pure ratio. Double the frequency (halve λ) and the same geometry gives twice the order and bands twice as close together. This is why high-frequency sound has a complicated loud-quiet pattern in a room while a low bass note fills it almost uniformly: at 50 Hz, λ ≈ 6.9 m, larger than most path differences in the room, so Δ/λ stays small and interference is weak.

Worked example. Two speakers 2.0 m apart play 680 Hz. Speed of sound 340 m/s, so λ = 340/680 = 0.50 m. At a point 3.00 m from one speaker and 3.75 m from the other, Δ = 0.75 m = 1.5λ. That is (m + 1/2)λ with m = 1: destructive. Move until distances are 3.00 m and 3.50 m: Δ = 0.50 m = λ, constructive, first order. Check units: Δ and λ both metres, ratio dimensionless, as a cycle count must be.

## 2.2 Intensity across the pattern

For two equal waves, each intensity I₀ alone, the combined intensity at phase difference Δφ is

$$ I = 4I₀ cos²(Δφ/2) $$

Check the limits: Δφ = 0 gives 4I₀ (Topic 1). Δφ = π gives 0. Δφ = π/2 gives 4I₀ × cos²45° = 4I₀ × 0.5 = 2I₀, the sum of separate intensities. Average cos² over a full cycle is 1/2, so average I over the whole pattern is 2I₀, exactly the sum of the two inputs. Energy conservation, satisfied by redistribution. The bright bands carry up to twice the average; the dark bands carry the deficit.

For unequal amplitudes the minimum is not zero: I ranges between (A₁ − A₂)² and (A₁ + A₂)² in proportional units. A quiet spot that is not silent usually means unequal amplitudes at that point, often because one source is farther away and its wave has spread and weakened.

> **Misconception:** "Destructive interference means the waves destroy each other and stop existing." No. The waves pass through the quiet point and continue. A microphone a metre beyond it, where Δ has changed, hears sound again. Cancellation is a local condition on Δ, not an annihilation of waves.

## 2.3 Phase changes on reflection

Path length is not the only source of phase difference. When a wave reflects from a boundary where the medium becomes **denser or stiffer** (a string tied to a wall, light reflecting off a higher-index material, sound hitting a rigid wall for the pressure wave), the reflected wave flips sign: a phase change of π, equivalent to half a wavelength. Reflecting from a **lighter or freer** boundary (string with a free end, light entering a lower-index material) gives no flip.

This matters whenever a direct wave interferes with its own reflection. Example: a thin soap film. Light reflects off the front surface (flip) and off the back surface (no flip). The two reflected waves differ by the round trip through the film plus the one flip. A film much thinner than λ still shows a dark reflection, because the flip alone puts the waves out of phase. That dark patch on a draining soap film is this effect, visible to the naked eye.

Worked check. Sound from a speaker reflects off a rigid wall behind it and returns to a listener in front. For the pressure wave at a rigid wall there is no sign flip in pressure (the wall is a pressure antinode; Topic 4). Do not apply the string rule blindly to every quantity. Ask: which quantity, which boundary? Displacement and pressure in sound behave oppositely at a wall. Naming the quantity before applying the rule prevents most sign errors here.

## 2.4 Using interference on purpose

**Noise-cancelling headphones** measure incoming noise and play its inverted copy: same amplitude, phase shifted by π at the eardrum, so Δφ = π by construction rather than by geometry. They work best at low frequencies, where λ is long and a few centimetres of position error is a small fraction of λ. At 4,000 Hz, λ ≈ 8.5 cm; moving the head 2 cm changes phase by about 85°, and cancellation collapses. That is a geometry limit, not an electronics limit.

**Interferometers** run the same physics in reverse: measure Δ by counting fringes. If moving a mirror by 0.30 µm shifts a laser pattern by one full fringe, you have measured a sub-micrometre displacement with a ruler made of light. Topic 8 returns to this, because it only works while the light stays coherent.

Antenna arrays, loudspeaker arrays at concerts, and anti-reflection coatings on lenses are all engineered path differences: arrange Δ so waves add where you want signal and cancel where you do not.

## Summary

Interference is superposition with a phase difference set by geometry: Δφ = 2πΔ/λ. Whole-wavelength path differences reinforce, half-wavelength differences cancel, and intensity follows 4I₀cos²(Δφ/2) for equal waves, averaging to the sum of inputs. Reflection can add a π flip; check which quantity and which boundary.

**What you can now do:** compute Δ and Δφ for a two-source geometry, classify a point as constructive, destructive, or partial, compute intensity ratios across a pattern, and explain headphone cancellation and its high-frequency limit.

**Used later in:** acoustics (room modes, speaker placement), optics (thin films, diffraction, interferometers), and radio antenna design.

## Calculation exercises

1. Sound, λ = 0.68 m. Path difference 1.36 m. Constructive or destructive, and what order? Repeat for Δ = 1.02 m.
2. Two in-phase speakers, 440 Hz, sound speed 343 m/s. Find λ. At a point with Δ = 0.39 m, classify the interference approximately.
3. Equal waves, I₀ = 3.0 units each. Find I at Δφ = 0°, 60°, 90°, 120°, 180°.
4. Amplitudes at a point are 5.0 and 3.0 units. Find maximum and minimum possible intensity (proportional units) as position varies, and the ratio max/min.
5. A listener is 4.0 m from speaker A and 4.0 m from speaker B, same signal. She walks until she is 4.0 m from A and 4.43 m from B and hears a minimum at 400 Hz (sound speed 343 m/s). Check consistency: compute λ/2 and compare with Δ.
6. Noise-cancelling headphone at 250 Hz: how far can the ear move before phase error reaches 90°? Repeat at 2,000 Hz. Sound speed 343 m/s.
7. Light λ = 550 nm reflects from a film with one phase flip. For a film so thin the round trip is negligible, constructive or destructive in reflection? What round-trip path in the film gives the first bright reflection?
8. Two radio antennas in phase, λ = 3.0 m. A receiver has Δ = 4.5 m. Classify. The frequency is doubled; same geometry. Classify again.

## Solutions

1. Δ/λ = 2.0: **constructive, order m = 2**. Δ/λ = 1.5: **destructive** (m = 1 in (m + 1/2)λ).
2. λ = 343/440 ≈ **0.78 m**. Δ = 0.39 m = λ/2: **destructive** (approximately; 0.39 is half of 0.78).
3. I = 12cos²(Δφ/2): 0° → **12**; 60° → 12cos²30° = 12 × 0.75 = **9.0**; 90° → **6.0**; 120° → 12cos²60° = **3.0**; 180° → **0**. Average over pattern is 6.0 = sum of inputs. Check passes.
4. Max ∝ (5 + 3)² = **64**; min ∝ (5 − 3)² = **4**; ratio **16**. Minimum is not zero because amplitudes are unequal.
5. λ = 343/400 = 0.858 m; λ/2 = **0.429 m**. Δ = 0.43 m. Matches: first destructive point. Consistent.
6. Phase error 90° means path change λ/4. At 250 Hz, λ = 1.37 m, λ/4 ≈ **34 cm**. At 2,000 Hz, λ = 0.172 m, λ/4 ≈ **4.3 cm**. Hence cancellation is a low-frequency tool.
7. One flip alone gives Δφ = π: **destructive**, dark. First bright when round trip adds another half wavelength: round-trip path = **λ/2** (in the film medium), total phase difference 2π.
8. Δ/λ = 1.5: **destructive**. Frequency doubled, λ = 1.5 m, Δ/λ = 3.0: **constructive, order 3**. Same geometry, opposite result.

## Essay prompts

1. Explain why a bass note fills a small room almost evenly while a high whistle has obvious loud and quiet spots. Use λ and typical path differences with numbers.
2. A friend says noise-cancelling headphones "destroy sound energy." Correct the statement: what happens at the eardrum, what happens elsewhere, and why does the trick fail at high frequency?
3. Two speakers produce a quiet spot that is not silent. Give two distinct physical reasons, and say how you would test which one is responsible.
