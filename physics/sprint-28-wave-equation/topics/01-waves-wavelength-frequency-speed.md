# 1. Waves, Wavelength, Frequency, and Speed

Flick one end of a long rope tied to a post. A hump runs down the rope, hits the post, and comes back. No piece of rope travelled to the post: each piece moved up, then down, roughly in place. What travelled was a pattern, and with it energy and information. That distinction — matter stays, pattern moves — is the whole subject of this sprint. It covers guitar strings, sound in air, ripples on a tank, seismic shaking, radio, and light. The mathematics is shared; only the medium and the speed change.

## What a wave is

A **wave** is a disturbance that propagates through space, carrying energy without net transport of the medium. The disturbance is described by a quantity that depends on position and time. On a string it is transverse displacement y(x, t): how far sideways the point at position x has moved at time t. In sound it is pressure variation p(x, t) or air displacement along the direction of travel. In light it is electric and magnetic field. The symbol changes; the structure does not.

Waves divide by geometry of motion. In a **transverse wave**, displacement is perpendicular to propagation: string, light, water surface approximately. In a **longitudinal wave**, displacement is parallel to propagation: sound in air, compression waves in a rod, a pushed slinky. Some waves mix both: surface water waves move particles in ellipses, seismic Rayleigh waves roll. Do not force every wave into one box; ask what quantity oscillates and in which direction.

A **pulse** is a single localized disturbance. A **periodic wave** repeats in time; a **sinusoidal (harmonic) wave** is the pure case,

$$y(x, t) = A cos(kx - ωt + φ)$$

Four numbers describe it, and this topic defines all four. Later topics derive why this shape travels unchanged on an ideal string, what happens when two such waves overlap, and what boundaries do to them.

## Amplitude, period, frequency

**Amplitude** A is the maximum displacement from equilibrium, in metres for a string. It sets energy: for most linear waves energy is proportional to A². Double the amplitude, four times the energy. This square law recurs everywhere — sound intensity, light intensity, seismic damage estimates.

Fix one point x and watch it move in time. It oscillates with **period** T, the seconds per full cycle. **Frequency** f = 1/T is cycles per second, unit hertz (Hz). **Angular frequency** ω = 2πf = 2π/T is radians per second; one cycle is 2π radians of phase. Confusing f and ω is the most common arithmetic error in wave work. Check: a 440 Hz tuning fork has ω = 2π × 440 ≈ 2765 rad/s, not 440 rad/s. Whenever a formula contains cos(ωt), ω must be angular; whenever a specification sheet says Hz, it is f.

**Phase** is the argument of the cosine, kx − ωt + φ, in radians. Points with the same phase are at the same stage of the cycle: both at crest, both crossing zero going down. φ is the phase offset at x = 0, t = 0. Phase differences matter more than absolute phase: two sources in phase reinforce, half a cycle (π radians) out of phase they cancel. That is the seed of interference, next sprint.

## Wavelength and wave number

Freeze time and look along x. The pattern repeats every **wavelength** λ (lambda), metres per cycle in space. Crest to next crest is λ; crest to trough is λ/2. The **wave number** k = 2π/λ is radians of phase per metre, the spatial twin of ω. A short wavelength means large k: phase changes fast in space. A 440 Hz sound wave in air, λ ≈ 0.78 m, has k ≈ 8.1 rad/m. A 100 MHz radio wave, λ = 3.0 m, has k ≈ 2.1 rad/m. Visible light at 550 nm has k ≈ 1.1 × 10⁷ rad/m — phase spinning millions of times per metre, which is why optics needs interferometers, not rulers, to measure path differences.

Table of scales worth memorizing:

| Wave | f | Speed | λ |
|---|---|---|---|
| Ocean swell | 0.1 Hz | 15 m/s | 150 m |
| Guitar A string (fundamental) | 110 Hz | 264 m/s on string | 2.4 m on string |
| Sound, middle A in air | 440 Hz | 343 m/s | 0.78 m |
| Ultrasound imaging | 5 MHz | 1540 m/s in tissue | 0.31 mm |
| FM radio | 100 MHz | 3.0 × 10⁸ m/s | 3.0 m |
| Green light | 5.5 × 10¹⁴ Hz | 3.0 × 10⁸ m/s | 550 nm |

