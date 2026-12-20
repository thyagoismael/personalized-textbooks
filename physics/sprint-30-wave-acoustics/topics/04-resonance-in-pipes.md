# Topic 4 — Resonance in Pipes

Blow across the mouth of an empty bottle and it hums one definite note. Fill it halfway and the note rises. The bottle is selecting, from the broadband noise of your breath, the frequencies that fit its air column as standing waves. Every flute, organ pipe, trumpet, and didgeridoo is this selection made deliberate. The mathematics is the standing-wave boundary-value problem from wave-equation and wave-superposition, with one new twist: for sound, the convenient variable is pressure, and its boundary conditions are the opposite of displacement's.

## Boundary conditions: the twist

At a **closed end** (a wall, a stopped pipe end), air cannot move: displacement node, s = 0. But pressure swings maximally there — parcels pile against the wall — so it is a pressure antinode. At an **open end**, pressure must equal atmospheric (the outside air is a huge reservoir): pressure node, Δp ≈ 0, and displacement is maximal, a displacement antinode. Topic 1's 90° phase offset is exactly this swap. Most student errors in this topic come from drawing displacement patterns and reading them as pressure, or vice versa. Pick one variable and stay with it; below, patterns are described in displacement unless stated.

## Open–open pipe

Both ends displacement antinodes. The shortest pattern fitting antinode–antinode is half a wavelength: L = λ₁/2. Higher modes fit integer half-wavelengths:

$$f_n = n v/(2L),    n = 1, 2, 3, ...$$

All harmonics present. A flute or open organ pipe of L = 0.66 m at v = 343 m/s: f₁ = 343/1.32 ≈ 260 Hz, near middle C. Halving the effective length (opening the octave hole, or overblowing) doubles f₁.

## Closed–open pipe

One end displacement node, other antinode. Shortest fit is a quarter wavelength: L = λ₁/4. Next fit adds half a wavelength: L = 3λ/4, then 5λ/4. Only odd harmonics:

$$f_n = n v/(4L),    n = 1, 3, 5, ...$$

A clarinet (effectively closed at the reed end) overblows to the third harmonic, a twelfth, not the octave — a direct audible consequence of the missing even harmonics. Its hollow timbre is the same fact heard another way (Topic 7). For the same length, a closed pipe sounds an octave lower than an open one, which is why stopped organ pipes save space and why a bottle hums low for its size.

> **Misconception:** "The air in a pipe vibrates at the frequency of whatever blows it, and the pipe just amplifies." Backwards. The pipe's geometry admits only its resonant frequencies as standing waves; the breath or reed supplies broadband energy and feedback, and the column locks the oscillation to a resonance. Blow harder and the note jumps to the next allowed harmonic (overblowing) rather than sliding up continuously — proof that the pipe, not the breath, chooses the frequency. The same locking happens in lasers, oscillators, and vocal tracts.

## End correction and real pipes

The pressure node at an open end sits slightly outside the physical opening, because air just outside also moves. The effective length is

$$L_eff = L + 0.6r$$

per open end, r the pipe radius (more precisely 0.61r for an unflanged end). For a wide, short pipe this is a big correction; for a long thin flute, small. Temperature also matters: f ∝ v ∝ √T, so an organ tuned at 15 °C is sharp at 25 °C by factor √(298/288) = 1.017, about 30 cents (a third of a semitone) — organists and orchestras retune as halls warm up, and a cold church organ fights the strings, whose pitch falls as they warm and stretch.

Resonance sharpness is Q from the damped-driven sprint: a pipe driven off-resonance responds weakly; at resonance, amplitude builds until radiation and wall losses balance input. Radiation from the open end is both the useful output and a loss — a pipe that radiated nothing would be inaudible, a pipe that radiates too freely has low Q and a weak, breathy note. Instrument design is largely managing this trade-off with bells, flares, and hole sizes.

**Worked check 1 — bottle.** A bottle with air column L = 0.15 m, closed at the bottom, open at the neck (ignore neck effects): f₁ = v/(4L) = 343/0.60 ≈ 572 Hz. Fill to L = 0.10 m: f₁ = 858 Hz. Ratio 1.5, a musical fifth — testable with a phone tuner app. Real bottles are Helmholtz resonators (neck mass + cavity spring) when the neck is narrow, so treat this as an estimate; the direction and rough size are right.

**Worked check 2 — organ pipe.** Open pipe for f₁ = 65.4 Hz (C2): L = v/(2f) = 343/130.8 = 2.62 m. Closed version: L = v/(4f) = 1.31 m. The great bass pipes you see on organ facades are metres tall for arithmetic reasons, and the lowest notes use stopped pipes or folded tubes to fit the building.

