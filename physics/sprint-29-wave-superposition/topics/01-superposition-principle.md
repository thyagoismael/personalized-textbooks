# 1. The superposition principle

Two people flick opposite ends of a long rope. Two humps travel toward each other, meet in the middle, and for an instant the rope takes a shape neither hump had alone. Then they pass through each other and continue, almost unchanged. That passing-through is the most useful fact in wave physics. It lets you build complicated motion out of simple pieces, solve one piece at a time, and add the answers. This sprint is about what that adding produces: interference, beats, standing waves, packets, and signals built from pure tones.

You already have the wave equation and Fourier analysis. This topic states exactly when adding is legal, and when it is not.

## 1.1 Adding displacements, point by point

The **superposition principle** says: if y₁(x,t) and y₂(x,t) are each possible motions of a linear system, then their sum y = y₁ + y₂ is also a possible motion. **Linear** means the governing equation contains the unknown and its derivatives only to the first power, with no products of the unknown with itself. The wave equation from the previous sprint,

$$ ∂²y/∂t² = v² ∂²y/∂x² $$

is linear: every term has y or a derivative of y exactly once. Check the claim directly. If y₁ and y₂ each satisfy it, then the left side for y₁ + y₂ is the sum of the two left sides, and the right side is the sum of the two right sides. Equal sums. So the sum is a solution. That one line of algebra is the whole principle.

Addition is **point by point and instant by instant**. At each position x and time t, add the two displacements with their signs. A crest (+3 cm) meeting a trough (−3 cm) gives 0 at that point at that instant. A crest meeting a crest gives +6 cm. Nothing is averaged, nothing is chosen. The rope does not decide which wave wins; it does both.

Worked example. Two pulses on a string, each triangular, peak 4.0 cm. One is upright, the other inverted, and they overlap exactly. At the overlap instant the string is flat everywhere the pulses coincide. Half a second later they have separated and each peak is again 4.0 cm, with its original sign. Check the energy: at the flat instant the displacement is zero but the string is moving fastest there; the energy is kinetic, not gone. Flat does not mean stopped. Keep that distinction; Topic 4 depends on it.

## 1.2 What adds, and what does not

Displacements add. Pressures add (for sound, the pressure variation from each source adds). Electric and magnetic fields add. Voltages in a linear circuit add. What does **not** add is anything quadratic in the wave: energy, intensity, power. Intensity is proportional to amplitude squared, I ∝ A². Two waves of amplitude A in phase give amplitude 2A and intensity 4 times one wave, not 2 times. Two waves exactly out of phase give amplitude 0 and intensity 0, not 2 times. Energy is not destroyed in the second case globally; it is redistributed. Where waves cancel, less energy arrives; where they reinforce, more arrives; the total over a large region balances. Topic 2 makes this precise.

> **Misconception:** "If two waves cancel at a point, their energy vanished, so superposition violates energy conservation." Wrong. Cancellation is local. The energy that would have arrived at the quiet point arrives instead at the loud points nearby, where intensity is up to four times the single-wave value. Averaged over a full fringe pattern, the total equals the sum of the two separate totals.

## 1.3 Phasors: adding sinusoids of the same frequency

Adding sines by hand is slow. The **phasor** method turns each sinusoid into an arrow: length equal to amplitude, angle equal to phase. Adding sinusoids of the **same frequency** becomes adding arrows head-to-tail, because all arrows rotate together and their relative angles never change. The resultant arrow gives the amplitude and phase of the sum, which is again a pure sinusoid at that frequency.

For two waves of amplitudes A₁ and A₂ with phase difference φ, the resultant amplitude is

$$ A² = A₁² + A₂² + 2A₁A₂cos φ $$

This is the law of cosines, the same geometry as adding two force vectors. Check the limits: φ = 0 gives A = A₁ + A₂. φ = π (180°) gives A = |A₁ − A₂|. φ = π/2 gives A = √(A₁² + A₂²). If your formula fails any of these, it is wrong.

Worked example. Two loudspeakers produce amplitudes 3.0 and 4.0 units at a microphone, with phase difference 90°. Resultant amplitude = √(9 + 16) = 5.0 units. Intensity is proportional to 25, between the in-phase value 49 and the opposed value 1. Check: 25 is also 9 + 16, the sum of separate intensities, which is what 90° phase difference always gives, because cos 90° = 0 kills the cross term 2A₁A₂cos φ. That cross term is the **interference term**. All of interference physics lives in it.

If the frequencies differ, phasors rotate at different rates, the relative angle drifts, and the sum is not a single sinusoid. That drifting is beats (Topic 3) and, with many frequencies, wave packets (Topic 5).

## 1.4 When superposition fails

Superposition is a property of linear systems, not a law of nature. It fails when amplitude is large enough that the system's response stops being proportional.