Note the guitar row: wavelength on the string is set by string length, and the sound wavelength in air at the same frequency is different, because speeds differ. Frequency is what the source imposes and what boundaries preserve; wavelength adapts to the medium. Remember that sentence; Topic 6 uses it at every interface.

## The speed relation v = fλ

In one period T, the pattern advances exactly one wavelength. So speed v = λ/T = fλ. In angular variables, v = ω/k. This is not a law of nature; it is bookkeeping from the definitions. The physics lies in what sets v for a given medium: tension and density for a string (Topic 2), stiffness and density for sound, the constants of electromagnetism for light. Given v from physics and f from the source, λ follows. Given λ from geometry — a string fixed at both ends fits half-wavelengths — f follows.

Worked example 1. A rope wave has crests 0.75 m apart passing a post twice per second. f = 2.0 Hz, λ = 0.75 m, so v = 1.5 m/s. Period T = 0.50 s, ω = 12.6 rad/s, k = 2π/0.75 = 8.38 rad/m. Check v = ω/k = 12.6/8.38 = 1.50 m/s. Consistent, as it must be.

Worked example 2. A siren at 700 Hz, sound speed 343 m/s at 20 °C. λ = 343/700 = 0.49 m. A wall 10 m away returns an echo after 20/343 ≈ 0.058 s. Check magnitude: sound crosses a room in tens of milliseconds, which is why echoes blur speech in a hall but a shout across a field returns as a distinct repeat.

Worked example 3. Wi-Fi at 2.4 GHz: λ = 3.0 × 10⁸ / 2.4 × 10⁹ = 0.125 m. Antenna elements are often a quarter wavelength, about 3 cm. At 5 GHz, λ = 6 cm, elements halve. This is why higher-frequency antennas shrink, and why a phone contains several antennas of different lengths.

> **Misconception:** "A faster wave means the particles move faster." No. Wave speed v is pattern speed. Particle speed is separate: for y = A cos(kx − ωt), a point on the string moves with maximum speed Aω. A loud 440 Hz tone with air displacement amplitude 10 μm has particle speed amplitude 2765 × 10⁻⁵ ≈ 0.028 m/s, while the pattern moves at 343 m/s, ten thousand times faster. Shaking the rope harder raises A and particle speed; it does not change v, which the rope and tension set. Confusing the two speeds breaks every energy calculation later.

## What sets the speed: preview

For mechanical waves, v = √(stiffness measure / inertia measure). String: v = √(F_T/μ), tension over mass per length. Sound in fluid: v = √(B/ρ), bulk modulus over density. Sound in a solid rod: v = √(E/ρ), Young's modulus over density. Stiffer medium, faster wave; denser medium, slower wave. Topic 7 works these properly. For light in vacuum, v = c = 3.00 × 10⁸ m/s, set by electric and magnetic constants, and no medium is needed. In glass, light slows to about c/1.5; frequency stays, wavelength shortens. That slowing, varying with frequency, is dispersion, Topic 8.

Speed also decides what "instant" means in engineering. An electrical signal in a cable travels near 2 × 10⁸ m/s, about 5 ns per metre. Across a circuit board that is negligible at low frequency and decisive at gigahertz clock rates, where a 30 cm trace delays a signal by a full cycle. A pressure surge in a water pipe travels near 1200 m/s; closing a valve fast sends a hammer blow down the pipe and back. Waves are not only acoustics; they are the reason nothing in a large system happens everywhere at once.

## Energy and intensity, briefly

