# 4. Standing waves as superposition

Pluck a guitar string and it does not look like a wave travelling anywhere. It bulges up, flattens, bulges down, with the ends pinned and the middle moving most. Yet the string obeys the same wave equation as a travelling pulse. The resolution: a standing wave is two travelling waves, equal and opposite, added. Nothing new is needed beyond superposition and boundary conditions. You met modes with coupled oscillators; here is the continuous version, derived rather than asserted.

## 4.1 Adding two counter-propagating waves

Take two waves of amplitude A, same frequency and wavelength, travelling in opposite directions:

$$ y₁ = A sin(kx − ωt),    y₂ = A sin(kx + ωt) $$

where k = 2π/λ is the **wavenumber** and ω = 2πf. Add them with the sum identity:

$$ y = y₁ + y₂ = 2A sin(kx) cos(ωt) $$

Read the structure. The spatial part sin(kx) fixes the shape; the time part cos(ωt) scales the whole shape up, through zero, and down. Shape and time have separated. That separation is the signature of a **standing wave**.

Points where sin(kx) = 0 never move: **nodes**, at kx = 0, π, 2π, …, i.e. x = 0, λ/2, λ, 3λ/2, … Node spacing is λ/2. Points where |sin(kx)| = 1 move with maximum amplitude 2A: **antinodes**, halfway between nodes, at x = λ/4, 3λ/4, … Every point oscillates at frequency f, in phase with its neighbours between the same pair of nodes, and exactly out of phase (180°) with points in the next segment. There is no travelling phase; the pattern stands.

Worked check. At t such that cos(ωt) = 0, y = 0 everywhere: the string is flat, like the colliding pulses of Topic 1, and moving fastest. A quarter period later cos(ωt) = ±1 and the string is at maximum displacement, momentarily still. Energy sloshes between kinetic (flat, moving) and potential (bent, still) twice per cycle, but on average no energy travels along an ideal standing wave: the two component waves carry equal power in opposite directions, net zero. A real plucked string slowly loses energy to sound and heat, which is why the note decays; the standing pattern is the shape of that decay.

> **Misconception:** "A standing wave is not really a wave, because nothing travels." The components travel; the sum does not. Every point still obeys the wave equation, energy still oscillates between forms, and if you cut the string the pattern dies instantly. Standing refers to the pattern, not to an absence of wave physics.

## 4.2 Boundary conditions select the modes

A string of length L fixed at both ends must have nodes at x = 0 and x = L. Node spacing λ/2 must fit L a whole number of times:

$$ L = n λ/2,    n = 1, 2, 3, … $$

so allowed wavelengths are λ_n = 2L/n and allowed frequencies, with wave speed v on the string, are

$$ f_n = v/λ_n = n v/(2L) = n f₁ $$

The **fundamental** f₁ = v/(2L) is the lowest mode, one bulge. Higher modes, **harmonics** or overtones, are exact integer multiples: 2f₁, 3f₁, … That integer ladder is why musical pitch is well defined and why a string's tone is rich: a pluck excites many modes at once (Topic 7 decomposes the pluck shape into them), all harmonically related.

Change the boundaries, change the ladder. A pipe open at both ends has pressure nodes (displacement antinodes) at both ends and the same f_n = nv/(2L) with v the speed of sound. A pipe closed at one end has a displacement node at the closed end and antinode at the open end: L = λ/4, 3λ/4, …, so only odd harmonics, f = (2n − 1)v/(4L). That is why a clarinet (approximately closed-open) sounds hollow compared with a flute: its even harmonics are missing. Acoustics next sprint develops this; the mechanism is pure boundary bookkeeping.

Worked example. Guitar string L = 0.65 m, fundamental 196 Hz (G string). Wave speed on string v = 2Lf₁ = 2 × 0.65 × 196 ≈ 255 m/s. Third harmonic: 588 Hz, wavelength 2L/3 ≈ 0.43 m, with nodes at 0, 0.217, 0.433, 0.65 m. Check: node spacing λ/2 = 0.217 m, three segments fill 0.65 m. Consistent. Pressing the string at its midpoint halves L, doubles f₁ to 392 Hz: one octave, exactly as every guitarist knows.

## 4.3 Unequal counter-propagating waves: partial standing waves

Perfect standing waves need equal amplitudes. If the reflected wave is weaker (lossy boundary, imperfect reflection), the sum is a standing wave plus a travelling remainder. Nodes become minima that do not reach zero. Engineers quantify this with the **standing wave ratio**, SWR = (A_max)/(A_min) of the envelope, where A_max = A₁ + A₂ and A_min = |A₁ − A₂|. SWR = 1 means pure travelling wave, no reflection, all power delivered. Large SWR in a radio antenna feed line means power is reflecting back toward the transmitter instead of radiating, heating the cable and possibly damaging the amplifier. Measuring SWR is measuring the quality of a boundary match, using nothing but Topic 1 phasor addition along the line.