- A pendulum at large angle: period depends on amplitude; two swings do not add.
- Sound at very high intensity: air compresses nonlinearly, crests travel faster than troughs, and the wave steepens into a shock. A sonic boom is superposition failing.
- Water waves that break: the crest outruns the base.
- A guitar string plucked hard: tension changes during the cycle, pitch bends slightly.
- Electronic amplifiers driven into clipping: output is not proportional to input, new frequencies appear.

The practical test: double the input. If the output doubles and nothing new appears, you are in the linear regime and may superpose. Most engineering wave problems — acoustics at normal levels, optics, radio, small vibrations — live there, which is why this sprint's tools are so widely used. But state the assumption. A calculation that silently assumes linearity for a breaking wave or a saturated amplifier is wrong before the arithmetic starts.

Boundary conditions superpose too, with care. If each solution separately satisfies a fixed-end condition y = 0 at x = 0, the sum does as well. That is how standing-wave modes (Topic 4) and Fourier series on a string (Topic 7) are built: each mode obeys the boundaries, so any sum of modes does.

## Summary

In a linear system, solutions add point by point with signs; the sum is again a solution. Amplitudes and fields add; intensities do not, because intensity is quadratic and carries an interference cross term. Same-frequency sinusoids add as phasor arrows. Large amplitudes break linearity and with it superposition.

**What you can now do:** decide whether superposition applies to a given system, add two waves at a point, compute a resultant amplitude from amplitudes and phase difference, and check the result in the in-phase, opposed, and 90° limits.

**Used later in:** every topic of this sprint, then acoustics (wave-acoustics), optics and diffraction, and quantum mechanics, where superposition of amplitudes is the central rule.

## Calculation exercises

1. At one point, wave 1 has displacement +2.5 cm and wave 2 has −1.0 cm at the same instant. What is the total displacement? Later wave 1 is +2.5 cm and wave 2 is +1.0 cm. Now what?
2. Two waves of amplitude 6.0 units each arrive in phase. Find resultant amplitude and intensity relative to one wave alone. Repeat for phase difference 180° and 90°.
3. Amplitudes 5.0 and 12 units, phase difference 90°. Find resultant amplitude. Then find it for phase difference 60° (cos 60° = 0.50).
4. A single wave has intensity 2.0 W/m². A second identical wave arrives in phase. What is the total intensity? What if it arrives 180° out of phase?
5. Three identical waves, amplitude A each, arrive with phases 0°, 120°, 240°. Use phasor reasoning to find the resultant amplitude.
6. Wave A: y = 3 sin(ωt). Wave B: y = 4 cos(ωt). Write the sum as a single sinusoid R sin(ωt + φ): find R and φ.
7. A string pulse of peak 5.0 cm meets an identical upright pulse. What is the peak during exact overlap? If instead the second pulse is inverted, what is the displacement at overlap, and is the string moving or still there?
8. An amplifier gives 2.0 V out for 0.10 V in, and 3.4 V out for 0.20 V in. Is it linear in this range? Can you superpose two inputs reliably? Justify with numbers.

## Solutions

1. **+1.5 cm**, then **+3.5 cm**. Signs matter; addition is algebraic.
2. In phase: A = **12 units**, intensity **4 times** one wave (amplitude doubled). 180°: A = **0**, intensity **0**. 90°: A = 6√2 ≈ **8.5 units**, intensity **2 times** one wave.
3. 90°: √(25 + 144) = **13 units**. 60°: A² = 25 + 144 + 2(5)(12)(0.50) = 229, A ≈ **15.1 units**. Check: between 13 (90°) and 17 (0°). Plausible.
4. In phase amplitude doubles, intensity quadruples: **8.0 W/m²**. Out of phase: **0**. The missing energy appears at other positions (Topic 2).
5. Three equal arrows at 120° close into a triangle: resultant **zero**. This is why three-phase power with balanced loads has no neutral current.
6. R = √(9 + 16) = **5**. cos(ωt) = sin(ωt + 90°), so phasors 3 at 0° and 4 at 90° give φ = arctan(4/3) ≈ **53°**. Sum = 5 sin(ωt + 53°).
7. Upright + upright: peak **10 cm**. Inverted: displacement **0** at overlap, but the string is **moving**; energy is kinetic at that instant.
8. Gain is 20 for the first input, 17 for the second. Output did not double when input doubled, so it is **not linear** here (approaching saturation). Superposition is unreliable; expect distortion and new frequencies.

## Essay prompts

1. Explain to a shopkeeper why two loudspeakers can make a spot in a room quieter than one loudspeaker alone, without any energy disappearing. Where does the energy go?
2. A student adds intensities of two in-phase waves and gets twice the single intensity. Find the error, explain what quantity actually adds, and show with numbers how large the error is.
3. Give two real systems where superposition fails, state the physical reason in each case, and describe the observable symptom that tells you linearity is gone.