A wave carries energy at speed v. **Intensity** I is power per unit area (W/m²) for waves spreading over area, or power for a string. For sinusoidal waves I is proportional to A² and, for mechanical waves, to f² as well: I ∝ ρ v ω² A² for sound, with a factor 1/2 from averaging. Practical consequence: to double sound intensity you need only √2 times the amplitude; to make a sound ten times as intense (roughly, noticeably louder) you need about 3.2 times the amplitude. Decibels exist because ears and instruments span many orders of magnitude; acoustics next sprint formalizes that.

Worked check. If amplitude triples at fixed frequency, intensity rises ninefold. If frequency doubles at fixed amplitude, intensity rises fourfold. If both happen, thirty-six-fold. Keep the squares straight; linear intuition underestimates wave energy badly.

## Exercises

1. A water wave has f = 0.50 Hz and λ = 12 m. Find v, T, ω, k.
2. Sound at 1000 Hz in air (343 m/s) and in water (1480 m/s): find λ in each and k in each.
3. A string wave y = 0.020 cos(5.0x − 40t) (metres, seconds). Find A, k, ω, f, λ, v, and maximum particle speed.
4. Radio station at 98.1 MHz. Find λ and the length of a quarter-wave antenna.
5. A pulse travels 30 m down a cable in 150 ns. Find signal speed as a fraction of c = 3.00 × 10⁸ m/s.
6. Two waves have amplitudes 1 mm and 3 mm at the same frequency. Ratio of intensities? If the second also has twice the frequency, ratio now?
7. A 256 Hz fork sounds in air at 343 m/s and the wave enters water at 1480 m/s. What happens to f, λ, v?
8. Seismic P wave speed 6000 m/s, dominant f = 2 Hz. Find λ. A building 30 m tall: is it large or small compared with λ, and why does that matter for how uniformly it is shaken?

## Solutions

1. v = fλ = 6.0 m/s. T = 2.0 s. ω = 2πf = 3.14 rad/s. k = 2π/12 = 0.524 rad/m. Check ω/k = 6.0 m/s.
2. Air: λ = 0.343 m, k = 18.3 rad/m. Water: λ = 1.48 m, k = 4.25 rad/m. Same f, faster medium, longer λ.
3. A = 0.020 m, k = 5.0 rad/m, ω = 40 rad/s, f = 6.37 Hz, λ = 1.26 m, v = ω/k = 8.0 m/s. Max particle speed Aω = 0.80 m/s, ten times slower than the pattern.
4. λ = 3.00 × 10⁸ / 9.81 × 10⁷ = 3.06 m. Quarter wave = 0.76 m.
5. v = 30 / 1.50 × 10⁻⁷ = 2.0 × 10⁸ m/s = 0.67c. Typical for cable.
6. Intensity ratio 9. With double frequency too: 9 × 4 = 36.
7. f stays 256 Hz (source and boundary preserve it). v rises to 1480 m/s. λ rises from 1.34 m to 5.78 m.
8. λ = 3000 m. Building is tiny compared with λ, so ground under it moves almost in unison; damage comes from acceleration of the whole base, not from different parts being pulled opposite ways. Short-λ waves would be a different, worse problem.

## Essay prompts

1. Explain to a shopkeeper why the rope hump reaches the post even though no rope does, and what exactly is being transported. Use one number from this topic.
2. Frequency is preserved across a boundary, wavelength is not. Argue why from the boundary's point of view: what must match, cycle by cycle, at the interface?
3. "Wave speed" and "particle speed" differ by orders of magnitude in sound. What would break in everyday experience if they were equal?

## Summary

A wave is a propagating pattern carrying energy. A, f (or ω = 2πf), λ (or k = 2π/λ), and phase describe a sinusoidal wave; v = fλ = ω/k is bookkeeping, while physics sets v from stiffness over inertia. Frequency is imposed by the source and preserved at boundaries; wavelength adapts.

What you can now do: read any y(x, t) expression and extract A, f, λ, v, particle speed; convert between f and ω without error; estimate λ for sound, radio, and light from memory of speeds.

Forward link: Topic 2 derives the wave equation for a string and shows v = √(F_T/μ) instead of asserting it (wave-equation).
