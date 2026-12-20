# 8. Coherence: when interference survives

Two flashlights shining on a wall produce no interference fringes, though light is a wave and Topic 2 promises bands. A laser through the same apparatus produces sharp fringes. The difference is not wave versus particle. It is **coherence**: whether the phase relationship between waves stays predictable long enough, and over large enough path differences, for interference to be visible. Every interference measurement in this sprint silently assumed coherence. This topic states the assumption, quantifies it, and shows where it bites.

## 8.1 Temporal coherence: phase memory in time

A real source does not emit an endless pure sinusoid. It emits wave trains of finite duration, with phase resetting randomly between them, equivalently a spread of frequencies Δν around the centre ν. (ν, Greek nu, is standard for light frequency.) The **coherence time** τ_c is how long the phase remains predictable:

$$ τ_c ≈ 1/Δν $$

This is Topic 5's Δt·Δf ≈ 1 read backwards: narrow spectrum, long phase memory. The **coherence length** is how far light travels in that time:

$$ L_c = c τ_c ≈ c/Δν ≈ λ²/Δλ $$

where Δλ is wavelength spread. The last form is the practical one for light. Constants of order unity depend on spectral shape and definitions; treat these as estimates, not exact equalities.

Numbers make the point. Sunlight, Δλ of order 300 nm around 550 nm: L_c ≈ (550 nm)²/300 nm ≈ 1,000 nm = 1 µm, only about two wavelengths. White-light fringes exist only at path differences near zero, which is why soap-film colours (Topic 2, path differences under a micrometre) work in sunlight but a metre-scale interferometer does not. A filtered lamp, Δλ = 0.1 nm: L_c ≈ 3 mm. A modest laser, Δν = 1 MHz: τ_c = 1 µs, L_c = 300 m. A stabilised laser reaches kilometres. Interference over large path differences is a laser privilege.

Worked example. An LED, centre λ = 630 nm, Δλ = 20 nm. L_c ≈ λ²/Δλ = (630 × 10⁻⁹)²/(20 × 10⁻⁹) ≈ 2.0 × 10⁻⁵ m = 20 µm. Fringes in an interferometer using this LED wash out once path difference exceeds a few tens of micrometres. Check the scale: 20 µm is about 32 wavelengths. The LED is far more coherent than sunlight, far less than a laser. That ordering matches laboratory experience.

## 8.2 Fringe visibility: partial coherence measured

Real patterns are rarely perfect. **Fringe visibility** (contrast) quantifies quality:

$$ V = (I_max − I_min)/(I_max + I_min) $$

V = 1 is perfect contrast, minima at zero. V = 0 is no pattern. As path difference grows toward L_c, V falls from 1 toward 0; measuring V versus path difference is measuring coherence. Unequal beam intensities also reduce V (Topic 2, exercise 4), so a careful experiment separates the two causes: balance intensities first, then attribute remaining contrast loss to coherence.

> **Misconception:** "Incoherent light does not interfere at all." It interferes at small enough path difference. White-light fringes near zero path difference are sharp and coloured, each wavelength forming its own pattern, reinforcing only where all agree. Incoherence limits the range of Δ over which fringes survive; it does not abolish interference.

## 8.3 Spatial coherence: phase across a wavefront

**Spatial coherence** asks whether phase is predictable between two separated points across the beam at one instant. A point source gives a spherical wave with definite phase relation across any surface: fully spatially coherent. An extended source, like the Sun's disc or a lamp filament, is many independent points; their fringe patterns overlap shifted, washing out contrast unless apertures select a small enough piece. The coherence width at distance R from a source of size s is of order λR/s. Sunlight at Earth: λ ≈ 550 nm, R = 1.5 × 10¹¹ m, s ≈ 1.4 × 10⁹ m, giving coherence width of order 60 µm. That is why sunlight interference needs tiny separations, and why stellar interferometers, measuring star diameters from fringe visibility versus baseline, are precision instruments. Lasers, emitting from one mode, are spatially coherent across the whole beam.

Sound version: two loudspeakers fed from one oscillator are coherent and interfere as Topic 2 describes. Two independent oscillators at nominally the same frequency drift in phase; the pattern wanders and time-averages away, leaving beats or mush. Coherence is about phase relationship, not about the medium.

## 8.4 Coherence as a tool and a nuisance

**Interferometry** (Topic 2) needs L_c longer than the path differences used; laser choice follows from that number. **Holography** records interference between object and reference beams; it became practical only with lasers. **Optical coherence tomography** in medicine runs the logic in reverse: deliberately short coherence length (broad spectrum) selects reflections from one depth at a time, imaging tissue layers micrometres apart. Short coherence as a feature.