**Worked check 3 — end correction.** A pipe L = 0.50 m, r = 0.040 m, open at both ends. L_eff = 0.50 + 2 × 0.6 × 0.040 = 0.548 m. f₁ = 343/(2 × 0.548) = 313 Hz, versus 343 Hz uncorrected — a 9% error, over a semitone, if you ignore the correction. Wide pipes demand it.

## Driven pipes, losses, and why notes speak

A pipe resonance is not infinitely sharp. Radiation from the open end, viscosity and heat conduction in the thin boundary layer at the walls, and turbulence at sharp edges all drain energy, giving Q values typically between 20 and 100 for wind instruments. That finite Q is a feature: it sets how fast a note speaks (build-up time of order Q/f cycles), how stable the pitch is against blowing pressure, and how forgiving the instrument is to play. A very high-Q pipe would be pure but slow and temperamental; a low-Q pipe speaks fast and bends pitch easily, as a saxophone player exploits and a recorder player suffers. Wall material matters far less than geometry for the air column itself — a plastic flute and a silver flute of identical bore sound nearly identical in blind tests — because the vibrating medium is air, and the wall's job is only to be smooth, rigid, and the right shape. Where material does matter is in the player's hands and in manufacturing precision. The same loss analysis sizes muffler resonators and duct silencers: a resonance with no damping is a whistle waiting for excitation, and deliberate damping — perforated linings, absorptive fill — is how engineers keep pipe resonances from becoming noise sources.

## Exercises — calculation

1. Open pipe L = 0.85 m at 20 °C. f₁, f₂, f₃?
2. Closed pipe L = 0.85 m. First three resonant frequencies? Compare with Exercise 1.
3. A flute's effective length for its lowest note is 0.60 m (open–open). f₁ at 20 °C? At 30 °C (v = 349 m/s)? Percentage change?
4. Design a closed pipe for f₁ = 110 Hz (A2) at 20 °C, radius 0.030 m, including end correction: physical length?
5. A pipe open at both ends resonates at 340, 680, 1020 Hz. Length? A second pipe resonates at 170, 510, 850 Hz. Type and length?
6. A clarinet effective length 0.66 m (closed–open). f₁ and the overblown note (third harmonic). What interval is that, in ratio?
7. A bottle hums at 400 Hz; water is added until it hums at 600 Hz. Ratio of air-column lengths (closed-pipe model)?
8. An exhaust pipe / muffler tube of length 1.2 m, open–open, is excited by engine pulses. Resonant frequencies below 500 Hz? Why might one engine speed boom?

## Solutions

1. f₁ = 343/(2 × 0.85) = 202 Hz; f₂ = 404 Hz; f₃ = 606 Hz.
2. f₁ = 343/(4 × 0.85) = 101 Hz; next 303 Hz, then 505 Hz. Half the open pipe's f₁, odd harmonics only.
3. f₁ = 343/1.20 = 286 Hz. At 30 °C: 349/1.20 = 291 Hz. Change +1.7%, about 30 cents sharp.
4. L_eff = v/(4f) = 343/440 = 0.780 m. Subtract end correction 0.6 × 0.030 = 0.018 m: L = 0.762 m.
5. All harmonics, spacing 340 Hz: open–open, L = v/(2 × 340) = 0.50 m. Odd only, f₁ = 170: closed–open, L = v/(4 × 170) = 0.50 m. Same length, different boundary conditions.
6. f₁ = 343/(4 × 0.66) = 130 Hz. Third harmonic 390 Hz, ratio 3:1, an octave plus a fifth (twelfth).
7. f ∝ 1/L, so L₂/L₁ = 400/600 = 0.67. The air column shortened to two-thirds.
8. f_n = n × 343/(2 × 1.2) = n × 143 Hz: 143, 286, 429 Hz. When engine pulse frequency (rpm × cylinders / 120 for a four-stroke, roughly) hits one of these, the tube resonates and booms; muffler design moves or damps these resonances.

## Exercises — essay

1. Explain to a shopkeeper why a clarinet and a flute of similar length sound different in pitch range and tone colour, using boundary conditions and harmonics.
2. "Blowing harder makes the note higher, so the breath sets the frequency." Refute with overblowing and with what happens between harmonics.
3. An organ and a string orchestra tune together in a cold hall; by the second half, they clash. Who moved which way, and why? Include the √T law.

## Summary

Closed end: displacement node, pressure antinode. Open end: the reverse. Open–open: f_n = nv/(2L), all harmonics. Closed–open: f_n = nv/(4L), odd harmonics only, an octave lower for the same length. Add end correction 0.6r per open end; pitch scales as √T.

**What you can now do:** predict pipe resonances, identify pipe type from a harmonic list, size a pipe for a target note with end correction, and estimate temperature drift.

**Forward:** Topic 5 does the same boundary-value problem for strings, where tension and mass density replace the speed of sound — and where the player, not the air, sets the length.