The same idea in a room: sound reflecting off walls forms partial standing waves, so bass is loud in corners (pressure antinodes) and weak at certain seats. Moving a subwoofer or a chair by a quarter wavelength changes the result, which at 60 Hz means about 1.4 m. Placement is interference management.

## 4.4 Standing waves store energy; travelling waves transport it

Contrast the two. A travelling wave carries energy at speed v; intensity is power per area crossing a surface. An ideal standing wave stores energy in place, oscillating between kinetic and potential, transporting none on average. Resonators — strings, organ pipes, microwave cavities, laser cavities — are standing-wave devices: energy builds up over many cycles because it is trapped between reflecting boundaries, leaking slowly. That build-up is resonance and Q factor from the damped-oscillation sprint, now in spatial form. A laser cavity is two mirrors with a standing wave between them; only frequencies fitting L = nλ/2 survive, which is why laser output is spectrally narrow (Topic 8).

## Summary

A standing wave is two equal counter-propagating waves added: y = 2A sin(kx)cos(ωt), with fixed nodes every λ/2 and antinodes between. Boundary conditions quantise the allowed wavelengths and give the harmonic ladder f_n = nf₁. Unequal components give partial standing waves, measured by SWR. Standing waves store energy; travelling waves transport it.

**What you can now do:** derive the standing-wave form, locate nodes and antinodes, compute mode frequencies for strings and pipes from length and wave speed, and interpret SWR and room bass patterns as partial standing waves.

**Used later in:** acoustics (instruments, rooms), optics (laser cavities, thin-film resonances), antennas and transmission lines, and quantum mechanics, where bound states are standing waves with quantised energies.

## Calculation exercises

1. Standing wave y = 0.040 sin(6.28x) cos(1256t), SI units. Find amplitude of each travelling component, λ, f, node positions in the first metre.
2. String L = 0.80 m, wave speed 320 m/s. Fundamental and third harmonic frequencies? Wavelength of the third harmonic?
3. A string fundamental is 110 Hz. Length is shortened to 2/3 by fingering. New fundamental? What musical interval is that, roughly (ratio)?
4. Organ pipe open at both ends, L = 1.70 m, sound speed 343 m/s. Fundamental? Same pipe closed at one end: fundamental and next allowed frequency?
5. Two counter-propagating waves, amplitudes 5.0 and 3.0 units. Envelope max, min, and SWR?
6. A feed line has SWR = 3.0. Ratio of reflected to forward amplitude? (Use SWR = (1 + r)/(1 − r) where r is amplitude ratio.)
7. Room dimension 4.3 m between rigid walls. Lowest standing-wave (axial mode) frequency for sound, 343 m/s? Where are pressure antinodes?
8. Violin string L = 0.33 m, fundamental 440 Hz. Wave speed on the string? If tension increases by 4.0%, frequency change, given v ∝ √tension?

## Solutions

1. Component amplitude **0.020 m** (half of 0.040). k = 6.28 rad/m, λ = 2π/k = **1.0 m**. ω = 1256 rad/s, f = **200 Hz**. Nodes at x = **0, 0.50, 1.0 m**.
2. f₁ = v/(2L) = 320/1.60 = **200 Hz**; f₃ = **600 Hz**; λ₃ = 2L/3 ≈ **0.53 m**. Check v = fλ = 600 × 0.53 ≈ 320 m/s.
3. f ∝ 1/L, so f = 110 × 3/2 = **165 Hz**, ratio 3:2, a perfect fifth.
4. Open: f₁ = 343/(2 × 1.70) ≈ **101 Hz**. Closed: f₁ = 343/(4 × 1.70) ≈ **50 Hz**; next allowed is odd harmonic 3f₁ ≈ **151 Hz**. No 101 Hz mode.
5. Max **8.0**, min **2.0**, SWR = **4.0**.
6. (1 + r)/(1 − r) = 3 gives 1 + r = 3 − 3r, r = **0.50**. Reflected amplitude half the forward; reflected power one quarter.
7. f₁ = v/(2L) = 343/8.6 ≈ **40 Hz**. Pressure antinodes at the **walls** (and node at centre, 2.15 m). Hence bass piles up in corners.
8. v = 2Lf₁ = 2 × 0.33 × 440 ≈ **290 m/s**. v rises by √1.04 ≈ 1.020, so f rises ≈ **2.0%**, to about 449 Hz. Small tension changes, audible pitch changes.

## Essay prompts

1. Explain why a plucked string sounds one definite pitch even though many modes vibrate at once. What would it sound like if mode frequencies were not integer multiples?
2. A radio engineer treats high SWR as a fault; a laser physicist treats a high-Q standing wave as the whole point. Explain both positions using energy storage versus transport.
3. Your room has boomy bass in the corners and weak bass at your chair. Explain with standing waves and numbers, and propose two fixes that do not involve buying equipment.