Nuisance side: laser speckle, the grainy pattern from coherent light scattering off rough surfaces, is interference with random path differences within L_c. Incoherent illumination (LED, sunlight) gives smooth images precisely because fringes average out. Display and microscopy lighting design chooses coherence deliberately. In radio, multipath fading is coherence at work: reflected signals within coherence time interfere, creating dead spots that move as you move; systems fight it with diversity and equalisation.

A practical habit follows. Before designing or interpreting any interference experiment, write down three numbers: the largest path difference involved, the source coherence length, and the expected visibility. If the first exceeds the second, no alignment skill will rescue the fringes; change the source, narrow its spectrum with a filter at the cost of brightness, or reduce the path difference. Many failed demonstrations are coherence failures misdiagnosed as alignment failures, and the three-number check separates them in advance.

The unifying statement: interference is always happening between wave components. Coherence decides whether the pattern holds still and stands out, or averages into uniform intensity. Visibility, path difference, and L_c are the three numbers that decide.

## Summary

Coherence is phase predictability. Temporal coherence: τ_c ≈ 1/Δν, L_c ≈ λ²/Δλ; fringes survive only for path differences within about L_c. Spatial coherence limits source size and aperture separation. Visibility V measures contrast and falls as coherence is lost. Lasers are long-coherence; sunlight is about a micrometre; LEDs sit between.

**What you can now do:** estimate coherence time and length from spectral width, judge whether fringes will be visible at a given path difference, compute visibility from intensities, and explain flashlights versus lasers, speckle, and white-light fringes.

**Used later in:** optics (interferometers, holography, imaging), acoustics and radio multipath, and quantum mechanics, where coherence and its loss (decoherence) govern interference of matter waves.

## Calculation exercises

1. Laser Δν = 10 MHz. Coherence time and length? (c = 3.0 × 10⁸ m/s.)
2. Lamp with filter: λ = 589 nm, Δλ = 0.050 nm. Coherence length? Fringes at path difference 1.0 cm: visible?
3. White light Δλ ≈ 300 nm at 550 nm. L_c? Why do soap films show colours but window glass (millimetres thick) does not show interference colours in sunlight?
4. Fringes with I_max = 9.0, I_min = 1.0 units. Visibility? If beams were equal and fully coherent, what would I_min be?
5. LED λ = 850 nm, Δλ = 40 nm. L_c and τ_c?
6. Two speakers from independent oscillators, both nominally 440 Hz, drifting by 0.5 Hz relative. Describe the interference pattern at a fixed point over 10 s.
7. Source size s = 1.0 mm, λ = 550 nm, screen distance R = 1.0 m. Spatial coherence width, order λR/s? What aperture separation still gives fringes?
8. An interferometer must work at path difference 10 m. Maximum Δν of the source, order of magnitude? What kind of source is required?

## Solutions

1. τ_c ≈ 1/10⁷ = **0.10 µs**; L_c = cτ_c = **30 m**.
2. L_c ≈ λ²/Δλ = (589 × 10⁻⁹)²/(0.050 × 10⁻⁹) ≈ **6.9 mm**. Path difference 1.0 cm exceeds L_c: fringes **washed out** or very weak.
3. L_c ≈ **1.0 µm**. Soap film path differences are under a micrometre, within L_c: colours. Window glass round trip is millimetres, thousands of times L_c: patterns from all wavelengths average to uniform. No colours.
4. V = (9 − 1)/(9 + 1) = **0.80**. Equal coherent beams give I_min = **0**, V = 1. The nonzero minimum signals unequal beams, partial coherence, or both.
5. L_c = (850 × 10⁻⁹)²/(40 × 10⁻⁹) ≈ **18 µm**. τ_c = L_c/c ≈ **6.0 × 10⁻¹⁴ s**. Short, as expected for a broad source.
6. Relative phase cycles every 1/0.5 = 2 s. The point cycles through constructive and destructive about **5 times in 10 s**: loudness pulsing, beats, no stable pattern. Time-averaged intensity is the sum of separate intensities.
7. Width ≈ 550 × 10⁻⁹ × 1.0/1.0 × 10⁻³ = **0.55 mm**. Apertures separated by less than roughly this still give fringes; wider separation washes them out. Hence pinholes in classic demonstrations.
8. Need L_c above 10 m, so Δν below about c/10 = **30 MHz**, and in practice well below for good visibility. A **laser**; lamps and LEDs fall short by orders of magnitude.

## Essay prompts

1. Two flashlights give no fringes and a laser does. Explain using coherence length and path difference, with numbers for sunlight and a laser. Why is "light is a wave" not enough to guarantee fringes?
2. Optical coherence tomography uses short coherence length on purpose. Explain how broad spectrum becomes depth resolution, and why a laser would ruin the instrument.
3. A student measures fringe visibility falling as path difference increases and concludes the light is "becoming particles." Correct the conclusion and state what the measurement actually determines.
